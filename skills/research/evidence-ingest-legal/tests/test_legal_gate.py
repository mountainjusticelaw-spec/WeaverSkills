"""Regression tests for scripts/legal_gate.py.

They drive the evidence-ingest core to produce real records, so the core
package must sit beside this one (../evidence-ingest) or be named by the
EVIDENCE_INGEST_DIR environment variable. Run from this package folder:
    python3 -B -m unittest discover -s tests -v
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


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


@unittest.skipUnless(HAVE_CORE, f"evidence-ingest core not found at {CORE}")
class LegalGate(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="eil-test-"))
        self.rec = ei.ingest(CORE / "evals/fixtures/memo_v1.pdf", self.tmp / "v1", doc_id="memo")
        self.sha = self.rec["source"]["sha256"]

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def review(self, page, passage, **extra):
        return {"support": "supported", "reviewer": "Test Reviewer", "date": "2026-10-31",
                "bound_to": {"source_sha256": self.sha, "page": page, "passage_sha256": sha(passage)}, **extra}

    def run_gate(self, citations, folders=("v1",), require_bates=False, corrections=None):
        assertions = self.tmp / "assertions.json"
        assertions.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [
            {"id": f"A{i + 1}", "statement": "s", "citations": [c]} for i, c in enumerate(citations)]}))
        corr = []
        if corrections:
            corr = [self.tmp / "corr.json"]
            corr[0].write_text(json.dumps(corrections))
        ei.check([self.tmp / f for f in folders], assertions, corr, self.tmp / "check")
        return lg.gate(self.tmp / "check" / "check.json", [self.tmp / f for f in folders],
                       require_bates=require_bates)

    def test_bates_per_page(self):
        report = lg.bates_for_extraction(lg.load_extraction(self.tmp / "v1"))
        self.assertEqual([p["bates"] for p in report["pages"]], ["SYNTH-000001", "SYNTH-000002", "SYNTH-000003"])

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
        self.assertTrue(any("support not established" in r for r in rows[0]["blocking_reasons"]))

    def test_unreviewed_exact_match_is_blocked(self):
        quote = "No leaks were observed at either pump."
        row = self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote}])["citations"][0]
        self.assertEqual(row["blocking_reasons"], ["support not established by review: unreviewed"])

    def test_changed_assertions_file_forces_recheck(self):
        quote = "No leaks were observed at either pump."
        self.run_gate([{"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote}])
        (self.tmp / "assertions.json").write_text("{}")
        with self.assertRaises(lg.GateError):
            lg.gate(self.tmp / "check" / "check.json", [self.tmp / "v1"])

    @unittest.skipUnless(HAVE_OCR, "OCR prerequisites missing")
    def test_ocr_page_needs_image_verification(self):
        rec = ei.ingest(CORE / "evals/fixtures/mixed_scan.pdf", self.tmp / "m", doc_id="mixed")
        raw = (self.tmp / "m" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        quote = "Pressure gauge G-3 read 42 psi after restart."
        self.assertIn(quote, raw, "OCR output differs from the fixture; inspect pages/page-0002.txt")
        msha = rec["source"]["sha256"]
        base = {"support": "supported", "reviewer": "Test Reviewer", "date": "2026-10-31",
                "bound_to": {"source_sha256": msha, "page": 2, "passage_sha256": sha(quote)}}
        cites = [{"doc_id": "mixed", "source_sha256": msha, "page": 2, "quote": quote, "review": base},
                 {"doc_id": "mixed", "source_sha256": msha, "page": 2, "quote": quote,
                  "review": dict(base, verified_against_image=True)}]
        rows = self.run_gate(cites, folders=("m",))["citations"]
        self.assertFalse(rows[0]["quotation_ready"])
        self.assertTrue(any("page image" in r for r in rows[0]["blocking_reasons"]))
        self.assertTrue(rows[1]["quotation_ready"], rows[1]["blocking_reasons"])
        self.assertEqual(rows[1]["bates_note"], "read by OCR; confirm against the page image")


if __name__ == "__main__":
    unittest.main()
