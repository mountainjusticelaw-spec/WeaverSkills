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
