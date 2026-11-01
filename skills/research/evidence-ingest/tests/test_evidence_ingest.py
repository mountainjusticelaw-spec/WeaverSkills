"""Regression tests for scripts/evidence_ingest.py.

Run from the package folder (no bytecode, so no __pycache__ lands in the package):
    python3 -B -m unittest discover -s tests -v

Needs pypdf 6.x. OCR tests need tesseract (eng) and pdftoppm and are skipped,
with the reason printed, when either is missing.
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))
import evidence_ingest as ei  # noqa: E402

FIX = PACKAGE / "evals" / "fixtures"
MEMO_V1, MEMO_V2, MIXED = FIX / "memo_v1.pdf", FIX / "memo_v2.pdf", FIX / "mixed_scan.pdf"
HAVE_OCR = bool(shutil.which("tesseract") and shutil.which("pdftoppm"))
OCR_SKIP = "OCR prerequisites missing: " + ", ".join(
    name for name in ("tesseract", "pdftoppm") if not shutil.which(name))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fake_ocr(text: str, confidence: float = 61.0):
    def runner(pdf_path, page_number, lang, dpi):
        return text, confidence
    return runner


def citation(doc_id, source_sha, page, quote, review=None):
    item = {"doc_id": doc_id, "source_sha256": source_sha, "page": page, "quote": quote}
    if review is not None:
        item["review"] = review
    return item


def review(support, source_sha, page, passage, reviewer="Test Reviewer"):
    return {"support": support, "reviewer": reviewer, "date": "2026-10-31", "note": "synthetic",
            "bound_to": {"source_sha256": source_sha, "page": page, "passage_sha256": sha(passage.encode())}}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ei-test-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def ingest(self, pdf, name, **kwargs):
        return ei.ingest(pdf, self.tmp / name, **kwargs)

    def run_check(self, extraction_names, assertions, corrections=None, out="check"):
        path = self.tmp / f"{out}-assertions.json"
        path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": assertions}))
        corr_paths = []
        for index, payload in enumerate(corrections or []):
            cp = self.tmp / f"{out}-corrections-{index}.json"
            cp.write_text(json.dumps(payload))
            corr_paths.append(cp)
        return ei.check([self.tmp / n for n in extraction_names], path, corr_paths, self.tmp / out)

    @staticmethod
    def only_citation(report, assertion_index=0):
        return report["assertions"][assertion_index]["citations"][0]


class IngestNative(Base):
    def test_preserves_original_bytes_hashes_and_versions(self):
        rec = self.ingest(MEMO_V1, "v1", doc_id="memo")
        original = MEMO_V1.read_bytes()
        stored = self.tmp / "v1" / rec["source"]["stored_copy"]
        self.assertEqual(rec["source"]["sha256"], sha(original))
        self.assertEqual(stored.read_bytes(), original)
        self.assertTrue(rec["source"]["stored_copy_verified"])
        self.assertFalse(stored.stat().st_mode & 0o222, "stored original must be read-only")
        self.assertEqual(rec["extractor"]["version"], ei.EXTRACTOR_VERSION)
        self.assertIn("pypdf", rec["extractor"]["tools"])
        cov = rec["coverage"]
        self.assertEqual((cov["page_count"], cov["extracted_native"], cov["complete"]), (3, [1, 2, 3], True))
        for page in rec["pages"]:
            text = (self.tmp / "v1" / page["text_file"]).read_text(encoding="utf-8")
            self.assertEqual(sha(text.encode()), page["text_sha256"])
            for seg in page["segments"]:
                self.assertEqual(sha(text[seg["start"]:seg["end"]].encode()), seg["sha256"])

    def test_extraction_id_is_reproducible_for_same_input_and_tools(self):
        first = self.ingest(MEMO_V1, "a", doc_id="memo")
        second = self.ingest(MEMO_V1, "b", doc_id="memo")
        self.assertEqual(first["extraction_id"], second["extraction_id"])

    def test_never_overwrites_a_record(self):
        self.ingest(MEMO_V1, "v1")
        with self.assertRaises(ei.IngestError):
            self.ingest(MEMO_V1, "v1")

    def test_rejects_non_pdf(self):
        bogus = self.tmp / "not.pdf"
        bogus.write_text("hello")
        with self.assertRaises(ei.IngestError):
            ei.ingest(bogus, self.tmp / "x")


class PartialExtraction(Base):
    def test_one_failing_page_is_recorded_and_others_kept(self):
        def flaky(page):
            text = page.extract_text()
            if "Follow-up actions" in text:
                raise RuntimeError("simulated extractor fault")
            return text
        rec = self.ingest(MEMO_V1, "v1", native_extractor=flaky)
        cov = rec["coverage"]
        self.assertEqual(cov["failed"], [2])
        self.assertEqual(cov["extracted"], [1, 3])
        self.assertFalse(cov["complete"])
        self.assertIn("simulated extractor fault", rec["pages"][1]["reason"])
        report = self.run_check(["v1"], [{"id": "A", "statement": "s", "citations": [
            citation("memo_v1", rec["source"]["sha256"], 2, "No leaks were observed at either pump.")]}])
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["status"], "page_failed")
        self.assertEqual(c["passage"]["status"], "not_checked")

    def test_page_range_records_omitted_pages(self):
        rec = self.ingest(MEMO_V1, "v1", pages="1")
        self.assertEqual(rec["coverage"]["not_extracted"], [2, 3])
        self.assertEqual(rec["pages"][2]["reason"], "outside_requested_pages")
        self.assertFalse(rec["coverage"]["complete"])

    def test_ocr_off_leaves_scanned_pages_unextracted_with_reason(self):
        rec = self.ingest(MIXED, "m", ocr_mode="off")
        self.assertEqual(rec["coverage"]["not_extracted"], [2, 3])
        self.assertEqual(rec["pages"][1]["reason"], "ocr_disabled_page_has_images")
        self.assertFalse(rec["coverage"]["complete"])
        with contextlib.redirect_stdout(io.StringIO()):
            code = ei.main(["ingest", str(MIXED), "--out", str(self.tmp / "cli"), "--ocr", "off"])
        self.assertEqual(code, ei.EXIT_PARTIAL)

    def test_ocr_unavailable_is_reported_precisely(self):
        original = ei.tool_versions
        ei.tool_versions = lambda lang: {"python": "x", "pypdf": "x", "tesseract": None, "pdftoppm": None,
                                         "ocr_language_available": False}
        try:
            rec = self.ingest(MIXED, "m")
        finally:
            ei.tool_versions = original
        self.assertEqual(rec["pages"][1]["status"], "not_extracted")
        self.assertEqual(rec["pages"][1]["reason"], "tesseract_not_found")
        self.assertEqual(rec["extractor"]["ocr_unavailable_reason"], "tesseract_not_found")


@unittest.skipUnless(HAVE_OCR, OCR_SKIP)
class ScannedPages(Base):
    def test_real_ocr_on_scanned_page_and_blank_image_page(self):
        rec = self.ingest(MIXED, "m", doc_id="mixed")
        cov = rec["coverage"]
        self.assertEqual(cov["extracted_native"], [1])
        self.assertEqual(cov["extracted_ocr"], [2])
        self.assertEqual(cov["empty"], [3])
        self.assertIn(3, cov["pages_with_warnings"])
        self.assertIsNotNone(rec["pages"][1]["ocr_mean_confidence"])
        self.assertTrue(rec["extractor"]["tools"]["tesseract"].startswith("tesseract"))
        report = self.run_check(["m"], [{"id": "A", "statement": "Gauge G-3 read 42 psi after restart.",
                                          "citations": [citation("mixed", rec["source"]["sha256"], 2,
                                                                 "Pressure gauge G-3 read 42 psi after restart.")]}])
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["page_method"], "ocr")
        self.assertIn(c["passage"]["status"], ei.MATCHED)
        self.assertEqual(c["support"]["status"], "unreviewed")


class CitationStates(Base):
    def setUp(self):
        super().setUp()
        self.rec = self.ingest(MEMO_V1, "v1", doc_id="memo")
        self.sha = self.rec["source"]["sha256"]

    def test_exact_match_does_not_establish_support(self):
        quote = "The south pump was not inspected because the access hatch was locked."
        report = self.run_check(["v1"], [{"id": "A1", "statement": "The south pump was not inspected.",
                                          "confidence": 0.99, "extracted_by": "synthetic model",
                                          "citations": [citation("memo", self.sha, 1, quote)]}])
        a = report["assertions"][0]
        c = a["citations"][0]
        self.assertEqual((c["existence"]["status"], c["passage"]["status"]), ("ok", "exact"))
        self.assertEqual(c["passage"]["passage"], quote)
        self.assertTrue(c["passage"]["segment_ids"])
        self.assertEqual(c["support"]["status"], "unreviewed")
        self.assertFalse(a["support_established_by_human_review"])
        self.assertFalse(a["upstream_confidence_used"])
        self.assertIn("citation 1: support unreviewed", a["open_issues"])

    def test_unrelated_citation_with_exact_quote_stays_separate_from_support(self):
        quote = "No leaks were observed at either pump."
        report = self.run_check(["v1"], [{"id": "A2", "statement": "A leak was found at the north pump.",
                                          "citations": [citation("memo", self.sha, 2, quote,
                                                                 review("contradicted", self.sha, 2, quote))]}])
        a = report["assertions"][0]
        c = a["citations"][0]
        self.assertEqual(c["passage"]["status"], "exact")
        self.assertEqual(c["support"]["status"], "contradicted")
        self.assertFalse(c["support"]["stale"])
        self.assertFalse(a["support_established_by_human_review"])

    def test_human_review_bound_to_passage_establishes_support(self):
        quote = "Replace the south hatch lock by 30 April 2025."
        report = self.run_check(["v1"], [{"id": "A3", "statement": "The lock is due for replacement by 30 April 2025.",
                                          "citations": [citation("memo", self.sha, 2, quote,
                                                                 review("supported", self.sha, 2, quote))]}])
        self.assertTrue(report["assertions"][0]["support_established_by_human_review"])
        self.assertEqual(report["assertions"][0]["open_issues"], [])

    def test_review_without_binding_or_reviewer_is_stale(self):
        quote = "Replace the south hatch lock by 30 April 2025."
        unbound = {"support": "supported", "reviewer": "R"}
        anonymous = review("supported", self.sha, 2, quote, reviewer=None)
        report = self.run_check(["v1"], [
            {"id": "U", "statement": "s", "citations": [citation("memo", self.sha, 2, quote, unbound)]},
            {"id": "N", "statement": "s", "citations": [citation("memo", self.sha, 2, quote, anonymous)]}])
        for a in report["assertions"]:
            self.assertTrue(a["citations"][0]["support"]["stale"])
            self.assertFalse(a["support_established_by_human_review"])

    def test_wrong_page_is_reported_not_relocated(self):
        report = self.run_check(["v1"], [{"id": "A4", "statement": "s", "citations": [
            citation("memo", self.sha, 1, "No leaks were observed at either pump.")]}])
        p = self.only_citation(report)["passage"]
        self.assertEqual(p["status"], "not_found")
        self.assertEqual(p["found_on_other_pages"], [2])
        self.assertNotIn("char_start", p)

    def test_fabricated_quote_with_high_confidence_is_not_found(self):
        report = self.run_check(["v1"], [{"id": "A5", "statement": "The north pump failed inspection.",
                                          "confidence": 0.98,
                                          "citations": [citation("memo", self.sha, 1, "The north pump failed inspection.")]}])
        a = report["assertions"][0]
        self.assertEqual(a["citations"][0]["passage"]["status"], "not_found")
        self.assertEqual(a["citations"][0]["passage"]["found_on_other_pages"], [])
        self.assertFalse(a["support_established_by_human_review"])

    def test_ligature_and_line_wrap_hyphen_match_as_normalized_not_exact(self):
        quote = "filter housing showed minor corrosion that needs routine maintenance"
        report = self.run_check(["v1"], [{"id": "A6", "statement": "s", "citations": [citation("memo", self.sha, 1, quote)]}])
        p = self.only_citation(report)["passage"]
        self.assertEqual(p["status"], "normalized_dehyphenated")
        self.assertIn("ﬁlter", p["passage"])
        self.assertIn("mainte-\nnance", p["passage"])

    def test_near_miss_is_not_matched(self):
        # One changed word must not match: no similarity or keyword fallback.
        report = self.run_check(["v1"], [{"id": "A7", "statement": "s", "citations": [
            citation("memo", self.sha, 1, "The south pump was not inspected because the access hatch was broken.")]}])
        self.assertEqual(self.only_citation(report)["passage"]["status"], "not_found")

    def test_incomplete_unknown_and_out_of_range_citations(self):
        report = self.run_check(["v1"], [
            {"id": "I", "statement": "s", "citations": [{"doc_id": "memo", "page": 1, "quote": "x"}]},
            {"id": "U", "statement": "s", "citations": [citation("other", "0" * 64, 1, "x")]},
            {"id": "R", "statement": "s", "citations": [citation("memo", self.sha, 9, "x")]},
            {"id": "Z", "statement": "s", "citations": []}])
        statuses = [a["citations"][0]["existence"]["status"] if a["citations"] else None for a in report["assertions"]]
        self.assertEqual(statuses, ["incomplete_citation", "unknown_source", "page_out_of_range", None])
        self.assertIn("no citations", report["assertions"][3]["open_issues"])

    def test_report_and_passage_command_are_inspectable(self):
        quote = "The north pump was inspected at 09:40"
        report = self.run_check(["v1"], [{"id": "A8", "statement": "s", "citations": [citation("memo", self.sha, 1, quote)]}])
        p = self.only_citation(report)["passage"]
        md = (self.tmp / "check" / "report.md").read_text(encoding="utf-8")
        self.assertIn(f"[[{quote}]]", md)
        self.assertIn("| Factual support | unreviewed |", md)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ei.main(["passage", "--extraction", str(self.tmp / "v1"), "--page", "1",
                            "--start", str(p["char_start"]), "--end", str(p["char_end"])])
        self.assertEqual(code, 0)
        self.assertIn(f"[[{quote}]]", buf.getvalue())

    def test_tampered_page_text_is_detected(self):
        page = self.tmp / "v1" / "pages" / "page-0001.txt"
        page.write_text(page.read_text(encoding="utf-8").replace("not inspected", "inspected"), encoding="utf-8")
        with self.assertRaises(ei.IngestError):
            ei.load_extraction(self.tmp / "v1")


class Corrections(Base):
    RAW = "Technician note\nPressure gauge G-3 read 4Z psi after restart.\n"

    def setUp(self):
        super().setUp()
        self.rec = self.ingest(MIXED, "m", doc_id="mixed", ocr_runner=fake_ocr(self.RAW))
        self.sha = self.rec["source"]["sha256"]
        self.raw_file = self.tmp / "m" / "pages" / "page-0002.txt"
        self.raw_before = self.raw_file.read_bytes()

    def correction(self, original="4Z", replacement="42"):
        start = self.RAW.index("4Z")
        return {"schema": ei.CORRECTIONS_SCHEMA, "extraction_id": self.rec["extraction_id"], "corrections": [
            {"id": "C1", "page": 2, "start": start, "end": start + 2, "original": original,
             "replacement": replacement, "author": "Test Reviewer", "date": "2026-10-31",
             "reason": "OCR misread checked against page image"}]}

    def test_match_only_after_correction_is_labelled_and_raw_is_untouched(self):
        quote = "read 42 psi after restart"
        assertions = [{"id": "C", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote)]}]
        without = self.run_check(["m"], assertions, out="raw")
        self.assertEqual(self.only_citation(without)["passage"]["status"], "not_found")
        report = self.run_check(["m"], assertions, corrections=[self.correction()], out="corr")
        p = self.only_citation(report)["passage"]
        self.assertEqual((p["status"], p["view"], p["corrections_applied"]), ("exact", "corrected", ["C1"]))
        self.assertIn("4Z", p["passage"])
        self.assertEqual(p["corrected_passage"], quote)
        self.assertEqual(self.raw_file.read_bytes(), self.raw_before)

    def test_correction_must_quote_the_raw_text(self):
        with self.assertRaises(ei.IngestError):
            self.run_check(["m"], [], corrections=[self.correction(original="43")])


class ChangedSourceVersion(Base):
    def setUp(self):
        super().setUp()
        self.v1 = self.ingest(MEMO_V1, "v1", doc_id="memo")
        self.v2 = self.ingest(MEMO_V2, "v2", doc_id="memo")
        self.s1, self.s2 = self.v1["source"]["sha256"], self.v2["source"]["sha256"]

    def test_versions_differ_and_citations_to_old_version_are_flagged(self):
        self.assertNotEqual(self.s1, self.s2)
        changed = "The south pump was not inspected because the access hatch was locked."
        stable = "No leaks were observed at either pump."
        report = self.run_check(["v2"], [
            {"id": "X", "statement": "s", "citations": [citation("memo", self.s1, 1, changed, review("supported", self.s1, 1, changed))]},
            {"id": "Y", "statement": "s", "citations": [citation("memo", self.s1, 2, stable)]}])
        x, y = (a["citations"][0] for a in report["assertions"])
        self.assertEqual(x["existence"]["status"], "source_version_mismatch")
        self.assertEqual(x["existence"]["loaded_versions"], [self.s2])
        self.assertEqual(x["passage"]["reanchor_candidates"], [])
        self.assertTrue(x["support"]["stale"])
        self.assertEqual(y["passage"]["reanchor_candidates"], [{"source_sha256": self.s2, "page": 2, "status": "exact"}])
        self.assertFalse(report["assertions"][0]["support_established_by_human_review"])

    def test_review_of_old_version_is_stale_against_new_version(self):
        stable = "No leaks were observed at either pump."
        report = self.run_check(["v1", "v2"], [
            {"id": "Z", "statement": "s", "citations": [citation("memo", self.s2, 2, stable, review("supported", self.s1, 2, stable))]}])
        c = self.only_citation(report)
        self.assertEqual((c["existence"]["status"], c["passage"]["status"]), ("ok", "exact"))
        self.assertTrue(c["support"]["stale"])


class BaselineGap(unittest.TestCase):
    """Documents the gap this package closes (see references/gap-and-design.md)."""

    def test_concatenated_whole_document_text_silently_loses_scanned_pages(self):
        from pypdf import PdfReader
        text = "".join(page.extract_text() for page in PdfReader(str(MIXED)).pages)
        self.assertNotIn("Pressure gauge", text)  # page 2 vanished with no record of it
        self.assertIn("Valve V-12", text)


if __name__ == "__main__":
    unittest.main()
