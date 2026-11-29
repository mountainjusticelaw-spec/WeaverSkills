"""Regression tests for scripts/legal_gate.py.

They drive the evidence-ingest core to produce real records, so the core
package must sit beside this one (../evidence-ingest) or be named by the
EVIDENCE_INGEST_DIR environment variable. Run from this package folder:
    python3 -B -m unittest discover -s tests -v
OCR tests skip without tesseract and pdftoppm; REQUIRE_OCR=1 makes that an error.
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
        """A review recorded in the 0.2.0 form (no location_sha256); 0.3.0 reports it stale."""
        return {"support": "supported", "reviewer": "Test Reviewer", "date": "2026-10-31",
                "bound_to": {"statement_sha256": sha("s"), "quote_sha256": sha(quote or passage),
                             "source_sha256": source or self.sha, "page": page, "passage_sha256": sha(passage)},
                **extra}

    @staticmethod
    def reviewed(citation, **extra):
        """Mark a citation for a review bound to the review_binding a probe check reports."""
        return dict(citation, review={"support": "supported", "reviewer": "Test Reviewer", "date": "2026-11-01",
                                      "_bind": True, **extra})

    def write_assertions(self, assertions, name="assertions.json"):
        path = self.tmp / name
        path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": assertions}))
        return path

    def bind(self, assertions, folders, corr, current, transcriptions=None):
        """Run a probe check without reviews, then bind each marked review to the reported location."""
        if not any(c.get("review", {}).get("_bind") for a in assertions for c in a["citations"]):
            return assertions
        probe_in = [dict(a, citations=[{k: v for k, v in c.items() if k != "review"} for c in a["citations"]])
                    for a in assertions]
        out = self.tmp / f"probe-{len(list(self.tmp.iterdir()))}"
        report = ei.check([self.tmp / f for f in folders], self.write_assertions(probe_in, f"{out.name}.json"),
                          corr, out, current, transcriptions)
        bound = []
        for a, checked in zip(assertions, report["assertions"]):
            cites = []
            for c, result in zip(a["citations"], checked["citations"]):
                if c.get("review", {}).get("_bind"):
                    rv = {k: v for k, v in c["review"].items() if k != "_bind"}
                    rv["bound_to"] = dict(result["review_binding"])
                    c = dict(c, review=rv)
                cites.append(c)
            bound.append(dict(a, citations=cites))
        return bound

    def run_check(self, assertions, folders=("v1",), corrections=None, current=None, transcriptions=None):
        corr = []
        if corrections:
            corr = [self.tmp / "corr.json"]
            corr[0].write_text(json.dumps(corrections))
        assertions = self.bind(assertions, folders, corr, current, transcriptions)
        path = self.write_assertions(assertions)
        out = self.tmp / f"check-{len(list(self.tmp.iterdir()))}"
        ei.check([self.tmp / f for f in folders], path, corr, out, current, transcriptions)
        self.last_check = out / "check.json"
        return self.last_check

    def run_gate(self, citations, folders=("v1",), require_bates=False, corrections=None, prefixes=("SYNTH",),
                 current=None, transcriptions=None):
        self.run_check([{"id": f"A{i + 1}", "statement": "s", "citations": [c]} for i, c in enumerate(citations)],
                       folders, corrections, current, transcriptions)
        return lg.gate(self.last_check, [self.tmp / f for f in folders],
                       prefixes=list(prefixes) if prefixes else None, require_bates=require_bates)

    def transcription(self, pages, name="reading.json"):
        path = self.tmp / name
        path.write_text(json.dumps({
            "schema": ei.TRANSCRIPTIONS_SCHEMA, "extraction_id": self.rec["extraction_id"],
            "reader": {"kind": "human", "name": "Test Reader"},
            "render": {"tool": "pdftoppm", "dpi": 150}, "pages": pages}))
        return path

    def test_bates_per_page_needs_a_configured_prefix(self):
        report = lg.bates_for_extraction(lg.load_extraction(self.tmp / "v1"), prefixes=["SYNTH"])
        self.assertEqual([p["bates"] for p in report["pages"]], ["SYNTH-000001", "SYNTH-000002", "SYNTH-000003"])
        self.assertEqual([p["bates_layer"] for p in report["pages"]], ["primary", "primary", "primary"])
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

    def test_bates_present_only_in_the_ocr_supplement_is_reported(self):
        record = lg.load_extraction(self.tmp / "v1")
        record["_texts"][1] = "The north pump was inspected. No production number in this text layer."
        record["_supplements"] = {1: "SYNTH-000888\n"}
        page = lg.bates_for_extraction(record, prefixes=["SYNTH"])["pages"][0]
        self.assertEqual(page["status"], "found")
        self.assertEqual(page["bates"], "SYNTH-000888")
        self.assertEqual(page["bates_layer"], "ocr_supplement")
        self.assertEqual(page["ocr_note"], "read by OCR; confirm against the page image")

    def test_extra_supplement_match_does_not_choose_a_number(self):
        record = lg.load_extraction(self.tmp / "v1")
        record["_supplements"] = {1: "SYNTH-000001\nSYNTH-999999"}
        page = lg.bates_for_extraction(record, prefixes=["SYNTH"])["pages"][0]
        self.assertEqual(page["status"], "ambiguous")
        self.assertIsNone(page["bates"])
        self.assertEqual(page["candidates"], ["SYNTH-000001", "SYNTH-999999"])
        self.assertIsNone(page["bates_layer"])

    def test_several_supplement_only_bates_numbers_stay_ambiguous(self):
        record = lg.load_extraction(self.tmp / "v1")
        record["_texts"][1] = "No production number in this text layer."
        record["_supplements"] = {1: "SYNTH-000004 and SYNTH-000005"}
        page = lg.bates_for_extraction(record, prefixes=["SYNTH"])["pages"][0]
        self.assertEqual(page["status"], "ambiguous")
        self.assertIsNone(page["bates"])
        self.assertEqual(page["candidates"], ["SYNTH-000004", "SYNTH-000005"])

    def test_loaded_supplement_file_supplies_the_only_bates_number(self):
        folder = self.tmp / "v1"
        record = json.loads((folder / "extraction.json").read_text(encoding="utf-8"))
        page = record["pages"][0]
        primary_path = folder / page["text_file"]
        stripped = primary_path.read_text(encoding="utf-8").replace("SYNTH-000001", "REDACTED")
        self.assertNotIn("SYNTH-", stripped)
        primary_path.write_text(stripped, encoding="utf-8")
        supplement_rel = "pages/page-0001.ocr-supplement.txt"
        supplement = "SYNTH-000888\n"
        (folder / supplement_rel).write_text(supplement, encoding="utf-8")
        page["text_sha256"] = lg.sha256_text(stripped)
        page["chars"] = len(stripped)
        page["image_coverage"] = "ocr_supplement"
        page["supplement"] = {"text_file": supplement_rel, "text_sha256": lg.sha256_text(supplement),
                              "chars": len(supplement), "segments": []}
        covered = record["coverage"].get("ocr_supplemented") or []
        if 1 not in covered:
            record["coverage"]["ocr_supplemented"] = sorted(covered + [1])
        record["extraction_id"] = lg.sha256_text(lg.canonical_json(lg.extraction_identity(record)))
        (folder / "extraction.json").write_text(json.dumps(record), encoding="utf-8")
        loaded = lg.bates_for_extraction(lg.load_extraction(folder), prefixes=["SYNTH"])
        self.assertEqual(loaded["pages"][0]["bates"], "SYNTH-000888")
        self.assertEqual(loaded["pages"][0]["bates_layer"], "ocr_supplement")
        self.assertEqual(loaded["pages"][1]["bates"], "SYNTH-000002")
        self.assertEqual(loaded["pages"][1]["bates_layer"], "primary")
        quote = "The north pump was inspected at 09:40 and found running within normal pressure."
        cite = {"doc_id": "memo", "source_sha256": self.sha, "page": 1, "quote": quote}
        rows = self.run_gate([self.reviewed(cite), self.reviewed(cite, verified_against_image=True)],
                             require_bates=True)["citations"]
        self.assertEqual(rows[0]["pin"], "SYNTH-000888 (memo p. 1)")
        self.assertEqual(rows[0]["bates_note"], "read by OCR; confirm against the page image")
        self.assertFalse(rows[0]["quotation_ready"])
        self.assertTrue(any("OCR supplement" in reason for reason in rows[0]["blocking_reasons"]),
                        rows[0]["blocking_reasons"])
        self.assertTrue(rows[1]["quotation_ready"], rows[1]["blocking_reasons"])

    def test_uncertainty_or_disagreement_touching_a_quote_shows_at_the_gate(self):
        leaks = "No leaks were observed at either pump."
        hatch = "Replace the south hatch lock by 30 April 2025."
        page = (self.tmp / "v1" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        self.assertIn(leaks, page)
        self.assertIn(hatch, page)
        uncertain = self.transcription([
            {"page": 2, "text": page, "uncertain": [{"text": "either", "note": "faint"}]},
        ], name="uncertain.json")
        blocked = self.run_gate([self.reviewed({"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": leaks})],
                                transcriptions=[uncertain])["citations"][0]
        self.assertFalse(blocked["quotation_ready"])
        self.assertTrue(any("uncertain" in reason and "either" in reason for reason in blocked["blocking_reasons"]),
                        blocked["blocking_reasons"])
        self.assertTrue(blocked["reading_conflicts"])

        other = self.run_gate([self.reviewed({"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": hatch})],
                              transcriptions=[uncertain])["citations"][0]
        self.assertTrue(other["quotation_ready"], other["blocking_reasons"])
        self.assertEqual(other["reading_conflicts"], [])

        confirmed = self.run_gate([
            self.reviewed({"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": leaks},
                          verified_against_image=True)], transcriptions=[uncertain])["citations"][0]
        self.assertTrue(confirmed["quotation_ready"], confirmed["blocking_reasons"])
        self.assertTrue(any("either" in item for item in confirmed["reading_conflicts"]))

        disagreed = self.transcription([
            {"page": 2, "text": page.replace("either", "neither", 1)},
        ], name="disagreed.json")
        conflict = self.run_gate([self.reviewed({"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": leaks})],
                                 transcriptions=[disagreed])["citations"][0]
        self.assertFalse(conflict["quotation_ready"])
        self.assertTrue(any("either" in reason for reason in conflict["blocking_reasons"]), conflict["blocking_reasons"])
        spared = self.run_gate([self.reviewed({"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": hatch})],
                               transcriptions=[disagreed])["citations"][0]
        self.assertTrue(spared["quotation_ready"], spared["blocking_reasons"])

    def test_curly_apostrophe_and_trailing_punctuation_still_touch_the_quote(self):
        quote = "He didn’t sign."
        core_words = {folded for folded, _original in ei._words(quote)}
        self.assertIn("didn't", core_words)
        self.assertEqual(lg.quote_words(quote), core_words)
        leaks = "No leaks were observed at either pump."
        self.assertTrue(lg.fragment_in_quote("either.", leaks))
        self.assertTrue(lg.fragment_in_quote("either,", leaks))
        self.assertTrue(lg.fragment_in_quote("didn’t.", quote))
        self.assertFalse(lg.fragment_in_quote("sign.", leaks))

        cited = {"quote": quote, "source_sha256": "abc", "page": 2}
        passage = {"text_layer": "native"}
        disagreed = {"layer_comparison": [{
            "source_sha256": "abc", "page": 2, "machine_layer": "native",
            "declared_uncertain": [],
            "differences": {
                "only_in_machine_text": [{"word": "didn't", "kind": "negation"}],
                "only_in_transcription": [{"word": "did", "kind": "word"}],
            },
        }]}
        conflicts = lg.reading_conflicts(disagreed, cited, passage)
        self.assertTrue(any("didn't" in item for item in conflicts), conflicts)

        uncertain = {"layer_comparison": [{
            "source_sha256": "abc", "page": 2, "machine_layer": "native",
            "declared_uncertain": [{"text": "didn’t.", "note": "faint"}],
            "differences": {"only_in_machine_text": [], "only_in_transcription": []},
        }]}
        conflicts = lg.reading_conflicts(uncertain, cited, passage)
        self.assertTrue(any("didn’t." in item for item in conflicts), conflicts)

    def test_one_character_uncertainty_touches_a_whole_quote_word(self):
        quote = "Replace label A by 5 May."
        other = "Replace the south hatch lock by 30 April 2025."
        self.assertTrue(lg.fragment_in_quote("A", quote))
        self.assertTrue(lg.fragment_in_quote("5", quote))
        self.assertFalse(lg.fragment_in_quote("A", other))
        self.assertFalse(lg.fragment_in_quote("5", other))
        cited = {"quote": quote, "source_sha256": "abc", "page": 2}
        check = {"layer_comparison": [{
            "source_sha256": "abc", "page": 2, "machine_layer": "native",
            "declared_uncertain": [{"text": "5", "note": "faint"}],
            "differences": {"only_in_machine_text": [], "only_in_transcription": []},
        }]}
        conflicts = lg.reading_conflicts(check, cited, {"text_layer": "native"})
        self.assertTrue(any("'5'" in item for item in conflicts), conflicts)

    def test_edited_check_cannot_hide_a_quote_conflict_and_a_blocked_row_still_shows_it(self):
        leaks = "No leaks were observed at either pump."
        page = (self.tmp / "v1" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        uncertain = self.transcription([
            {"page": 2, "text": page, "uncertain": [{"text": "either", "note": "faint"}]},
        ], name="uncertain-tamper.json")
        cite = {"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": leaks}
        self.run_check([{"id": "A1", "statement": "s", "citations": [
            self.reviewed(cite, verified_against_image=True)]}], transcriptions=[uncertain])
        stored = json.loads(self.last_check.read_text(encoding="utf-8"))
        self.assertTrue(stored["layer_comparison"])
        stored["layer_comparison"] = []
        self.last_check.write_text(json.dumps(stored), encoding="utf-8")
        gated = lg.gate(self.last_check, [self.tmp / "v1"], prefixes=["NOPE"], require_bates=True)
        row = gated["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("either" in item for item in row["reading_conflicts"]), row)
        self.assertTrue(any("Bates" in reason for reason in row["blocking_reasons"]), row["blocking_reasons"])
        rendered = lg.render(gated)
        self.assertIn("reading conflict, image confirmed", rendered)
        self.assertIn("either", rendered)

    def test_exact_reviewed_native_quote_is_ready_with_pin_cite(self):
        quote = "No leaks were observed at either pump."
        row = self.run_gate([self.reviewed({"doc_id": "memo", "source_sha256": self.sha, "page": 2, "quote": quote})],
                            require_bates=True)["citations"][0]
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

    # ---- 0.3.0 repairs (engineering memo R1-R4). Synthetic fixtures only.

    def cite(self, page, quote, occurrence=None, doc_id="memo", source=None):
        c = {"doc_id": doc_id, "source_sha256": source or self.sha, "page": page, "quote": quote}
        if occurrence is not None:
            c["occurrence"] = occurrence
        return c

    def test_r1_unchanged_valid_review_is_ready(self):
        row = self.run_gate([self.reviewed(self.cite(1, "pump was", 1))])["citations"][0]
        self.assertTrue(row["quotation_ready"], row["blocking_reasons"])

    def test_r1_review_does_not_follow_identical_words_to_another_occurrence(self):
        # "pump was" occurs twice on page 1: "north pump was inspected" and "south pump was not inspected".
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.reviewed(self.cite(1, "pump was", 1))]}])
        review = json.loads((self.tmp / "assertions.json").read_text())["assertions"][0]["citations"][0]["review"]
        moved = dict(self.cite(1, "pump was", 2), review=review)
        row = self.run_gate([moved])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("location_sha256 differs" in r for r in row["blocking_reasons"]), row["blocking_reasons"])

    def test_r1_review_recorded_under_0_2_0_is_stale(self):
        quote = "No leaks were observed at either pump."
        row = self.run_gate([dict(self.cite(2, quote), review=self.review(2, quote))])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("not bound to location_sha256" in r for r in row["blocking_reasons"]))

    def test_r1_edited_report_cannot_clear_a_stale_review(self):
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.reviewed(self.cite(1, "pump was", 1))]}])
        review = json.loads((self.tmp / "assertions.json").read_text())["assertions"][0]["citations"][0]["review"]
        self.run_check([{"id": "A1", "statement": "s", "citations": [dict(self.cite(1, "pump was", 2), review=review)]}])
        report = json.loads(self.last_check.read_text())
        support = report["assertions"][0]["citations"][0]["support"]
        self.assertTrue(support["stale"])
        support.update(stale=False, stale_reasons=[])
        edited = self.tmp / "edited-check.json"
        edited.write_text(json.dumps(report))
        row = lg.gate(edited, [self.tmp / "v1"])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("not bound to this exact location" in r for r in row["blocking_reasons"]))

    def test_r1_review_location_digest_must_match_its_fields(self):
        self.run_gate([self.reviewed(self.cite(1, "pump was", 1))])
        report = json.loads(self.last_check.read_text())
        report["assertions"][0]["citations"][0]["review_location"]["char_end"] += 1
        edited = self.tmp / "edited-check.json"
        edited.write_text(json.dumps(report))
        row = lg.gate(edited, [self.tmp / "v1"])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("re-run check" in r for r in row["blocking_reasons"]), row["blocking_reasons"])

    def test_r2_stored_original_replaced_after_check_is_refused_at_gate_time(self):
        quote = "No leaks were observed at either pump."
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.reviewed(self.cite(2, quote))]}])
        self.assertTrue(lg.gate(self.last_check, [self.tmp / "v1"])["citations"][0]["quotation_ready"])
        stored = self.tmp / "v1" / self.rec["source"]["stored_copy"]
        os.chmod(stored, 0o644)
        stored.write_bytes(b"%PDF-1.7 replaced after the check")
        with self.assertRaisesRegex(lg.GateError, "does not match its source hash"):
            lg.gate(self.last_check, [self.tmp / "v1"])
        stored.unlink()
        with self.assertRaisesRegex(lg.GateError, "missing"):
            lg.gate(self.last_check, [self.tmp / "v1"])

    def test_r2_symlinked_or_escaping_stored_original_is_refused(self):
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.cite(2, "No leaks")]}])
        stored = self.tmp / "v1" / self.rec["source"]["stored_copy"]
        real = self.tmp / "elsewhere.pdf"
        shutil.copy(stored, real)
        os.chmod(stored, 0o644)
        stored.unlink()
        stored.symlink_to(real)
        with self.assertRaisesRegex(lg.GateError, "symlink"):
            lg.gate(self.last_check, [self.tmp / "v1"])
        stored.unlink()
        shutil.copy(real, stored)
        record_path = self.tmp / "v1" / "extraction.json"
        record = json.loads(record_path.read_text())
        record["source"]["stored_copy"] = "../elsewhere.pdf"   # not part of extraction_id
        record_path.write_text(json.dumps(record))
        with self.assertRaisesRegex(lg.GateError, "unsafe path"):
            lg.gate(self.last_check, [self.tmp / "v1"])

    def test_r2_changed_text_or_record_after_check_is_refused(self):
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.cite(2, "No leaks")]}])
        page = self.tmp / "v1" / "pages" / "page-0002.txt"
        original = page.read_text(encoding="utf-8")
        os.chmod(page, 0o644)
        page.write_text(original.replace("No leaks", "Leaks"), encoding="utf-8")
        with self.assertRaisesRegex(lg.GateError, "text hash mismatch"):
            lg.gate(self.last_check, [self.tmp / "v1"])
        page.write_text(original, encoding="utf-8")
        record_path = self.tmp / "v1" / "extraction.json"
        os.chmod(record_path, 0o644)
        record = json.loads(record_path.read_text())
        record["coverage"]["complete"] = not record["coverage"]["complete"]
        record_path.write_text(json.dumps(record))
        with self.assertRaisesRegex(lg.GateError, "extraction_id does not match"):
            lg.gate(self.last_check, [self.tmp / "v1"])

    def test_r2_changed_transcription_or_corrections_input_is_refused(self):
        tr = self.tmp / "tr.json"
        tr.write_text(json.dumps({"schema": ei.TRANSCRIPTIONS_SCHEMA, "extraction_id": self.rec["extraction_id"],
                                  "reader": {"kind": "model", "name": "Visual Reader"},
                                  "pages": [{"page": 2, "text": "Handwritten margin: call the plumber."}]}))
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.cite(2, "call the plumber")]}],
                       transcriptions=[tr])
        lg.gate(self.last_check, [self.tmp / "v1"])
        tr.write_text(tr.read_text().replace("call the plumber", "call nobody"))
        with self.assertRaisesRegex(lg.GateError, "transcriptions file .* changed"):
            lg.gate(self.last_check, [self.tmp / "v1"])
        tr.unlink()
        with self.assertRaisesRegex(lg.GateError, "missing"):
            lg.gate(self.last_check, [self.tmp / "v1"])
        raw = (self.tmp / "v1" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        start = raw.index("No leaks")
        corrections = {"schema": ei.CORRECTIONS_SCHEMA, "extraction_id": self.rec["extraction_id"], "corrections": [
            {"id": "C1", "page": 2, "start": start, "end": start + 2, "original": "No", "replacement": "No",
             "author": "R", "date": "2026-11-01", "reason": "synthetic"}]}
        self.run_check([{"id": "A1", "statement": "s", "citations": [self.cite(2, "No leaks")]}], corrections=corrections)
        lg.gate(self.last_check, [self.tmp / "v1"])
        (self.tmp / "corr.json").write_text(json.dumps(dict(corrections, note="edited")))
        with self.assertRaisesRegex(lg.GateError, "corrections file .* changed"):
            lg.gate(self.last_check, [self.tmp / "v1"])

    def test_r2_identity_parity_with_the_core_for_both_extraction_schemas(self):
        v2 = json.loads((self.tmp / "v1" / "extraction.json").read_text())
        self.assertEqual(v2["schema"], "evidence-ingest/extraction@2")
        self.assertEqual(lg.extraction_identity(v2), ei._extraction_identity(v2))
        self.assertEqual(lg.sha256_text(lg.canonical_json(lg.extraction_identity(v2))), v2["extraction_id"])
        v1 = json.loads(json.dumps(v2))
        v1["schema"] = "evidence-ingest/extraction@1"
        v1["extractor"]["version"] = "0.1.0"
        v1["extractor"].pop("limits")
        for page in v1["pages"]:
            for key in ("supplement", "image_coverage"):
                page.pop(key, None)
        self.assertEqual(lg.extraction_identity(v1), ei._extraction_identity(v1))
        self.assertNotIn("doc_id", lg.extraction_identity(v1))

    def test_r3_wrong_document_label_never_yields_a_ready_pin_cite(self):
        quote = "No leaks were observed at either pump."
        row = self.run_gate([self.reviewed(self.cite(2, quote))])["citations"][0]
        self.assertTrue(row["quotation_ready"], row["blocking_reasons"])
        row = self.run_gate([self.cite(2, quote, doc_id="unrelated-document")])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("does not match the document its source hash identifies" in r
                            for r in row["blocking_reasons"]), row["blocking_reasons"])

    def test_r3_edited_report_cannot_relabel_a_ready_citation(self):
        quote = "No leaks were observed at either pump."
        self.run_gate([self.reviewed(self.cite(2, quote))])
        report = json.loads(self.last_check.read_text())
        report["assertions"][0]["citations"][0]["cited"]["doc_id"] = "unrelated-document"
        edited = self.tmp / "edited-check.json"
        edited.write_text(json.dumps(report))
        row = lg.gate(edited, [self.tmp / "v1"])["citations"][0]
        self.assertFalse(row["quotation_ready"])
        self.assertTrue(any("does not match" in r for r in row["blocking_reasons"]))

    def test_r3_missing_doc_id_and_boolean_page_are_incomplete(self):
        quote = "No leaks were observed at either pump."
        rows = self.run_gate([{"source_sha256": self.sha, "page": 2, "quote": quote},
                              self.cite(True, quote)])["citations"]
        for row in rows:
            self.assertFalse(row["quotation_ready"])
            self.assertIn("source or page not usable: incomplete_citation", row["blocking_reasons"])

    def gate_cli(self, assertions):
        self.run_check(assertions)
        out = self.tmp / f"gate-{len(list(self.tmp.iterdir()))}"
        with contextlib.redirect_stdout(io.StringIO()):
            code = lg.main(["gate", "--check", str(self.last_check), "--extraction", str(self.tmp / "v1"),
                            "--prefix", "SYNTH", "--out", str(out)])
        return code, json.loads((out / "gate.json").read_text()), (out / "gate.md").read_text()

    def test_r4_uncited_assertion_only_report_fails(self):
        code, report, md = self.gate_cli([{"id": "U1", "statement": "s", "citations": []}])
        self.assertEqual(code, 4)
        self.assertEqual(report["citations"], [])
        self.assertEqual([i["assertion_id"] for i in report["assertion_issues"]], ["U1"])
        self.assertIn("| U1 | none | no citation | NO |", md)

    def test_r4_mixed_report_keeps_ready_rows_but_fails(self):
        quote = "No leaks were observed at either pump."
        code, report, md = self.gate_cli([
            {"id": "C1", "statement": "s", "citations": [self.reviewed(self.cite(2, quote))]},
            {"id": "U1", "statement": "s", "citations": []}])
        self.assertEqual(code, 4)
        self.assertTrue(report["citations"][0]["quotation_ready"])
        self.assertEqual([i["assertion_id"] for i in report["assertion_issues"]], ["U1"])
        self.assertIn("Complete and ready: NO", md)

    def test_r4_empty_assertion_list_fails(self):
        code, report, _md = self.gate_cli([])
        self.assertEqual(code, 4)
        self.assertEqual(report["assertion_issues"][0]["assertion_id"], None)

    def test_r4_complete_ready_report_exits_zero(self):
        code, report, md = self.gate_cli([{"id": "C1", "statement": "s", "citations": [
            self.reviewed(self.cite(2, "No leaks were observed at either pump."))]}])
        self.assertEqual((code, report["assertion_issues"]), (0, []))
        self.assertIn("Complete and ready: yes", md)

    def test_check_v2_report_is_refused_with_rerun_instruction(self):
        self.run_gate([self.cite(2, "No leaks")])
        report = json.loads(self.last_check.read_text())
        report["schema"] = "evidence-ingest/check@2"
        old = self.tmp / "old-check2.json"
        old.write_text(json.dumps(report))
        with self.assertRaisesRegex(lg.GateError, "re-run evidence-ingest 0.3.0"):
            lg.gate(old, [self.tmp / "v1"])

    @unittest.skipUnless(HAVE_OCR, "OCR prerequisites missing")
    def test_ocr_page_needs_image_verification(self):
        rec = ei.ingest(CORE / "evals/fixtures/mixed_scan.pdf", self.tmp / "m", doc_id="mixed")
        raw = (self.tmp / "m" / "pages" / "page-0002.txt").read_text(encoding="utf-8")
        quote = "Pressure gauge G-3 read 42 psi after restart."
        self.assertIn(quote, raw, "OCR output differs from the fixture; inspect pages/page-0002.txt")
        msha = rec["source"]["sha256"]
        cite = {"doc_id": "mixed", "source_sha256": msha, "page": 2, "quote": quote}
        cites = [self.reviewed(cite), self.reviewed(cite, verified_against_image=True)]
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
        cite = {"doc_id": "stamp", "source_sha256": ssha, "page": 1, "quote": quote}
        cites = [self.reviewed(cite), self.reviewed(cite, verified_against_image=True)]
        rows = self.run_gate(cites, folders=("s",), require_bates=True)["citations"]
        self.assertTrue(any("from OCR" in r for r in rows[0]["blocking_reasons"]), rows[0]["blocking_reasons"])
        self.assertTrue(rows[1]["quotation_ready"], rows[1]["blocking_reasons"])
        self.assertEqual(rows[1]["pin"], "SYNTH-000777 (stamp p. 1)")

    def _supplement_runner(self, line: str):
        def runner(*_args):
            tsv = ("level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext\n"
                   f"5\t1\t1\t1\t1\t1\t10\t40\t160\t20\t90\t{line}\n")
            text, words, mean = ei.parse_tsv(tsv)
            return {"text": text, "words": words, "mean_confidence": mean, "dpi": 300,
                    "image_width_px": 400, "image_height_px": 400}
        return runner

    def test_bates_only_in_the_ocr_supplement_is_reported_and_unverified(self):
        original = ei.NativeWorker.page

        def page(worker, number, _original=original):
            reply = _original(worker, number)
            if isinstance(reply, dict) and "text" in reply:
                reply = dict(reply, text="The valve was closed for scheduled maintenance today.\n", images=1)
            return reply

        ei.NativeWorker.page = page
        try:
            rec = ei.ingest(CORE / "evals/fixtures/stamp_scan.pdf", self.tmp / "sup", doc_id="stamp",
                            ocr_runner=self._supplement_runner("SYNTH-000555"),
                            versions={"python": "x", "pypdf": "x", "tesseract": "tesseract 0 (fake)",
                                      "pdftoppm": "pdftoppm 0 (fake)", "ocr_language_available": True})
        finally:
            ei.NativeWorker.page = original
        page_bates = lg.bates_for_extraction(lg.load_extraction(self.tmp / "sup"), prefixes=["SYNTH"])["pages"][0]
        self.assertEqual((page_bates["status"], page_bates["bates"], page_bates["bates_layer"]),
                         ("found", "SYNTH-000555", "ocr_supplement"))
        self.assertIn("OCR", page_bates["ocr_note"])
        quote = "The valve was closed for scheduled maintenance today."
        cite = {"doc_id": "stamp", "source_sha256": rec["source"]["sha256"], "page": 1, "quote": quote}
        rows = self.run_gate([self.reviewed(cite), self.reviewed(cite, verified_against_image=True)],
                             folders=("sup",), require_bates=True)["citations"]
        self.assertFalse(rows[0]["quotation_ready"])
        self.assertTrue(any("OCR supplement" in reason for reason in rows[0]["blocking_reasons"]),
                        rows[0]["blocking_reasons"])
        self.assertTrue(rows[1]["quotation_ready"], rows[1]["blocking_reasons"])
        self.assertEqual(rows[1]["pin"], "SYNTH-000555 (stamp p. 1)")
        self.assertEqual(rows[1]["bates_note"], "read by OCR; confirm against the page image")

    def test_bates_disagreement_between_primary_and_supplement_is_not_guessed(self):
        rec = ei.ingest(CORE / "evals/fixtures/stamp_scan.pdf", self.tmp / "disagree", doc_id="stamp",
                        ocr_runner=self._supplement_runner("SYNTH-000888"),
                        versions={"python": "x", "pypdf": "x", "tesseract": "tesseract 0 (fake)",
                                  "pdftoppm": "pdftoppm 0 (fake)", "ocr_language_available": True})
        page_bates = lg.bates_for_extraction(lg.load_extraction(self.tmp / "disagree"), prefixes=["SYNTH"])["pages"][0]
        self.assertEqual(page_bates["status"], "ambiguous")
        self.assertIsNone(page_bates["bates"])
        self.assertEqual(page_bates["candidates"], ["SYNTH-000777", "SYNTH-000888"])
        cite = {"doc_id": "stamp", "source_sha256": rec["source"]["sha256"], "page": 1,
                "quote": "CONFIDENTIAL - SYNTHETIC PRODUCTION STAMP"}
        rows = self.run_gate([self.reviewed(cite, verified_against_image=True)], folders=("disagree",),
                             require_bates=True)["citations"]
        self.assertFalse(rows[0]["quotation_ready"])
        self.assertTrue(any("no single confirmed Bates" in reason for reason in rows[0]["blocking_reasons"]),
                        rows[0]["blocking_reasons"])
        self.assertIsNone(rows[0]["bates"])


if __name__ == "__main__":
    unittest.main()
