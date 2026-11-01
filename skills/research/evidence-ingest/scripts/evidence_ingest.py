#!/usr/bin/env python3
"""evidence-ingest: source-linked extraction with page accounting.

document -> extracted text -> structured assertion -> inspectable source passage

Three commands:

  ingest   Preserve the original bytes, extract text page by page (native text
           layer first, OCR only where a page has no usable text and OCR is
           available), and write an immutable extraction record with hashes,
           tool versions, page coverage, and line-level segments.
  check    Resolve each citation in an assertions file against one or more
           extraction records and report three separate results per citation:
           citation existence, passage match, and factual support. Support is
           never computed; it is copied from a human review and marked stale
           when the reviewed passage or source version no longer matches.
  passage  Print an exact source passage (page and character offsets) from an
           extraction record, with context, for inspection.

Required: Python 3.10+, pypdf 6.x. Optional for OCR: tesseract (5.x tested) and
pdftoppm (poppler-utils). No network access, no model calls.

The passage normalizer (_norm_map) is adapted from docuchat.app
pipeline/verifier.py (MIT, Copyright (c) 2026 Jacob Anderson), revision
f37a93ec344d93c5d456c84ad954942687779be2. See THIRD_PARTY_NOTICES.md.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import html
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path
from typing import Callable, Iterable

EXTRACTOR_NAME = "evidence-ingest"
EXTRACTOR_VERSION = "0.1.0"
EXTRACTION_SCHEMA = "evidence-ingest/extraction@1"
ASSERTIONS_SCHEMA = "evidence-ingest/assertions@1"
CORRECTIONS_SCHEMA = "evidence-ingest/corrections@1"
CHECK_SCHEMA = "evidence-ingest/check@1"

MIN_NATIVE_CHARS = 20          # fewer non-space native chars than this => try OCR
OCR_TIMEOUT_SECONDS = 180
CONTEXT_CHARS = 120

MATCHED = ("exact", "normalized", "normalized_dehyphenated")
SUPPORT_STATUSES = ("unreviewed", "supported", "partially_supported", "not_supported", "contradicted")

EXIT_OK = 0
EXIT_ERROR = 2
EXIT_PARTIAL = 3
EXIT_ISSUES = 4


class IngestError(Exception):
    """A whole-document problem: the record cannot be produced."""


# --------------------------------------------------------------------------- hashing / io

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json(value) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def write_new_text(path: Path, text: str) -> None:
    """Create a file; never overwrite an existing one."""
    with path.open("x", encoding="utf-8", newline="") as handle:
        handle.write(text)


def utc_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# --------------------------------------------------------------------------- tool discovery

def _first_line(command: list[str]) -> str | None:
    try:
        done = subprocess.run(command, capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    out = (done.stdout or "") + (done.stderr or "")
    for line in out.splitlines():
        if line.strip():
            return line.strip()
    return None


def tool_versions(ocr_lang: str) -> dict:
    import pypdf  # required dependency

    versions = {
        "python": platform.python_version(),
        "pypdf": getattr(pypdf, "__version__", "unknown"),
        "tesseract": None,
        "pdftoppm": None,
        "ocr_language_available": False,
    }
    if shutil.which("tesseract"):
        versions["tesseract"] = _first_line(["tesseract", "--version"])
        langs = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True, timeout=30)
        listed = {line.strip() for line in (langs.stdout + langs.stderr).splitlines()}
        versions["ocr_language_available"] = all(part in listed for part in ocr_lang.split("+"))
    if shutil.which("pdftoppm"):
        versions["pdftoppm"] = _first_line(["pdftoppm", "-v"])
    return versions


def ocr_available(versions: dict) -> tuple[bool, str]:
    if not versions.get("tesseract"):
        return False, "tesseract_not_found"
    if not versions.get("pdftoppm"):
        return False, "pdftoppm_not_found"
    if not versions.get("ocr_language_available"):
        return False, "ocr_language_not_installed"
    return True, ""


# --------------------------------------------------------------------------- page extraction

def parse_page_range(spec: str | None, page_count: int) -> set[int]:
    if not spec:
        return set(range(1, page_count + 1))
    wanted: set[int] = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            low, high = part.split("-", 1)
            start, end = int(low), int(high)
        else:
            start = end = int(part)
        if start < 1 or end < start:
            raise IngestError(f"invalid page range '{part}'")
        wanted.update(range(start, end + 1))
    return wanted


def native_page_text(page) -> str:
    return page.extract_text() or ""


def page_image_count(page) -> int | None:
    """Number of images pypdf reports on the page; None if it cannot tell."""
    try:
        return len(page.images)
    except Exception:  # noqa: BLE001 - malformed resources; report as unknown
        return None


def ocr_page(pdf_path: Path, page_number: int, lang: str, dpi: int) -> tuple[str, float | None]:
    """Rasterize one page and OCR it. Returns (text, mean word confidence 0-100)."""
    with tempfile.TemporaryDirectory(prefix="evidence-ingest-ocr-") as tmp:
        prefix = Path(tmp) / "page"
        subprocess.run(
            ["pdftoppm", "-f", str(page_number), "-l", str(page_number), "-r", str(dpi),
             "-png", "-singlefile", str(pdf_path), str(prefix)],
            check=True, capture_output=True, timeout=OCR_TIMEOUT_SECONDS,
        )
        image = prefix.with_suffix(".png")
        text = subprocess.run(
            ["tesseract", str(image), "stdout", "-l", lang, "--psm", "3"],
            check=True, capture_output=True, text=True, timeout=OCR_TIMEOUT_SECONDS,
        ).stdout
        tsv = subprocess.run(
            ["tesseract", str(image), "stdout", "-l", lang, "--psm", "3", "tsv"],
            check=True, capture_output=True, text=True, timeout=OCR_TIMEOUT_SECONDS,
        ).stdout
    confidences = []
    for row in tsv.splitlines()[1:]:
        cols = row.split("\t")
        if len(cols) >= 12 and cols[11].strip():
            try:
                conf = float(cols[10])
            except ValueError:
                continue
            if conf >= 0:
                confidences.append(conf)
    mean = round(sum(confidences) / len(confidences), 1) if confidences else None
    return text, mean


def line_segments(page_number: int, text: str) -> list[dict]:
    """Non-empty lines as addressable segments with offsets into the raw page text."""
    segments = []
    offset = 0
    index = 0
    for line in text.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        stripped = body.strip()
        if stripped:
            index += 1
            lead = len(body) - len(body.lstrip())
            start = offset + lead
            end = start + len(stripped)
            segments.append({"id": f"p{page_number}.l{index}", "start": start, "end": end,
                             "sha256": sha256_text(text[start:end])})
        offset += len(line)
    return segments


def ingest(pdf_path: Path, out_dir: Path, *, doc_id: str | None = None, ocr_mode: str = "auto",
           ocr_lang: str = "eng", ocr_dpi: int = 300, pages: str | None = None,
           native_extractor: Callable = native_page_text,
           ocr_runner: Callable = ocr_page) -> dict:
    """Create an extraction record in out_dir. Raises IngestError for whole-document failures."""
    from pypdf import PdfReader
    from pypdf.errors import PdfReadError

    if ocr_mode not in ("auto", "off", "force"):
        raise IngestError("ocr mode must be auto, off, or force")
    pdf_path = Path(pdf_path)
    if not pdf_path.is_file():
        raise IngestError(f"source not found: {pdf_path}")
    out_dir = Path(out_dir)
    if (out_dir / "extraction.json").exists():
        raise IngestError(f"{out_dir}/extraction.json exists; records are never overwritten. Use a new --out folder.")

    data = pdf_path.read_bytes()
    if not data.startswith(b"%PDF-"):
        raise IngestError("not a PDF (missing %PDF- signature)")
    source_sha = sha256_bytes(data)

    # Preserve the original bytes before interpreting them.
    (out_dir / "source").mkdir(parents=True, exist_ok=True)
    (out_dir / "pages").mkdir(exist_ok=True)
    stored = out_dir / "source" / f"{source_sha}.pdf"
    if not stored.exists():
        with stored.open("xb") as handle:
            handle.write(data)
        os.chmod(stored, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    copy_verified = sha256_file(stored) == source_sha

    try:
        reader = PdfReader(str(stored))
        if reader.is_encrypted:
            raise IngestError("encrypted PDF: not extracted")
        page_objects = list(reader.pages)
    except PdfReadError as exc:
        raise IngestError(f"unreadable PDF: {exc}") from exc

    page_count = len(page_objects)
    wanted = parse_page_range(pages, page_count)
    out_of_range = sorted(p for p in wanted if p > page_count)
    versions = tool_versions(ocr_lang)
    can_ocr, ocr_missing_reason = ocr_available(versions)

    page_records = []
    for number, page in enumerate(page_objects, start=1):
        record = {"page": number, "status": None, "method": None, "reason": None, "chars": 0,
                  "text_file": None, "text_sha256": None, "images": None,
                  "ocr_mean_confidence": None, "warnings": [], "segments": []}
        if number not in wanted:
            record.update(status="not_extracted", reason="outside_requested_pages")
            page_records.append(record)
            continue
        record["images"] = page_image_count(page)
        try:
            text = native_extractor(page)
            method = "native"
            native_usable = len("".join(text.split())) >= MIN_NATIVE_CHARS
            wants_ocr = ocr_mode == "force" or (ocr_mode == "auto" and not native_usable)
            if wants_ocr:
                if can_ocr:
                    text, conf = ocr_runner(stored, number, ocr_lang, ocr_dpi)
                    method = "ocr"
                    record["ocr_mean_confidence"] = conf
                elif not native_usable:
                    record.update(status="not_extracted", method=None, reason=ocr_missing_reason,
                                  chars=0)
                    if text.strip():
                        record["warnings"].append("native text below threshold was discarded; OCR unavailable")
                    page_records.append(record)
                    continue
                else:
                    record["warnings"].append(f"OCR requested but unavailable ({ocr_missing_reason}); native text kept")
            elif not native_usable and ocr_mode == "off" and record["images"]:
                record.update(status="not_extracted", reason="ocr_disabled_page_has_images")
                page_records.append(record)
                continue
        except Exception as exc:  # noqa: BLE001 - one page failing must not hide the others
            record.update(status="failed", reason=f"{type(exc).__name__}: {exc}"[:300])
            page_records.append(record)
            continue

        record["method"] = method
        if method == "native" and record["images"]:
            record["warnings"].append("page has images that were not OCR'd; image content is not covered")
        if not text.strip():
            record.update(status="empty",
                          reason="ocr_returned_no_text" if method == "ocr" else "no_text_layer")
            if method == "ocr":
                record["warnings"].append("OCR found no text on this page; confirm visually that it has none")
            elif not record["images"]:
                record["warnings"].append("no text layer and no images; confirm visually that the page is blank")
        else:
            record["status"] = "extracted"
        record["chars"] = len(text)
        name = f"page-{number:04d}.txt"
        write_new_text(out_dir / "pages" / name, text)
        record["text_file"] = f"pages/{name}"
        record["text_sha256"] = sha256_text(text)
        record["segments"] = line_segments(number, text)
        page_records.append(record)

    by_status: dict[str, list[int]] = {"extracted": [], "empty": [], "failed": [], "not_extracted": []}
    for rec in page_records:
        by_status[rec["status"]].append(rec["page"])
    coverage = {
        "page_count": page_count,
        "requested_pages": sorted(p for p in wanted if p <= page_count),
        "requested_out_of_range": out_of_range,
        "extracted": by_status["extracted"],
        "extracted_native": [r["page"] for r in page_records if r["status"] == "extracted" and r["method"] == "native"],
        "extracted_ocr": [r["page"] for r in page_records if r["status"] == "extracted" and r["method"] == "ocr"],
        "empty": by_status["empty"],
        "failed": by_status["failed"],
        "not_extracted": by_status["not_extracted"],
        "pages_with_warnings": [r["page"] for r in page_records if r["warnings"]],
        "complete": not by_status["failed"] and not by_status["not_extracted"] and not out_of_range,
    }
    config = {"ocr_mode": ocr_mode, "ocr_lang": ocr_lang, "ocr_dpi": ocr_dpi,
              "min_native_chars": MIN_NATIVE_CHARS, "pages": pages}
    identity = {"source_sha256": source_sha, "extractor": EXTRACTOR_VERSION, "config": config,
                "tools": versions,
                "pages": [[r["page"], r["status"], r["method"], r["text_sha256"]] for r in page_records]}
    record = {
        "schema": EXTRACTION_SCHEMA,
        "extraction_id": sha256_text(canonical_json(identity)),
        "created_utc": utc_now(),
        "extractor": {"name": EXTRACTOR_NAME, "version": EXTRACTOR_VERSION, "tools": versions,
                      "config": config, "ocr_available": can_ocr,
                      "ocr_unavailable_reason": ocr_missing_reason or None},
        "source": {"doc_id": doc_id or pdf_path.stem, "original_name": pdf_path.name,
                   "sha256": source_sha, "size_bytes": len(data),
                   "stored_copy": f"source/{source_sha}.pdf", "stored_copy_verified": copy_verified},
        "coverage": coverage,
        "pages": page_records,
        "notes": [
            "Raw extraction. Corrections belong in a separate corrections file and never modify pages/.",
            "OCR mean confidence is the engine's word confidence, not a measure of correctness.",
        ],
    }
    write_new_text(out_dir / "extraction.json", json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return record


# --------------------------------------------------------------------------- loading records

def load_extraction(folder: Path) -> dict:
    folder = Path(folder)
    record = json.loads((folder / "extraction.json").read_text(encoding="utf-8"))
    if record.get("schema") != EXTRACTION_SCHEMA:
        raise IngestError(f"{folder}: unsupported extraction schema {record.get('schema')!r}")
    texts = {}
    for page in record["pages"]:
        if page.get("text_file"):
            text = (folder / page["text_file"]).read_text(encoding="utf-8")
            if sha256_text(text) != page["text_sha256"]:
                raise IngestError(f"{folder}/{page['text_file']}: text hash mismatch; record was altered")
            texts[page["page"]] = text
    stored = folder / record["source"]["stored_copy"]
    record["_integrity"] = {"stored_copy_present": stored.is_file(),
                            "stored_copy_matches": stored.is_file() and sha256_file(stored) == record["source"]["sha256"]}
    record["_texts"] = texts
    record["_folder"] = str(folder)
    return record


def load_corrections(paths: Iterable[Path], extractions: dict[str, dict]) -> dict[tuple[str, int], list[dict]]:
    """Corrections keyed by (extraction_id, page). Each must quote the raw text it replaces."""
    keyed: dict[tuple[str, int], list[dict]] = {}
    for path in paths:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if payload.get("schema") != CORRECTIONS_SCHEMA:
            raise IngestError(f"{path}: unsupported corrections schema {payload.get('schema')!r}")
        extraction = extractions.get(payload.get("extraction_id"))
        if extraction is None:
            raise IngestError(f"{path}: corrections target extraction {payload.get('extraction_id')} which is not loaded")
        for item in payload["corrections"]:
            raw = extraction["_texts"].get(item["page"])
            if raw is None:
                raise IngestError(f"{path}: correction {item.get('id')} targets page {item['page']} with no text")
            if raw[item["start"]:item["end"]] != item["original"]:
                raise IngestError(f"{path}: correction {item.get('id')} 'original' does not equal the raw text at "
                                  f"page {item['page']} [{item['start']}:{item['end']}]")
            for field in ("id", "replacement", "author", "date", "reason"):
                if field not in item:
                    raise IngestError(f"{path}: correction missing '{field}'")
            keyed.setdefault((payload["extraction_id"], item["page"]), []).append(item)
    for items in keyed.values():
        items.sort(key=lambda c: c["start"])
        for left, right in zip(items, items[1:]):
            if right["start"] < left["end"]:
                raise IngestError(f"overlapping corrections {left['id']} and {right['id']}")
    return keyed


def corrected_view(raw: str, corrections: list[dict]) -> tuple[str, list[int]]:
    """Corrected text plus a map from each corrected char to a raw index."""
    out: list[str] = []
    rmap: list[int] = []
    cursor = 0
    for item in corrections:
        for i in range(cursor, item["start"]):
            out.append(raw[i])
            rmap.append(i)
        for ch in item["replacement"]:
            out.append(ch)
            rmap.append(item["start"])
        cursor = item["end"]
    for i in range(cursor, len(raw)):
        out.append(raw[i])
        rmap.append(i)
    return "".join(out), rmap


# --------------------------------------------------------------------------- passage matching

_QUOTES = "\"'“”‘’"
_DASHES = "‐‑‒–—−"


def _norm_map(text: str, dehyphenate: bool = False) -> tuple[str, list[int]]:
    """Normalize for comparison and keep a map from each normalized char to its raw index.

    Adapted from docuchat.app pipeline/verifier.py (MIT). Kept: HTML-entity decoding,
    dropping backslashes that escape quotes, de-wrapping "-\\n" to "-", dropping quote
    characters, collapsing whitespace, lowercasing. Added: Unicode NFKC per character
    (so ligatures such as U+FB01 compare as "fi"), casefold instead of lower, and
    folding typographic dashes to "-", and an optional dehyphenate pass that drops a
    line-wrap hyphen entirely ("mainte-\\nnance" -> "maintenance"). Normalization only removes or canonicalizes
    characters; it never inserts words, so it cannot make unrelated text match.
    """
    pairs: list[tuple[str, int]] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\" and i + 1 < n and text[i + 1] in _QUOTES:
            i += 1
            continue
        if c == "&":
            j = text.find(";", i + 1)
            if 0 < j - i <= 10:
                entity = text[i:j + 1]
                decoded = html.unescape(entity)
                if decoded != entity:
                    for d in decoded:
                        pairs.append((d, i))
                    i = j + 1
                    continue
        for d in unicodedata.normalize("NFKC", c):
            pairs.append((d, i))
        i += 1

    out: list[str] = []
    omap: list[int] = []
    p, m = 0, len(pairs)
    while p < m:
        c, idx = pairs[p]
        if c in _DASHES:
            c = "-"
        if c == "-" and p + 1 < m and pairs[p + 1][0] == "\n":
            if not dehyphenate:
                out.append("-")
                omap.append(idx)
            p += 2
            continue
        if c in _QUOTES:
            p += 1
            continue
        if c.isspace():
            out.append(" ")
            omap.append(idx)
            p += 1
            while p < m and pairs[p][0].isspace():
                p += 1
            continue
        for folded in c.casefold():
            out.append(folded)
            omap.append(idx)
        p += 1
    return "".join(out), omap


def find_all(haystack: str, needle: str) -> list[int]:
    hits, start = [], 0
    while needle:
        k = haystack.find(needle, start)
        if k < 0:
            break
        hits.append(k)
        start = k + 1
    return hits


def locate(text: str, quote: str) -> tuple[str, list[tuple[int, int]]]:
    """Find quote in text. Returns (method, [(raw_start, raw_end), ...]).

    method is exact (raw substring), normalized (after _norm_map, keeping line-wrap
    hyphens), normalized_dehyphenated (line-wrap hyphens removed), or not_found.
    There is no fuzzy, similarity, or keyword fallback.
    """
    if quote and quote in text:
        return "exact", [(k, k + len(quote)) for k in find_all(text, quote)]
    nquote, _ = _norm_map(quote)
    nquote = nquote.strip()
    if not nquote:
        return "not_found", []
    for method, dehyphenate in (("normalized", False), ("normalized_dehyphenated", True)):
        ntext, omap = _norm_map(text, dehyphenate=dehyphenate)
        spans = [(omap[k], omap[k + len(nquote) - 1] + 1) for k in find_all(ntext, nquote)]
        if spans:
            return method, spans
    return "not_found", []


def context_snippet(text: str, start: int, end: int) -> str:
    before = text[max(0, start - CONTEXT_CHARS):start]
    after = text[end:end + CONTEXT_CHARS]
    return f"{'...' if start > CONTEXT_CHARS else ''}{before}[[{text[start:end]}]]{after}{'...' if end + CONTEXT_CHARS < len(text) else ''}"


def overlapping_segments(page_record: dict, start: int, end: int) -> list[str]:
    return [s["id"] for s in page_record["segments"] if s["start"] < end and start < s["end"]]


# --------------------------------------------------------------------------- check

def _page_record(extraction: dict, page: int) -> dict | None:
    for rec in extraction["pages"]:
        if rec["page"] == page:
            return rec
    return None


def _match_on_page(extraction: dict, page: int, quote: str, corrections) -> dict | None:
    """Try raw view first, then the corrected view if corrections exist for the page."""
    raw = extraction["_texts"].get(page)
    if raw is None:
        return None
    rec = _page_record(extraction, page)
    method, spans = locate(raw, quote)
    if spans:
        start, end = spans[0]
        return {"status": method, "view": "raw", "page": page, "char_start": start, "char_end": end,
                "occurrences": len(spans), "segment_ids": overlapping_segments(rec, start, end),
                "passage": raw[start:end], "passage_sha256": sha256_text(raw[start:end]),
                "context": context_snippet(raw, start, end)}
    fixes = corrections.get((extraction["extraction_id"], page))
    if fixes:
        corrected, rmap = corrected_view(raw, fixes)
        method, spans = locate(corrected, quote)
        if spans:
            cstart, cend = spans[0]
            start, end = rmap[cstart], rmap[cend - 1] + 1
            for fix in fixes:  # widen to whole corrected regions touched
                if fix["start"] < end and start < fix["end"]:
                    start, end = min(start, fix["start"]), max(end, fix["end"])
            return {"status": method, "view": "corrected", "page": page, "char_start": start, "char_end": end,
                    "occurrences": len(spans), "segment_ids": overlapping_segments(rec, start, end),
                    "passage": raw[start:end], "passage_sha256": sha256_text(raw[start:end]),
                    "corrected_passage": corrected[cstart:cend],
                    "corrections_applied": [f["id"] for f in fixes if f["start"] < end and start < f["end"]],
                    "context": context_snippet(raw, start, end)}
    return None


def check_citation(citation: dict, by_sha: dict[str, dict], by_doc: dict[str, list[dict]], corrections) -> dict:
    doc_id, sha, page, quote = (citation.get(k) for k in ("doc_id", "source_sha256", "page", "quote"))
    result = {"cited": {"doc_id": doc_id, "source_sha256": sha, "page": page, "quote": quote},
              "existence": {}, "passage": {"status": "not_checked"}, "support": {}}

    # 1. Citation existence: is there such a source version and page, and was it extracted?
    extraction = by_sha.get(sha) if sha else None
    if not sha or not isinstance(page, int) or not isinstance(quote, str):
        result["existence"] = {"status": "incomplete_citation",
                               "detail": "citation needs doc_id, source_sha256, integer page, and quote"}
    elif extraction is None and doc_id in by_doc:
        result["existence"] = {"status": "source_version_mismatch",
                               "detail": "cited source version is not loaded; another version of this document is",
                               "loaded_versions": [e["source"]["sha256"] for e in by_doc[doc_id]]}
    elif extraction is None:
        result["existence"] = {"status": "unknown_source", "detail": "no loaded extraction has this source hash"}
    else:
        rec = _page_record(extraction, page)
        if rec is None:
            result["existence"] = {"status": "page_out_of_range",
                                   "detail": f"source has {extraction['coverage']['page_count']} pages"}
        elif rec["status"] == "extracted":
            result["existence"] = {"status": "ok", "extraction_id": extraction["extraction_id"],
                                   "page_method": rec["method"], "page_warnings": rec["warnings"]}
        else:
            result["existence"] = {"status": f"page_{rec['status']}", "reason": rec["reason"],
                                   "detail": "the cited page has no usable extracted text, so the quote cannot be checked"}
    if doc_id and extraction is not None and extraction["source"]["doc_id"] != doc_id:
        result["existence"]["doc_id_note"] = f"source hash belongs to doc_id {extraction['source']['doc_id']!r}"

    # 2. Passage match on the cited page only; elsewhere is reported, never substituted.
    if result["existence"]["status"] == "ok":
        if not quote.strip():
            result["passage"] = {"status": "empty_quote"}
        else:
            hit = _match_on_page(extraction, page, quote, corrections)
            if hit:
                result["passage"] = hit
            else:
                elsewhere = [p for p in sorted(extraction["_texts"]) if p != page
                             and _match_on_page(extraction, p, quote, corrections)]
                result["passage"] = {"status": "not_found", "found_on_other_pages": elsewhere}
    if result["existence"]["status"] == "source_version_mismatch" and isinstance(quote, str) and quote.strip():
        candidates = []
        for other in by_doc[doc_id]:
            for p in sorted(other["_texts"]):
                hit = _match_on_page(other, p, quote, corrections)
                if hit:
                    candidates.append({"source_sha256": other["source"]["sha256"], "page": p, "status": hit["status"]})
        result["passage"] = {"status": "not_checked", "reanchor_candidates": candidates,
                             "detail": "candidates are informational; the citation still points at the missing version"}

    # 3. Factual support: from a human review only, bound to the passage it reviewed.
    review = citation.get("review") or {}
    status = review.get("support", "unreviewed")
    if status not in SUPPORT_STATUSES:
        status = "invalid_review_status"
    support = {"status": status, "reviewer": review.get("reviewer"), "date": review.get("date"),
               "note": review.get("note"), "source": "human_review" if review else "none"}
    if status not in ("unreviewed", "invalid_review_status"):
        bound = review.get("bound_to") or {}
        current = (result["passage"].get("passage_sha256"), sha, page)
        if not bound:
            support["stale"] = True
            support["stale_reason"] = "review is not bound to a passage hash"
        elif (bound.get("passage_sha256"), bound.get("source_sha256"), bound.get("page")) != current:
            support["stale"] = True
            support["stale_reason"] = "reviewed passage, page, or source version differs from the current match"
        else:
            support["stale"] = False
        if not review.get("reviewer"):
            support["stale"] = True
            support["stale_reason"] = "review has no named reviewer"
    result["support"] = support
    return result


def summarize(result: dict) -> str:
    exist = result["existence"]["status"]
    passage = result["passage"].get("status")
    support = result["support"]
    sup = support["status"] + (" (stale)" if support.get("stale") else "")
    if exist != "ok":
        return f"citation {exist}; passage {passage}; support {sup}"
    view = result["passage"].get("view")
    where = f" ({view} view)" if view == "corrected" else ""
    return f"citation ok; passage {passage}{where}; support {sup}"


def check(extraction_dirs: list[Path], assertions_path: Path, correction_paths: list[Path], out_dir: Path) -> dict:
    extractions = [load_extraction(d) for d in extraction_dirs]
    by_sha: dict[str, dict] = {}
    by_doc: dict[str, list[dict]] = {}
    by_id: dict[str, dict] = {}
    for e in extractions:
        by_sha[e["source"]["sha256"]] = e
        by_doc.setdefault(e["source"]["doc_id"], []).append(e)
        by_id[e["extraction_id"]] = e
    corrections = load_corrections(correction_paths, by_id)
    payload = json.loads(Path(assertions_path).read_text(encoding="utf-8"))
    if payload.get("schema") != ASSERTIONS_SCHEMA:
        raise IngestError(f"{assertions_path}: unsupported assertions schema {payload.get('schema')!r}")

    results = []
    for assertion in payload["assertions"]:
        cited = [check_citation(c, by_sha, by_doc, corrections) for c in assertion.get("citations", [])]
        established = any(c["existence"]["status"] == "ok" and c["passage"].get("status") in MATCHED
                          and c["support"]["status"] == "supported" and c["support"].get("stale") is False
                          for c in cited)
        issues = []
        if not cited:
            issues.append("no citations")
        for index, c in enumerate(cited, 1):
            if c["existence"]["status"] != "ok":
                issues.append(f"citation {index}: {c['existence']['status']}")
            elif c["passage"].get("status") not in MATCHED:
                issues.append(f"citation {index}: passage {c['passage'].get('status')}")
            if c["support"]["status"] == "unreviewed":
                issues.append(f"citation {index}: support unreviewed")
            elif c["support"].get("stale"):
                issues.append(f"citation {index}: support review stale ({c['support']['stale_reason']})")
            elif c["support"]["status"] in ("not_supported", "contradicted", "invalid_review_status"):
                issues.append(f"citation {index}: support {c['support']['status']}")
        results.append({
            "id": assertion.get("id"), "statement": assertion.get("statement"),
            "extracted_by": assertion.get("extracted_by"),
            "upstream_confidence": assertion.get("confidence"),
            "upstream_confidence_used": False,
            "support_established_by_human_review": established,
            "open_issues": issues,
            "citations": [dict(c, summary=summarize(c)) for c in cited],
        })

    report = {
        "schema": CHECK_SCHEMA, "created_utc": utc_now(),
        "checker": {"name": EXTRACTOR_NAME, "version": EXTRACTOR_VERSION},
        "inputs": {
            "assertions": {"path": str(assertions_path), "sha256": sha256_file(Path(assertions_path))},
            "extractions": [{"folder": e["_folder"], "extraction_id": e["extraction_id"],
                             "doc_id": e["source"]["doc_id"], "source_sha256": e["source"]["sha256"],
                             "coverage_complete": e["coverage"]["complete"], **e["_integrity"]} for e in extractions],
            "corrections": [{"path": str(p), "sha256": sha256_file(Path(p))} for p in correction_paths],
        },
        "rules": [
            "Citation existence, passage match, and factual support are reported separately.",
            "A located passage does not establish that the statement is true or supported.",
            "Support comes only from a named human review bound to the passage hash, page, and source version.",
            "Upstream confidence scores are recorded and never used for any status.",
            "Quotes are matched only on the cited page; matches elsewhere are reported, never substituted.",
        ],
        "assertions": results,
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    write_new_text(out_dir / "check.json", json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    write_new_text(out_dir / "report.md", render_report(report, extractions))
    return report


def render_report(report: dict, extractions: list[dict]) -> str:
    lines = ["# Evidence check report", "",
             f"Checker {report['checker']['name']} {report['checker']['version']}, {report['created_utc']}.",
             "Three separate results per citation: citation existence, passage match, factual support. "
             "A located passage is not proof that the statement is correct.", "", "## Sources", ""]
    for e in extractions:
        cov = e["coverage"]
        lines.append(f"- `{e['source']['doc_id']}` sha256 `{e['source']['sha256']}`; extraction `{e['extraction_id'][:16]}`; "
                     f"pages {cov['page_count']}; native {cov['extracted_native']}; OCR {cov['extracted_ocr']}; "
                     f"empty {cov['empty']}; failed {cov['failed']}; not extracted {cov['not_extracted']}; "
                     f"coverage complete: {'yes' if cov['complete'] else 'NO'}")
    for a in report["assertions"]:
        lines += ["", f"## {a['id']}: {a['statement']}", "",
                  f"- Extracted by: {a['extracted_by'] or 'not stated'}; upstream confidence: "
                  f"{a['upstream_confidence'] if a['upstream_confidence'] is not None else 'none'} (not used)",
                  f"- Support established by human review: {'yes' if a['support_established_by_human_review'] else 'no'}",
                  f"- Open issues: {'; '.join(a['open_issues']) if a['open_issues'] else 'none'}"]
        for index, c in enumerate(a["citations"], 1):
            cited = c["cited"]
            lines += ["", f"### Citation {index}: {cited['doc_id']} p.{cited['page']}", "",
                      "| Check | Result |", "|---|---|",
                      f"| Citation existence | {c['existence']['status']} |",
                      f"| Passage match | {c['passage'].get('status')}"
                      f"{' (' + c['passage']['view'] + ' view)' if c['passage'].get('view') else ''} |",
                      f"| Factual support | {c['support']['status']}{' (stale: ' + c['support']['stale_reason'] + ')' if c['support'].get('stale') else ''} |",
                      "", f"Quoted: \"{cited['quote']}\""]
            p = c["passage"]
            if p.get("context"):
                lines += ["", f"Source passage (raw extraction), page {p['page']}, chars {p['char_start']}-{p['char_end']}, "
                              f"segments {', '.join(p['segment_ids']) or 'none'}, passage sha256 `{p['passage_sha256'][:16]}`:",
                          "", "```text", p["context"], "```"]
                if p.get("view") == "corrected":
                    lines.append(f"Matched only after corrections {p['corrections_applied']}; corrected text: \"{p['corrected_passage']}\"")
            if p.get("found_on_other_pages"):
                lines.append(f"Not on the cited page; the quote appears on page(s) {p['found_on_other_pages']}. The citation was not changed.")
            if p.get("reanchor_candidates") is not None:
                lines.append(f"Re-anchor candidates in loaded versions (informational): {p['reanchor_candidates']}")
            for warning in c["existence"].get("page_warnings", []):
                lines.append(f"Page warning: {warning}")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- passage command

def show_passage(folder: Path, page: int, start: int | None, end: int | None) -> str:
    extraction = load_extraction(folder)
    rec = _page_record(extraction, page)
    if rec is None:
        raise IngestError(f"page {page} is out of range")
    text = extraction["_texts"].get(page)
    if text is None:
        raise IngestError(f"page {page} has no extracted text (status {rec['status']}, reason {rec['reason']})")
    start = 0 if start is None else start
    end = len(text) if end is None else end
    if not (0 <= start <= end <= len(text)):
        raise IngestError(f"offsets out of range for page {page} (0..{len(text)})")
    header = (f"{extraction['source']['doc_id']} sha256 {extraction['source']['sha256']} page {page} "
              f"method {rec['method']} chars {start}-{end} segments {overlapping_segments(rec, start, end)}")
    return header + "\n" + context_snippet(text, start, end)


# --------------------------------------------------------------------------- cli

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="evidence_ingest.py", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_ing = sub.add_parser("ingest", help="extract a PDF into a new record folder")
    p_ing.add_argument("pdf", type=Path)
    p_ing.add_argument("--out", type=Path, required=True, help="new folder for the record")
    p_ing.add_argument("--doc-id", help="stable document identifier (default: file name stem)")
    p_ing.add_argument("--ocr", choices=("auto", "off", "force"), default="auto")
    p_ing.add_argument("--ocr-lang", default="eng")
    p_ing.add_argument("--ocr-dpi", type=int, default=300)
    p_ing.add_argument("--pages", help="pages to extract, e.g. 1-3,5 (others are recorded as not extracted)")
    p_chk = sub.add_parser("check", help="check assertions against extraction records")
    p_chk.add_argument("--extraction", type=Path, action="append", required=True)
    p_chk.add_argument("--assertions", type=Path, required=True)
    p_chk.add_argument("--corrections", type=Path, action="append", default=[])
    p_chk.add_argument("--out", type=Path, required=True)
    p_pas = sub.add_parser("passage", help="print a source passage from a record")
    p_pas.add_argument("--extraction", type=Path, required=True)
    p_pas.add_argument("--page", type=int, required=True)
    p_pas.add_argument("--start", type=int)
    p_pas.add_argument("--end", type=int)
    args = parser.parse_args(argv)
    try:
        if args.command == "ingest":
            record = ingest(args.pdf, args.out, doc_id=args.doc_id, ocr_mode=args.ocr, ocr_lang=args.ocr_lang,
                            ocr_dpi=args.ocr_dpi, pages=args.pages)
            cov = record["coverage"]
            print(json.dumps({"extraction_id": record["extraction_id"], "source_sha256": record["source"]["sha256"],
                              "coverage": cov}, indent=2))
            return EXIT_OK if cov["complete"] else EXIT_PARTIAL
        if args.command == "check":
            report = check(args.extraction, args.assertions, args.corrections, args.out)
            for a in report["assertions"]:
                for c in a["citations"]:
                    print(f"{a['id']}: {c['summary']}")
            return EXIT_ISSUES if any(a["open_issues"] for a in report["assertions"]) else EXIT_OK
        print(show_passage(args.extraction, args.page, args.start, args.end))
        return EXIT_OK
    except IngestError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
