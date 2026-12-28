"""Tests for check_acts.py. CI does not run this file; run it by hand:

  python3 -m unittest sources/research/2026-12-22-verification-tools/test_check_acts.py

The act texts below are invented and shaped like pdftotext output of a Georgia act.
"""
import importlib.util, io, json, pathlib, tempfile, unittest
from contextlib import redirect_stdout

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("check_acts", HERE / "check_acts.py")
ca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ca)

ACT = """                                      AS PASSED
BE IT ENACTED BY THE GENERAL ASSEMBLY OF GEORGIA:
                                             SECTION 1.
1   Title 9 of the Official Code of Georgia Annotated is amended by revising Code Section
2   9-11-30, relating to depositions, as follows:
3    "9-11-30.
4        (a) A party may take a deposition as provided in Code Section 9-11-26."
                                                  H. B. 100
                                                    - 2 -
                                             SECTION 2-1.
1405   Said title is further amended in Code Section 9-11-9.1, relating to affidavits,
1406   by revising paragraph (8) as follows:
1407        "(8) Licensed dietitians;"
                                             SECTION 3.
5   Code Sections 15-5A-3 through 15-5A-5 are repealed.
"""


class ActSections(unittest.TestCase):
    def setUp(self):
        self.named, self.heads, self.ranges = ca.act_sections(ACT)

    def test_instruction_text_is_named(self):
        self.assertIn("9-11-30", self.named)

    def test_cross_reference_inside_quoted_text_is_not_named(self):
        # Detects counting a section the act only refers to as one it amends.
        self.assertNotIn("9-11-26", self.named)

    def test_quoted_heading_is_found(self):
        self.assertIn("9-11-30", self.heads)

    def test_hyphenated_part_number_and_four_digit_line_numbers(self):
        # Detects the miss of HB 185's "SECTION 2-1." found on 2026-12-28.
        self.assertIn("9-11-9.1", self.named)

    def test_range_is_kept(self):
        self.assertIn(("15-5A-3", "15-5A-5"), self.ranges)


class LineCites(unittest.TestCase):
    def test_shorthand_after_full_citation(self):
        self.assertEqual(ca.line_cites("§§ 15-5A-3 and -4 govern"), {"15-5A-3", "15-5A-4"})

    def test_line_without_section_sign_counts(self):
        self.assertEqual(ca.line_cites("| Sentencing | 17-10-3.2, 17-10-21 |"), {"17-10-3.2", "17-10-21"})

    def test_leading_zero_is_not_a_section(self):
        self.assertEqual(ca.line_cites("dated 03-03-26"), set())


class Check(unittest.TestCase):
    def run_check(self, skill_text):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            (d / "data" / "text").mkdir(parents=True)
            (d / "data" / "text" / "HB100.txt").write_text(ACT, encoding="utf-8")
            (d / "data" / "acts.json").write_text(json.dumps([{
                "bill": "HB 100", "act": "123", "signed": "2026-05-01", "effective": "2026-07-01",
                "caption": "Civil practice; depositions; revise", "url": "", "text": "HB100.txt"}]))
            (d / "skills" / "ga-x" / "evals").mkdir(parents=True)
            (d / "skills" / "ga-x" / "SKILL.md").write_text(skill_text, encoding="utf-8")
            (d / "skills" / "ga-x" / "evals" / "cases.md").write_text("§ 15-5A-4 invented", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                return ca.check(d / "data", d / "skills")

    def test_unnamed_act_is_reported(self):
        rows = self.run_check("Depositions: O.C.G.A. § 9-11-30.")
        self.assertEqual([(r["section"], r["skill_names_act"]) for r in rows], [("9-11-30", False)])

    def test_named_act_is_recognised(self):
        rows = self.run_check("§ 9-11-30, as amended by H.B. 100 (2026).")
        self.assertTrue(rows[0]["skill_names_act"])

    def test_evals_folder_is_skipped(self):
        # The fixture in evals/ cites § 15-5A-4, inside the repealed range; it must not be reported.
        rows = self.run_check("Nothing cited here.")
        self.assertEqual(rows, [])

    def test_range_match(self):
        rows = self.run_check("Business court: § 15-5A-4.")
        self.assertEqual(rows[0]["how"], "range 15-5A-3 through 15-5A-5")


class Detail(unittest.TestCase):
    XML = ("<a:Caption>Courts; revise</a:Caption><a:DocumentType>HB</a:DocumentType><a:Number>100</a:Number>"
           "<a:Suffix></a:Suffix><a:LegislationType>GEN</a:LegislationType>"
           "<a:LatestVersion><a:Description>HB 100/AP</a:Description><a:Url>https://www.legis.ga.gov/api/x</a:Url>"
           "</a:LatestVersion><a:StatusListing><a:Code>EFF</a:Code><a:Date>2026-07-01T23:59:59</a:Date>"
           "<a:Description>Effective Date</a:Description></a:StatusListing><a:StatusListing><a:Code>Signed Gov"
           "</a:Code><a:Date>2026-05-01T23:59:59</a:Date><a:Description>Act 123</a:Description></a:StatusListing>")

    def test_signed_general_act_is_kept(self):
        rec = ca.parse_detail(self.XML)
        self.assertEqual(ca.signed_act(rec, 2026), ("123", "2026-05-01", "2026-07-01"))

    def test_veto_and_other_year_are_dropped(self):
        self.assertIsNone(ca.signed_act(ca.parse_detail(self.XML.replace("Act 123", "Veto 5")), 2026))
        self.assertIsNone(ca.signed_act(ca.parse_detail(self.XML), 2025))


if __name__ == "__main__":
    unittest.main()
