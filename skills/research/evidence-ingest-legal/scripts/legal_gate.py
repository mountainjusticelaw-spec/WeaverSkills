#!/usr/bin/env python3
"""evidence-ingest-legal: legal-record extension for evidence-ingest outputs.

Reads the JSON records written by the evidence-ingest core (extraction@1 or
extraction@2, and check@2; a check@1 report must be re-run with core 0.2.0).
It does not import or modify the core and never edits its records.

Two commands:

  bates  Find production numbers with a configured prefix (for example SYNTH) on
         each extracted page and report one locator per page, or none, or
         ambiguous. Without a prefix or explicit pattern, matches are reported
         only as unconfirmed candidates, because a generic letters-plus-digits
         pattern also matches form numbers, ZIP codes, and standards.
  gate   Apply a stricter quotation gate for filings and other legal work
         product to a core check report: a citation is quotation-ready only when
         the source page exists and was extracted, the quote is an exact match
         in the raw text at a single location, a current support review bound to
         the claim and passage is recorded, OCR-derived text was checked against
         the page image, and no other loaded version of the document is unresolved.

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
from pathlib import Path

VERSION = "0.2.0"
GATE_SCHEMA = "evidence-ingest-legal/gate@1"
BATES_SCHEMA = "evidence-ingest-legal/bates@1"
DEFAULT_BATES = r"\b([A-Z][A-Z0-9]{1,15})[-_ ]?(\d{4,10})\b"   # candidates only
EXTRACTION_SCHEMAS = ("evidence-ingest/extraction@1", "evidence-ingest/extraction@2")
CHECK_SCHEMA = "evidence-ingest/check@2"
OCR_LAYERS = ("ocr", "ocr_supplement")
TRANSCRIPTION_LAYERS = ("transcription",)


class GateError(Exception):
    pass


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_new(path: Path, text: str) -> None:
    with Path(path).open("x", encoding="utf-8") as handle:
        handle.write(text)


def load_extraction(folder: Path) -> dict:
    folder = Path(folder)
    record = json.loads((folder / "extraction.json").read_text(encoding="utf-8"))
    if record.get("schema") not in EXTRACTION_SCHEMAS:
        raise GateError(f"{folder}: not an evidence-ingest extraction@1/@2 record")
    texts = {}
    for page in record["pages"]:
        if page.get("text_file"):
            text = (folder / page["text_file"]).read_text(encoding="utf-8")
            if hashlib.sha256(text.encode("utf-8")).hexdigest() != page["text_sha256"]:
                raise GateError(f"{folder}/{page['text_file']}: text hash mismatch")
            texts[page["page"]] = text
    record["_texts"] = texts
    return record


def bates_pattern(prefixes: list[str] | None, pattern: str | None) -> tuple[str, bool]:
    """Return (regex, confirmed). Only a configured prefix or explicit pattern can confirm a number."""
    if pattern:
        return pattern, True
    if prefixes:
        alternatives = "|".join(re.escape(p) for p in prefixes)
        return rf"\b({alternatives})[-_ ]?(\d{{4,10}})\b", True
    return DEFAULT_BATES, False


def bates_for_extraction(record: dict, pattern: str | None = None, prefixes: list[str] | None = None) -> dict:
    regex_text, confirmed = bates_pattern(prefixes, pattern)
    regex = re.compile(regex_text)
    pages = []
    for page in record["pages"]:
        text = record["_texts"].get(page["page"])
        entry = {"page": page["page"], "page_status": page["status"], "page_method": page["method"]}
        if text is None:
            entry.update(status="no_text", bates=None, candidates=[])
        else:
            found = []
            for match in regex.finditer(text):
                value = match.group(0)
                if value not in found:
                    found.append(value)
            if not found:
                entry.update(status="none", bates=None, candidates=[])
            elif not confirmed:
                entry.update(status="unconfirmed_candidates", bates=None, candidates=found,
                             note="no Bates prefix configured; pass --prefix to confirm a production number")
            elif len(found) == 1:
                entry.update(status="found", bates=found[0], candidates=found)
            else:
                entry.update(status="ambiguous", bates=None, candidates=found)
            if page["method"] == "ocr" and found:
                entry["ocr_note"] = "read by OCR; confirm against the page image"
        pages.append(entry)
    return {"schema": BATES_SCHEMA, "version": VERSION, "pattern": regex_text, "confirmed_pattern": confirmed,
            "prefixes": prefixes or [], "doc_id": record["source"]["doc_id"],
            "source_sha256": record["source"]["sha256"], "extraction_id": record["extraction_id"], "pages": pages}


def gate(check_path: Path, extraction_dirs: list[Path], *, pattern: str | None = None,
         prefixes: list[str] | None = None, require_bates: bool = False) -> dict:
    check = json.loads(Path(check_path).read_text(encoding="utf-8"))
    if check.get("schema") != CHECK_SCHEMA:
        raise GateError(f"{check_path}: schema {check.get('schema')!r}; this gate needs {CHECK_SCHEMA} "
                        "(re-run evidence-ingest 0.2.0 check)")
    if require_bates and not (pattern or prefixes):
        raise GateError("--require-bates needs --prefix or --pattern so a production number can be confirmed")
    assertions_input = check["inputs"]["assertions"]
    assertions_path = Path(assertions_input["path"])
    if not assertions_path.is_file() or sha256_file(assertions_path) != assertions_input["sha256"]:
        raise GateError("the assertions file named in the check report is missing or changed since the check; re-run check")

    extractions = {e["source"]["sha256"]: e for e in (load_extraction(d) for d in extraction_dirs)}
    for item in check["inputs"]["extractions"]:
        loaded = extractions.get(item["source_sha256"])
        if loaded is None or loaded["extraction_id"] != item["extraction_id"]:
            raise GateError(f"extraction {item['extraction_id'][:16]} used by the check is not among --extraction folders")
        if not item.get("stored_copy_matches", False):
            raise GateError(f"stored original for {item['doc_id']} is missing or does not match its hash")
    bates = {sha: {p["page"]: p for p in bates_for_extraction(e, pattern, prefixes)["pages"]}
             for sha, e in extractions.items()}

    rows = []
    for assertion in check["assertions"]:
        for index, citation in enumerate(assertion["citations"]):
            cited = citation["cited"]
            passage = citation["passage"]
            support = citation["support"]
            review_fields = support.get("review_fields", {})
            blocks = []
            if citation["existence"]["status"] != "ok":
                blocks.append(f"source or page not usable: {citation['existence']['status']}")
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
            page_bates = bates.get(cited["source_sha256"], {}).get(cited["page"])
            locator = None
            if page_bates and page_bates["status"] == "found":
                locator = page_bates["bates"]
            elif require_bates:
                blocks.append(f"no single confirmed Bates number on the cited page "
                              f"({page_bates['status'] if page_bates else 'unknown page'})")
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
            "citations": rows}


def render(report: dict) -> str:
    lines = ["# Record citation gate", "", report["scope_note"], report["readiness_note"], "",
             "| Assertion | # | Pin cite | Ready | Blocking reasons |", "|---|---|---|---|---|"]
    for row in report["citations"]:
        reasons = "<br>".join(row["blocking_reasons"]) or "none"
        lines.append(f"| {row['assertion_id']} | {row['citation_index']} | {row['pin']} | "
                     f"{'yes' if row['quotation_ready'] else 'NO'} | {reasons} |")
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
        return 0 if all(r["quotation_ready"] for r in report["citations"]) else 4
    except GateError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
