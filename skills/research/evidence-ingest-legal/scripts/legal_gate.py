#!/usr/bin/env python3
"""evidence-ingest-legal: legal-record extension for evidence-ingest outputs.

Reads the JSON records written by the evidence-ingest core (extraction@1 or
extraction@2, and check@3; an older check report must be re-run with core 0.3.0).
It does not import or modify the core and never edits its records. It re-verifies
those records when it runs instead of trusting the check report's own integrity flags.

Two commands:

  bates  Find production numbers with a configured prefix (for example SYNTH) on
         each extracted page and report one locator per page, or none, or
         ambiguous. The primary text and, when present, the OCR supplement are
         both searched. A number found only in the supplement is labelled as OCR.
         If the two layers name different numbers, the page is ambiguous and none
         is chosen. Without a prefix or explicit pattern, matches are reported
         only as unconfirmed candidates, because a generic letters-plus-digits
         pattern also matches form numbers, ZIP codes, and standards.
  gate   Apply a stricter quotation gate for filings and other legal work
         product to a core check report: a citation is quotation-ready only when
         the source page exists and was extracted, the quote is an exact match
         in the raw text at a single location, a current support review bound to
         the claim and the exact location is recorded, OCR-derived text was checked
         against the page image, a recorded reading does not conflict with the
         quote (or that conflict was confirmed against the page image), the
         document label matches the source hash, and no other loaded version of
         the document is unresolved. Assertions with no
         citation are listed as issues, and the command exits 4 unless every
         assertion is cited and every citation is ready.

Reviewer names and flags are unauthenticated entries in the assertions file.

Scope: record citations (discovery, exhibits, transcripts, productions). It does
not check legal authority (cases, statutes, rules); that needs a citator.

Standard library only. Python 3.10+.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

VERSION = "0.3.2"
GATE_SCHEMA = "evidence-ingest-legal/gate@2"
BATES_SCHEMA = "evidence-ingest-legal/bates@1"
DEFAULT_BATES = r"\b([A-Z][A-Z0-9]{1,15})[-_ ]?(\d{4,10})\b"   # candidates only
EXTRACTION_SCHEMAS = ("evidence-ingest/extraction@1", "evidence-ingest/extraction@2")
EXTRACTION_SCHEMA_V2 = "evidence-ingest/extraction@2"
CHECK_SCHEMA = "evidence-ingest/check@3"
TRANSCRIPTIONS_SCHEMA = "evidence-ingest/transcriptions@1"
REVIEW_LOCATION_SCHEMA = "evidence-ingest/review-location@1"
REVIEW_BINDING_FIELDS = ("statement_sha256", "quote_sha256", "source_sha256", "page", "passage_sha256",
                         "location_sha256")
MATCHED = ("exact", "normalized", "normalized_dehyphenated")
OCR_LAYERS = ("ocr", "ocr_supplement")
TRANSCRIPTION_LAYERS = ("transcription",)


class GateError(Exception):
    pass


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical_json(value) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def extraction_identity(record: dict) -> dict:
    """The fields the core hashes into extraction_id. Mirrors evidence_ingest._extraction_identity for
    extraction@1 and @2; tests/test_legal_gate.py checks parity against the core for both schemas."""
    pages = []
    for p in record["pages"]:
        row = [p["page"], p["status"], p["method"], p["text_sha256"]]
        if record["schema"] == EXTRACTION_SCHEMA_V2:
            sup = p.get("supplement") or {}
            row += [sup.get("text_sha256"), p.get("image_coverage")]
        pages.append(row)
    ident = {"source_sha256": record["source"]["sha256"], "extractor": record["extractor"]["version"],
             "config": record["extractor"]["config"], "tools": record["extractor"]["tools"], "pages": pages}
    if record["schema"] == EXTRACTION_SCHEMA_V2:
        ident["limits"] = record["extractor"]["limits"]
        ident["doc_id"] = record["source"]["doc_id"]
        ident["coverage"] = record["coverage"]
    return ident


def checked_path(folder: Path, rel: str) -> Path:
    """A path inside the extraction folder, with no absolute part, '..', or symlink along the way."""
    if not isinstance(rel, str) or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
        raise GateError(f"{folder}: unsafe path {rel!r} in the extraction record")
    path = Path(folder)
    for part in Path(rel).parts:
        path = path / part
        if path.is_symlink():
            raise GateError(f"{path} is a symlink; refusing to read through it")
    return path


def verify_stored_original(record: dict) -> None:
    folder = Path(record["_folder"])
    stored = checked_path(folder, record["source"].get("stored_copy"))
    if not stored.is_file():
        raise GateError(f"stored original for {record['source']['doc_id']} is missing ({stored}); re-run check")
    if sha256_file(stored) != record["source"]["sha256"]:
        raise GateError(f"stored original for {record['source']['doc_id']} does not match its source hash; "
                        "re-run check")


def require_current_hash(path_text: str, recorded: str, kind: str, text: bool) -> None:
    path = Path(path_text)
    if not path.is_file():
        raise GateError(f"the {kind} file {path} used by the check is missing; re-run check")
    # The core hashes a transcription file as decoded text and a corrections file as bytes.
    actual = sha256_text(path.read_text(encoding="utf-8")) if text else sha256_file(path)
    if actual != recorded:
        raise GateError(f"the {kind} file {path} changed since the check; re-run check")


def write_new(path: Path, text: str) -> None:
    with Path(path).open("x", encoding="utf-8") as handle:
        handle.write(text)


def load_extraction(folder: Path) -> dict:
    folder = Path(folder)
    record = json.loads(checked_path(folder, "extraction.json").read_text(encoding="utf-8"))
    if record.get("schema") not in EXTRACTION_SCHEMAS:
        raise GateError(f"{folder}: not an evidence-ingest extraction@1/@2 record")
    if sha256_text(canonical_json(extraction_identity(record))) != record.get("extraction_id"):
        raise GateError(f"{folder}: extraction_id does not match the record's contents; re-run check")
    texts, supplements = {}, {}
    for page in record["pages"]:
        layers = [("text_file", "text_sha256", page)]
        supplement = page.get("supplement")
        if supplement:
            layers.append(("text_file", "text_sha256", supplement))
        for file_key, hash_key, info in layers:
            if info.get(file_key):
                text = checked_path(folder, info[file_key]).read_text(encoding="utf-8")
                if sha256_text(text) != info[hash_key]:
                    raise GateError(f"{folder}/{info[file_key]}: text hash mismatch; re-run check")
                if info is page:
                    texts[page["page"]] = text
                elif info is supplement:
                    supplements[page["page"]] = text
    record["_texts"] = texts
    record["_supplements"] = supplements
    record["_folder"] = str(folder)
    return record


def bates_pattern(prefixes: list[str] | None, pattern: str | None) -> tuple[str, bool]:
    """Return (regex, confirmed). Only a configured prefix or explicit pattern can confirm a number."""
    if pattern:
        return pattern, True
    if prefixes:
        alternatives = "|".join(re.escape(p) for p in prefixes)
        return rf"\b({alternatives})[-_ ]?(\d{{4,10}})\b", True
    return DEFAULT_BATES, False


def bates_matches(text: str | None, regex: re.Pattern) -> list[str]:
    """Unique matches in appearance order. Empty or missing text contributes none."""
    if not text:
        return []
    found = []
    for match in regex.finditer(text):
        value = match.group(0)
        if value not in found:
            found.append(value)
    return found


def bates_for_extraction(record: dict, pattern: str | None = None, prefixes: list[str] | None = None) -> dict:
    regex_text, confirmed = bates_pattern(prefixes, pattern)
    regex = re.compile(regex_text)
    supplements = record.get("_supplements") or {}
    pages = []
    for page in record["pages"]:
        primary = record["_texts"].get(page["page"])
        supplement = supplements.get(page["page"])
        entry = {"page": page["page"], "page_status": page["status"], "page_method": page["method"]}
        if primary is None and supplement is None:
            entry.update(status="no_text", bates=None, candidates=[], bates_layer=None)
            pages.append(entry)
            continue
        primary_found = bates_matches(primary, regex)
        supplement_found = bates_matches(supplement, regex)
        candidates = list(primary_found)
        for value in supplement_found:
            if value not in candidates:
                candidates.append(value)
        primary_set, supplement_set = set(primary_found), set(supplement_found)
        if not candidates:
            entry.update(status="none", bates=None, candidates=[], bates_layer=None)
        elif not confirmed:
            entry.update(status="unconfirmed_candidates", bates=None, candidates=candidates, bates_layer=None,
                         note="no Bates prefix configured; pass --prefix to confirm a production number")
        elif primary_set and supplement_set and primary_set != supplement_set:
            entry.update(status="ambiguous", bates=None, candidates=candidates, bates_layer=None,
                         note="primary text and the OCR supplement do not name the same production number; none chosen")
        elif len(primary_set | supplement_set) != 1:
            entry.update(status="ambiguous", bates=None, candidates=candidates, bates_layer=None)
        else:
            if primary_set and supplement_set:
                layer = "both"
            elif primary_set:
                layer = "primary"
            else:
                layer = "ocr_supplement"
            entry.update(status="found", bates=candidates[0], candidates=candidates, bates_layer=layer)
            if layer == "ocr_supplement" or page["method"] == "ocr":
                entry["ocr_note"] = "read by OCR; confirm against the page image"
        pages.append(entry)
    return {"schema": BATES_SCHEMA, "version": VERSION, "pattern": regex_text, "confirmed_pattern": confirmed,
            "prefixes": prefixes or [], "doc_id": record["source"]["doc_id"],
            "source_sha256": record["source"]["sha256"], "extraction_id": record["extraction_id"], "pages": pages}


_QUOTE_WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9,.:/$']*")
# Same marks the core folds in evidence_ingest._words before it tokenizes. Kept here so this
# package does not import the core.
_SINGLE_QUOTES = "‘’‚‛"


def _fold_apostrophes(text: str) -> str:
    for mark in _SINGLE_QUOTES:
        text = text.replace(mark, "'")
    return text


def folded_words(text: str) -> list[str]:
    """Case-folded words, in order, using the same token shape as the core's reading comparison.

    Typographic apostrophes are folded to straight ones first, and trailing punctuation is
    stripped, so a disagreement the core records as "didn't" still matches a quote written "didn’t".
    A one-character word such as "5" or "A" is kept.
    """
    words = []
    for token in _QUOTE_WORD.findall(_fold_apostrophes(text)):
        token = token.rstrip(".,:;'")
        if token:
            words.append(token.casefold())
    return words


def quote_words(quote: str) -> set[str]:
    """The distinct words of a quote."""
    return set(folded_words(quote))


def fragment_in_quote(fragment: str, quote: str) -> bool:
    """A declared uncertain span touches the quote when its text is in the quote.

    A single word, including a one-character word, must match a whole quote word, so a short
    fragment does not fire inside a longer word. The fragment is tokenized the same way as the
    quote, so "either." matches the word "either" and "5" matches the word "5".
    """
    fragment = fragment.strip()
    if not fragment:
        return False
    folded = _fold_apostrophes(fragment)
    if _QUOTE_WORD.fullmatch(folded):
        tokens = quote_words(folded)
        return len(tokens) == 1 and next(iter(tokens)) in quote_words(quote)
    if len(folded) < 2:
        return False
    return folded.casefold() in _fold_apostrophes(quote).casefold()


def word_differences(machine: str, transcription: str) -> dict:
    """Words one reading has and the other lacks, counted the same way as the core."""
    machine_counts = Counter(folded_words(machine))
    transcription_counts = Counter(folded_words(transcription))

    def side(counter: Counter) -> list[dict]:
        rows = []
        for word, count in sorted(counter.items()):
            rows.extend({"word": word} for _ in range(count))
        return rows

    return {
        "only_in_transcription": side(transcription_counts - machine_counts),
        "only_in_machine_text": side(machine_counts - transcription_counts),
    }


def _machine_layers(record: dict, page: int) -> list[tuple[str, str]]:
    method = "none"
    for item in record.get("pages") or []:
        if item.get("page") == page:
            method = item.get("method") or "none"
            break
    layers = []
    if page in record.get("_texts", {}):
        layers.append((method, record["_texts"][page]))
    if page in record.get("_supplements", {}):
        layers.append(("ocr_supplement", record["_supplements"][page]))
    if not layers:
        layers.append(("none", ""))
    return layers


def derived_layer_comparison(extractions_by_id: dict, transcription_inputs: list) -> list[dict]:
    """Word differences and uncertain spans from the verified page text and transcription files.

    The check report's layer_comparison is not used. Removing a row from that list cannot hide a conflict.
    """
    rows = []
    for item in transcription_inputs or []:
        if not isinstance(item, dict) or not isinstance(item.get("path"), str):
            raise GateError("the check report's transcription list is not usable; re-run check")
        path = Path(item["path"])
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("schema") != TRANSCRIPTIONS_SCHEMA:
            raise GateError(f"{path}: unsupported transcriptions schema {payload.get('schema')!r}; re-run check")
        extraction = extractions_by_id.get(payload.get("extraction_id"))
        if extraction is None:
            raise GateError(f"{path}: transcriptions target an extraction that is not loaded; re-run check")
        source = extraction["source"]["sha256"]
        seen = set()
        for page_item in payload.get("pages") or []:
            if not isinstance(page_item, dict):
                raise GateError(f"{path}: each transcription page must be an object; re-run check")
            page, text = page_item.get("page"), page_item.get("text")
            if type(page) is not int or not isinstance(text, str):
                raise GateError(f"{path}: each page needs an integer page and a text string; re-run check")
            if page in seen:
                raise GateError(f"{path}: page {page} transcribed twice in one file; re-run check")
            seen.add(page)
            uncertain = page_item.get("uncertain") or []
            if not isinstance(uncertain, list):
                raise GateError(f"{path}: page {page} uncertain spans must be a list; re-run check")
            for layer, machine in _machine_layers(extraction, page):
                rows.append({
                    "source_sha256": source, "page": page, "machine_layer": layer,
                    "declared_uncertain": uncertain, "differences": word_differences(machine, text),
                })
    return rows


def reading_conflicts(check: dict, cited: dict, passage: dict) -> list[str]:
    """Uncertainties and word disagreements on the quote's own text layer.

    Order-only differences are left out: column and table reflow flags them without changing the words.
    A disagreement on another layer, or on words the quote does not contain, is not this citation's conflict.
    """
    quote, source, page = cited.get("quote"), cited.get("source_sha256"), cited.get("page")
    if not isinstance(quote, str) or not quote or not isinstance(source, str) or type(page) is not int:
        return []
    layer = passage.get("text_layer")
    words = quote_words(quote)
    found, seen = [], set()

    def add(message: str) -> None:
        if message not in seen:
            seen.add(message)
            found.append(message)

    for row in check.get("layer_comparison") or []:
        if not isinstance(row, dict) or row.get("source_sha256") != source or row.get("page") != page:
            continue
        if layer in ("native", "ocr", "ocr_supplement") and row.get("machine_layer") != layer:
            continue
        for item in row.get("declared_uncertain") or []:
            if not isinstance(item, dict) or not isinstance(item.get("text"), str):
                continue
            if fragment_in_quote(item["text"], quote):
                note = item.get("note") if isinstance(item.get("note"), str) and item.get("note") else ""
                add(f"uncertain {item['text']!r}" + (f" ({note})" if note else ""))
        touched = []
        differences = row.get("differences") if isinstance(row.get("differences"), dict) else {}
        for side in ("only_in_transcription", "only_in_machine_text"):
            for entry in differences.get(side) or []:
                word = entry.get("word") if isinstance(entry, dict) else None
                if isinstance(word, str) and word.casefold() in words and word not in touched:
                    touched.append(word)
        if touched:
            add("disagrees on " + ", ".join(touched))
    return found


def gate(check_path: Path, extraction_dirs: list[Path], *, pattern: str | None = None,
         prefixes: list[str] | None = None, require_bates: bool = False) -> dict:
    check = json.loads(Path(check_path).read_text(encoding="utf-8"))
    if check.get("schema") != CHECK_SCHEMA:
        raise GateError(f"{check_path}: schema {check.get('schema')!r}; this gate needs {CHECK_SCHEMA} "
                        "(re-run evidence-ingest 0.3.0 check; reviews recorded before 0.3.0 must be re-recorded "
                        "against the new review_binding)")
    if require_bates and not (pattern or prefixes):
        raise GateError("--require-bates needs --prefix or --pattern so a production number can be confirmed")
    assertions_input = check["inputs"]["assertions"]
    assertions_path = Path(assertions_input["path"])
    if not assertions_path.is_file() or sha256_file(assertions_path) != assertions_input["sha256"]:
        raise GateError("the assertions file named in the check report is missing or changed since the check; re-run check")
    submitted = json.loads(assertions_path.read_text(encoding="utf-8")).get("assertions")

    # Re-verify everything the check relied on, now; never trust the report's earlier integrity flags.
    extractions = {e["source"]["sha256"]: e for e in (load_extraction(d) for d in extraction_dirs)}
    for item in check["inputs"]["extractions"]:
        loaded = extractions.get(item["source_sha256"])
        if loaded is None or loaded["extraction_id"] != item["extraction_id"]:
            raise GateError(f"extraction {item['extraction_id'][:16]} used by the check is not among --extraction "
                            "folders, or its record changed; re-run check")
        if loaded["source"]["doc_id"] != item["doc_id"]:
            raise GateError(f"extraction {item['extraction_id'][:16]} now names doc_id "
                            f"{loaded['source']['doc_id']!r}, not {item['doc_id']!r}; re-run check")
        verify_stored_original(loaded)
    for item in check["inputs"].get("corrections", []):
        require_current_hash(item["path"], item["sha256"], "corrections", text=False)
    for item in check["inputs"].get("transcriptions", []):
        require_current_hash(item["path"], item["sha256"], "transcriptions", text=True)
    by_id = {e["extraction_id"]: e for e in extractions.values()}
    comparison = derived_layer_comparison(by_id, check["inputs"].get("transcriptions", []))
    bates = {sha: {p["page"]: p for p in bates_for_extraction(e, pattern, prefixes)["pages"]}
             for sha, e in extractions.items()}

    rows = []
    assertion_issues = []
    if not check["assertions"]:
        assertion_issues.append({"assertion_id": None, "issue": "the check report contains no assertions"})
    original = {a.get("id"): a for a in submitted} if isinstance(submitted, list) else {}
    for assertion in check["assertions"]:
        if not assertion["citations"]:
            assertion_issues.append({"assertion_id": assertion["id"],
                                     "issue": "assertion has no citations, so nothing supports it in the record"})
        for index, citation in enumerate(assertion["citations"]):
            cited = citation["cited"]
            passage = citation["passage"]
            support = citation["support"]
            review_fields = support.get("review_fields", {})
            blocks = []
            status_text = citation["existence"]["status"]
            if status_text == "doc_id_mismatch":
                blocks.append(f"the citation's doc_id {cited['doc_id']!r} does not match the document its source hash "
                              f"identifies ({citation['existence'].get('source_doc_id')!r}); correct the citation")
            elif status_text != "ok":
                blocks.append(f"source or page not usable: {status_text}")
            loaded = extractions.get(cited["source_sha256"]) if isinstance(cited["source_sha256"], str) else None
            if status_text == "ok":
                if loaded is None:
                    blocks.append("the cited source is not among the --extraction folders")
                elif loaded["source"]["doc_id"] != cited["doc_id"]:
                    blocks.append(f"the citation's doc_id {cited['doc_id']!r} does not match the document its source "
                                  f"hash identifies ({loaded['source']['doc_id']!r}); correct the citation")
                elif citation["existence"].get("extraction_id") != loaded["extraction_id"]:
                    blocks.append("the check used a different extraction of this source; re-run check")
            if status_text == "ok" and passage.get("status") in MATCHED:
                blocks.extend(location_problems(citation, by_id))
                if support["status"] == "supported" and not support.get("stale"):
                    blocks.extend(review_binding_problems(citation, original.get(assertion["id"]), index))
            if citation["existence"].get("other_versions_loaded"):
                blocks.append("other versions of this document were loaded and none was designated current "
                              "(core check --current DOC_ID=SHA256)")
            status = passage.get("status")
            if status == "exact" and passage.get("view") == "raw":
                pass
            elif status in ("normalized", "normalized_dehyphenated") and passage.get("view") == "raw":
                blocks.append("quotation differs from the source text (spacing, case, quote marks, ligatures, or "
                              "hyphenation); conform the quotation to the source wording")
            elif passage.get("view") == "corrected":
                blocks.append("quotation matches only after transcription corrections; quote the corrected text "
                              "only with the correction disclosed and checked against the page image")
            elif status in ("ambiguous", "occurrence_out_of_range"):
                blocks.append(f"quotation occurs {passage.get('occurrences')} times on the cited page; the citation "
                              "must name which occurrence ('occurrence', 1-based)")
            else:
                blocks.append(f"quotation not located on the cited page: {status}")
            if support["status"] != "supported":
                blocks.append(f"no current support review on record: {support['status']}")
            elif support.get("stale"):
                blocks.append(f"support review is stale: {'; '.join(support.get('stale_reasons', []))}")
            layer = passage.get("text_layer") or citation["existence"].get("page_method")
            if layer in TRANSCRIPTION_LAYERS and review_fields.get("verified_against_image") is not True:
                blocks.append("quoted text was found only in a transcription by "
                              f"{passage.get('reader', {}).get('name')}, not in the document's extracted text; "
                              "a person must confirm it against the page image (review.verified_against_image: true)")
            if layer in OCR_LAYERS and review_fields.get("verified_against_image") is not True:
                blocks.append("quoted text comes from OCR; the reviewer must confirm it against the page image "
                              "(review.verified_against_image: true)")
            page_bates = (bates.get(cited["source_sha256"], {}).get(cited["page"])
                          if isinstance(cited["source_sha256"], str) and type(cited["page"]) is int else None)
            locator = None
            if page_bates and page_bates["status"] == "found":
                locator = page_bates["bates"]
            elif require_bates:
                blocks.append(f"no single confirmed Bates number on the cited page "
                              f"({page_bates['status'] if page_bates else 'unknown page'})")
            if (page_bates and page_bates.get("bates_layer") == "ocr_supplement"
                    and review_fields.get("verified_against_image") is not True):
                blocks.append("the Bates number was read only from the OCR supplement, not from the page's primary "
                              "text; confirm it against the page image (review.verified_against_image: true)")
            conflicts = reading_conflicts({"layer_comparison": comparison}, cited, passage)
            image_confirmed = review_fields.get("verified_against_image") is True
            if conflicts and not image_confirmed:
                blocks.append("a recorded reading conflicts with this quote (" + "; ".join(conflicts)
                              + "); confirm against the page image (review.verified_against_image: true)")
            visual = citation.get("visual", {})
            rows.append({
                "assertion_id": assertion["id"], "citation_index": index + 1,
                "doc_id": cited["doc_id"], "source_sha256": cited["source_sha256"], "page": cited["page"],
                "bates": locator,
                "bates_status": page_bates["status"] if page_bates else None,
                "bates_note": (page_bates.get("ocr_note") or page_bates.get("note")) if page_bates else None,
                "pin": (f"{locator} ({cited['doc_id']} p. {cited['page']})" if locator
                        else f"{cited['doc_id']} p. {cited['page']}"),
                "visual_anchor": visual.get("status"),
                "reviewer_label": support.get("reviewer_label"),
                "reviewer_authenticated": False,
                "reading_conflicts": conflicts,
                "reading_image_confirmed": image_confirmed,
                "quotation_ready": not blocks, "blocking_reasons": blocks,
            })
    return {"schema": GATE_SCHEMA, "version": VERSION,
            "created_utc": _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
            "check_report": {"path": str(check_path), "sha256": sha256_file(Path(check_path))},
            "require_bates": require_bates, "bates_prefixes": prefixes or [],
            "bates_pattern": bates_pattern(prefixes, pattern)[0],
            "scope_note": "Record citations only. Legal authority (cases, statutes, rules) is not checked here.",
            "readiness_note": "quotation_ready means the quotation and its pin cite were mechanically checked against "
                              "the extracted record and a current review is on file. Reviewer names are "
                              "unauthenticated entries. It is not a judgment of relevance, admissibility, "
                              "authenticity of the document, or whether the argument is sound.",
            "assertion_issues": assertion_issues,
            "citations": rows}


def location_problems(citation: dict, by_id: dict) -> list[str]:
    """The review location must be present, name the loaded extraction, and match its own digest."""
    loc, binding, cited, passage = (citation.get("review_location"), citation.get("review_binding"),
                                    citation["cited"], citation["passage"])
    if not isinstance(loc, dict) or not isinstance(binding, dict):
        return ["the check report has no review location for this passage; re-run check"]
    problems = []
    expected = {"schema": REVIEW_LOCATION_SCHEMA, "doc_id": cited["doc_id"], "source_sha256": cited["source_sha256"],
                "page": cited["page"], "text_layer": passage.get("text_layer"), "view": passage.get("view"),
                "char_start": passage.get("char_start"), "char_end": passage.get("char_end"),
                "passage_binding_sha256": passage.get("passage_binding_sha256")}
    if any(loc.get(k) != v for k, v in expected.items()) or loc.get("extraction_id") not in by_id:
        problems.append("the review location does not match the cited passage or a loaded extraction; re-run check")
    if sha256_text(canonical_json(loc)) != binding.get("location_sha256"):
        problems.append("the review location digest does not match its fields; re-run check")
    return problems


def review_binding_problems(citation: dict, submitted: dict | None, index: int) -> list[str]:
    """Compare the review as written in the (hash-verified) assertions file with the checked binding,
    rather than relying only on the report's stale flag."""
    try:
        bound = submitted["citations"][index]["review"]["bound_to"]
    except (TypeError, KeyError, IndexError):
        return ["the recorded review could not be found in the assertions file; re-run check"]
    binding = citation.get("review_binding") or {}
    if not isinstance(bound, dict) or any(bound.get(k) != binding.get(k) for k in REVIEW_BINDING_FIELDS):
        return ["the recorded review is not bound to this exact location (review_binding); re-review"]
    return []


def gate_passed(report: dict) -> bool:
    """Complete (every assertion cited), has work (at least one citation), and every citation ready."""
    complete = not report["assertion_issues"]
    has_work = bool(report["citations"])
    ready = all(row["quotation_ready"] for row in report["citations"])
    return complete and has_work and ready


def render(report: dict) -> str:
    lines = ["# Record citation gate", "", report["scope_note"], report["readiness_note"], "",
             "| Assertion | # | Pin cite | Ready | Blocking reasons |", "|---|---|---|---|---|"]
    for row in report["citations"]:
        reasons = list(row["blocking_reasons"])
        if row.get("reading_conflicts") and row.get("reading_image_confirmed"):
            reasons.append("reading conflict, image confirmed: " + "; ".join(row["reading_conflicts"]))
        reasons = "<br>".join(reasons) or "none"
        lines.append(f"| {row['assertion_id']} | {row['citation_index']} | {row['pin']} | "
                     f"{'yes' if row['quotation_ready'] else 'NO'} | {reasons} |")
    for issue in report["assertion_issues"]:
        lines.append(f"| {issue['assertion_id'] if issue['assertion_id'] is not None else '(report)'} | none | "
                     f"no citation | NO | {issue['issue']} |")
    lines += ["", f"Complete and ready: {'yes' if gate_passed(report) else 'NO'}. Ready rows show quotation readiness "
                  "for that citation only; an uncited assertion or any blocked row makes the report incomplete."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="legal_gate.py", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_b = sub.add_parser("bates", help="report Bates numbers per page")
    p_b.add_argument("--extraction", type=Path, required=True)
    p_b.add_argument("--pattern", help="explicit Bates regex (confirms matches)")
    p_b.add_argument("--prefix", action="append", default=[], help="Bates prefix, e.g. SYNTH (repeatable)")
    p_g = sub.add_parser("gate", help="apply the quotation gate to a check report")
    p_g.add_argument("--check", type=Path, required=True)
    p_g.add_argument("--extraction", type=Path, action="append", required=True)
    p_g.add_argument("--pattern", help="explicit Bates regex (confirms matches)")
    p_g.add_argument("--prefix", action="append", default=[], help="Bates prefix, e.g. SYNTH (repeatable)")
    p_g.add_argument("--require-bates", action="store_true")
    p_g.add_argument("--out", type=Path, required=True, help="new folder for gate.json and gate.md")
    args = parser.parse_args(argv)
    try:
        if args.command == "bates":
            print(json.dumps(bates_for_extraction(load_extraction(args.extraction), args.pattern, args.prefix), indent=2))
            return 0
        report = gate(args.check, args.extraction, pattern=args.pattern, prefixes=args.prefix,
                      require_bates=args.require_bates)
        for name in ("gate.json", "gate.md"):
            if (args.out / name).exists() or (args.out / name).is_symlink():
                raise GateError(f"{args.out / name} already exists; outputs are never overwritten")
        args.out.mkdir(parents=True, exist_ok=True)
        write_new(args.out / "gate.json", json.dumps(report, indent=2, ensure_ascii=False) + "\n")
        write_new(args.out / "gate.md", render(report))
        for row in report["citations"]:
            print(f"{row['assertion_id']}#{row['citation_index']} {row['pin']}: "
                  f"{'ready' if row['quotation_ready'] else 'blocked: ' + '; '.join(row['blocking_reasons'])}")
        for issue in report["assertion_issues"]:
            print(f"{issue['assertion_id'] if issue['assertion_id'] is not None else '(report)'}: incomplete: {issue['issue']}")
        return 0 if gate_passed(report) else 4
    except GateError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
