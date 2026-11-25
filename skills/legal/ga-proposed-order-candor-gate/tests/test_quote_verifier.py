"""Tests for scripts/verify_quote_exactness.py. All source text is invented."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support
from support import verifier

SOURCE = """*15 The trial court may not consider matters outside the pleadings
without first giving notice of conversion to summary judgment, and the
party opposing the motion shall have a reasonable opportunity to respond.
*16 A pleading is construed in the pleader’s favor, and doubts are resolved — always — for the pleader.
The per-
formance of the contract was excused."""


def status(quote: str, source: str = SOURCE) -> str:
    return verifier.verify_quote(quote, source)["status"]


class SingleQuotation(unittest.TestCase):
    def test_exact(self):
        r = verifier.verify_quote("The trial court may not consider matters outside the pleadings", SOURCE)
        self.assertEqual(r["status"], "EXACT")
        self.assertEqual((r["source_page_start"], r["source_page_end"]), (15, 15))

    def test_line_wrapped_source_is_still_exact(self):
        self.assertEqual(status("may not consider matters outside the pleadings without first giving notice of conversion"), "EXACT")

    def test_curly_and_straight_marks_are_a_normalized_match(self):
        self.assertEqual(status("A pleading is construed in the pleader's favor"), "NORMALIZED_MATCH")

    def test_dash_style_is_a_normalized_match(self):
        self.assertEqual(status("doubts are resolved - always - for the pleader"), "NORMALIZED_MATCH")

    def test_line_break_hyphen_is_joined(self):
        self.assertIn(status("The performance of the contract was excused"), ("EXACT", "NORMALIZED_MATCH"))

    def test_surrounding_quotation_marks_are_ignored(self):
        self.assertIn(status('"The trial court may not consider matters outside the pleadings"'), ("EXACT", "NORMALIZED_MATCH"))

    def test_first_letter_case_is_tolerated_but_not_all_caps(self):
        self.assertIn(status("the trial court may not consider matters outside the pleadings"), ("EXACT", "NORMALIZED_MATCH"))
        self.assertEqual(status("THE TRIAL COURT MAY NOT CONSIDER MATTERS OUTSIDE THE PLEADINGS"), "ALTERED")

    def test_dropped_not_is_altered_and_flagged_as_critical(self):
        r = verifier.verify_quote("The trial court may consider matters outside the pleadings", SOURCE)
        self.assertEqual(r["status"], "ALTERED")
        self.assertIn("not", r["critical_word_changes"])

    def test_shall_changed_to_may_is_flagged(self):
        r = verifier.verify_quote("the party opposing the motion may have a reasonable opportunity to respond", SOURCE)
        self.assertEqual(r["status"], "ALTERED")
        self.assertTrue({"may", "shall"} <= set(r["critical_word_changes"]))

    def test_text_not_in_source_is_not_found(self):
        self.assertEqual(status("The appellate court reviews all questions of law de novo"), "NOT_FOUND")

    def test_empty_quotation_is_not_found(self):
        self.assertEqual(status("..."), "NOT_FOUND")


class EllipsesAndBrackets(unittest.TestCase):
    def test_ellipsis_in_order_checks_each_segment(self):
        r = verifier.verify_quote("The trial court may not consider ... without first giving notice of conversion", SOURCE)
        self.assertEqual(r["status"], "EXACT")
        self.assertTrue(any("ellipses" in n for n in r["notes"]))

    def test_ellipsis_out_of_order_is_altered(self):
        r = verifier.verify_quote("without first giving notice of conversion ... The trial court may not consider", SOURCE)
        self.assertEqual(r["status"], "ALTERED")

    def test_one_bad_segment_makes_the_whole_quotation_fail(self):
        r = verifier.verify_quote("The trial court may not consider ... and the weather was fair", SOURCE)
        self.assertIn(r["status"], ("ALTERED", "NOT_FOUND"))

    def test_bracketed_first_letter(self):
        self.assertIn(status("[t]he trial court may not consider matters outside the pleadings"), ("EXACT", "NORMALIZED_MATCH"))

    def test_editorial_marks_are_ignored(self):
        self.assertIn(status("The trial court may not consider matters outside the pleadings [emphasis added]"), ("EXACT", "NORMALIZED_MATCH"))


class StarPages(unittest.TestCase):
    def test_quotation_spanning_a_page_break_matches_and_reports_both_pages(self):
        r = verifier.verify_quote(
            "party opposing the motion shall have a reasonable opportunity to respond. A pleading is construed", SOURCE)
        self.assertIn(r["status"], ("EXACT", "NORMALIZED_MATCH"))
        self.assertEqual((r["source_page_start"], r["source_page_end"]), (15, 16))

    def test_bracketed_star_page_marker_is_handled(self):
        source = "[*16] The rule is plain and the court applies it [*17] without any exception whatever to the parties."
        r = verifier.verify_quote("the court applies it without any exception whatever", source)
        self.assertIn(r["status"], ("EXACT", "NORMALIZED_MATCH"))
        self.assertEqual((r["source_page_start"], r["source_page_end"]), (16, 17))

    def test_marker_does_not_hide_a_real_alteration(self):
        source = "*3 The court may not act *4 without notice to the parties."
        self.assertEqual(status("The court may act without notice", source), "ALTERED")


class BatchCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.extraction = support.extract(support.DEFECTIVE_ORDER)
        cls.batch = support.verify(cls.extraction)
        cls.by_id = {r["quote_id"]: r for r in cls.batch["quote_results"]}

    def test_statuses_on_the_defective_order(self):
        self.assertEqual({k: v["status"] for k, v in self.by_id.items()},
                         {"Q1": "EXACT", "Q2": "ALTERED", "Q3": "NO_ATTRIBUTION", "Q4": "RECORD_QUOTE"})

    def test_altered_quotation_names_the_flipped_word(self):
        # The order inserts "not" before "consider equitable tolling"; the opinion has no "not" there.
        self.assertIn("not", self.by_id["Q2"]["critical_word_changes"])

    def test_only_exact_primary_text_counts_as_verified(self):
        self.assertTrue(self.by_id["Q1"]["counts_as_verified"])
        self.assertFalse(self.by_id["Q2"].get("counts_as_verified"))

    def test_results_are_bound_to_the_extraction(self):
        self.assertEqual(self.batch["extraction_sha256"], self.extraction["source_sha256"])

    def test_no_problems_reading_fixture_sources(self):
        self.assertEqual(self.batch["problems"], [])

    def _batch_with_source(self, **meta):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "q.txt").write_text((support.FIXTURES / "sources" / "quillfeather.txt").read_text(encoding="utf-8"), encoding="utf-8")
            sources = {"901 Ga. App. 12": {"path": "q.txt", "scope": "full_opinion", "tier": "PRIMARY_VIA_CONNECTOR", **meta}}
            batch = verifier.check_batch(self.extraction, sources, base)
        return {r["quote_id"]: r for r in batch["quote_results"]}

    def test_mirror_text_matches_but_does_not_count_as_verified(self):
        q1 = self._batch_with_source(tier="MIRROR")["Q1"]
        self.assertIn(q1["status"], ("EXACT", "NORMALIZED_MATCH"))
        self.assertFalse(q1["counts_as_verified"])

    def test_secondary_text_does_not_count_as_verified(self):
        self.assertFalse(self._batch_with_source(tier="SECONDARY")["Q1"]["counts_as_verified"])

    def test_summary_scope_cannot_verify_a_quotation(self):
        q1 = self._batch_with_source(scope="summary")["Q1"]
        self.assertEqual(q1["status"], "SOURCE_NOT_PRIMARY_TEXT")
        self.assertFalse(q1.get("counts_as_verified"))

    def test_headnote_scope_cannot_verify_a_quotation(self):
        self.assertEqual(self._batch_with_source(scope="headnote")["Q1"]["status"], "SOURCE_NOT_PRIMARY_TEXT")

    def test_passages_scope_is_checkable_with_a_review_note(self):
        q1 = self._batch_with_source(scope="passages")["Q1"]
        self.assertIn(q1["status"], ("EXACT", "NORMALIZED_MATCH"))
        self.assertTrue(any("passages only" in n for n in q1.get("notes", [])))

    def test_statute_rule_and_constitution_scopes_are_checkable_and_count_as_verified(self):
        # the ledger and the verification protocol count these scopes; a quotation from statute,
        # rule or constitution text must be able to verify against a primary source
        for scope in ("statute_text", "rule_text", "constitution_text"):
            q1 = self._batch_with_source(scope=scope)["Q1"]
            self.assertIn(q1["status"], ("EXACT", "NORMALIZED_MATCH"), scope)
            self.assertTrue(q1["counts_as_verified"], scope)
            self.assertFalse(any("passages only" in n for n in q1.get("notes", [])), scope)

    def test_statute_text_from_a_mirror_still_does_not_count_as_verified(self):
        q1 = self._batch_with_source(scope="statute_text", tier="MIRROR")["Q1"]
        self.assertIn(q1["status"], ("EXACT", "NORMALIZED_MATCH"))
        self.assertFalse(q1["counts_as_verified"])

    def test_unknown_scope_is_not_checkable(self):
        self.assertEqual(self._batch_with_source(scope="blog_post")["Q1"]["status"], "SOURCE_NOT_PRIMARY_TEXT")

    def test_authority_without_supplied_text_is_no_source_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch = verifier.check_batch(self.extraction, {}, Path(tmp))
        self.assertEqual({r["status"] for r in batch["quote_results"] if r["quote_id"] in ("Q1", "Q2")}, {"NO_SOURCE_TEXT"})

    def test_unreadable_source_is_reported_as_a_problem(self):
        with tempfile.TemporaryDirectory() as tmp:
            batch = verifier.check_batch(self.extraction, {"901 Ga. App. 12": {"path": "missing.txt"}}, Path(tmp))
        self.assertTrue(batch["problems"])
        self.assertEqual(batch["quote_results"][0]["status"], "NO_SOURCE_TEXT")


class CommandLine(unittest.TestCase):
    script = str(support.SCRIPTS / "verify_quote_exactness.py")

    def test_single_quote_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "s.txt"
            src.write_text(SOURCE, encoding="utf-8")
            proc = subprocess.run([sys.executable, "-B", self.script, "--quote", "may not consider matters", "--source", str(src)],
                                  capture_output=True, text=True, cwd=tmp)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(json.loads(proc.stdout)["status"], "EXACT")

    def test_unreadable_input_exits_2(self):
        proc = subprocess.run([sys.executable, "-B", self.script, "--quote", "x", "--source", "/nonexistent/source.txt"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 2)


if __name__ == "__main__":
    unittest.main()
