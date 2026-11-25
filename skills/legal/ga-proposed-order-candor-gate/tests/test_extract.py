"""Tests for scripts/extract_and_parse_cites.py. Fixtures are invented."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import support
from support import extractor


def warn_codes(extraction: dict) -> set[str]:
    return {w["code"] for w in extraction["warnings"]}


class DefectiveOrderExtraction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = support.read_text(support.DEFECTIVE_ORDER)
        cls.e = extractor.build(cls.text, record_index=support.record_index())

    def test_source_hash_matches_text(self):
        self.assertEqual(self.e["source_sha256"], hashlib.sha256(self.text.encode("utf-8")).hexdigest())
        self.assertEqual(self.e["source_chars"], len(self.text))

    def test_authority_keys(self):
        keys = [a["key"] for a in self.e["authorities"]]
        self.assertEqual(
            keys,
            ["901 Ga. App. 12", "902 Ga. 340", "903 Ga. App. 77", "904 Ga. App. 5", "905 Ga. App. 210",
             "Ct. App. R. 7", "OCGA 9-11-12", "OCGA 9-15-14"],
        )

    def test_court_hints(self):
        hints = {a["key"]: a.get("court_hint") for a in self.e["authorities"] if a["type"] == "case"}
        self.assertEqual(hints["902 Ga. 340"], "Supreme Court of Georgia")
        for key in ("901 Ga. App. 12", "903 Ga. App. 77", "904 Ga. App. 5", "905 Ga. App. 210"):
            self.assertEqual(hints[key], "Court of Appeals of Georgia")

    def test_hallucinated_case_is_still_extracted(self):
        # The gate must see the cite so that the ledger can fail it; the extractor never drops a cite.
        calloway = [a for a in self.e["authorities"] if a["key"] == "905 Ga. App. 210"]
        self.assertEqual(len(calloway), 1)
        self.assertEqual(calloway[0]["case_name"], "Calloway Freight v. Dunmore")

    def test_short_cite_and_id_resolve_to_the_right_authority(self):
        short = self.e["short_cites"][0]
        self.assertEqual(short["key"], "901 Ga. App. 12")
        self.assertEqual(self.e["id_cites"][0]["key"], "902 Ga. 340")
        self.assertEqual(self.e["id_cites"][0]["pinpoint"], "345")

    def test_statutes_and_rules(self):
        statutes = {s["key"]: s for s in self.e["statutes"]}
        self.assertEqual(set(statutes), {"OCGA 9-11-12", "OCGA 9-15-14"})
        self.assertEqual(statutes["OCGA 9-11-12"]["subsections"], ["(b)", "(c)"])
        self.assertEqual(self.e["rules"][0]["key"], "Ct. App. R. 7")

    def test_quote_attribution(self):
        quotes = {q["id"]: q for q in self.e["quotes"]}
        self.assertEqual(len(quotes), 4)
        self.assertEqual(quotes["Q1"]["authority_key"], "901 Ga. App. 12")
        self.assertEqual(quotes["Q2"]["authority_key"], "904 Ga. App. 5")
        self.assertIsNone(quotes["Q3"]["authority_key"])
        self.assertTrue(quotes["Q3"]["block"])
        self.assertEqual(quotes["Q4"]["record_cite_id"], "RC5")
        self.assertIsNone(quotes["Q4"]["authority_key"])

    def test_record_cites(self):
        pages = {r["id"]: (r["prefix"], r["page"]) for r in self.e["record_cites"]}
        self.assertEqual(pages["RC1"], ("R", 4))
        self.assertEqual(pages["RC4"], ("R", 999))
        self.assertEqual(pages["RC5"], ("T", 12))
        self.assertEqual(self.e["record_cites"][4]["end_page"], 14)

    def test_expected_warnings(self):
        self.assertEqual(warn_codes(self.e), {"RECORD_CITE_OUT_OF_RANGE", "UNATTRIBUTED_QUOTE"})
        for w in self.e["warnings"]:
            self.assertEqual(w["severity"], "blocking")

    def test_no_record_index_means_no_range_warning(self):
        e = extractor.build(self.text)
        self.assertNotIn("RECORD_CITE_OUT_OF_RANGE", warn_codes(e))


class CleanOrderExtraction(unittest.TestCase):
    def test_clean_order_has_no_warnings(self):
        e = support.extract(support.CLEAN_ORDER)
        self.assertEqual(e["warnings"], [])
        self.assertEqual([a["key"] for a in e["authorities"]], ["901 Ga. App. 12", "903 Ga. App. 77", "OCGA 9-11-12"])
        self.assertEqual(e["quotes"][0]["authority_key"], "901 Ga. App. 12")


class CoverageChecks(unittest.TestCase):
    """The extractor must say so when it probably missed a citation."""

    def test_old_two_part_code_section_is_flagged(self):
        e = extractor.build("The Court applies Code Ann. § 105-2001 here.")
        self.assertIn("COVERAGE_MISMATCH_STATUTES", warn_codes(e))

    def test_bare_section_symbol_is_flagged(self):
        e = extractor.build("The Court applies § 9-11-12 here.")
        self.assertIn("COVERAGE_MISMATCH_STATUTES", warn_codes(e))

    def test_multiple_section_cite_is_not_flagged(self):
        e = extractor.build("See O.C.G.A. §§ 9-11-12 and 9-11-56 (c).")
        self.assertNotIn("COVERAGE_MISMATCH_STATUTES", warn_codes(e))
        self.assertEqual({s["key"] for s in e["statutes"]}, {"OCGA 9-11-12", "OCGA 9-11-56"})

    def test_constitution_and_statute_together_are_not_flagged(self):
        e = extractor.build("Ga. Const. of 1983, Art. I, § I, ¶ I; O.C.G.A. § 9-15-14 (b).")
        self.assertNotIn("COVERAGE_MISMATCH_STATUTES", warn_codes(e))

    def test_uncited_case_name_is_flagged(self):
        e = extractor.build("Smith v. Jones requires the Court to dismiss the claim, and so the Court does.")
        self.assertIn("UNCITED_CASE_NAME", warn_codes(e))

    def test_empty_document_finds_nothing(self):
        e = extractor.build("The Court has considered the motion and rules as follows.")
        self.assertEqual(e["authorities"], [])
        self.assertEqual(e["quotes"], [])
        self.assertEqual(e["record_cites"], [])


class QuotationThreshold(unittest.TestCase):
    def test_short_quote_below_threshold_is_ignored(self):
        e = extractor.build('The Court noted "plain error" in Smith v. Jones, 901 Ga. App. 1 (2019).')
        self.assertEqual(e["quotes"], [])

    def test_long_quote_without_cite_is_unattributed(self):
        e = extractor.build('The Court holds that "every defense not raised in the first responsive pleading is lost forever" today.')
        self.assertEqual(len(e["quotes"]), 1)
        self.assertIn("UNATTRIBUTED_QUOTE", warn_codes(e))

    def test_threshold_is_configurable(self):
        text = 'The Court noted "plain error here" in Smith v. Jones, 901 Ga. App. 1 (2019).'
        self.assertEqual(extractor.build(text, min_quote_words=6)["quotes"], [])
        self.assertEqual(len(extractor.build(text, min_quote_words=3)["quotes"]), 1)


class CourtHints(unittest.TestCase):
    """The court the citation names decides whether Court of Appeals Rule 33.2 applies, so it must not be lost."""

    def hint(self, cite: str):
        return extractor.build(f"The motion is granted. {cite}\n")["cases"][0]["court_hint"]

    def test_georgia_court_of_appeals_parenthetical_without_a_georgia_reporter(self):
        for court in ("Ga. Ct. App.", "Ga. App.", "Ga. Court of Appeals"):
            self.assertEqual(self.hint(f"Alpha v. One, 2026 WL 12345 ({court} 2026)"), "Court of Appeals of Georgia", court)

    def test_georgia_supreme_court_parenthetical(self):
        for court in ("Ga.", "Ga. Sup. Ct.", "Ga. Supreme Court"):
            self.assertEqual(self.hint(f"Gamma v. Delta, 2025 WL 99 ({court} 2025)"), "Supreme Court of Georgia", court)

    def test_parallel_regional_reporter_with_a_court_parenthetical(self):
        self.assertEqual(self.hint("Alpha v. One, 800 S.E.2d 100 (Ga. Ct. App. 2018)"), "Court of Appeals of Georgia")

    def test_other_courts_keep_the_text_the_citation_gave(self):
        self.assertEqual(self.hint("Eps v. Zeta, 2025 WL 98 (N.D. Ga. 2025)"), "N.D. Ga.")
        self.assertEqual(self.hint("Eps v. Zeta, 2025 WL 97 (Fla. Dist. Ct. App. 2020)"), "Fla. Dist. Ct. App.")
        self.assertEqual(self.hint("Eps v. Zeta, 2025 WL 96 (Ga. State Ct. 2020)"), "Ga. State Ct.")

    def test_no_court_anywhere_leaves_the_hint_empty(self):
        self.assertIsNone(self.hint("Eta v. Theta, 2025 WL 5 (2025)"))

    def test_reporter_hint_still_wins_when_the_citation_names_a_georgia_reporter(self):
        self.assertEqual(self.hint("Alpha v. One, 300 Ga. App. 10 (2020)"), "Court of Appeals of Georgia")
        self.assertEqual(self.hint("Alpha v. One, 300 Ga. 10 (2020)"), "Supreme Court of Georgia")


class ShortCiteResolution(unittest.TestCase):
    TWO_CASES = ("Alpha v. One, 300 Ga. 10, 12 (2020). Beta v. Two, 300 Ga. 20, 22 (2021).\n\n")

    def shorts(self, tail: str):
        e = extractor.build(self.TWO_CASES + tail)
        return e, e["short_cites"]

    def test_short_name_picks_the_case_when_volume_and_reporter_are_shared(self):
        e, shorts = self.shorts("The rule is settled. See Beta, 300 Ga. at 22. Alpha, 300 Ga. at 11.\n")
        self.assertEqual([s["key"] for s in shorts], ["300 Ga. 20", "300 Ga. 10"])
        self.assertNotIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_a_short_cite_with_no_name_is_ambiguous_when_two_cases_share_the_volume(self):
        e, shorts = self.shorts("The rule is settled. 300 Ga. at 22.\n")
        self.assertIsNone(shorts[0]["resolved_to"])
        self.assertIsNone(shorts[0]["key"])
        warning = next(w for w in e["warnings"] if w["code"] == "SHORT_CITE_AMBIGUOUS")
        self.assertEqual(warning["severity"], "blocking")
        self.assertIn("300 Ga. 10", warning["detail"])
        self.assertIn("300 Ga. 20", warning["detail"])

    def test_two_full_cites_to_the_same_case_are_one_candidate(self):
        e = extractor.build("Alpha v. One, 300 Ga. 10, 12 (2020).\n\nAlpha v. One, 300 Ga. 10, 15 (2020).\n\nSee Alpha, 300 Ga. at 11.\n")
        short = e["short_cites"][0]
        self.assertEqual(short["candidates"], ["300 Ga. 10"])
        self.assertEqual(short["key"], "300 Ga. 10")
        self.assertEqual(short["resolved_to"], "C2", "the nearest earlier full cite of the case")
        self.assertNotIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_a_repeated_full_cite_does_not_hide_a_real_ambiguity(self):
        e = extractor.build("Alpha v. One, 300 Ga. 10, 12 (2020).\n\nAlpha v. One, 300 Ga. 10, 15 (2020). Beta v. Two, 300 Ga. 20, 22 (2021).\n\n300 Ga. at 22.\n")
        self.assertEqual(e["short_cites"][0]["candidates"], ["300 Ga. 10", "300 Ga. 20"])
        self.assertIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_a_name_that_matches_neither_case_is_ambiguous_not_a_guess(self):
        e, shorts = self.shorts("The rule is settled. See Gamma, 300 Ga. at 22.\n")
        self.assertIsNone(shorts[0]["resolved_to"])
        self.assertIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_a_single_candidate_still_resolves(self):
        e = extractor.build("Alpha v. One, 300 Ga. 10, 12 (2020).\n\nThe rule is settled. See Alpha, 300 Ga. at 11.\n")
        self.assertEqual(e["short_cites"][0]["key"], "300 Ga. 10")
        self.assertNotIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_a_quotation_after_an_ambiguous_short_cite_is_not_attributed_by_guess(self):
        e, _ = self.shorts('The court held "the party may not rely on any oral promise made before signing" (300 Ga. at 22).\n')
        self.assertIsNone(e["quotes"][0]["authority_key"])

    def test_id_after_an_unresolved_short_cite_does_not_borrow_an_earlier_authority(self):
        e, _ = self.shorts("The rule is settled. 300 Ga. at 22. Id. at 23.\n")
        self.assertIsNone(e["id_cites"][0]["resolved_to"])
        self.assertIn("ID_NO_ANTECEDENT", warn_codes(e))

    def test_id_after_a_resolved_short_cite_follows_it(self):
        e, _ = self.shorts("The rule is settled. See Beta, 300 Ga. at 22. Id. at 23.\n")
        self.assertEqual(e["id_cites"][0]["key"], "300 Ga. 20")

    def test_a_pinpoint_before_a_case_first_page_rules_that_case_out(self):
        e, shorts = self.shorts("The rule is settled. 300 Ga. at 11.\n")
        self.assertEqual(shorts[0]["key"], "300 Ga. 10")
        self.assertNotIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_a_name_that_fits_no_case_is_not_rescued_by_the_pinpoint(self):
        e, shorts = self.shorts("The rule is settled. See Gamma, 300 Ga. at 11.\n")
        self.assertIsNone(shorts[0]["resolved_to"])
        self.assertIn("SHORT_CITE_AMBIGUOUS", warn_codes(e))

    def test_the_ambiguity_warning_lists_the_candidates_on_the_short_cite(self):
        _, shorts = self.shorts("The rule is settled. 300 Ga. at 22.\n")
        self.assertEqual(shorts[0]["candidates"], ["300 Ga. 10", "300 Ga. 20"])

    def test_a_signal_is_not_part_of_the_short_name(self):
        _, shorts = self.shorts("The rule is settled. See also Beta, 300 Ga. at 22.\n")
        self.assertEqual(shorts[0]["short_name"], "Beta")

    def test_a_short_name_stops_at_the_end_of_the_previous_sentence(self):
        _, shorts = self.shorts("The rule is settled. Alpha, 300 Ga. at 11.\n")
        self.assertEqual(shorts[0]["short_name"], "Alpha")

    def test_id_follows_the_nearest_authority_even_when_an_earlier_id_exists(self):
        e = extractor.build(
            "Alpha v. One, 300 Ga. 10, 12 (2020). Id. at 13. See O.C.G.A. § 9-11-12 (b). Id. at 14.\n"
        )
        self.assertEqual([i["key"] for i in e["id_cites"]], ["300 Ga. 10", "OCGA 9-11-12"])


class TrailingParentheticals(unittest.TestCase):
    def cases(self, text: str):
        return extractor.build(text)["cases"]

    def test_collects_the_parentheticals_that_follow_the_cite(self):
        c = self.cases("Alpha v. One, 300 Ga. App. 10, 12 (2020) (physical precedent only) (Division 2).\n")[0]
        self.assertEqual(c["trailing_parentheticals"], ["physical precedent only", "Division 2"])

    def test_stops_at_the_first_text_that_is_not_a_parenthetical(self):
        c = self.cases("Alpha v. One, 300 Ga. App. 10 (2020), and the court agreed (physical precedent only).\n")[0]
        self.assertEqual(c["trailing_parentheticals"], [])

    def test_a_mark_after_the_next_cite_does_not_belong_to_the_first(self):
        first, second = self.cases("Alpha v. One, 300 Ga. App. 10 (2020). Beta v. Two, 301 Ga. App. 5 (2021) (physical precedent only).\n")
        self.assertEqual(first["trailing_parentheticals"], [])
        self.assertEqual(second["trailing_parentheticals"], ["physical precedent only"])

    def test_a_mark_after_a_parenthetical_that_cites_another_case_still_belongs_to_this_cite(self):
        for cite in ("(citing Gamma v. Three, 100 Ga. 5, 7 (1990))", "(citing Gamma v. Three, 100 Ga. 5)"):
            c = self.cases(f"Alpha v. One, 300 Ga. App. 10, 12 (2020) {cite} (physical precedent only).\n")[0]
            self.assertEqual(c["trailing_parentheticals"], ["physical precedent only"], cite)

    def test_a_mark_inside_a_parenthetical_that_cites_another_case_is_not_this_cites(self):
        c = self.cases("Alpha v. One, 300 Ga. App. 10, 12 (2020) (citing Gamma v. Three, 100 Ga. 5 (1990) (physical precedent only)).\n")[0]
        self.assertEqual(c["trailing_parentheticals"], [])

    def test_a_parenthetical_with_inner_parentheses_is_collected_whole(self):
        c = self.cases("Alpha v. One, 300 Ga. App. 10, 12 (2020) (physical precedent only under Ct. App. R. 33.2(a)(1)).\n")[0]
        self.assertEqual(c["trailing_parentheticals"], ["physical precedent only under Ct. App. R. 33.2(a)(1)"])

    def test_the_cited_case_in_a_citing_parenthetical_gets_its_own_mark(self):
        first, second = self.cases("Alpha v. One, 300 Ga. App. 10 (2020) (citing Gamma v. Three, 100 Ga. 5 (1990) (physical precedent only)).\n")
        self.assertEqual(first["trailing_parentheticals"], [])
        self.assertEqual(second["trailing_parentheticals"], ["physical precedent only"])

    def test_a_cite_with_no_parenthetical_has_an_empty_list(self):
        self.assertEqual(self.cases("Alpha v. One, 300 Ga. App. 10, 12.\n")[0]["trailing_parentheticals"], [])


class QuoteScanner(unittest.TestCase):
    CITE = " in Alpha v. One, 300 Ga. 10, 12 (2020).\n"

    def build(self, body: str):
        return extractor.build(body + self.CITE)

    def test_a_simple_curly_quotation_is_extracted(self):
        e = self.build("The court said “the party may not rely on any oral promise made before signing”")
        self.assertEqual(len(e["quotes"]), 1)
        self.assertEqual(e["quotes"][0]["authority_key"], "300 Ga. 10")

    def test_a_nested_curly_quotation_is_one_quotation_with_its_inner_marks(self):
        e = self.build("The court said “the party may not rely on “any oral promise” made before the writing was signed”")
        self.assertEqual(len(e["quotes"]), 1)
        text = e["quotes"][0]["text"]
        self.assertTrue(text.startswith("the party may not rely on"), text)
        self.assertIn("any oral promise", text)
        self.assertTrue(text.endswith("was signed"), text)
        self.assertNotIn("ODD_QUOTE_MARKS", warn_codes(e))

    def test_single_curly_marks_inside_a_double_quotation_stay_inside_it(self):
        e = self.build("The court said “the party may not rely on ‘any oral promise’ made before the writing was signed”")
        self.assertEqual(len(e["quotes"]), 1)
        self.assertIn("any oral promise", e["quotes"][0]["text"])

    def test_an_unclosed_curly_quotation_is_flagged_not_dropped_silently(self):
        e = self.build("The court said “the party may not rely on any oral promise made before the writing was signed")
        self.assertIn("ODD_QUOTE_MARKS", warn_codes(e))
        self.assertEqual(next(w for w in e["warnings"] if w["code"] == "ODD_QUOTE_MARKS")["severity"], "blocking")

    def test_a_closing_mark_with_no_opening_mark_is_flagged(self):
        e = self.build("The court said the party may not rely on any oral promise made before the writing was signed”")
        self.assertIn("ODD_QUOTE_MARKS", warn_codes(e))

    def test_an_unmatched_straight_mark_is_still_flagged(self):
        e = self.build('The court said "the party may not rely on any oral promise made before the writing was signed')
        self.assertIn("ODD_QUOTE_MARKS", warn_codes(e))

    def test_two_separate_quotations_in_one_paragraph_are_both_found(self):
        e = self.build("The court said “the party may not rely on any oral promise” and also “a written contract controls over earlier talk”")
        self.assertEqual(len(e["quotes"]), 2)

    def test_a_straight_pair_still_works(self):
        e = self.build('The court said "the party may not rely on any oral promise made before signing"')
        self.assertEqual(len(e["quotes"]), 1)
        self.assertNotIn("ODD_QUOTE_MARKS", warn_codes(e))

    def test_a_curly_open_with_a_straight_close_is_still_one_quotation(self):
        e = self.build('The court said “the party may not rely on any oral promise made before signing"')
        self.assertEqual(len(e["quotes"]), 1)
        self.assertNotIn("ODD_QUOTE_MARKS", warn_codes(e))

    def test_apostrophes_are_not_quotation_marks(self):
        e = self.build("The pleader’s claim and the court’s order control, and the defendant’s reply is late")
        self.assertEqual(e["quotes"], [])
        self.assertNotIn("ODD_QUOTE_MARKS", warn_codes(e))


class CommandLine(unittest.TestCase):
    def test_cli_writes_json_and_matches_library(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "extraction.json"
            proc = subprocess.run(
                [sys.executable, "-B", str(support.SCRIPTS / "extract_and_parse_cites.py"),
                 str(support.FIXTURES / support.DEFECTIVE_ORDER),
                 "--record-index", str(support.FIXTURES / "record_index.json"), "--out", str(out)],
                capture_output=True, text=True, cwd=tmp,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            written = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual(written["source_sha256"], support.extract(support.DEFECTIVE_ORDER)["source_sha256"])
        self.assertEqual(len(written["authorities"]), 8)

    def test_cli_missing_file_exits_nonzero(self):
        proc = subprocess.run(
            [sys.executable, "-B", str(support.SCRIPTS / "extract_and_parse_cites.py"), "/nonexistent/order.txt"],
            capture_output=True, text=True,
        )
        self.assertNotEqual(proc.returncode, 0)


if __name__ == "__main__":
    unittest.main()
