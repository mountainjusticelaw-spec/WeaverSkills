#!/usr/bin/env python3
"""Transcript page:line layer for evidence-ingest records.

Builds a line map (printed page, printed line, speaker label) from the OCR word
boxes that `evidence-ingest` already records, keeps every engine reading, and
verifies reviewed passages into citations. Nothing here edits extraction
records: corrections and name variants are separate append-only files.

Subcommands
  layout   OCR word boxes (+ optional digits-only margin and footer passes)
           -> transcript-lines@1
  counts   line-status and printed-page totals from one or more lines files
  search   find text (with name variants and confirmed corrections)
  verify   passages + reviews + corrections -> transcript-verify@1

Standard library only, plus `pdftoppm` and `tesseract` for the digit passes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

VERSION = "0.5.0"
SCHEMA_LINES = "evidence-ingest-legal/transcript-lines@1"
SCHEMA_PASSAGES = "evidence-ingest-legal/transcript-passages@1"
SCHEMA_CORRECTIONS = "evidence-ingest-legal/transcript-corrections@1"
SCHEMA_VARIANTS = "evidence-ingest-legal/name-variants@1"
SCHEMA_VERIFY = "evidence-ingest-legal/transcript-verify@1"

# Line-number provenance, strongest first. Only the first five can be cited,
# and only `visually_verified` comes from a person reading the image.
LINE_STATUSES = (
    "visually_verified",
    "ocr_both",
    "margin_pass_only",
    "disagreement_spacing_resolved",
    "page_pass_only",
    "inferred_spacing",
    "unresolved",
)
CITABLE_LINE_STATUSES = set(LINE_STATUSES[:5])
PAGE_STATUSES = ("visually_verified", "agree", "page_pass_only", "footer_pass_only", "disagree", "none")
CITABLE_PAGE_STATUSES = {"visually_verified", "agree", "page_pass_only", "footer_pass_only"}

INSPECT_FIELDS = ("text", "speaker", "printed_page", "line_numbers")
INSPECT_VALUES = {"match", "mismatch", "not_inspected"}
SCOPES = {"full_page", "rows", "footer_only", "region"}

SPEAKER_RE = re.compile(
    r"^\s*(?:(?P<qa>[QA])\.(?=\s|$)"
    r"|(?P<label>(?:THE\s+[A-Z]+|(?:MR|MS|MRS|DR|SGT|LT|CPL)\.\s+[A-Z][A-Z'\-]+(?:\s+[A-Z][A-Z'\-]+)?"
    r"|(?:AGENT|DETECTIVE|OFFICER|DEPUTY|TROOPER|INVESTIGATOR|JUROR|D\.A\.|A\.D\.A\.)\s+[A-Z][A-Z'\-]+"
    r"|[A-Z][A-Z'\-]+(?:\s+[A-Z][A-Z'\-]+){0,2})):(?=\s|$))"
)
DIGITS_RE = re.compile(r"^\d{1,4}$")


class TranscriptError(Exception):
    pass


# ---------------------------------------------------------------- utilities

def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical(value) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def write_new(path: Path, text: str) -> None:
    """Write a file that must not already exist (records are never replaced)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(text)


def load_json(path: Path, schema: str) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("schema") != schema:
        raise TranscriptError(f"{path}: expected schema {schema}, found {data.get('schema')!r}")
    return data


def normalize(text: str) -> str:
    """Fold case, quote style, dashes, and whitespace. Never deletes letters."""
    text = unicodedata.normalize("NFC", text)
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = re.sub("[‐-―−]", "-", text)
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text


def parse_pages(spec: str | None) -> set[int] | None:
    if not spec:
        return None
    pages: set[int] = set()
    for part in spec.split(","):
        a, _, b = part.partition("-")
        pages.update(range(int(a), int(b or a) + 1))
    return pages


# ------------------------------------------------------------------ layout

def _center_y(box) -> float:
    return (box[1] + box[3]) / 2


def _height(box) -> float:
    return box[3] - box[1]


def speaker_of(text: str) -> str | None:
    m = SPEAKER_RE.match(text)
    if not m:
        return None
    if m.group("qa"):
        return m.group("qa") + "."
    return re.sub(r"\s+", " ", m.group("label")).strip()


def _fit_grid(points: list[tuple[float, int]]):
    """Robust y = a + b*n fit from (y, n) readings. Returns (a, b) or None."""
    pts = sorted(set(points))
    if len(pts) < 4:
        return None
    slopes = []
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            (y1, n1), (y2, n2) = pts[i], pts[j]
            if n2 != n1:
                slopes.append((y2 - y1) / (n2 - n1))
    if not slopes:
        return None
    b = statistics.median(slopes)
    if b <= 0:
        return None
    a = statistics.median(y - b * n for y, n in pts)
    # keep only readings close to the fit, then refit the intercept
    good = [(y, n) for y, n in pts if abs((y - a) / b - n) < 0.35]
    if len(good) < 4:
        return None
    a = statistics.median(y - b * n for y, n in good)
    return a, b


def layout_page(page: int, words: list[dict], width: int, height: int, *,
                margin_pass: list[dict] | None = None,
                footer_pass: list[dict] | None = None,
                margin_frac: float = 0.165,
                footer_frac: float = 0.975,
                max_line: int = 25) -> dict:
    """Map OCR words on one page to printed lines.

    `words` are ocr-words@1 entries (text, box_px). `margin_pass` and
    `footer_pass` are separate digits-only readings: dicts with `value`
    (int) and `y` (page pixel centre). Readings are kept, never overwritten.
    """
    margin_x = margin_frac * width
    # The printed page number sits below the last numbered line. Find that line
    # from margin numbers; fall back to a fixed fraction of the page height.
    margin_digits = [w for w in words if w["box_px"][2] <= margin_x and DIGITS_RE.match(w["text"])
                     and 1 <= int(w["text"]) <= max_line]
    margin_digits += [{"box_px": [0, r["y"] - 1, 1, r["y"] + 1], "text": str(r["value"])} for r in (margin_pass or [])
                      if 1 <= r["value"] <= max_line]
    footer_y = footer_frac * height
    if len(margin_digits) >= 5:
        ys = sorted(_center_y(w["box_px"]) for w in margin_digits)
        gaps = [b - a for a, b in zip(ys, ys[1:]) if b - a > 5]
        spacing = statistics.median(gaps) if gaps else 0
        if spacing:
            footer_y = min(footer_y, ys[-1] + 0.75 * spacing)
    page_margin, body, footer_words = [], [], []
    for w in words:
        box = w["box_px"]
        text = w["text"]
        if box[1] >= footer_y:
            footer_words.append(w)
        elif box[2] <= margin_x:
            if DIGITS_RE.match(text) and 1 <= int(text) <= 99:
                page_margin.append({"value": int(text), "y": _center_y(box), "word_id": w.get("id")})
            else:
                body.append(w)  # stray mark in the margin stays visible as body text
        else:
            body.append(w)

    # group body words into rows
    heights = [_height(w["box_px"]) for w in body if _height(w["box_px"]) > 0]
    tol = 0.5 * (statistics.median(heights) if heights else 30)
    rows: list[dict] = []
    for w in sorted(body, key=lambda w: (_center_y(w["box_px"]), w["box_px"][0])):
        cy = _center_y(w["box_px"])
        if rows and abs(rows[-1]["y"] - cy) <= tol:
            rows[-1]["words"].append(w)
            rows[-1]["y"] = statistics.mean(_center_y(x["box_px"]) for x in rows[-1]["words"])
        else:
            rows.append({"y": cy, "words": [w]})

    margin_pass = margin_pass or []
    grid = _fit_grid([(r["y"], r["value"]) for r in page_margin + margin_pass if 1 <= r["value"] <= max_line])
    lines = []
    for idx, row in enumerate(rows, start=1):
        ws = sorted(row["words"], key=lambda w: w["box_px"][0])
        text = " ".join(w["text"] for w in ws)
        near = lambda readings: sorted({r["value"] for r in readings if abs(r["y"] - row["y"]) <= tol * 1.6})
        p_all, m_all = near(page_margin), near(margin_pass)
        # A number outside 1..max_line (e.g. "7" misread as "71") is not a line number.
        p_vals = [v for v in p_all if 1 <= v <= max_line]
        m_vals = [v for v in m_all if 1 <= v <= max_line]
        discarded = sorted(set(p_all + m_all) - set(p_vals + m_vals))
        p = p_vals[0] if len(p_vals) == 1 else None
        m = m_vals[0] if len(m_vals) == 1 else None
        expected = None
        if grid:
            a, b = grid
            nhat = (row["y"] - a) / b
            if abs(nhat - round(nhat)) < 0.3 and 1 <= round(nhat) <= max_line:
                expected = int(round(nhat))
        if len(p_vals) > 1 or len(m_vals) > 1:
            status, line = "unresolved", None
        elif discarded and (p is not None or m is not None):
            # An out-of-range reading conflicts with the in-range one; only the grid can settle it.
            if expected is not None and expected in {v for v in (p, m) if v is not None}:
                status, line = "disagreement_spacing_resolved", expected
            else:
                status, line = "unresolved", None
        elif p is not None and m is not None and p == m:
            status, line = "ocr_both", p
        elif p is not None and m is not None:
            if expected in (p, m):
                status, line = "disagreement_spacing_resolved", expected
            else:
                status, line = "unresolved", None
        elif m is not None:
            status, line = "margin_pass_only", m
        elif p is not None:
            status, line = "page_pass_only", p
        elif expected is not None:
            status, line = "inferred_spacing", expected
        else:
            status, line = "unresolved", None
        lines.append({
            "row": idx,
            "line": line,
            "line_status": status,
            "readings": dict({"page_pass": p_all, "margin_pass": m_all, "spacing_expected": expected},
                             **({"out_of_range": discarded} if discarded else {})),
            "text": text,
            "speaker_label": speaker_of(text),
            "word_ids": [w.get("id") for w in ws],
            "y_px": round(row["y"], 1),
        })
    # duplicate line numbers on one page cannot both be right
    seen: dict[int, list[dict]] = {}
    for ln in lines:
        if ln["line"] is not None:
            seen.setdefault(ln["line"], []).append(ln)
    for dupes in seen.values():
        if len(dupes) > 1:
            for ln in dupes:
                ln["readings"]["conflict"] = "duplicate_line_number"
                ln["line"], ln["line_status"] = None, "unresolved"

    # printed page: page-pass footer token standing alone, and the footer digits pass
    footer_rows: dict[str, list[dict]] = {}
    for w in footer_words:
        footer_rows.setdefault(w.get("line_key") or str(round(_center_y(w["box_px"]) / max(tol, 1))), []).append(w)
    page_read = []
    for ws in footer_rows.values():
        if len(ws) == 1 and DIGITS_RE.match(ws[0]["text"]):
            page_read.append(int(ws[0]["text"]))
        # a number that shares its line with other text is not a page number
    footer_vals = sorted({r["value"] for r in (footer_pass or [])})
    pv = page_read[0] if len(set(page_read)) == 1 else None
    fv = footer_vals[0] if len(footer_vals) == 1 else None
    if pv is not None and fv is not None:
        pstatus, printed = ("agree", pv) if pv == fv else ("disagree", None)
    elif pv is not None:
        pstatus, printed = "page_pass_only", pv
    elif fv is not None:
        pstatus, printed = "footer_pass_only", fv
    else:
        pstatus, printed = "none", None
    numbered = sum(1 for ln in lines if ln["line_status"] in CITABLE_LINE_STATUSES)
    return {
        "pdf_page": page,
        "grid": bool(grid) and numbered >= 5,
        "printed_page": {"value": printed, "status": pstatus,
                         "readings": {"page_pass": sorted(set(page_read)), "footer_pass": footer_vals}},
        "lines": lines,
    }


def flag_sequence(pages: list[dict]) -> None:
    """Flag a printed page that disagrees with both neighbours (value kept)."""
    vals = [p["printed_page"]["value"] for p in pages]
    for i, p in enumerate(pages):
        v = vals[i]
        if v is None or i == 0 or i == len(pages) - 1:
            continue
        prev, nxt = vals[i - 1], vals[i + 1]
        if prev is not None and nxt is not None and nxt - prev == 2 and v != prev + 1:
            p["printed_page"]["sequence_flag"] = {"expected": prev + 1, "kept_value": v}
    # A run of misread pages defeats the neighbour test (each neighbour is
    # wrong the same way), so also test each value against the offset most
    # pages of this file share. Covers and exhibits are flagged too; the flag
    # is a reason to look, not a correction.
    # Only pages with a line grid vote: covers and exhibits carry other numbers.
    offsets = [v - p["pdf_page"] for p, v in zip(pages, vals) if v is not None and p.get("grid", True)]
    if len(offsets) >= 5:
        off, n = max(((o, offsets.count(o)) for o in set(offsets)), key=lambda t: (t[1], -t[0]))
        if n * 2 > len(offsets):
            for p, v in zip(pages, vals):
                if v is not None and v != p["pdf_page"] + off:
                    p["printed_page"]["offset_flag"] = {"expected": p["pdf_page"] + off, "kept_value": v,
                                                        "file_offset": off, "pages_with_offset": n}


# ------------------------------------------------------------ digit passes

def _tesseract_digits(image: Path, psm: int) -> list[dict]:
    env = dict(os.environ, OMP_THREAD_LIMIT=os.environ.get("OMP_THREAD_LIMIT", "1"))
    out = subprocess.run(
        ["tesseract", str(image), "stdout", "--psm", str(psm), "-c", "tessedit_char_whitelist=0123456789", "tsv"],
        capture_output=True, text=True, env=env, timeout=120)
    if out.returncode != 0:
        raise TranscriptError(f"tesseract digits pass failed: {out.stderr.strip()[:200]}")
    found = []
    for line in out.stdout.splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) < 12 or not parts[11].strip():
            continue
        text = parts[11].strip()
        if DIGITS_RE.match(text):
            left, top, w, h = map(int, parts[6:10])
            found.append({"value": int(text), "y_local": top + h / 2, "x_local": left + w / 2, "conf": float(parts[10])})
    return found


def _tesseract_text(image: Path, psm: int) -> str:
    env = dict(os.environ, OMP_THREAD_LIMIT=os.environ.get("OMP_THREAD_LIMIT", "1"))
    out = subprocess.run(["tesseract", str(image), "stdout", "--psm", str(psm)],
                         capture_output=True, text=True, env=env, timeout=120)
    if out.returncode != 0:
        raise TranscriptError(f"tesseract text pass failed: {out.stderr.strip()[:200]}")
    return " ".join(out.stdout.split())


def lowest_footer_tokens(tokens: list[dict], width: int, line_px: float) -> list[dict]:
    """Keep the digit tokens on the lowest text line, right of the page centre.

    In these transcripts the printed page number is the lowest text on the page.
    Several tokens on that line are returned together (the caller treats them
    as ambiguous); nothing is chosen between them.
    """
    if not tokens:
        return []
    low = max(t["y"] for t in tokens)
    line = [t for t in tokens if low - t["y"] <= 0.5 * line_px]
    return [t for t in line if t["x"] >= 0.5 * width]


def _read_pgm(path: Path) -> tuple[int, int, bytes]:
    data = path.read_bytes()
    parts, i = [], 0
    while len(parts) < 4:  # magic, width, height, maxval, skipping comments
        while data[i:i + 1].isspace():
            i += 1
        if data[i:i + 1] == b"#":
            i = data.index(b"\n", i) + 1
            continue
        j = i
        while not data[j:j + 1].isspace():
            j += 1
        parts.append(data[i:j])
        i = j
    if parts[0] != b"P5":
        raise TranscriptError("expected a binary PGM render")
    return int(parts[1]), int(parts[2]), data[i + 1:]


def _box_bottom(width: int, height: int, pixels: bytes) -> int | None:
    """Lowest pixel row that is mostly dark: the transcript box's bottom rule."""
    for y in range(height - 1, -1, -1):
        row = pixels[y * width:(y + 1) * width]
        if sum(1 for v in row if v < 128) > 0.5 * width:
            return y
    return None


def _render(pdf: Path, page: int, dpi: int, x: int, y: int, w: int, h: int, stem: Path, fmt: str) -> Path:
    args = ["pdftoppm", "-r", str(dpi), "-f", str(page), "-l", str(page), "-x", str(x), "-y", str(y),
            "-W", str(w), "-H", str(h), "-gray", "-singlefile", "-cropbox"]
    if fmt == "png":
        args.append("-png")
    subprocess.run(args + [str(pdf), str(stem)], check=True, capture_output=True, timeout=120)
    return stem.with_suffix(".png" if fmt == "png" else ".pgm")


def footer_digits_pass(pdf: Path, page: int, width: int, height: int, dpi: int, workdir: Path,
                       strip_frac: float = 0.80) -> dict:
    """Read the printed page number from the region below the transcript box.

    Finds the box's bottom rule in a grayscale render of the lower page and
    reads digits only below it (single-line mode, then sparse mode). Without a
    rule (exhibits, some covers) it reads the lowest digits right of centre.
    Returns the tokens and how they were found; nothing is chosen between
    several tokens.
    """
    fy = int(strip_frac * height)
    pgm = _render(pdf, page, dpi, 0, fy, width, height - fy, workdir / f"strip-{page}", "pgm")
    w, h, px = _read_pgm(pgm)
    rule = _box_bottom(w, h, px)
    if rule is not None and h - rule > 0.01 * height:
        y0 = fy + rule + 4
        png = _render(pdf, page, dpi, 0, y0, width, height - y0, workdir / f"below-{page}", "png")
        toks = [dict(t, y=t["y_local"] + y0, x=t["x_local"]) for t in _tesseract_digits(png, 7)]
        toks = [t for t in toks if t["x"] >= 0.5 * width and t["value"] < 10000]
        if len(toks) == 1:
            return {"method": "below_box_rule_digits_psm7", "tokens": toks}
        # Footers such as "Vol. 2 - Page 314": read the line as text and take
        # the number after "Page", or a lone number at the end of the line.
        text = _tesseract_text(png, 7)
        m = re.search(r"page\s*(\d{1,4})\b", text, re.I) or re.search(r"(?:^|\s)(\d{1,4})\s*$", text)
        if m:
            return {"method": "below_box_rule_text_psm7", "line_text": text,
                    "tokens": [{"value": int(m.group(1)), "y": None, "x": None, "conf": None}]}
        return {"method": "below_box_rule_unread", "tokens": toks, "line_text": text}
    png = _render(pdf, page, dpi, 0, fy, width, height - fy, workdir / f"strip-{page}", "png")
    strip = [dict(t, y=t["y_local"] + fy, x=t["x_local"]) for t in _tesseract_digits(png, 11)]
    return {"method": "no_box_rule", "tokens": lowest_footer_tokens(strip, width, line_px=dpi * 0.11)}


def digit_passes(pdf: Path, page: int, width: int, height: int, dpi: int, *,
                 margin_frac: float = 0.165) -> tuple[list[dict], list[dict]]:
    """Digits-only readings of the margin line numbers and the footer page number."""
    if not (shutil.which("pdftoppm") and shutil.which("tesseract")):
        raise TranscriptError("digit passes need pdftoppm and tesseract")
    with tempfile.TemporaryDirectory() as td:
        mx = int(margin_frac * width)
        png = _render(pdf, page, dpi, 0, 0, mx, height, Path(td) / "margin", "png")
        margin = [dict(r, y=r["y_local"]) for r in _tesseract_digits(png, 6)]
        footer = footer_digits_pass(pdf, page, width, height, dpi, Path(td))["tokens"]
    return margin, footer


def layout_extraction(folder: Path, pdf: Path | None, pages: set[int] | None, digit_pass: bool,
                      proceeding: str | None, volume: str | None, max_line: int = 25) -> dict:
    record = json.loads((folder / "extraction.json").read_text(encoding="utf-8"))
    source_sha = record.get("source_sha256") or record.get("source", {}).get("sha256")
    if not source_sha:
        raise TranscriptError("extraction.json has no source_sha256")
    if pdf is not None and sha256_file(pdf) != source_sha:
        raise TranscriptError(f"{pdf} does not match the extraction's source SHA-256")
    out_pages = []
    for wf in sorted((folder / "pages").glob("page-*.words.json")):
        if ".supplement" in wf.name:
            continue
        wd = json.loads(wf.read_text(encoding="utf-8"))
        page = int(wd["page"])
        if pages and page not in pages:
            continue
        margin = footer = None
        if digit_pass:
            if pdf is None:
                raise TranscriptError("--digit-passes needs --pdf")
            margin, footer = digit_passes(pdf, page, wd["image_width_px"], wd["image_height_px"], wd["dpi"])
        lp = layout_page(page, wd["words"], wd["image_width_px"], wd["image_height_px"],
                         margin_pass=margin, footer_pass=footer, max_line=max_line)
        lp["words_sha256"] = sha256_file(wf)
        out_pages.append(lp)
    flag_sequence(out_pages)
    return {
        "schema": SCHEMA_LINES,
        "tool": f"evidence-ingest-legal transcript.py {VERSION}",
        "source_sha256": source_sha,
        "doc_id": record.get("doc_id"),
        "extraction_id": record.get("extraction_id"),
        "proceeding": proceeding,
        "volume": volume,
        "digit_passes": digit_pass,
        "rules": {
            "citable_line_statuses": sorted(CITABLE_LINE_STATUSES),
            "inferred_spacing": "position only; never cited",
            "footer_number_on_shared_line": "not a page number",
        },
        "pages": out_pages,
    }


# ------------------------------------------------- corrections and variants

def load_corrections(paths: list[Path]) -> dict:
    """Apply append-only correction logs: later entries may retract earlier ones."""
    entries, active, problems = [], {}, []
    for path in paths:
        data = load_json(path, SCHEMA_CORRECTIONS)
        for e in data.get("entries", []):
            entries.append(e)
            for key in ("id", "reviewer", "date"):
                if not e.get(key):
                    raise TranscriptError(f"{path}: correction missing {key}")
            if e.get("retracts"):
                if e["retracts"] not in active:
                    problems.append(f"{e['id']} retracts unknown or already retracted {e['retracts']}")
                active.pop(e["retracts"], None)
                continue
            if e.get("kind") not in {"ocr_error", "printed_in_original"}:
                raise TranscriptError(f"{path}: {e['id']} kind must be ocr_error or printed_in_original")
            if e.get("field") not in {"text", "speaker", "printed_line", "printed_page"}:
                raise TranscriptError(f"{path}: {e['id']} field must be text, speaker, printed_line, or printed_page")
            if not e.get("image_sha256"):
                raise TranscriptError(f"{path}: {e['id']} must name the image it was read from (image_sha256)")
            if e["kind"] == "printed_in_original" and e.get("confirmed_reading") != e.get("ocr_reading"):
                raise TranscriptError(f"{path}: {e['id']} printed_in_original keeps the printed text; "
                                      "confirmed_reading must equal ocr_reading")
            active[e["id"]] = e
    return {"entries": entries, "active": active, "problems": problems}


def load_variants(paths: list[Path]) -> list[dict]:
    out = []
    for path in paths:
        for v in load_json(path, SCHEMA_VARIANTS).get("variants", []):
            if not v.get("canonical") or not v.get("variants") or not v.get("confirmed_from"):
                raise TranscriptError(f"{path}: each variant needs canonical, variants, and confirmed_from")
            out.append(v)
    return out


def _line_key(source: str, page: int, row: dict) -> tuple:
    return (source, page, row.get("line"), row.get("row"))


def build_index(lines_files: list[dict], corrections: dict) -> dict:
    """Per (source, pdf_page): page record with corrected views attached."""
    index: dict = {}
    for lf in lines_files:
        for page in lf["pages"]:
            key = (lf["source_sha256"], page["pdf_page"])
            if key in index:
                raise TranscriptError(f"page {page['pdf_page']} of {lf['source_sha256'][:12]} appears twice")
            pg = json.loads(json.dumps(page))  # never mutate the loaded record
            pg["_file"] = lf
            pg["corrections_applied"] = []
            for ln in pg["lines"]:
                ln["ocr_text"] = ln["text"]
                ln["corrected_text"] = ln["text"]
                ln["applied"] = []
                ln["sic"] = []
            index[key] = pg
    for e in corrections["active"].values():
        key = (e["source_sha256"], e["pdf_page"])
        pg = index.get(key)
        if pg is None:
            corrections["problems"].append(f"{e['id']}: page not loaded")
            continue
        if e["field"] == "printed_page":
            if pg["printed_page"]["value"] is not None and str(pg["printed_page"]["value"]) != str(e["ocr_reading"]):
                corrections["problems"].append(f"{e['id']}: ocr_reading does not equal the recorded printed page")
                continue
            pg["printed_page"] = dict(pg["printed_page"], value=int(e["confirmed_reading"]),
                                      status="visually_verified", correction=e["id"])
            pg["corrections_applied"].append(e["id"])
            continue
        target = [ln for ln in pg["lines"] if (e.get("row") is not None and ln["row"] == e["row"])
                  or (e.get("row") is None and ln["line"] == e.get("line"))]
        if len(target) != 1:
            corrections["problems"].append(f"{e['id']}: no single line matches")
            continue
        ln = target[0]
        if e["field"] == "printed_line":
            ln["line"], ln["line_status"] = int(e["confirmed_reading"]), "visually_verified"
            ln["applied"].append(e["id"])
        elif e["kind"] == "printed_in_original":
            if e["ocr_reading"] not in ln["ocr_text"]:
                corrections["problems"].append(f"{e['id']}: printed text not found on the line")
                continue
            ln["sic"].append({"id": e["id"], "text": e["ocr_reading"]})
        else:
            if e["ocr_reading"] not in ln["corrected_text"]:
                corrections["problems"].append(f"{e['id']}: ocr_reading not found on the line")
                continue
            ln["corrected_text"] = ln["corrected_text"].replace(e["ocr_reading"], e["confirmed_reading"], 1)
            if e["field"] == "speaker":
                ln["speaker_label"] = speaker_of(ln["corrected_text"])
            ln["applied"].append(e["id"])
    return index


# ------------------------------------------------------------------ search

def _hit_line(source: str, page: int, pg: dict, ln: dict) -> dict:
    return {"pdf_page": page, "printed_page": pg["printed_page"]["value"],
            "printed_page_status": pg["printed_page"]["status"], "line": ln["line"],
            "line_status": ln["line_status"], "row": ln["row"], "ocr_text": ln["ocr_text"],
            "corrected_text": ln["corrected_text"]}


def search(index: dict, query: str, variants: list[dict]) -> list[dict]:
    """Find a query on one line, or across two consecutive lines (including a
    page break). A hit is never a citation."""
    terms = {normalize(query)}
    alias_note = []
    for v in variants:
        forms = [v["canonical"], *v["variants"]]
        if any(normalize(f) in normalize(query) for f in forms):
            for f in forms:
                for g in forms:
                    terms.add(normalize(query).replace(normalize(g), normalize(f)))
            alias_note.append(v["canonical"])
    terms.discard("")
    seq: dict[str, list[tuple[int, dict, dict]]] = {}
    for (source, page), pg in sorted(index.items()):
        for ln in pg["lines"]:
            seq.setdefault(source, []).append((page, pg, ln))

    def views(lns: list[dict]) -> dict:
        return {"ocr": normalize(_join([l["ocr_text"] for l in lns])),
                "corrected": normalize(_join([l["corrected_text"] for l in lns]))}

    hits = []
    for source, rows in seq.items():
        for i, (page, pg, ln) in enumerate(rows):
            one = views([ln])
            matched = sorted({n for n, t in one.items() for q in terms if q in t})
            span = [(page, pg, ln)]
            view_text = one
            # Continue onto the next row, and also onto the next numbered row
            # of a page with a line grid, skipping headers, covers and
            # inserted exhibits between two transcript pages.
            nexts = []
            if not matched and i + 1 < len(rows):
                nexts.append(rows[i + 1])
                for cand in rows[i + 1:]:
                    if cand[2]["line"] is not None and cand[1]["grid"]:
                        if cand is not rows[i + 1]:
                            nexts.append(cand)
                        break
            for nxt in nexts:
                two = views([ln, nxt[2]])
                nxt_one = views([nxt[2]])
                matched = sorted({n for n, t in two.items() for q in terms
                                  if q in t and q not in nxt_one[n]})
                if matched:
                    span.append(nxt)
                    view_text = two
                    break
            if not matched:
                continue
            lines = [_hit_line(source, p, g, l) for p, g, l in span]
            hit = {"source_sha256": source, **lines[0], "matched_views": matched,
                   "matched_by_variant": [n for n in alias_note if normalize(query) not in view_text["ocr"]],
                   "citation": "not verified: search hit only; inspect the page image and record a review"}
            if len(lines) > 1:
                hit["spans_lines"] = lines
            hits.append(hit)
    return hits


# ------------------------------------------------------------------ verify

def _segment_lines(pg: dict, seg: dict) -> list[dict]:
    lo, hi = seg["lines"]
    chosen = [ln for ln in pg["lines"] if ln["line"] is not None and lo <= ln["line"] <= hi]
    rows = [ln["row"] for ln in chosen]
    return chosen if rows == sorted(rows) else []


def contains_phrase(phrase: str, text: str) -> bool:
    """True when the normalized phrase occurs in the normalized text at word boundaries."""
    phrase, text = normalize(phrase), normalize(text)
    if not phrase:
        return False
    return re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text) is not None


def _valid_lines(lines) -> bool:
    return (isinstance(lines, list) and len(lines) == 2
            and all(isinstance(n, int) and not isinstance(n, bool) and n >= 1 for n in lines)
            and lines[0] <= lines[1])


def passage_binding(passage: dict, segs: list[dict]) -> str:
    return sha256_text(canonical({
        "source_sha256": passage["source_sha256"],
        "quotation": passage["quotation"],
        "speaker": passage.get("speaker"),
        "segments": [dict({k: s[k] for k in ("pdf_page", "lines", "printed_page", "printed_page_status",
                                               "line_statuses", "ocr_text", "corrected_text", "corrections")},
                          # Printed-in-original entries change no text; hash them only when present
                          # so adding or retracting one makes a review stale.
                          **({"sic": sorted(x["id"] for x in s["sic"])} if s.get("sic") else {}))
                     for s in segs],
    }))


def _join(texts: list[str]) -> str:
    out = ""
    for t in texts:
        t = t.strip()
        if out.endswith("-") and not out.endswith("--") and t[:1].islower():
            out = out[:-1] + t
        else:
            out = (out + " " + t).strip()
    return out


def verify_passage(passage: dict, index: dict) -> dict:
    res = {"id": passage.get("id"), "problems": [], "segments": []}
    for key in ("id", "source_sha256", "quotation", "segments"):
        if not passage.get(key):
            res["problems"].append(f"missing {key}")
    if res["problems"]:
        res["citation_status"] = "invalid_passage"
        return res
    segs = []
    for seg in passage["segments"]:
        pg = index.get((passage["source_sha256"], seg["pdf_page"]))
        if pg is None:
            res["problems"].append(f"PDF page {seg['pdf_page']} not in the loaded line maps")
            continue
        entry = {"pdf_page": seg["pdf_page"], "lines": seg.get("lines"),
                 "printed_page": pg["printed_page"]["value"], "printed_page_status": pg["printed_page"]["status"],
                 "grid": pg["grid"], "line_statuses": [], "ocr_text": "", "corrected_text": "", "corrections": [],
                 "sequence_flag": pg["printed_page"].get("sequence_flag"),
                 "offset_flag": pg["printed_page"].get("offset_flag")}
        if "lines" in seg and seg["lines"] is not None and not _valid_lines(seg["lines"]):
            res["problems"].append(f"PDF page {seg['pdf_page']}: lines must be two positive whole numbers, "
                                   f"first <= last (got {seg['lines']!r})")
            continue
        numbered = [ln["line"] for ln in pg["lines"] if ln["line"] is not None]
        entry["page_first_line"] = min(numbered) if numbered else None
        entry["page_last_line"] = max(numbered) if numbered else None
        if seg.get("lines"):
            chosen = _segment_lines(pg, seg)
            want = list(range(seg["lines"][0], seg["lines"][1] + 1))
            got = [ln["line"] for ln in chosen]
            if got != want:
                res["problems"].append(f"PDF page {seg['pdf_page']}: lines {seg['lines'][0]}-{seg['lines'][1]} "
                                       f"not all mapped (found {got})")
            entry["line_statuses"] = [ln["line_status"] for ln in chosen]
            entry["ocr_text"] = _join([ln["ocr_text"] for ln in chosen])
            entry["corrected_text"] = _join([ln["corrected_text"] for ln in chosen])
            entry["corrections"] = sorted({c for ln in chosen for c in ln["applied"]}
                                          | set(pg.get("corrections_applied", [])))
            entry["sic"] = [s for ln in chosen for s in ln["sic"]]
            entry["speakers"] = [ln["speaker_label"] for ln in chosen if ln["speaker_label"]]
            entry["first_label"] = chosen[0]["speaker_label"] if chosen else None
        else:
            entry["ocr_text"] = _join([ln["ocr_text"] for ln in pg["lines"]])
            entry["corrected_text"] = _join([ln["corrected_text"] for ln in pg["lines"]])
            entry["corrections"] = sorted({c for ln in pg["lines"] for c in ln["applied"]}
                                          | set(pg.get("corrections_applied", [])))
            entry["sic"] = [s for ln in pg["lines"] for s in ln["sic"]]
        segs.append(entry)
    res["segments"] = segs
    binding = passage_binding(passage, segs)
    res["passage_binding_sha256"] = binding

    q = passage["quotation"]
    in_ocr = contains_phrase(q, _join([s["ocr_text"] for s in segs]))
    in_corr = contains_phrase(q, _join([s["corrected_text"] for s in segs]))
    res["quotation_found"] = "ocr_text" if in_ocr else ("corrected_text_only" if in_corr else "not_found")

    reviews = passage.get("reviews", [])
    retracted = {r["retracts"] for r in reviews if r.get("retracts")}
    live = [r for r in reviews if not r.get("retracts") and r.get("id") not in retracted]
    res["reviews_considered"] = [r.get("id") for r in live]
    res["reviews_retracted"] = sorted(retracted)
    review = live[-1] if live else None
    res["review"] = None
    if review is None:
        res["citation_status"] = "unreviewed"
        res["blocking"] = ["no current review: inspect the page image and record a review bound to this passage"]
        return res
    if res["problems"]:
        res["citation_status"] = "not_verified"
        res["blocking"] = ["the passage does not match the line maps: " + "; ".join(res["problems"])]
        return res
    blocking = []
    for key in ("id", "reviewer", "date", "scope", "inspected", "bound_to"):
        if not review.get(key):
            blocking.append(f"review {review.get('id')} missing {key}")
    scope = review.get("scope")
    inspected = review.get("inspected") or {}
    if scope and scope not in SCOPES:
        blocking.append(f"review scope {scope!r} unknown")
    for f in INSPECT_FIELDS:
        if inspected.get(f, "not_inspected") not in INSPECT_VALUES:
            blocking.append(f"inspected.{f} must be match, mismatch, or not_inspected")
    images = review.get("image_sha256") or {}
    for s in segs:
        h = images.get(str(s["pdf_page"]))
        if not h:
            blocking.append(f"review names no image hash for PDF page {s['pdf_page']}")
        elif not (isinstance(h, str) and re.fullmatch(r"[0-9a-f]{64}", h)):
            blocking.append(f"review image hash for PDF page {s['pdf_page']} is not a SHA-256 hex digest")
    if review.get("bound_to") and review["bound_to"] != binding:
        blocking.append("review is stale: the passage, its line map, or an applied correction changed after the review")
    res["review"] = {"id": review.get("id"), "reviewer": review.get("reviewer"), "date": review.get("date"),
                     "scope": scope, "inspected": {f: inspected.get(f, "not_inspected") for f in INSPECT_FIELDS},
                     "authenticated": False}
    if blocking:
        res["citation_status"] = "not_verified"
        res["blocking"] = blocking
        return res

    if scope == "footer_only":
        res["citation_status"] = "not_verified"
        res["blocking"] = ["a footer-only check cannot verify testimony text"]
        if inspected.get("printed_page") == "match":
            res["confirmed"] = ["printed_page"]
        return res
    if inspected.get("text") != "match":
        res["citation_status"] = "not_verified"
        res["blocking"] = [f"text inspection: {inspected.get('text', 'not_inspected')}"]
        return res
    observed = review.get("observed_text")
    if not observed or not contains_phrase(q, observed):
        res["citation_status"] = "not_verified"
        res["blocking"] = ["the review's observed_text does not contain the quotation"]
        return res
    if res["quotation_found"] == "not_found":
        res["citation_status"] = "not_verified"
        res["blocking"] = ["the quotation is not in the OCR or corrected text of the cited lines; "
                           "record a correction for the misread words first"]
        return res

    notes = []
    if res["quotation_found"] == "corrected_text_only":
        notes.append("quotation relies on confirmed corrections " + ", ".join(sorted({c for s in segs for c in s["corrections"]})))
    if any(s.get("sic") for s in segs):
        notes.append("contains text printed that way in the original; keep it as printed")
    speaker_ok = True
    if passage.get("speaker"):
        if inspected.get("speaker") != "match":
            speaker_ok = False
            notes.append("speaker attribution not verified")
        first_label = segs[0].get("first_label") if segs else None
        if first_label and normalize(first_label) != normalize(passage["speaker"]):
            speaker_ok = False
            notes.append(f"speaker label on the first cited line reads {first_label!r}, not {passage['speaker']!r}")
    res["speaker_verified"] = bool(passage.get("speaker")) and speaker_ok

    grid_segs = [s for s in segs if s["lines"]]
    reasons = []
    if grid_segs:
        for s in grid_segs:
            if not s["grid"]:
                reasons.append(f"PDF page {s['pdf_page']} has no line grid")
            bad = sorted({st for st in s["line_statuses"] if st not in CITABLE_LINE_STATUSES})
            if bad:
                reasons.append(f"PDF page {s['pdf_page']}: line position {', '.join(bad)} (not citable)")
            if s["printed_page_status"] not in CITABLE_PAGE_STATUSES:
                reasons.append(f"PDF page {s['pdf_page']}: printed page {s['printed_page_status']}")
            elif s["printed_page_status"] != "visually_verified":
                for flag in ("sequence_flag", "offset_flag"):
                    if s.get(flag):
                        reasons.append(f"PDF page {s['pdf_page']}: printed page {s[flag]['kept_value']} conflicts with "
                                       f"the page sequence (expected {s[flag]['expected']}); record a printed_page "
                                       f"correction from the image")
        for a, b in zip(segs, segs[1:]):
            if b["pdf_page"] <= a["pdf_page"] or not (isinstance(a["printed_page"], int)
                                                     and b["printed_page"] == a["printed_page"] + 1):
                reasons.append(f"PDF pages {a['pdf_page']} and {b['pdf_page']}: printed pages "
                               f"{a['printed_page']} and {b['printed_page']} are not consecutive")
            elif not (a["lines"] and b["lines"] and a["lines"][1] == a.get("page_last_line")
                      and b["lines"][0] == b.get("page_first_line")):
                reasons.append(f"PDF pages {a['pdf_page']} and {b['pdf_page']}: the cited lines are not continuous "
                               f"across the page break (page {a['printed_page']} ends at line "
                               f"{a.get('page_last_line')}, page {b['printed_page']} starts at line "
                               f"{b.get('page_first_line')}); cite each part separately")
            if b["pdf_page"] > a["pdf_page"] + 1:
                notes.append(f"PDF pages {a['pdf_page'] + 1}-{b['pdf_page'] - 1} lie between the cited "
                             f"transcript pages (inserted pages); confirm on the images that nothing is omitted")
        if inspected.get("line_numbers") != "match":
            reasons.append("line numbers not inspected on the image")
        if inspected.get("printed_page") != "match":
            reasons.append("printed page not inspected on the image")
    if grid_segs and not reasons and len(grid_segs) == len(segs):
        first, last = segs[0], segs[-1]
        if len(segs) == 1 and first["lines"][0] == last["lines"][1]:
            cite = f"{first['printed_page']}:{first['lines'][0]}"
        elif len(segs) == 1:
            cite = f"{first['printed_page']}:{first['lines'][0]}-{last['lines'][1]}"
        else:
            cite = f"{first['printed_page']}:{first['lines'][0]}-{last['printed_page']}:{last['lines'][1]}"
        res["citation_status"] = "verified_page_line"
        res["citation"] = cite
    else:
        res["citation_status"] = "verified_text_pdf_page"
        res["citation"] = "PDF p. " + ", ".join(str(s["pdf_page"]) for s in segs)
        if reasons:
            notes.extend(reasons)
            notes.append("page:line citation withheld")
    res["pdf_pages"] = [s["pdf_page"] for s in segs]
    res["notes"] = notes
    return res


def verify(lines_paths: list[Path], passages_path: Path, corrections_paths: list[Path]) -> dict:
    lines_files = [load_json(p, SCHEMA_LINES) for p in lines_paths]
    corrections = load_corrections(corrections_paths)
    index = build_index(lines_files, corrections)
    passages = load_json(passages_path, SCHEMA_PASSAGES)
    results = [verify_passage(p, index) for p in passages.get("passages", [])]
    meta = {(lf["source_sha256"]): {"proceeding": lf.get("proceeding"), "volume": lf.get("volume")} for lf in lines_files}
    for r, p in zip(results, passages.get("passages", [])):
        m = meta.get(p.get("source_sha256"), {})
        r["source_sha256"] = p.get("source_sha256")
        r["proceeding"], r["volume"] = m.get("proceeding"), m.get("volume")
        r["quotation"], r["speaker"] = p.get("quotation"), p.get("speaker")
    counts: dict = {}
    for r in results:
        counts[r["citation_status"]] = counts.get(r["citation_status"], 0) + 1
    return {
        "schema": SCHEMA_VERIFY,
        "tool": f"evidence-ingest-legal transcript.py {VERSION}",
        "inputs": {
            "lines": [{"path": str(p), "sha256": sha256_file(p)} for p in lines_paths],
            "passages": {"path": str(passages_path), "sha256": sha256_file(passages_path)},
            "corrections": [{"path": str(p), "sha256": sha256_file(p)} for p in corrections_paths],
        },
        "rules": [
            "verified_page_line needs a current review (bound to the passage), text inspected as a match with the "
            "observed text containing the quotation, printed page and line numbers inspected as a match, a citable "
            "printed page, and no line in range whose position is inferred_spacing or unresolved",
            "a footer_only review never verifies text",
            "pages without a line grid (exhibits, covers, indexes) are cited by PDF page",
            "corrections never change OCR text; a quotation found only in corrected text names the corrections",
            "reviews are unauthenticated data",
        ],
        "correction_problems": corrections["problems"],
        "status_counts": counts,
        "passages": results,
    }


def render_verify(report: dict) -> str:
    lines = ["# Transcript passage verification", "",
             "Record citations only; not legal authority, relevance, or admissibility. Reviews are unauthenticated.", ""]
    if report["correction_problems"]:
        lines += ["## Correction problems", ""] + [f"- {p}" for p in report["correction_problems"]] + [""]
    for r in report["passages"]:
        lines.append(f"## {r['id']}: {r['citation_status']}")
        if r.get("citation"):
            where = " ".join(x for x in (r.get("proceeding"), r.get("volume")) if x)
            lines.append(f"- Citation: {where} {r['citation']}".rstrip() + f" (PDF p. {', '.join(map(str, r.get('pdf_pages', [])))})")
        lines.append(f"- Quotation: \"{r.get('quotation')}\"")
        if r.get("speaker"):
            lines.append(f"- Speaker: {r['speaker']} ({'verified' if r.get('speaker_verified') else 'not verified'})")
        lines.append(f"- Found in: {r.get('quotation_found')}")
        for b in r.get("blocking", []) + r.get("problems", []):
            lines.append(f"- Blocking: {b}")
        for n in r.get("notes", []):
            lines.append(f"- Note: {n}")
        if r.get("review"):
            rv = r["review"]
            lines.append(f"- Review: {rv['id']} by {rv['reviewer']} on {rv['date']}, scope {rv['scope']}, "
                         f"inspected {rv['inspected']}")
        lines.append(f"- Binding: `{r.get('passage_binding_sha256')}`")
        lines.append("")
    return "\n".join(lines)


# ------------------------------------------------------------------ counts

def counts(lines_paths: list[Path]) -> dict:
    line_totals = {s: 0 for s in LINE_STATUSES}
    page_totals = {s: 0 for s in PAGE_STATUSES}
    pages = grid_pages = 0
    for p in lines_paths:
        lf = load_json(p, SCHEMA_LINES)
        for pg in lf["pages"]:
            pages += 1
            grid_pages += pg["grid"]
            page_totals[pg["printed_page"]["status"]] += 1
            for ln in pg["lines"]:
                line_totals[ln["line_status"]] += 1
    return {"pages": pages, "grid_pages": grid_pages, "lines": sum(line_totals.values()),
            "line_status": line_totals, "printed_page_status": page_totals,
            "rule": "one count per mapped text row; line_status from layout plus applied printed_line corrections "
                    "is not included here (counts reflect the lines files as written)"}


# ------------------------------------------------------------------ CLI

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("layout")
    a.add_argument("--extraction", required=True, type=Path)
    a.add_argument("--pdf", type=Path)
    a.add_argument("--pages")
    a.add_argument("--digit-passes", action="store_true")
    a.add_argument("--proceeding")
    a.add_argument("--volume")
    a.add_argument("--max-line", type=int, default=25)
    a.add_argument("--out", required=True, type=Path)
    c = sub.add_parser("counts")
    c.add_argument("--lines", required=True, nargs="+", type=Path)
    s = sub.add_parser("search")
    s.add_argument("--lines", required=True, nargs="+", type=Path)
    s.add_argument("--query", required=True)
    s.add_argument("--variants", nargs="*", type=Path, default=[])
    s.add_argument("--corrections", nargs="*", type=Path, default=[])
    v = sub.add_parser("verify")
    v.add_argument("--lines", required=True, nargs="+", type=Path)
    v.add_argument("--passages", required=True, type=Path)
    v.add_argument("--corrections", nargs="*", type=Path, default=[])
    v.add_argument("--out", required=True, type=Path)
    args = ap.parse_args(argv)
    try:
        if args.cmd == "layout":
            rec = layout_extraction(args.extraction, args.pdf, parse_pages(args.pages), args.digit_passes,
                                    args.proceeding, args.volume, args.max_line)
            write_new(args.out, json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
            print(json.dumps(counts_from_record(rec)))
            return 0
        if args.cmd == "counts":
            print(json.dumps(counts(args.lines), indent=1))
            return 0
        if args.cmd == "search":
            index = build_index([load_json(p, SCHEMA_LINES) for p in args.lines], load_corrections(args.corrections))
            print(json.dumps(search(index, args.query, load_variants(args.variants)), indent=1, ensure_ascii=False))
            return 0
        if args.cmd == "verify":
            report = verify(args.lines, args.passages, args.corrections)
            if args.out.exists() and any(args.out.iterdir()):
                raise TranscriptError(f"{args.out} is not empty; write each verification to a new folder")
            write_new(args.out / "verify.json", json.dumps(report, indent=1, ensure_ascii=False) + "\n")
            write_new(args.out / "verify.md", render_verify(report) + "\n")
            ok = all(r["citation_status"] in ("verified_page_line", "verified_text_pdf_page") for r in report["passages"])
            print(json.dumps(report["status_counts"]))
            return 0 if ok and report["passages"] else 4
    except TranscriptError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 2


def counts_from_record(rec: dict) -> dict:
    totals = {s: 0 for s in LINE_STATUSES}
    for pg in rec["pages"]:
        for ln in pg["lines"]:
            totals[ln["line_status"]] += 1
    return {"pages": len(rec["pages"]), "line_status": totals}


if __name__ == "__main__":
    sys.exit(main())
