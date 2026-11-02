"""Regression tests for scripts/evidence_ingest.py (0.3.1).

Run from the package folder (no bytecode, so no __pycache__ lands in the package):
    python3 -B -m unittest discover -s tests -v

Needs pypdf 6.x. Tests that run real OCR need tesseract (eng) and pdftoppm and are
skipped, with the reason printed, when either is missing. Set REQUIRE_OCR=1 to turn
those skips into failures (the CI OCR job does this).
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import time
import unittest
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))
import evidence_ingest as ei  # noqa: E402

FIX = PACKAGE / "evals" / "fixtures"
MEMO_V1, MEMO_V2, MIXED = FIX / "memo_v1.pdf", FIX / "memo_v2.pdf", FIX / "mixed_scan.pdf"
STAMP, GEO = FIX / "stamp_scan.pdf", FIX / "geometry.pdf"
GEO_EXPECTED = json.loads((FIX / "geometry_expected.json").read_text(encoding="utf-8"))
MISSING = [name for name in ("tesseract", "pdftoppm") if not shutil.which(name)]
HAVE_OCR = not MISSING
OCR_SKIP = "OCR prerequisites missing: " + ", ".join(MISSING)
if os.environ.get("REQUIRE_OCR") == "1" and not HAVE_OCR:
    raise RuntimeError(OCR_SKIP + " (REQUIRE_OCR=1)")
TOL_PT = 3.0  # OCR word boxes vs. the fixture's drawn glyph boxes, in points
NO_OCR = {"python": "x", "pypdf": "x", "tesseract": None, "pdftoppm": None, "ocr_language_available": False}


def sha(data) -> str:
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def fake_tsv(text: str, scale: int = 10) -> str:
    """TSV for `text`: one block, one line per text line, made-up boxes at a fixed scale."""
    rows = ["level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"]
    for ln, line in enumerate(text.splitlines(), start=1):
        x = 10
        for wn, word in enumerate(line.split(), start=1):
            rows.append(f"5\t1\t1\t1\t{ln}\t{wn}\t{x * scale // 10}\t{ln * 40 * scale // 10}\t"
                        f"{len(word) * 12 * scale // 10}\t{30 * scale // 10}\t90\t{word}")
            x += len(word) * 12 + 12
    return "\n".join(rows) + "\n"


def fake_ocr(text: str, scale: int = 10, size=(1700, 2200)):
    def runner(pdf_path, page_number, lang, dpi, geometry, limits):
        page_text, words, mean = ei.parse_tsv(fake_tsv(text, scale))
        return {"text": page_text, "words": words, "mean_confidence": mean, "dpi": dpi,
                "image_width_px": size[0], "image_height_px": size[1]}
    return runner


def citation(doc_id, source_sha, page, quote, review=None, occurrence=None):
    item = {"doc_id": doc_id, "source_sha256": source_sha, "page": page, "quote": quote}
    if review is not None:
        item["review"] = review
    if occurrence is not None:
        item["occurrence"] = occurrence
    return item


def review(support, statement, quote, source_sha, page, passage, reviewer="Test Reviewer", **extra):
    return {"support": support, "reviewer": reviewer, "date": "2026-10-31", "note": "synthetic",
            "bound_to": {"statement_sha256": sha(statement), "quote_sha256": sha(quote),
                         "source_sha256": source_sha, "page": page, "passage_sha256": sha(passage)}, **extra}


def bound_review(support, checked, reviewer="Test Reviewer", **extra):
    """A review bound to the complete review_binding a check reported, as a reviewer records it."""
    assert checked["review_binding"], "no located passage to bind to"
    return {"support": support, "reviewer": reviewer, "date": "2026-11-01", "note": "synthetic",
            "bound_to": dict(checked["review_binding"]), **extra}


def box_union(boxes):
    return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]


def max_diff(a, b):
    return max(abs(x - y) for x, y in zip(a, b))


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="ei-test-"))

    def tearDown(self):
        for root, _dirs, files in os.walk(self.tmp):
            for name in files:
                with contextlib.suppress(OSError):
                    os.chmod(Path(root) / name, 0o644)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def ingest(self, pdf, name, **kwargs):
        return ei.ingest(pdf, self.tmp / name, **kwargs)

    def run_check(self, extraction_names, assertions, corrections=None, out="check", current=None):
        path = self.tmp / f"{out}-assertions.json"
        path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": assertions}))
        corr_paths = []
        for index, payload in enumerate(corrections or []):
            cp = self.tmp / f"{out}-corrections-{index}.json"
            cp.write_text(json.dumps(payload))
            corr_paths.append(cp)
        return ei.check([self.tmp / n for n in extraction_names], path, corr_paths, self.tmp / out, current)

    @staticmethod
    def only_citation(report, assertion_index=0):
        return report["assertions"][assertion_index]["citations"][0]

    def leftovers(self):
        return [p.name for p in self.tmp.iterdir() if ".partial-" in p.name]


# --------------------------------------------------------------------------- ingest basics

class IngestNative(Base):
    def test_preserves_original_bytes_hashes_and_versions(self):
        rec = self.ingest(MEMO_V1, "v1", doc_id="memo")
        original = MEMO_V1.read_bytes()
        stored = self.tmp / "v1" / rec["source"]["stored_copy"]
        self.assertEqual(rec["schema"], ei.EXTRACTION_SCHEMA)
        self.assertEqual(rec["source"]["sha256"], sha(original))
        self.assertEqual(stored.read_bytes(), original)
        self.assertTrue(rec["source"]["stored_copy_verified"])
        self.assertFalse(stored.stat().st_mode & 0o222, "stored original must be read-only")
        self.assertEqual(rec["extractor"]["version"], ei.EXTRACTOR_VERSION)
        self.assertIn("pypdf", rec["extractor"]["tools"])
        cov = rec["coverage"]
        self.assertEqual((cov["page_count"], cov["extracted_native"], cov["complete"]), (3, [1, 2, 3], True))
        self.assertEqual(cov["images_not_covered"], [])
        for page in rec["pages"]:
            self.assertEqual(page["image_coverage"], "none")
            text = (self.tmp / "v1" / page["text_file"]).read_text(encoding="utf-8")
            self.assertEqual(sha(text), page["text_sha256"])
            for seg in page["segments"]:
                self.assertEqual(sha(text[seg["start"]:seg["end"]]), seg["sha256"])
        loaded = ei.load_extraction(self.tmp / "v1")
        self.assertTrue(loaded["_integrity"]["stored_copy_matches"])

    def test_extraction_and_geometry_ids_are_reproducible(self):
        first = self.ingest(MEMO_V1, "a", doc_id="memo")
        second = self.ingest(MEMO_V1, "b", doc_id="memo")
        self.assertEqual(first["extraction_id"], second["extraction_id"])
        self.assertEqual(first["geometry"]["geometry_id"], second["geometry"]["geometry_id"])
        third = self.ingest(MEMO_V1, "c", doc_id="other-label")
        self.assertNotEqual(first["extraction_id"], third["extraction_id"], "doc_id is part of v2 identity")

    def test_never_overwrites_a_record_or_writes_through_a_symlink(self):
        self.ingest(MEMO_V1, "v1")
        with self.assertRaises(ei.IngestError):
            self.ingest(MEMO_V1, "v1")
        target = self.tmp / "elsewhere"
        target.mkdir()
        (self.tmp / "link").symlink_to(target)
        with self.assertRaises(ei.IngestError):
            self.ingest(MEMO_V1, "link")
        self.assertEqual(list(target.iterdir()), [])
        self.assertEqual(self.leftovers(), [])

    def test_rejects_non_pdf_and_unreadable_pdf_without_leaving_partial_output(self):
        bogus = self.tmp / "not.pdf"
        bogus.write_text("hello")
        with self.assertRaises(ei.IngestError):
            ei.ingest(bogus, self.tmp / "x")
        broken = self.tmp / "broken.pdf"
        broken.write_bytes(b"%PDF-1.7\n" + b"\x00garbage" * 50)
        with self.assertRaises(ei.IngestError):
            ei.ingest(broken, self.tmp / "y")
        self.assertFalse((self.tmp / "y").exists())
        self.assertEqual(self.leftovers(), [])


# --------------------------------------------------------------------------- bounded processing

class BoundedProcessing(Base):
    def test_hanging_page_times_out_is_killed_and_later_pages_are_kept(self):
        started = time.monotonic()
        rec = self.ingest(MEMO_V1, "v1", limits={"page_timeout_s": 2}, _test_fault="2:hang")
        self.assertLess(time.monotonic() - started, 15)
        cov = rec["coverage"]
        self.assertEqual((cov["extracted"], cov["failed"]), ([1, 3], [2]))
        self.assertIn("timeout", rec["pages"][1]["reason"])
        self.assertFalse(cov["complete"])
        self.assertFalse(cov["all_requested_pages_processed"])

    def test_crashing_worker_is_recorded_and_restarted(self):
        rec = self.ingest(MEMO_V1, "v1", _test_fault="2:crash")
        self.assertEqual(rec["coverage"]["failed"], [2])
        self.assertIn("worker_exited", rec["pages"][1]["reason"])
        self.assertEqual(rec["coverage"]["extracted"], [1, 3])

    def test_raising_extractor_is_a_failed_page_not_a_silent_gap(self):
        rec = self.ingest(MEMO_V1, "v1", _test_fault="2:raise")
        self.assertEqual(rec["coverage"]["failed"], [2])
        self.assertIn("simulated extractor fault", rec["pages"][1]["reason"])
        report = self.run_check(["v1"], [{"id": "A", "statement": "s", "citations": [
            citation(rec["source"]["doc_id"], rec["source"]["sha256"], 2, "No leaks were observed at either pump.")]}])
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["status"], "page_failed")
        self.assertEqual(c["passage"]["status"], "not_checked")

    @unittest.skipUnless(sys.platform.startswith("linux"), "RLIMIT_AS is enforced on Linux; other platforms differ")
    def test_memory_limit_stops_a_runaway_page(self):
        rec = self.ingest(MEMO_V1, "v1", limits={"memory_mb": 400, "page_timeout_s": 30}, _test_fault="2:memory")
        self.assertEqual(rec["coverage"]["failed"], [2])
        self.assertTrue(any(k in rec["pages"][1]["reason"] for k in ("MemoryError", "worker_exited")),
                        rec["pages"][1]["reason"])
        self.assertIs(rec["extractor"]["limit_enforcement"]["worker_rlimits_applied"]["RLIMIT_AS"], True)

    def test_limits_and_their_enforcement_are_recorded(self):
        rec = self.ingest(MEMO_V1, "v1")
        enf = rec["extractor"]["limit_enforcement"]
        self.assertIs(enf["sandbox"], False)
        self.assertIs(enf["wall_clock_timeouts"], True)
        self.assertEqual(rec["extractor"]["limits"]["max_pages"], ei.DEFAULT_LIMITS["max_pages"])
        if os.name == "posix":
            self.assertIn("RLIMIT_AS", enf["worker_rlimits_applied"])

    def test_page_count_time_input_and_text_limits(self):
        rec = self.ingest(MEMO_V1, "pages", limits={"max_pages": 1})
        self.assertEqual(rec["coverage"]["not_extracted"], [2, 3])
        self.assertIn("page_limit", rec["pages"][1]["reason"])
        rec = self.ingest(MEMO_V1, "time", limits={"max_seconds": 0})
        self.assertEqual(rec["coverage"]["not_extracted"], [1, 2, 3])
        self.assertIn("time_budget_exhausted", rec["pages"][0]["reason"])
        rec = self.ingest(MEMO_V1, "chars", limits={"max_page_chars": 50})
        self.assertEqual(rec["coverage"]["failed"], [1, 2, 3])
        self.assertIn("page_text_limit", rec["pages"][0]["reason"])
        with self.assertRaises(ei.IngestError):
            self.ingest(MEMO_V1, "bytes", limits={"max_input_bytes": 100})
        with contextlib.redirect_stdout(io.StringIO()):
            code = ei.main(["ingest", str(MEMO_V1), "--out", str(self.tmp / "cli"), "--max-pages", "2"])
        self.assertEqual(code, ei.EXIT_PARTIAL)

    @unittest.skipUnless(os.name == "posix" and shutil.which("sh"), "POSIX shell needed")
    def test_tool_limits_are_applied_without_preexec_fn(self):
        out, _ = ei.run_bounded(["sh", "-c", "ulimit -v; ulimit -t"], 10, ei._rlimit_plan(512, 7, None))
        self.assertEqual(out.decode().split(), ["524288", "7"])
        with self.assertRaises(ei.ToolFailed) as ctx:
            ei.run_bounded(["sh", "-c", "exit 3"], 10, ei._rlimit_plan(512, 7, None))
        self.assertIn("sh exited 3", str(ctx.exception))

    def test_render_budget_lowers_dpi_or_refuses(self):
        letter = {"display_size_pt": [612, 792]}
        limits = dict(ei.DEFAULT_LIMITS, max_render_pixels=4_000_000)
        dpi, problem = ei.plan_render(letter, 300, limits)
        self.assertIsNone(problem)
        self.assertLess(dpi, 300)
        self.assertLessEqual((612 * dpi / 72) * (792 * dpi / 72), 4_000_000)
        huge = {"display_size_pt": [14400, 14400]}
        dpi, problem = ei.plan_render(huge, 300, limits)
        self.assertIsNone(dpi)
        self.assertIn("render_limit", problem)

    def test_bounded_tool_is_killed_on_timeout_with_its_children(self):
        # The grandchild inherits the captured stdout and stderr. If it survived the kill, communicate()
        # would wait for EOF until its own 10-second cleanup timeout, so elapsed time is the observable
        # contract. (0.2.0 also read /proc/<pid>/status, which inspects the wrong process when the test runs
        # in a PID namespace with a host-mounted /proc; that lookup was removed.)
        code = ("import subprocess, sys, time; "
                "subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); time.sleep(60)")
        started = time.monotonic()
        with self.assertRaises(ei.ToolTimeout):
            ei.run_bounded([sys.executable, "-c", code], 2, [])
        self.assertLess(time.monotonic() - started, 8)

    @unittest.skipUnless(os.name == "posix", "process-group cleanup after leader exit is POSIX-only")
    def test_child_holding_pipes_after_its_leader_exited_is_killed(self):
        # The leader starts a child that keeps the captured pipes open, then exits at once. 0.2.0 returned
        # from _kill_tree because the leader had exited, so the run took the full 10-second cleanup wait.
        code = ("import subprocess, sys; "
                "subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])")
        started = time.monotonic()
        with self.assertRaises(ei.ToolTimeout):
            ei.run_bounded([sys.executable, "-c", code], 1, [])
        self.assertLess(time.monotonic() - started, 8)


# --------------------------------------------------------------------------- coverage

class Coverage(Base):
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
        rec = self.ingest(MIXED, "m", versions=dict(NO_OCR))
        self.assertEqual(rec["pages"][1]["status"], "not_extracted")
        self.assertEqual(rec["pages"][1]["reason"], "tesseract_not_found")
        self.assertEqual(rec["extractor"]["ocr_unavailable_reason"], "tesseract_not_found")

    def test_native_text_page_with_images_is_not_silently_complete(self):
        # The stamp page has more than MIN_NATIVE_CHARS of native text over a scanned body.
        rec = self.ingest(STAMP, "s", mixed_ocr="off")
        cov = rec["coverage"]
        self.assertEqual(cov["extracted_native"], [1])
        self.assertEqual(cov["images_not_covered"], [1])
        self.assertTrue(cov["all_requested_pages_processed"])
        self.assertFalse(cov["complete"])
        self.assertTrue(any("not covered" in w for w in rec["pages"][0]["warnings"]))
        rec = self.ingest(STAMP, "s2", versions=dict(NO_OCR))
        self.assertEqual(rec["coverage"]["images_not_covered"], [1])
        self.assertIn("tesseract_not_found", rec["pages"][0]["warnings"][0])
        with contextlib.redirect_stdout(io.StringIO()):
            code = ei.main(["ingest", str(STAMP), "--out", str(self.tmp / "cli"), "--mixed-ocr", "off"])
        self.assertEqual(code, ei.EXIT_PARTIAL)

    def test_unknown_image_count_is_not_complete(self):
        original = ei.NativeWorker.page

        def page(worker, number, _original=original):
            reply = _original(worker, number)
            if isinstance(reply, dict) and "text" in reply:
                reply = dict(reply, images=None)
            return reply

        ei.NativeWorker.page = page
        try:
            out = self.tmp / "cli"
            with contextlib.redirect_stdout(io.StringIO()):
                code = ei.main(["ingest", str(MEMO_V1), "--out", str(out), "--doc-id", "memo"])
            record = json.loads((out / "extraction.json").read_text(encoding="utf-8"))
        finally:
            ei.NativeWorker.page = original
        self.assertEqual(code, ei.EXIT_PARTIAL)
        self.assertEqual(record["coverage"]["images_unassessed"], [1, 2, 3])
        self.assertFalse(record["coverage"]["complete"])
        self.assertTrue(any("image count could not be read" in w for w in record["pages"][0]["warnings"]))
        self.assertEqual([p["image_coverage"] for p in record["pages"]], ["unknown", "unknown", "unknown"])

    def test_supplement_failure_is_recorded_not_swallowed(self):
        def broken(*_args):
            raise ei.ToolFailed("tesseract exited 1: simulated")
        rec = self.ingest(STAMP, "s", ocr_runner=broken, versions=self._fake_ocr_versions())
        page = rec["pages"][0]
        self.assertEqual(page["image_coverage"], "ocr_failed")
        self.assertEqual(rec["coverage"]["images_not_covered"], [1])
        self.assertIn("simulated", page["warnings"][0])

    def test_primary_ocr_dependency_error_is_a_failed_page(self):
        def broken(*_args):
            raise ei.ToolTimeout("pdftoppm exceeded 1s and was killed")
        rec = self.ingest(MIXED, "m", ocr_runner=broken, versions=self._fake_ocr_versions())
        self.assertEqual(rec["coverage"]["failed"], [2, 3])
        self.assertIn("ocr_timeout", rec["pages"][1]["reason"])

    @staticmethod
    def _fake_ocr_versions():
        return dict(NO_OCR, tesseract="tesseract 0 (fake)", pdftoppm="pdftoppm 0 (fake)", ocr_language_available=True)


# --------------------------------------------------------------------------- citations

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
        self.assertEqual(report["schema"], ei.CHECK_SCHEMA)
        self.assertEqual((c["existence"]["status"], c["passage"]["status"]), ("ok", "exact"))
        self.assertEqual(c["passage"]["passage"], quote)
        self.assertTrue(c["passage"]["segment_ids"])
        self.assertEqual(c["support"]["status"], "unreviewed")
        self.assertFalse(a["support_recorded"])
        self.assertFalse(a["support_authenticated"])
        self.assertFalse(a["upstream_confidence_used"])
        self.assertIn("citation 1: support unreviewed", a["open_issues"])

    def test_current_bound_review_is_recorded_but_not_authenticated(self):
        statement = "The lock is due for replacement by 30 April 2025."
        quote = "Replace the south hatch lock by 30 April 2025."
        probe = self.only_citation(self.run_check(["v1"], [{"id": "A3", "statement": statement, "citations": [
            citation("memo", self.sha, 2, quote)]}], out="probe"))
        report = self.run_check(["v1"], [{"id": "A3", "statement": statement, "citations": [
            citation("memo", self.sha, 2, quote, bound_review("supported", probe, verified_against_image=True))]}])
        a = report["assertions"][0]
        sup = a["citations"][0]["support"]
        self.assertTrue(a["support_recorded"])
        self.assertEqual(a["open_issues"], [])
        self.assertEqual((sup["source"], sup["authenticated"], sup["reviewer_label"]),
                         ("recorded_review", False, "Test Reviewer"))
        self.assertEqual(sup["review_fields"], {"verified_against_image": True})
        self.assertIn("unauthenticated", report["trust_boundary"])

    def test_edited_claim_or_quote_makes_the_review_stale(self):
        statement = "The lock is due for replacement by 30 April 2025."
        quote = "Replace the south hatch lock by 30 April 2025."
        old = review("supported", statement, quote, self.sha, 2, quote)
        report = self.run_check(["v1"], [
            {"id": "S", "statement": "The lock was replaced on 30 April 2025.",
             "citations": [citation("memo", self.sha, 2, quote, old)]},
            {"id": "Q", "statement": statement,
             "citations": [citation("memo", self.sha, 2, "Replace the south hatch lock", old)]}])
        s, q = (a["citations"][0]["support"] for a in report["assertions"])
        self.assertTrue(s["stale"])
        self.assertIn("statement_sha256 differs from what was reviewed", s["stale_reasons"])
        self.assertTrue(q["stale"])
        self.assertIn("quote_sha256 differs from what was reviewed", q["stale_reasons"])
        self.assertFalse(any(a["support_recorded"] for a in report["assertions"]))

    def test_v01_style_binding_without_claim_hash_is_stale(self):
        quote = "Replace the south hatch lock by 30 April 2025."
        legacy = {"support": "supported", "reviewer": "R", "bound_to": {
            "source_sha256": self.sha, "page": 2, "passage_sha256": sha(quote)}}
        c = self.only_citation(self.run_check(["v1"], [{"id": "L", "statement": "s", "citations": [
            citation("memo", self.sha, 2, quote, legacy)]}]))
        self.assertTrue(c["support"]["stale"])
        self.assertTrue(any("statement_sha256" in r and "re-review" in r for r in c["support"]["stale_reasons"]))

    def test_unrelated_citation_with_exact_quote_stays_separate_from_support(self):
        statement = "A leak was found at the north pump."
        quote = "No leaks were observed at either pump."
        probe = self.only_citation(self.run_check(["v1"], [{"id": "A2", "statement": statement, "citations": [
            citation("memo", self.sha, 2, quote)]}], out="probe"))
        report = self.run_check(["v1"], [{"id": "A2", "statement": statement, "citations": [
            citation("memo", self.sha, 2, quote, bound_review("contradicted", probe))]}])
        a = report["assertions"][0]
        c = a["citations"][0]
        self.assertEqual(c["passage"]["status"], "exact")
        self.assertEqual(c["support"]["status"], "contradicted")
        self.assertFalse(c["support"]["stale"])
        self.assertFalse(a["support_recorded"])
        self.assertIn("citation 1: support contradicted", a["open_issues"])

    def test_review_without_binding_or_reviewer_is_stale(self):
        quote = "Replace the south hatch lock by 30 April 2025."
        unbound = {"support": "supported", "reviewer": "R"}
        anonymous = review("supported", "s", quote, self.sha, 2, quote, reviewer=None)
        report = self.run_check(["v1"], [
            {"id": "U", "statement": "s", "citations": [citation("memo", self.sha, 2, quote, unbound)]},
            {"id": "N", "statement": "s", "citations": [citation("memo", self.sha, 2, quote, anonymous)]}])
        for a in report["assertions"]:
            self.assertTrue(a["citations"][0]["support"]["stale"])
            self.assertFalse(a["support_recorded"])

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

    def test_ligature_and_line_wrap_hyphen_match_as_normalized_not_exact(self):
        quote = "filter housing showed minor corrosion that needs routine maintenance"
        p = self.only_citation(self.run_check(["v1"], [{"id": "A6", "statement": "s", "citations": [
            citation("memo", self.sha, 1, quote)]}]))["passage"]
        self.assertEqual(p["status"], "normalized_dehyphenated")
        self.assertIn("ﬁlter", p["passage"])
        self.assertIn("mainte-\nnance", p["passage"])

    def test_near_miss_is_not_matched(self):
        report = self.run_check(["v1"], [{"id": "A7", "statement": "s", "citations": [
            citation("memo", self.sha, 1, "The south pump was not inspected because the access hatch was broken.")]}])
        self.assertEqual(self.only_citation(report)["passage"]["status"], "not_found")

    def test_repeated_quote_is_ambiguous_until_an_occurrence_is_named(self):
        # "pump" occurs twice on page 1 ("north pump", "south pump").
        report = self.run_check(["v1"], [
            {"id": "R", "statement": "s", "citations": [citation("memo", self.sha, 1, "pump")]},
            {"id": "O", "statement": "s", "citations": [citation("memo", self.sha, 1, "pump", occurrence=2)]},
            {"id": "X", "statement": "s", "citations": [citation("memo", self.sha, 1, "pump", occurrence=9)]}])
        r, o, x = (a["citations"][0]["passage"] for a in report["assertions"])
        self.assertEqual(r["status"], "ambiguous")
        self.assertEqual(r["occurrences"], 2)
        self.assertNotIn("char_start", r)
        self.assertEqual(o["status"], "exact")
        self.assertEqual(o["char_start"], r["candidate_starts"][1])
        self.assertIn("short quote", o["warning"])
        self.assertEqual(x["status"], "occurrence_out_of_range")

    def test_incomplete_unknown_and_out_of_range_citations(self):
        report = self.run_check(["v1"], [
            {"id": "I", "statement": "s", "citations": [{"doc_id": "memo", "page": 1, "quote": "x"}]},
            {"id": "U", "statement": "s", "citations": [citation("other", "0" * 64, 1, "x")]},
            {"id": "R", "statement": "s", "citations": [citation("memo", self.sha, 9, "x")]},
            {"id": "Z", "statement": "s", "citations": []}])
        statuses = [a["citations"][0]["existence"]["status"] if a["citations"] else None for a in report["assertions"]]
        self.assertEqual(statuses, ["incomplete_citation", "unknown_source", "page_out_of_range", None])
        self.assertIn("no citations", report["assertions"][3]["open_issues"])

    def test_doc_id_that_does_not_match_the_source_hash_is_blocked(self):
        quote = "No leaks were observed at either pump."
        report = self.run_check(["v1"], [{"id": "M", "statement": "s", "citations": [
            citation("unrelated-document", self.sha, 2, quote)]}])
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["status"], "doc_id_mismatch")
        self.assertEqual(c["existence"]["source_doc_id"], "memo")
        self.assertEqual(c["passage"]["status"], "not_checked")
        self.assertIsNone(c["review_binding"])
        self.assertEqual(c["cited"]["doc_id"], "unrelated-document", "the label is reported, never substituted")
        self.assertIn("citation 1: doc_id_mismatch", report["assertions"][0]["open_issues"])

    def test_missing_blank_or_unhashable_doc_id_and_boolean_page_are_incomplete(self):
        quote = "No leaks were observed at either pump."
        report = self.run_check(["v1"], [
            {"id": "N", "statement": "s", "citations": [{"source_sha256": self.sha, "page": 2, "quote": quote}]},
            {"id": "B", "statement": "s", "citations": [citation("  ", self.sha, 2, quote)]},
            {"id": "L", "statement": "s", "citations": [citation(["memo"], self.sha, 2, quote)]},
            {"id": "P", "statement": "s", "citations": [citation("memo", self.sha, True, quote)]},
            {"id": "H", "statement": "s", "citations": [citation("memo", ["x"], 2, quote)]}])
        for a in report["assertions"]:
            self.assertEqual(a["citations"][0]["existence"]["status"], "incomplete_citation", a["id"])

    def test_boolean_occurrence_does_not_select_an_occurrence(self):
        c = self.only_citation(self.run_check(["v1"], [{"id": "O", "statement": "s", "citations": [
            citation("memo", self.sha, 1, "pump", occurrence=True)]}]))
        self.assertEqual(c["passage"]["status"], "occurrence_out_of_range")

    def test_malformed_assertion_records_are_refused_with_a_domain_error(self):
        for assertions in ([{"id": "A", "statement": "s", "citations": ["memo p. 2"]}],
                           ["not an object"],
                           [{"id": ["A"], "statement": "s", "citations": []}],
                           [{"id": True, "statement": "s", "citations": []}]):
            with self.assertRaises(ei.IngestError):
                self.run_check(["v1"], assertions, out=f"bad-{len(list(self.tmp.iterdir()))}")

    def test_duplicate_assertion_ids_and_duplicate_sources_are_rejected(self):
        with self.assertRaises(ei.IngestError):
            self.run_check(["v1"], [{"id": "D", "statement": "s", "citations": []},
                                    {"id": "D", "statement": "t", "citations": []}])
        self.ingest(MEMO_V1, "v1b", doc_id="memo")
        with self.assertRaises(ei.IngestError):
            self.run_check(["v1", "v1b"], [{"id": "A", "statement": "s", "citations": []}], out="dup")

    def test_report_and_passage_command_are_inspectable(self):
        quote = "The north pump was inspected at 09:40"
        report = self.run_check(["v1"], [{"id": "A8", "statement": "s", "citations": [citation("memo", self.sha, 1, quote)]}])
        p = self.only_citation(report)["passage"]
        md = (self.tmp / "check" / "report.md").read_text(encoding="utf-8")
        self.assertIn(f"[[{quote}]]", md)
        self.assertIn("| Recorded support | unreviewed |", md)
        self.assertIn("| Visual anchor | unavailable (native_text_geometry_not_implemented) |", md)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ei.main(["passage", "--extraction", str(self.tmp / "v1"), "--page", "1",
                            "--start", str(p["char_start"]), "--end", str(p["char_end"])])
        self.assertEqual(code, 0)
        self.assertIn(f"[[{quote}]]", buf.getvalue())

    def test_check_never_overwrites_outputs(self):
        args = [{"id": "A", "statement": "s", "citations": []}]
        self.run_check(["v1"], args)
        before = (self.tmp / "check" / "check.json").read_bytes()
        with self.assertRaises(ei.IngestError):
            self.run_check(["v1"], args)
        self.assertEqual((self.tmp / "check" / "check.json").read_bytes(), before)
        (self.tmp / "other").mkdir()
        (self.tmp / "other" / "report.md").write_text("keep me")
        with self.assertRaises(ei.IngestError):
            self.run_check(["v1"], args, out="other")
        self.assertFalse((self.tmp / "other" / "check.json").exists())
        self.assertEqual((self.tmp / "other" / "report.md").read_text(), "keep me")

    def test_tampered_page_text_record_or_stored_copy_is_detected(self):
        page = self.tmp / "v1" / "pages" / "page-0001.txt"
        record_path = self.tmp / "v1" / "extraction.json"
        original_page, original_record = page.read_text(encoding="utf-8"), record_path.read_text(encoding="utf-8")
        page.write_text(original_page.replace("not inspected", "inspected"), encoding="utf-8")
        with self.assertRaises(ei.IngestError):
            ei.load_extraction(self.tmp / "v1")
        page.write_text(original_page, encoding="utf-8")
        record = json.loads(original_record)
        record["pages"][0]["status"] = "failed"
        record_path.write_text(json.dumps(record), encoding="utf-8")
        with self.assertRaises(ei.IngestError):
            ei.load_extraction(self.tmp / "v1")
        record = json.loads(original_record)
        record["coverage"]["complete"] = False
        record_path.write_text(json.dumps(record), encoding="utf-8")
        with self.assertRaises(ei.IngestError):
            ei.load_extraction(self.tmp / "v1")
        record_path.write_text(original_record, encoding="utf-8")
        stored = self.tmp / "v1" / self.rec["source"]["stored_copy"]
        os.chmod(stored, 0o644)
        stored.write_bytes(b"%PDF-1.7 replaced")
        loaded = ei.load_extraction(self.tmp / "v1")
        self.assertFalse(loaded["_integrity"]["stored_copy_matches"])
        report = self.run_check(["v1"], [{"id": "A", "statement": "s", "citations": []}])
        self.assertFalse(report["inputs"]["extractions"][0]["stored_copy_matches"])

    def test_document_text_cannot_break_the_report_fence(self):
        self.assertEqual(ei._fence("a ```` b"), "`````")
        self.assertEqual(ei._fence("plain"), "```")


class Normalization(unittest.TestCase):
    def test_meaningful_characters_are_not_equated(self):
        self.assertEqual(ei.locate("The client\u2019s file", "the client's file")[0], "normalized")
        self.assertEqual(ei.locate("The client\u2019s file", "the clients file")[0], "not_found")
        self.assertEqual(ei.locate("Dose 10\u2075 units", "Dose 105 units")[0], "not_found")
        self.assertEqual(ei.locate("Smith &amp; Jones", "Smith & Jones")[0], "not_found")
        self.assertEqual(ei.locate("Path C:\\new", "Path C:\new")[0], "not_found")

    def test_quote_marks_fold_and_outer_quotes_strip(self):
        self.assertEqual(ei.locate('He said \u201cstop\u201d now', 'said "stop" now')[0], "normalized")
        self.assertEqual(ei.locate("x said stop now", '"said stop"')[0], "normalized")
        self.assertEqual(ei.locate('He said "stop" now', "He said stop now")[0], "not_found")

    def test_dashes_ligatures_and_invisible_characters(self):
        self.assertEqual(ei.locate("pages 1\u20133", "pages 1-3")[0], "normalized")
        self.assertEqual(ei.locate("the \ufb01nal", "the final")[0], "normalized")
        self.assertEqual(ei.locate("in\u00advoice", "invoice")[0], "normalized")
        method, spans = ei.locate("well-\nknown", "well-known")
        self.assertEqual(method, "normalized")
        self.assertEqual(ei.locate("mainte-\nnance", "maintenance")[0], "normalized_dehyphenated")


# --------------------------------------------------------------------------- corrections

class Corrections(Base):
    RAW = "Technician note\nPressure gauge G-3 read 4Z psi after restart.\n"

    def setUp(self):
        super().setUp()
        versions = dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True)
        self.rec = self.ingest(MIXED, "m", doc_id="mixed", ocr_runner=fake_ocr(self.RAW), versions=versions)
        self.sha = self.rec["source"]["sha256"]
        self.raw_file = self.tmp / "m" / "pages" / "page-0002.txt"
        self.raw_text = self.raw_file.read_text(encoding="utf-8")
        self.raw_before = self.raw_file.read_bytes()

    def correction(self, original="4Z", replacement="42"):
        start = self.raw_text.index("4Z")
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
        self.assertNotEqual(p["passage_binding_sha256"], p["passage_sha256"])
        self.assertEqual(self.raw_file.read_bytes(), self.raw_before)

    def test_review_of_corrected_passage_goes_stale_when_correction_changes(self):
        quote = "read 42 psi after restart"
        first = self.run_check(["m"], [{"id": "C", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote)]}],
                               corrections=[self.correction()], out="first")
        rv = bound_review("supported", self.only_citation(first))
        ok = self.run_check(["m"], [{"id": "C", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote, rv)]}],
                            corrections=[self.correction()], out="ok")
        self.assertFalse(self.only_citation(ok)["support"]["stale"])
        changed = self.correction()
        changed["corrections"][0]["reason"] = "different justification"
        stale = self.run_check(["m"], [{"id": "C", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote, rv)]}],
                               corrections=[changed], out="stale")
        self.assertTrue(self.only_citation(stale)["support"]["stale"])

    def test_correction_must_quote_the_raw_text(self):
        with self.assertRaises(ei.IngestError):
            self.run_check(["m"], [], corrections=[self.correction(original="43")])


# --------------------------------------------------------------------------- transcriptions

class Transcriptions(Base):
    OCR = "Technician note\nPressure gauge G-3 read 4Z psi after restart.\n"

    def setUp(self):
        super().setUp()
        versions = dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True)
        self.rec = self.ingest(MIXED, "m", doc_id="mixed", ocr_runner=fake_ocr(self.OCR), versions=versions)
        self.sha = self.rec["source"]["sha256"]

    def transcription(self, pages, name="T", reader="Visual Reader", kind="model", extraction_id=None):
        path = self.tmp / f"{name}.json"
        path.write_text(json.dumps({"schema": ei.TRANSCRIPTIONS_SCHEMA,
                                    "extraction_id": extraction_id or self.rec["extraction_id"],
                                    "reader": {"kind": kind, "name": reader},
                                    "render": {"tool": "pdftoppm", "dpi": 150}, "pages": pages}))
        return path

    def check_with(self, assertions, transcriptions, out="t"):
        path = self.tmp / f"{out}-a.json"
        path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": assertions}))
        return ei.check([self.tmp / "m"], path, [], self.tmp / out, None, transcriptions)

    def test_quote_found_only_in_a_transcription_is_labelled_and_left_open(self):
        tr = self.transcription([{"page": 2, "text": "Pressure gauge G-3 read 42 psi after restart.",
                                  "uncertain": [{"text": "42", "note": "smudged"}]}])
        quote = "Pressure gauge G-3 read 42 psi after restart."
        report = self.check_with([{"id": "A", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote)]}], [tr])
        c = self.only_citation(report)
        self.assertEqual((c["passage"]["status"], c["passage"]["text_layer"]), ("exact", "transcription"))
        self.assertEqual(c["passage"]["reader"]["name"], "Visual Reader")
        self.assertIn("page image", c["passage"]["warning"])
        self.assertEqual((c["visual"]["status"], c["visual"]["reason"]), ("unavailable", "transcription_has_no_geometry"))
        self.assertTrue(any("only in a transcription" in i for i in report["assertions"][0]["open_issues"]))
        raw = (self.tmp / "m" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        self.assertIn("4Z", raw)

    def test_extracted_text_is_preferred_over_a_transcription(self):
        tr = self.transcription([{"page": 2, "text": "Technician note. Pressure gauge G-3 read 4Z psi after restart."}])
        report = self.check_with([{"id": "A", "statement": "s", "citations": [
            citation("mixed", self.sha, 2, "read 4Z psi after restart")]}], [tr])
        self.assertEqual(self.only_citation(report)["passage"]["text_layer"], "ocr")

    def test_disagreements_list_names_and_numbers_from_each_reading(self):
        tr = self.transcription([
            {"page": 2, "text": "Technician note\nPressure gauge G-3 read 42 psi after restart."},
            {"page": 1, "text": "SYNTHETIC TEST RECORD - FICTIONAL\nValve V-13 was closed at 14:05 for maintenance."}])
        report = self.check_with([{"id": "A", "statement": "s", "citations": []}], [tr])
        rows = {r["page"]: r for r in report["inputs"] and report["layer_comparison"]}
        self.assertIn("42", rows[2]["only_in_transcription"])
        self.assertIn("4z", rows[2]["only_in_machine_text"])
        self.assertIn("ocr", rows[2]["machine_layer"])
        self.assertIn("13", rows[1]["only_in_transcription"])
        self.assertIn("12", rows[1]["only_in_machine_text"])
        self.assertEqual(rows[1]["machine_layer"], "native")
        self.assertIn("reading error", rows[1]["note"])
        md = (self.tmp / "t" / "report.md").read_text(encoding="utf-8")
        self.assertIn("Transcription versus extracted text", md)

    def test_reader_fields_cannot_claim_authentication(self):
        path = self.tmp / "claims.json"
        path.write_text(json.dumps({"schema": ei.TRANSCRIPTIONS_SCHEMA, "extraction_id": self.rec["extraction_id"],
                                    "reader": {"kind": "human", "name": "Senior Partner", "authenticated": True,
                                               "verified": True, "identity_authenticated": True},
                                    "pages": [{"page": 2, "text": "Pressure gauge G-3 read 42 psi after restart."}]}))
        quote = "read 42 psi after restart"
        report = self.check_with([{"id": "A", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote)]}], [path])
        reader = self.only_citation(report)["passage"]["reader"]
        self.assertEqual(reader, {"name": "Senior Partner", "kind": "human", "date": None, "identity_authenticated": False})
        self.assertEqual(report["inputs"]["transcriptions"][0]["reader"]["identity_authenticated"], False)
        self.assertFalse(report["layer_comparison"][0]["reader_identity_authenticated"])
        self.assertTrue(any("only in a transcription" in i for i in report["assertions"][0]["open_issues"]))
        self.assertEqual(self.only_citation(report)["support"]["status"], "unreviewed")
        self.assertNotIn('"verified": true', json.dumps(report))

    def test_transcription_of_one_version_is_not_used_for_another(self):
        versions = dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True)
        other = self.ingest(MEMO_V1, "memo", doc_id="memo", ocr_runner=fake_ocr(self.OCR), versions=versions)
        tr = self.transcription([{"page": 2, "text": "Margin note: valve replaced."}])
        path = self.tmp / "va.json"
        path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [
            {"id": "A", "statement": "s", "citations": [citation("memo", other["source"]["sha256"], 2, "valve replaced")]}]}))
        report = ei.check([self.tmp / "m", self.tmp / "memo"], path, [], self.tmp / "vo", None, [tr])
        self.assertEqual(self.only_citation(report)["passage"]["status"], "not_found")

    def test_transcription_can_cover_a_page_with_no_extracted_text(self):
        shutil.rmtree(self.tmp / "m")
        self.rec = self.ingest(MIXED, "m", doc_id="mixed", pages="1-2", ocr_runner=fake_ocr(self.OCR),
                               versions=dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True))
        self.assertEqual(self.rec["pages"][2]["status"], "not_extracted")
        tr = self.transcription([{"page": 3, "text": "Pencil note: recheck valve on Friday."}])
        report = self.check_with([{"id": "A", "statement": "s", "citations": [
            citation("mixed", self.sha, 3, "recheck valve on Friday")]}], [tr])
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["status"], "ok")
        self.assertEqual(c["existence"]["text_source"], "transcription_only")
        self.assertEqual(c["passage"]["text_layer"], "transcription")

    def test_review_of_a_transcription_passage_goes_stale_when_the_reader_changes(self):
        quote = "read 42 psi after restart"
        tr = self.transcription([{"page": 2, "text": "Pressure gauge G-3 read 42 psi after restart."}])
        first = self.check_with([{"id": "A", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote)]}], [tr], out="t1")
        rv = bound_review("supported", self.only_citation(first))
        same = self.check_with([{"id": "A", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote, rv)]}], [tr], out="t2")
        self.assertFalse(self.only_citation(same)["support"]["stale"])
        other = self.transcription([{"page": 2, "text": "Pressure gauge G-3 read 42 psi after restart."}], name="T2", reader="Someone Else")
        changed = self.check_with([{"id": "A", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote, rv)]}], [other], out="t3")
        self.assertTrue(self.only_citation(changed)["support"]["stale"])

    def test_review_of_a_transcription_passage_is_bound_to_the_transcription_file(self):
        quote = "read 42 psi after restart"
        page2 = {"page": 2, "text": "Pressure gauge G-3 read 42 psi after restart."}
        tr = self.transcription([page2])
        cite = [{"id": "A", "statement": "s", "citations": [citation("mixed", self.sha, 2, quote)]}]
        first = self.only_citation(self.check_with(cite, [tr], out="f1"))
        self.assertEqual(first["review_location"]["transcription_file_sha256"], first["passage"]["transcription_file_sha256"])
        rv = bound_review("supported", first)
        # Same reader and the same page-2 text, but the file now also reads page 1 differently.
        other = self.transcription([page2, {"page": 1, "text": "Unrelated reading."}], name="T3")
        c = self.only_citation(self.check_with([{"id": "A", "statement": "s", "citations": [
            citation("mixed", self.sha, 2, quote, rv)]}], [other], out="f2"))
        self.assertEqual(c["passage"]["passage_binding_sha256"], first["passage"]["passage_binding_sha256"])
        self.assertEqual(c["support"]["stale_reasons"], ["location_sha256 differs from what was reviewed"])

    def test_invalid_transcription_files_are_refused(self):
        for kwargs, pages in (({"extraction_id": "0" * 64}, [{"page": 1, "text": "x"}]),
                              ({"kind": "oracle"}, [{"page": 1, "text": "x"}]),
                              ({}, [{"page": 9, "text": "x"}]),
                              ({}, [{"page": 1, "text": "x"}, {"page": 1, "text": "y"}])):
            tr = self.transcription(pages, name=f"bad{len(list(self.tmp.iterdir()))}", **kwargs)
            with self.assertRaises(ei.IngestError):
                self.check_with([], [tr], out=f"bad{len(list(self.tmp.iterdir()))}")


class ReadingComparison(unittest.TestCase):
    """Deterministic cases for compare_readings: what it catches and what it does not."""

    def cmp(self, machine, transcription):
        return ei.compare_readings(machine, transcription)

    def test_negation_dropped_or_added_is_listed(self):
        r = self.cmp("Talia Ibarra did not authorize the shutdown.", "Talia Ibarra did authorize the shutdown.")
        self.assertEqual(r["only_in_machine_text"], ["not"])
        self.assertEqual(r["differences"]["only_in_machine_text"][0]["kind"], "negation")
        r = self.cmp("He didn't sign.", "He did sign.")
        self.assertIn("didn't", r["only_in_machine_text"])

    def test_swapped_dates_with_the_same_words_are_out_of_order(self):
        r = self.cmp("Opened 3 March 2025. Closed 5 April 2025.", "Opened 5 April 2025. Closed 3 March 2025.")
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"]), ([], []))
        self.assertTrue(r["critical_order"]["out_of_order"])

    def test_reordered_digits_and_reordered_values(self):
        r = self.cmp("Discharged 3,201 gallons.", "Discharged 3,210 gallons.")
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"]), (["3,210"], ["3,201"]))
        r = self.cmp("PSI 55 then 37", "PSI 37 then 55")
        self.assertEqual(r["only_in_transcription"], [])
        self.assertTrue(r["critical_order"]["out_of_order"])

    def test_repeated_and_omitted_tokens_are_counted(self):
        r = self.cmp("The hatch was found open. The hatch was found open.", "The hatch was found open.")
        self.assertEqual(sorted(r["only_in_machine_text"]), ["found", "hatch", "open", "the", "was"])
        r = self.cmp("Operator Log - Page 4 of 4", "Operator Log - Page A of 4")
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"]), (["a"], ["4"]))

    def test_ordinary_word_substitution_is_listed(self):
        r = self.cmp("Hatch lock failed", "Hatch lock passed")
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"]), (["passed"], ["failed"]))

    def test_layout_reflow_changes_order_but_not_word_counts(self):
        native = "Valve V-485 was closed at       The crew left the\n16:55 on 26 September 2025       site before noon."
        reading = "Valve V-485 was closed at 16:55 on 26 September 2025. The crew left the site before noon."
        r = self.cmp(native, reading)
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"]), ([], []))
        self.assertTrue(r["critical_order"]["out_of_order"])
        self.assertEqual(self.cmp("A | B | 55", "A B 55")["only_in_transcription"], [])

    def test_identical_readings_still_say_absence_is_not_verification(self):
        r = self.cmp("Same text 42.", "Same text 42.")
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"], r["critical_order"]["out_of_order"]),
                         ([], [], []))
        self.assertIs(r["absence_is_not_verification"], True)

    def test_known_blind_spot_lowercase_words_trading_places(self):
        # Two rows trade their lowercase results: same words, same counts, no critical word moves.
        r = self.cmp("pump passed\nvalve failed", "pump failed\nvalve passed")
        self.assertEqual((r["only_in_transcription"], r["only_in_machine_text"], r["critical_order"]["out_of_order"]),
                         ([], [], []))


# --------------------------------------------------------------------------- versions

class ReviewLocation(Base):
    """R1: a review is bound to the exact extraction, text layer, view, and character range it reviewed."""
    TEXT = ("Witness A stated: The light was green.\n"
            "Witness B denied this and said it was false that The light was green.\n")

    def setUp(self):
        super().setUp()
        self.versions = dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True)
        self.rec = self.ingest(MIXED, "m", doc_id="mixed", ocr_runner=fake_ocr(self.TEXT), versions=self.versions)
        self.sha = self.rec["source"]["sha256"]
        self.quote = "The light was green."

    def check(self, folder, occurrence, rv=None, out=None):
        return self.only_citation(self.run_check([folder], [{"id": "W", "statement": "Witness A saw a green light.",
                                                             "citations": [citation("mixed", self.sha, 2, self.quote,
                                                                                    rv, occurrence)]}],
                                                 out=out or f"c{len(list(self.tmp.iterdir()))}"))

    def test_location_fields_are_readable_and_the_digest_covers_them(self):
        c = self.check("m", 1)
        loc = c["review_location"]
        self.assertEqual(loc["schema"], ei.REVIEW_LOCATION_SCHEMA)
        self.assertEqual((loc["doc_id"], loc["source_sha256"], loc["extraction_id"], loc["page"]),
                         ("mixed", self.sha, self.rec["extraction_id"], 2))
        self.assertEqual((loc["text_layer"], loc["view"]), ("ocr", "raw"))
        self.assertEqual((loc["char_start"], loc["char_end"]), (c["passage"]["char_start"], c["passage"]["char_end"]))
        self.assertIsNone(loc["transcription_file_sha256"])
        self.assertEqual(c["review_binding"]["location_sha256"], ei.sha256_text(ei.canonical_json(loc)))
        self.assertEqual(set(c["review_binding"]), set(ei.REVIEW_BINDING_FIELDS))

    def test_unchanged_review_stays_current(self):
        rv = bound_review("supported", self.check("m", 1))
        c = self.check("m", 1, rv)
        self.assertFalse(c["support"]["stale"], c["support"]["stale_reasons"])

    def test_review_does_not_follow_identical_words_to_another_occurrence(self):
        first = self.check("m", 1)
        rv = bound_review("supported", first)
        moved = self.check("m", 2, rv)
        self.assertEqual(moved["passage"]["passage_sha256"], first["passage"]["passage_sha256"])
        self.assertNotEqual(moved["passage"]["char_start"], first["passage"]["char_start"])
        self.assertTrue(moved["support"]["stale"])
        self.assertIn("location_sha256 differs from what was reviewed", moved["support"]["stale_reasons"])

    def test_review_from_another_extraction_of_the_same_pdf_is_stale(self):
        rv = bound_review("supported", self.check("m", 1))
        # Same PDF, same page-2 passage at the same offsets, but a different extraction (text appended).
        self.ingest(MIXED, "m2", doc_id="mixed", ocr_runner=fake_ocr(self.TEXT + "Signed.\n"), versions=self.versions)
        c = self.check("m2", 1, rv)
        self.assertNotEqual(c["review_location"]["extraction_id"], self.rec["extraction_id"])
        self.assertEqual(c["review_location"]["char_start"], c["passage"]["char_start"])
        self.assertTrue(c["support"]["stale"])
        self.assertEqual(c["support"]["stale_reasons"], ["location_sha256 differs from what was reviewed"])

    def test_review_recorded_under_0_2_0_is_stale_and_never_upgraded(self):
        c0 = self.check("m", 1)
        old = bound_review("supported", c0)
        old["bound_to"].pop("location_sha256")
        c = self.check("m", 1, old)
        self.assertTrue(c["support"]["stale"])
        self.assertIn("review is not bound to location_sha256 (older record format; re-review)", c["support"]["stale_reasons"])

    def test_review_of_an_unlocated_passage_is_stale(self):
        rv = bound_review("supported", self.check("m", 1))
        c = self.check("m", None, rv)  # ambiguous: no location chosen
        self.assertEqual(c["passage"]["status"], "ambiguous")
        self.assertIsNone(c["review_binding"])
        self.assertIn("no located passage on the cited page to bind the review to", c["support"]["stale_reasons"])


class ChangedSourceVersion(Base):
    def setUp(self):
        super().setUp()
        self.v1 = self.ingest(MEMO_V1, "v1", doc_id="memo")
        self.v2 = self.ingest(MEMO_V2, "v2", doc_id="memo")
        self.s1, self.s2 = self.v1["source"]["sha256"], self.v2["source"]["sha256"]

    def test_citations_to_an_unloaded_version_are_flagged(self):
        self.assertNotEqual(self.s1, self.s2)
        changed = "The south pump was not inspected because the access hatch was locked."
        stable = "No leaks were observed at either pump."
        report = self.run_check(["v2"], [
            {"id": "X", "statement": "s", "citations": [citation("memo", self.s1, 1, changed,
                                                                  review("supported", "s", changed, self.s1, 1, changed))]},
            {"id": "Y", "statement": "s", "citations": [citation("memo", self.s1, 2, stable)]}])
        x, y = (a["citations"][0] for a in report["assertions"])
        self.assertEqual(x["existence"]["status"], "source_version_mismatch")
        self.assertEqual(x["existence"]["loaded_versions"], [self.s2])
        self.assertEqual(x["passage"]["reanchor_candidates"], [])
        self.assertTrue(x["support"]["stale"])
        self.assertEqual(y["passage"]["reanchor_candidates"], [{"source_sha256": self.s2, "page": 2, "status": "exact"}])

    def test_multiple_loaded_versions_need_a_designated_current_version(self):
        stable = "No leaks were observed at either pump."
        a = [{"id": "Z", "statement": "s", "citations": [citation("memo", self.s1, 2, stable)]}]
        report = self.run_check(["v1", "v2"], a, out="both")
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["status"], "ok")
        self.assertEqual(c["existence"]["other_versions_loaded"], [self.s2])
        self.assertTrue(any("--current" in i for i in report["assertions"][0]["open_issues"]))
        report = self.run_check(["v1", "v2"], a, out="cur", current={"memo": self.s2})
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["status"], "superseded_version")
        self.assertEqual(c["passage"]["reanchor_candidates"][0]["source_sha256"], self.s2)
        with self.assertRaises(ei.IngestError):
            self.run_check(["v1"], a, out="bad", current={"memo": self.s2})

    def test_review_of_old_version_is_stale_against_new_version(self):
        stable = "No leaks were observed at either pump."
        report = self.run_check(["v1", "v2"], [
            {"id": "Z", "statement": "s", "citations": [citation("memo", self.s2, 2, stable,
                                                                  review("supported", "s", stable, self.s1, 2, stable))]}],
            current={"memo": self.s2})
        c = self.only_citation(report)
        self.assertEqual((c["existence"]["status"], c["passage"]["status"]), ("ok", "exact"))
        self.assertTrue(c["support"]["stale"])
        self.assertIn("source_sha256 differs from what was reviewed", c["support"]["stale_reasons"])


# --------------------------------------------------------------------------- geometry contract (deterministic)

class CoordinateContract(unittest.TestCase):
    CROP = [10, 20, 110, 220]  # W=100, H=200, nonzero origin

    def geometry(self, rotate):
        w, h = 100, 200
        size = [h, w] if rotate in (90, 270) else [w, h]
        return {"cropbox": self.CROP, "mediabox": [0, 0, 300, 300], "rotate": rotate, "user_unit": 1.0,
                "display_size_pt": size}

    def test_display_corners_map_to_the_right_user_space_corners(self):
        # (display top-left, display bottom-right) -> user-space points, worked out by hand.
        cases = {0: [(10, 220), (110, 20)], 90: [(10, 20), (110, 220)],
                 180: [(110, 20), (10, 220)], 270: [(110, 220), (10, 20)]}
        for rotate, (tl, br) in cases.items():
            g = self.geometry(rotate)
            w, h = g["display_size_pt"]
            self.assertEqual(ei.display_to_user(g, 0, 0), tl, f"rotate {rotate}")
            self.assertEqual(ei.display_to_user(g, w, h), br, f"rotate {rotate}")
        with self.assertRaises(ValueError):
            ei.display_to_user(dict(self.geometry(0), rotate=45), 0, 0)

    def test_pixels_convert_with_actual_image_size_not_nominal_dpi(self):
        # 512 x 692 pt at 300 dpi renders as 2134 x 2884 px (pdftoppm rounds up), not 2133.33 x 2883.33.
        g = {"display_size_pt": [512, 692], "cropbox": [150, 250, 662, 942], "rotate": 0}
        meta = {"image_width_px": 2134, "image_height_px": 2884}
        box = ei.px_box_to_display([2134, 2884, 2134, 2884], meta, g)
        self.assertEqual(box, [512.0, 692.0, 512.0, 692.0])
        box = ei.px_box_to_display([300, 600, 600, 700], meta, g)
        self.assertAlmostEqual(box[0], 300 * 512 / 2134, places=2)
        self.assertAlmostEqual(box[1], 600 * 692 / 2884, places=2)
        self.assertEqual(ei.display_box_to_user([0, 0, 512, 692], g), [150, 250, 662, 942])


class GeometryIdentity(Base):
    TEXT = "Golf report filed late.\n"

    def test_geometry_changes_get_a_new_geometry_id_without_changing_text_identity(self):
        versions = dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True)
        a = self.ingest(MIXED, "a", ocr_runner=fake_ocr(self.TEXT, scale=10), versions=versions)
        b = self.ingest(MIXED, "b", ocr_runner=fake_ocr(self.TEXT, scale=11), versions=versions)
        self.assertEqual(a["pages"][1]["text_sha256"], b["pages"][1]["text_sha256"])
        self.assertEqual(a["extraction_id"], b["extraction_id"])
        self.assertNotEqual(a["geometry"]["geometry_id"], b["geometry"]["geometry_id"])
        words = self.tmp / "a" / a["pages"][1]["ocr"]["words_file"]
        doc = json.loads(words.read_text(encoding="utf-8"))
        doc["words"][0]["box_px"][0] += 5
        words.write_text(json.dumps(doc, separators=(",", ":")) + "\n", encoding="utf-8")
        with self.assertRaises(ei.IngestError):
            ei.load_extraction(self.tmp / "a")

    def test_alignment_failure_and_missing_geometry_are_distinct_outcomes(self):
        versions = dict(NO_OCR, tesseract="fake", pdftoppm="fake", ocr_language_available=True)
        self.ingest(MIXED, "a", ocr_runner=fake_ocr(self.TEXT), versions=versions)
        e = ei.load_extraction(self.tmp / "a")
        newline = e["_texts"][2].index("\n")
        self.assertEqual(ei.visual_anchor(e, 2, "ocr", newline, newline + 1)["status"], "alignment_failed")
        del e["_words"][(2, "primary")]
        self.assertEqual(ei.visual_anchor(e, 2, "ocr", 0, 4)["reason"], "ocr_words_missing")
        native = ei.visual_anchor(e, 1, "native", 0, 4)
        self.assertEqual((native["status"], native["reason"]), ("unavailable", "native_text_geometry_not_implemented"))
        self.assertTrue(native["approximate"]["approximate"])
        self.assertEqual(native["approximate"]["precision"], "page")


class LegacyRecords(Base):
    def make_v1_record(self):
        """Rewrite a fresh record in the 0.1.0 layout (extraction@1), as 0.1.0 would have."""
        rec = self.ingest(MEMO_V1, "old", doc_id="memo")
        path = self.tmp / "old" / "extraction.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        record["schema"] = "evidence-ingest/extraction@1"
        record["extractor"]["version"] = "0.1.0"
        record["extractor"].pop("limits")
        record["extractor"].pop("limit_enforcement")
        record.pop("geometry")
        for page in record["pages"]:
            for key in ("geometry", "ocr", "supplement", "supplement_ocr", "image_coverage"):
                page.pop(key)
        for key in ("ocr_supplemented", "images_not_covered", "all_requested_pages_processed"):
            record["coverage"].pop(key)
        record["extractor"]["config"].pop("mixed_ocr")
        record["extraction_id"] = ei.sha256_text(ei.canonical_json(ei._extraction_identity(record)))
        path.write_text(json.dumps(record, indent=2), encoding="utf-8")
        return rec["source"]["sha256"]

    def test_v1_records_load_and_check_without_visual_anchors(self):
        source = self.make_v1_record()
        loaded = ei.load_extraction(self.tmp / "old")
        self.assertTrue(loaded["_legacy"])
        quote = "No leaks were observed at either pump."
        report = self.run_check(["old"], [{"id": "A", "statement": "s", "citations": [citation("memo", source, 2, quote)]}])
        c = self.only_citation(report)
        self.assertEqual(c["passage"]["status"], "exact")
        self.assertEqual(c["visual"]["status"], "unavailable")
        self.assertIn("record_has_no_geometry", c["visual"]["reason"])
        self.assertEqual(c["existence"]["image_coverage"], "unknown (extraction@1)")
        inputs = report["inputs"]["extractions"][0]
        self.assertEqual(inputs["schema"], "evidence-ingest/extraction@1")
        self.assertIn("does not account for images", inputs["coverage_semantics"])
        self.assertIsNone(inputs["geometry_id"])

    def test_v1_assertions_schema_is_still_accepted(self):
        source = self.make_v1_record()
        path = self.tmp / "a1.json"
        path.write_text(json.dumps({"schema": "evidence-ingest/assertions@1", "assertions": [
            {"id": "A", "statement": "s", "citations": [citation("memo", source, 2, "No leaks were observed")]}]}))
        report = ei.check([self.tmp / "old"], path, [], self.tmp / "out")
        self.assertEqual(report["inputs"]["assertions"]["schema"], "evidence-ingest/assertions@1")


# --------------------------------------------------------------------------- real OCR

@unittest.skipUnless(HAVE_OCR, OCR_SKIP)
class ScannedAndMixedPages(Base):
    def test_real_ocr_on_scanned_page_and_blank_image_page(self):
        rec = self.ingest(MIXED, "m", doc_id="mixed")
        cov = rec["coverage"]
        self.assertEqual((cov["extracted_native"], cov["extracted_ocr"], cov["empty"]), ([1], [2], [3]))
        self.assertIn(3, cov["pages_with_warnings"])
        self.assertTrue(rec["extractor"]["tools"]["tesseract"].startswith("tesseract"))
        report = self.run_check(["m"], [{"id": "A", "statement": "Gauge G-3 read 42 psi after restart.",
                                          "citations": [citation("mixed", rec["source"]["sha256"], 2,
                                                                 "Pressure gauge G-3 read 42 psi after restart.")]}])
        c = self.only_citation(report)
        self.assertEqual(c["existence"]["page_method"], "ocr")
        self.assertIn(c["passage"]["status"], ei.MATCHED)
        self.assertEqual(c["visual"]["status"], "anchored")
        self.assertEqual(c["support"]["status"], "unreviewed")

    def test_mixed_page_supplement_is_separate_from_native_text(self):
        rec = self.ingest(STAMP, "s", doc_id="stamp")
        page = rec["pages"][0]
        self.assertEqual((page["method"], page["image_coverage"]), ("native", "ocr_supplement"))
        self.assertEqual(rec["coverage"]["ocr_supplemented"], [1])
        self.assertTrue(rec["coverage"]["complete"])
        native = (self.tmp / "s" / page["text_file"]).read_text(encoding="utf-8")
        supplement = (self.tmp / "s" / page["supplement"]["text_file"]).read_text(encoding="utf-8")
        self.assertNotIn("logbook", native)
        self.assertIn("logbook", supplement)
        self.assertIn("SYNTH-000777", native)
        report = self.run_check(["s"], [
            {"id": "B", "statement": "s", "citations": [citation("stamp", rec["source"]["sha256"], 1,
                                                                 "The operator signed the logbook at 3:15 PM.")]},
            {"id": "N", "statement": "s", "citations": [citation("stamp", rec["source"]["sha256"], 1,
                                                                 "CONFIDENTIAL - SYNTHETIC PRODUCTION STAMP")]}])
        body, stamp = (a["citations"][0] for a in report["assertions"])
        self.assertEqual(body["passage"]["text_layer"], "ocr_supplement")
        self.assertEqual(body["visual"]["status"], "anchored")
        self.assertEqual(body["visual"]["text_layer"], "supplement")
        self.assertEqual(stamp["passage"]["text_layer"], "native")
        self.assertEqual(stamp["visual"]["status"], "unavailable")


@unittest.skipUnless(HAVE_OCR, OCR_SKIP)
class VisualAnchors(Base):
    @classmethod
    def setUpClass(cls):
        cls.dir = Path(tempfile.mkdtemp(prefix="ei-geo-"))
        cls.rec = ei.ingest(GEO, cls.dir / "g", doc_id="geo")
        cls.sha = cls.rec["source"]["sha256"]
        cls.extraction = ei.load_extraction(cls.dir / "g")

    @classmethod
    def tearDownClass(cls):
        for root, _dirs, files in os.walk(cls.dir):
            for name in files:
                os.chmod(Path(root) / name, 0o644)
        shutil.rmtree(cls.dir, ignore_errors=True)

    def check_one(self, page, quote, occurrence=None):
        path = self.tmp / "a.json"
        path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [
            {"id": "G", "statement": "s", "citations": [citation("geo", self.sha, page, quote, occurrence=occurrence)]}]}))
        out = self.tmp / f"out-{len(list(self.tmp.iterdir()))}"
        return ei.check([self.dir / "g"], path, [], out)["assertions"][0]["citations"][0]

    def expected_words(self, page, line, words=None):
        rows = [w for w in GEO_EXPECTED["pages"][page - 1]["words"] if w["line"] == line]
        return rows if words is None else [w for w in rows if w["text"] in words]

    def test_every_ocr_word_box_matches_the_drawn_box_on_rotated_cropped_and_offset_pages(self):
        for exp in GEO_EXPECTED["pages"]:
            n = exp["page"]
            rec = ei._page_record(self.extraction, n)
            self.assertEqual(rec["geometry"]["rotate"], exp["rotate"])
            self.assertEqual(rec["geometry"]["cropbox"], [float(v) for v in exp["cropbox"]])
            self.assertEqual(rec["geometry"]["display_size_pt"], [float(v) for v in exp["display_size_pt"]])
            words = self.extraction["_words"][(n, "primary")]
            for w in exp["words"]:
                candidates = [x for x in words["words"] if x["text"] == w["text"]]
                self.assertTrue(candidates, f"page {n}: OCR missed {w['text']!r}")
                best = min(candidates, key=lambda x: max_diff(
                    ei.px_box_to_display(x["box_px"], words, rec["geometry"]), w["box_display_pt"]))
                disp = ei.px_box_to_display(best["box_px"], words, rec["geometry"])
                self.assertLess(max_diff(disp, w["box_display_pt"]), TOL_PT, f"page {n} {w['text']} display")
                user = ei.display_box_to_user(disp, rec["geometry"])
                self.assertLess(max_diff(user, w["box_user_pt"]), TOL_PT, f"page {n} {w['text']} user space")

    def test_repeated_line_is_ambiguous_and_occurrence_selects_the_right_column(self):
        quote = "Alpha valve opened at noon."
        amb = self.check_one(1, quote)
        self.assertEqual(amb["passage"]["status"], "ambiguous")
        self.assertEqual(amb["visual"]["status"], "not_applicable")
        right = self.check_one(1, quote, occurrence=2)
        self.assertEqual(right["visual"]["status"], "anchored")
        (region,) = right["visual"]["regions"]
        expected = box_union([w["box_display_pt"] for w in self.expected_words(1, quote)][5:])
        self.assertLess(max_diff(region["box_display_pt"], expected), TOL_PT)
        self.assertGreater(region["box_display_pt"][0], 300)

    def test_passage_across_columns_and_lines_keeps_separate_regions(self):
        c = self.check_one(1, "Charlie line stayed shut. Delta tank was drained.")
        self.assertIn(c["passage"]["status"], ei.MATCHED)
        regions = c["visual"]["regions"]
        self.assertEqual(len(regions), 2)
        first = box_union([w["box_display_pt"] for w in self.expected_words(1, "Charlie line stayed shut.")])
        second = box_union([w["box_display_pt"] for w in self.expected_words(1, "Delta tank was drained.")])
        self.assertLess(max_diff(regions[0]["box_display_pt"], first), TOL_PT)
        self.assertLess(max_diff(regions[1]["box_display_pt"], second), TOL_PT)
        self.assertTrue(any("not one area" in w for w in c["visual"]["warnings"]))
        # Neither region may swallow the unrelated column text ("Bravo...", "Echo...").
        bravo = box_union([w["box_display_pt"] for w in self.expected_words(1, "Bravo gauge read normal.")])
        self.assertGreater(regions[0]["box_display_pt"][0], bravo[2])
        echo = box_union([w["box_display_pt"] for w in self.expected_words(1, "Echo door was locked.")])
        self.assertLess(regions[1]["box_display_pt"][2], echo[0])

    def test_one_ocr_line_spanning_two_columns_is_split_at_the_gap(self):
        c = self.check_one(1, "Bravo gauge read normal. Charlie line stayed shut.")
        regions = c["visual"]["regions"]
        self.assertEqual(len(regions), 2)
        self.assertTrue(any("horizontal gap" in w for w in c["visual"]["warnings"]))

    def test_rotated_page_anchor_in_user_space(self):
        line = "Foxtrot pump restarted at dawn."
        c = self.check_one(2, line)
        (region,) = c["visual"]["regions"]
        expected = self.expected_words(2, line)
        self.assertLess(max_diff(region["box_display_pt"], box_union([w["box_display_pt"] for w in expected])), TOL_PT)
        self.assertLess(max_diff(region["box_user_pt"], box_union([w["box_user_pt"] for w in expected])), TOL_PT)
        self.assertEqual(c["visual"]["page_geometry"]["rotate"], 90)
        self.assertNotEqual(region["box_px"], region["box_display_pt"])

    def test_offset_cropped_page_anchor_in_user_space(self):
        line = "Golf report filed late."
        c = self.check_one(3, line)
        (region,) = c["visual"]["regions"]
        expected = self.expected_words(3, line)
        self.assertLess(max_diff(region["box_user_pt"], box_union([w["box_user_pt"] for w in expected])), TOL_PT)
        self.assertGreaterEqual(region["box_user_pt"][0], 150)

    def test_partial_word_quote_is_flagged(self):
        c = self.check_one(3, "report filed la")
        self.assertTrue(c["visual"]["regions"][0]["partial_words"])


class BatchAccounting(Base):
    """The public batch command must account for every input and must not call a mixed set complete."""

    def _run(self, paths, name="batch"):
        out = self.tmp / name
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ei.main(["batch", *[str(p) for p in paths], "--out", str(out), "--ocr", "off"])
        manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
        return code, manifest

    def test_valid_pdf_is_complete_and_bytes_match(self):
        code, manifest = self._run([MEMO_V1], "ok")
        self.assertEqual(code, ei.EXIT_OK)
        self.assertTrue(manifest["complete"])
        item = manifest["items"][0]
        self.assertEqual((item["status"], item["format"], item["coverage_complete"]), ("extracted", "pdf", True))
        stored = self.tmp / "ok" / item["stored_copy"]
        self.assertEqual(stored.read_bytes(), MEMO_V1.read_bytes())
        self.assertEqual(item["sha256"], sha(MEMO_V1.read_bytes()))
        self.assertFalse(stored.stat().st_mode & 0o222)

    def test_mixed_txt_bin_and_corrupt_docx_are_not_complete(self):
        txt = self.tmp / "note.txt"
        binary = self.tmp / "scan.bin"
        docx = self.tmp / "broken.docx"
        corrupt_pdf = self.tmp / "broken.pdf"
        txt.write_text("Valve V-12 was closed at 14:05.\n", encoding="utf-8")
        binary.write_bytes(b"\x00\x01\x02not a document")
        docx.write_bytes(b"PK\x03\x04this is not a valid docx")
        corrupt_pdf.write_bytes(b"%PDF-1.7\nthis is not a readable pdf")
        code, manifest = self._run([MEMO_V1, txt, binary, docx, corrupt_pdf], "mixed")
        self.assertEqual(code, ei.EXIT_PARTIAL)
        self.assertFalse(manifest["complete"])
        by_name = {item["input_name"]: item for item in manifest["items"]}
        self.assertEqual(set(by_name), {"memo_v1.pdf", "note.txt", "scan.bin", "broken.docx", "broken.pdf"})
        self.assertEqual(by_name["memo_v1.pdf"]["status"], "extracted")
        self.assertEqual(by_name["note.txt"]["status"], "unsupported")
        self.assertEqual(by_name["scan.bin"]["status"], "unsupported")
        self.assertEqual(by_name["broken.docx"]["status"], "unsupported")
        self.assertEqual(by_name["broken.pdf"]["status"], "failed")
        self.assertIn("unreadable PDF", by_name["broken.pdf"]["reason"])
        for name in ("note.txt", "scan.bin", "broken.docx", "broken.pdf"):
            item = by_name[name]
            stored = (self.tmp / "mixed" / item["stored_copy"]).read_bytes()
            self.assertEqual(sha(stored), item["sha256"])
        self.assertEqual(manifest["counts"]["requested"], 5)
        self.assertEqual(manifest["counts"]["extracted_complete"], 1)
        self.assertEqual(manifest["counts"]["unsupported"], 3)
        self.assertEqual(manifest["counts"]["failed"], 1)

    def test_symlink_directory_and_fifo_are_refused_without_following_them(self):
        target = self.tmp / "secret.pdf"
        target.write_bytes(MEMO_V1.read_bytes())
        link = self.tmp / "linked.pdf"
        link.symlink_to(target)
        folder = self.tmp / "folder"
        folder.mkdir()
        fifo = self.tmp / "pipe"
        os.mkfifo(fifo)
        started = time.monotonic()
        code, manifest = self._run([link, folder, fifo], "refused")
        self.assertLess(time.monotonic() - started, 3)
        self.assertEqual(code, ei.EXIT_PARTIAL)
        self.assertFalse(manifest["complete"])
        by_name = {item["input_name"]: item for item in manifest["items"]}
        self.assertEqual(by_name["linked.pdf"]["status"], "failed")
        self.assertIn("symlink", by_name["linked.pdf"]["reason"])
        self.assertIsNone(by_name["linked.pdf"]["sha256"])
        self.assertIsNone(by_name["linked.pdf"]["stored_copy"])
        self.assertEqual(by_name["folder"]["status"], "unsupported")
        self.assertEqual(by_name["pipe"]["status"], "failed")
        self.assertIn("regular file", by_name["pipe"]["reason"])
        self.assertFalse(any(p.name.startswith(".refused.partial-") for p in self.tmp.iterdir()))

    def test_retry_does_not_overwrite_the_manifest(self):
        code, first = self._run([MEMO_V1], "keep")
        self.assertEqual(code, ei.EXIT_OK)
        before = (self.tmp / "keep" / "manifest.json").read_bytes()
        buf = io.StringIO()
        err = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
            again = ei.main(["batch", str(MEMO_V1), "--out", str(self.tmp / "keep"), "--ocr", "off"])
        self.assertEqual(again, ei.EXIT_ERROR)
        self.assertIn("already exists", err.getvalue())
        self.assertEqual((self.tmp / "keep" / "manifest.json").read_bytes(), before)
        self.assertEqual(first["items"][0]["sha256"], sha(MEMO_V1.read_bytes()))

    def test_pdf_extension_without_signature_is_failed_not_unsupported(self):
        fake = self.tmp / "renamed.pdf"
        fake.write_text("not a pdf\n", encoding="utf-8")
        code, manifest = self._run([fake], "fake")
        self.assertEqual(code, ei.EXIT_PARTIAL)
        item = manifest["items"][0]
        self.assertEqual(item["status"], "failed")
        self.assertIn("missing %PDF-", item["reason"])
        self.assertEqual((self.tmp / "fake" / item["stored_copy"]).read_bytes(), fake.read_bytes())


class BaselineGap(unittest.TestCase):
    """Documents the gaps this package closes (see references/gap-and-design.md)."""

    def test_concatenated_whole_document_text_silently_loses_scanned_pages(self):
        from pypdf import PdfReader
        text = "".join(page.extract_text() for page in PdfReader(str(MIXED)).pages)
        self.assertNotIn("Pressure gauge", text)
        self.assertIn("Valve V-12", text)

    def test_native_text_on_a_scanned_page_hides_the_scanned_body(self):
        from pypdf import PdfReader
        text = PdfReader(str(STAMP)).pages[0].extract_text()
        self.assertGreaterEqual(len("".join(text.split())), ei.MIN_NATIVE_CHARS)
        self.assertNotIn("logbook", text)


if __name__ == "__main__":
    unittest.main()
