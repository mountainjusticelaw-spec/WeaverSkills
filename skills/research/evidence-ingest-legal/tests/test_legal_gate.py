"""Regression tests for scripts/legal_gate.py.

They drive the evidence-ingest core to produce real records, so the core
package must sit beside this one (../evidence-ingest) or be named by the
EVIDENCE_INGEST_DIR environment variable. Run from this package folder:
    python3 -B -m unittest discover -s tests -v
OCR tests skip without tesseract and pdftoppm; REQUIRE_OCR=1 makes that an error.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
CORE = Path(os.environ.get("EVIDENCE_INGEST_DIR", PACKAGE.parent / "evidence-ingest"))
sys.path.insert(0, str(PACKAGE / "scripts"))
import legal_gate as lg  # noqa: E402

HAVE_CORE = (CORE / "scripts" / "evidence_ingest.py").is_file()
if HAVE_CORE:
    sys.path.insert(0, str(CORE / "scripts"))
    import evidence_ingest as ei  # noqa: E402

HAVE_OCR = bool(shutil.which("tesseract") and shutil.which("pdftoppm"))
if os.environ.get("REQUIRE_OCR") == "1" and not HAVE_OCR:
    raise RuntimeError("OCR prerequisites missing (REQUIRE_OCR=1)")
if os.environ.get("REQUIRE_OCR") == "1" and not HAVE_CORE:
    raise RuntimeError(f"evidence-ingest core not found at {CORE}")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


@unittest.skipUnless(HAVE_CORE, f"evidence-ingest core not found at {CORE}")
class LegalGate(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="eil-test-"))
        self.rec = ei.ingest(CORE / "evals/fixtures/memo_v1.pdf", self.tmp / "v1", doc_id="memo")
        self.sha = self.rec["source"]["sha256"]

    def tearDown(self):
        for root, _dirs, files in os.walk(self.tmp):
            for name in files:
                os.chmod(Path(root) / name, 0o644)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def review(self, page, passage, source=None, quote=None, **extra):
        return {"support": "supported", "reviewer": "Test Reviewer", "date": "2026-10-31",
                "bound_to": {"statement_sha256": sha("s"), "quote_sha256": sha(quote or passage),
                             "source_sha256": source or self.sha, "page": page, "passage_sha256": sha(passage)},
                **extra}

    def run_gate(self, citations, folders=("v1",), require_bates=False, corrections=None, prefixes=("SYNTH",),
                 current=None):
        assertions = self.tmp / "assertions.json"
        assertions.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [
            {"id": f"A{i + 1}", "statement": "s", "citations": [c]} for i, c in enumerate(citations)]}))
        corr = []
        if corrections:
            corr = [self.tmp / "corr.json"]
            corr[0].write_text(json.dumps(corrections))
        out = self.tmp / f"check-{len(list(self.tmp.iterdir()))}"
        ei.check([self.tmp / f for f in folders], assertions, corr, out, current)
        self.last_check = out / "check.json"
        return lg.gate(self.last_check, [self.tmp / f for f in folders],
                       prefixes=list(prefixes) if prefixes else None, require_bates=require_bates)

    def test_bates_per_page_needs_a_configured_prefix(self):
        report = lg.bates_for_extraction(lg.load_extraction(self.tmp / "v1"), prefixes=["SYNTH"])
        self.assertEqual([p["bates"] for p in report["pages"]], ["SYNTH-000001", "SYNTH-000002", "SYNTH-000003"])
        generic = lg.bates_for_extraction(lg.load_extraction(self.tmp / "v1"))
        self.assertEqual({p["status"] for p in generic["pages"]}, {"unconfirmed_candidates"})
        self.assertEqual({p["bates"] for p in generic["pages"]}, {None})

    def test_generic_pattern_does_not_mistake_form_numbers_for_bates(self):
        record = lg.load_extraction(self.tmp / "v1")
        record["_texts"] = {1: "Filed on FORM 1040 under ISO 9001.", 2: "", 3: ""}
        page = lg.bates_for_extraction(record)["pages"][0]
        self.assertEqual(page["status"], "unconfirmed_candidates")
        self.assertEqual(lg.bates_for_extraction(record, prefixes=["SYNTH"])["pages"][0]["status"], "none")

    def test_require_bates_without_prefix_is_refused(self):
        with self.assertRaises(lg.GateError):
            self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": "x"}],
                          prefixes=None, require_bates=True)

    def test_check_v1_report_is_refused(self):
        self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": "x"}])
        report = json.loads(self.last_check.read_text())
        report["schema"] = "evidence-ingest/check@1"
        old = self.tmp / "old-check.json"
        old.write_text(json.dumps(report))
        with self.assertRaises(lg.GateError):
            lg.gate(old, [self.tmp / "v1"])

    def test_ambiguous_bates_is_not_guessed(self):
        report = lg.bates_for_extraction(lg.load_extraction(self.tmp / "v1"), pattern=r"\b[A-Z]{3,}\b")
        self.assertEqual(report["pages"][0]["status"], "ambiguous")
        self.assertIsNone(report["pages"][0]["bates"])

    def test_exact_reviewed_native_quote_is_ready_with_pin_cite(self):
        quote = "No leaks were observed at either pump."
        row = self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote,
                              "review": self.review(2, quote)}], require_bates=True)["citations"][0]
        self.assertTrue(row["quotation_ready"], row["blocking_reasons"])
        self.assertEqual(row["pin"], "SYNTH-000002 (memo p. 2)")

    def test_normalized_match_blocks_a_filing_quotation(self):
        quote = "filter housing showed minor corrosion that needs routine maintenance"
        rows = self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 1, "quote": quote}])["citations"]
        self.assertFalse(rows[0]["quotation_ready"])
        self.assertTrue(any("differs from the source text" in r for r in rows[0]["blocking_reasons"]))
        self.assertTrue(any("no current support review" in r for r in rows[0]["blocking_reasons"]))

    def test_unreviewed_exact_match_is_blocked(self):
        quote = "No leaks were observed at either pump."
        row = self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote}])["citations"][0]
        self.assertEqual(row["blocking_reasons"], ["no current support review on record: unreviewed"])
        self.assertFalse(row["reviewer_authenticated"])

    def test_ambiguous_quote_is_blocked(self):
        row = self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 1, "quote": "pump"}])["citations"][0]
        self.assertTrue(any("2 times" in r for r in row["blocking_reasons"]), row["blocking_reasons"])

    def test_unresolved_versions_block_and_superseded_version_blocks(self):
        rec2 = ei.ingest(CORE / "evals/fixtures/memo_v2.pdf", self.tmp / "v2", doc_id="memo")
        quote = "No leaks were observed at either pump."
        cite = {"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote, "review": self.review(2, quote)}
        row = self.run_gate([cite], folders=("v1", "v2"))["citations"][0]
        self.assertTrue(any("designated current" in r for r in row["blocking_reasons"]))
        row = self.run_gate([cite], folders=("v1", "v2"), current={"memo": rec2["source"]["sha256"]})["citations"][0]
        self.assertTrue(any("superseded_version" in r for r in row["blocking_reasons"]))

    def test_transcription_only_quote_is_never_quotation_ready(self):
        path = self.tmp / "tr.json"
        path.write_text(json.dumps({"schema": ei.TRANSCRIPTIONS_SCHEMA, "extraction_id": self.rec["extraction_id"],
                                    "reader": {"kind": "model", "name": "Visual Reader"},
                                    "pages": [{"page": 2, "text": "Handwritten margin: call the plumber."}]}))
        quote = "call the plumber"
        assertions = self.tmp / "ta.json"
        assertions.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [
            {"id": "T", "statement": "s", "citations": [{"doc_id": "memo", "source_sha256": self.sha, "page": 2,
                                                         "quote": quote, "review": self.review(2, quote)}]}]}))
        out = self.tmp / "tcheck"
        ei.check([self.tmp / "v1"], assertions, [], out, None, [path])
        row = lg.gate(out / "check.json", [self.tmp / "v1"], prefixes=["SYNTH"])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("only in a transcription" in r for r in row["blocking_reasons"]), row["blocking_reasons"])

    def test_tampered_stored_original_is_refused(self):
        quote = "No leaks were observed at either pump."
        self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote}])
        stored = self.tmp / "v1" / self.rec["source"]["stored_copy"]
        os.chmod(stored, 0o644)
        stored.write_bytes(b"%PDF-1.7 replaced")
        with self.assertRaises(lg.GateError):
            self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote}])

    def test_changed_assertions_file_forces_recheck(self):
        quote = "No leaks were observed at either pump."
        self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote}])
        (self.tmp / "assertions.json").write_text("{}")
        with self.assertRaises(lg.GateError):
            lg.gate(self.last_check, [self.tmp / "v1"])

    @unittest.skipUnless(HAVE_OCR, "OCR prerequisites missing")
    def test_ocr_page_needs_image_verification(self):
        rec = ei.ingest(CORE / "evals/fixtures/mixed_scan.pdf", self.tmp / "m", doc_id="mixed")
        raw = (self.tmp / "m" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        quote = "Pressure gauge G-3 read 42 psi after restart."
        self.assertIn(quote, raw, "OCR output differs from the fixture; inspect pages/page-0002.txt")
        msha = rec["source"]["sha256"]
        base = self.review(2, quote, source=msha)
        cites = [{"doc_id": "mixed", "source_sha256": msha, "page": 2, "quote": quote, "review": base},
                 {"doc_id": "mixed", "source_sha256": msha, "page": 2, "quote": quote,
                  "review": dict(base, verified_against_image=True)}]
        rows = self.run_gate(cites, folders=("m",))["citations"]
        self.assertFalse(rows[0]["quotation_ready"])
        self.assertTrue(any("page image" in r for r in rows[0]["blocking_reasons"]))
        self.assertTrue(rows[1]["quotation_ready"], rows[1]["blocking_reasons"])
        self.assertEqual(rows[1]["bates_note"], "read by OCR; confirm against the page image")
        self.assertEqual(rows[1]["visual_anchor"], "anchored")

    @unittest.skipUnless(HAVE_OCR, "OCR prerequisites missing")
    def test_quote_from_ocr_supplement_on_a_native_page_needs_image_verification(self):
        rec = ei.ingest(CORE / "evals/fixtures/stamp_scan.pdf", self.tmp / "s", doc_id="stamp")
        ssha = rec["source"]["sha256"]
        quote = "The operator signed the logbook at 3:15 PM."
        cites = [{"doc_id": "stamp", "source_sha256": ssha, "page": 1, "quote": quote,
                  "review": self.review(1, quote, source=ssha)},
                 {"doc_id": "stamp", "source_sha256": ssha, "page": 1, "quote": quote,
                  "review": self.review(1, quote, source=ssha, verified_against_image=True)}]
        rows = self.run_gate(cites, folders=("s",), require_bates=True)["citations"]
        self.assertTrue(any("from OCR" in r for r in rows[0]["blocking_reasons"]), rows[0]["blocking_reasons"])
        self.assertTrue(rows[1]["quotation_ready"], rows[1]["blocking_reasons"])
        self.assertEqual(rows[1]["pin"], "SYNTH-000777 (stamp p. 1)")


if __name__ == "__main__":
    unittest.main()
