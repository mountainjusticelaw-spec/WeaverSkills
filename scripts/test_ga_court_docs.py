"""Regression tests for the two scripts bundled with the imported ga-court-docs skills.

Upstream (codearranger/claude-legal @ ff9c340) ships a pytest suite for ten other
states' calendars but none for Georgia, so these cases were written for the firm.
Expected dates were computed by hand from the rules the script claims to implement
(O.C.G.A. § 1-3-1(d)(3) via § 9-11-6(a); § 9-11-6(e); the predictable § 1-4-1
holidays), not by running the script. Each date's weekday is noted so a reader can
check it against a calendar.

The year-based cases cover the firm's repair of an upstream defect (upstream
added fixed day counts such as 2,191 for six years, landing a day early); see
skills/legal/ga-deadlines/CHANGES.md.
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import io
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEGAL = ROOT / "skills" / "legal"
CALENDAR = LEGAL / "ga-deadlines" / "scripts" / "case-calendar.py"
FORMAT_CHECK = LEGAL / "ga-statewide-format" / "scripts" / "format-check.py"


def load(path: Path, name: str):
    sys.dont_write_bytecode = True  # never leave __pycache__ inside a distributed package
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # dataclasses with postponed annotations look the module up here
    spec.loader.exec_module(module)
    return module


D = dt.date


@unittest.skipUnless(CALENDAR.is_file(), "ga-deadlines package not present")
class GeorgiaCalendarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cal = load(CALENDAR, "ga_case_calendar")

    def rule(self, start, key, mail=False):
        return self.cal.compute_rule(start, key, mail)[0]

    # --- holiday table (predictable § 1-4-1 days) ---
    def test_2026_predictable_holidays(self):
        expected = {
            D(2026, 1, 1),    # Thu  New Year's Day
            D(2026, 1, 19),   # Mon  King Day (3rd Monday)
            D(2026, 5, 25),   # Mon  Memorial Day (last Monday)
            D(2026, 6, 19),   # Fri  Juneteenth
            D(2026, 7, 3),    # Fri  Independence Day observed (July 4 is a Saturday)
            D(2026, 9, 7),    # Mon  Labor Day
            D(2026, 10, 12),  # Mon  Columbus Day (2nd Monday)
            D(2026, 11, 11),  # Wed  Veterans Day
            D(2026, 11, 26),  # Thu  Thanksgiving
            D(2026, 11, 27),  # Fri  day after Thanksgiving
            D(2026, 12, 25),  # Fri  Christmas
        }
        self.assertEqual(self.cal.ga_holidays(2026), expected)

    def test_saturday_new_year_observed_prior_friday(self):
        # January 1, 2028 is a Saturday, so it is observed Friday, December 31,
        # 2027 (filed under 2028 by ga_holidays). Reported by Bugbot on PR #21.
        self.assertIn(D(2027, 12, 31), self.cal.ga_holidays(2028))
        self.assertFalse(self.cal.is_court_day(D(2027, 12, 31)))
        self.assertEqual(self.cal.add_calendar_days(D(2027, 12, 21), 10), D(2028, 1, 3))
        self.assertEqual(self.rule(D(2026, 12, 31), "sol-defamation"), D(2028, 1, 3))

    def test_floating_state_holidays_are_not_computed(self):
        # Documented limitation: proclamation-driven days (deferred Washington's
        # Birthday, the April "State Holiday") are absent, so December 24 counts
        # as a court day. Verify against the Governor's proclamation for the year.
        self.assertTrue(self.cal.is_court_day(D(2026, 12, 24)))  # Thu

    # --- periods of 7 days or more ---
    def test_answer_due_plain(self):
        self.assertEqual(self.rule(D(2026, 11, 17), "answer-due"), D(2026, 12, 17))  # Tue -> Thu

    def test_answer_due_rolls_past_thanksgiving_and_weekend(self):
        # 30 days from Tue Oct 27 is Thu Nov 26 (holiday); Fri 27 holiday; Sat/Sun; -> Mon Nov 30
        self.assertEqual(self.rule(D(2026, 10, 27), "answer-due"), D(2026, 11, 30))

    def test_rolls_past_saturday_observed_independence_day(self):
        # 30 days from Wed Jun 3 is Fri Jul 3 (observed holiday) -> Mon Jul 6
        self.assertEqual(self.cal.compute_deadline(D(2026, 6, 3), 30, "calendar"), D(2026, 7, 6))

    def test_dispossessory_seven_days_over_christmas(self):
        # 7 days from Fri Dec 18 is Fri Dec 25 (holiday) -> Mon Dec 28
        self.assertEqual(self.rule(D(2026, 12, 18), "dispossessory-answer"), D(2026, 12, 28))

    # --- periods under 7 days exclude intermediate weekends and holidays ---
    def test_five_day_period_skips_weekend_and_thanksgiving(self):
        # From Fri Nov 20: Mon 23, Tue 24, Wed 25, (Thu 26, Fri 27 holidays), Mon 30, Tue Dec 1
        self.assertEqual(self.cal.compute_deadline(D(2026, 11, 20), 5, "calendar"), D(2026, 12, 1))

    # --- § 9-11-6(e) three days for mail or e-mail service ---
    def test_mail_service_adds_three_days_before_rollover(self):
        # 30 + 3 = 33 days from Mon Nov 2 is Sat Dec 5 -> Mon Dec 7
        self.assertEqual(self.rule(D(2026, 11, 2), "rfp-response", mail=True), D(2026, 12, 7))

    def test_mail_service_not_applied_to_backward_periods(self):
        with_mail = self.rule(D(2026, 12, 30), "sj-motion-before-hearing", mail=True)
        without = self.rule(D(2026, 12, 30), "sj-motion-before-hearing")
        self.assertEqual(with_mail, without)

    def test_mail_service_only_extends_periods_after_service_of_a_paper(self):
        # Answer, appeal, and post-judgment motions run from process or entry of judgment.
        for key in ("answer-due", "notice-of-appeal", "motion-new-trial", "dispossessory-answer",
                    "interrogatory-response-with-summons", "garnishment-claim"):
            with self.subTest(rule=key):
                self.assertEqual(self.rule(D(2026, 11, 2), key, mail=True), self.rule(D(2026, 11, 2), key))
        self.assertTrue(self.cal.compute_rule(D(2026, 11, 2), "motion-response", True)[1])
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2026-11-02", "--rule", "answer-due",
                                 "--mail-service"], capture_output=True, text=True)
        self.assertIn("--mail-service ignored", result.stdout)
        self.assertNotIn("+3 days added", result.stdout)

    # --- backward periods ---
    def test_backward_period_rolls_earlier(self):
        # 30 days before Mon Dec 28 is Sat Nov 28; the script steps back past
        # Fri 27 and Thu 26 (holidays) to Wed Nov 25. Earlier is the safe
        # direction for an "at least 30 days before" requirement.
        self.assertEqual(self.rule(D(2026, 12, 28), "sj-motion-before-hearing"), D(2026, 11, 25))

    # --- year-based periods (upstream added fixed day counts; repaired) ---
    def test_six_year_sol_lands_on_anniversary(self):
        # Six years from Fri Mar 15, 2019 is Sat Mar 15, 2025 -> Mon Mar 17, 2025.
        # Upstream returned Fri Mar 14, 2025, a day short.
        self.assertEqual(self.rule(D(2019, 3, 15), "sol-credit-card"), D(2025, 3, 17))

    def test_one_year_sol_across_leap_day(self):
        # One year from Mon Mar 1, 2027 is Wed Mar 1, 2028 (upstream: Tue Feb 29).
        self.assertEqual(self.rule(D(2027, 3, 1), "sol-fdcpa"), D(2028, 3, 1))

    def test_dormancy_seven_years(self):
        # Seven years from Tue Jun 15, 2021 is Thu Jun 15, 2028 (a court day).
        self.assertEqual(self.rule(D(2021, 6, 15), "judgment-dormancy"), D(2028, 6, 15))

    def test_discovery_period_counts_six_calendar_months(self):
        # Six months from Mon Mar 1, 2027 is Wed Sep 1, 2027; 180 days was Sat Aug 28.
        self.assertEqual(self.rule(D(2027, 3, 1), "discovery-period"), D(2027, 9, 1))
        # From Mon Aug 31, 2026 the sixth month has 28 days: Sun Feb 28, 2027 -> Mon Mar 1.
        self.assertEqual(self.rule(D(2026, 8, 31), "discovery-period"), D(2027, 3, 1))
        # Across a leap year: Tue Aug 31, 2027 -> Tue Feb 29, 2028.
        self.assertEqual(self.rule(D(2027, 8, 31), "discovery-period"), D(2028, 2, 29))

    def test_discovery_period_when_no_answer_is_filed(self):
        # USCR 5.1: service Mon Mar 1, 2027; 30 days -> Wed Mar 31; six months -> Thu Sep 30, 2027.
        self.assertEqual(self.rule(D(2027, 3, 1), "discovery-period-no-answer"), D(2027, 9, 30))
        # Service Thu Oct 1, 2026: day 30 is Sat Oct 31 -> Mon Nov 2; six months -> Sun May 2 -> Mon May 3, 2027.
        self.assertEqual(self.rule(D(2026, 10, 1), "discovery-period-no-answer"), D(2027, 5, 3))
        self.assertIn("USCR 5.1", self.cal.RULES["discovery-period"][3])

    def test_garnishment_cites_the_current_chapter(self):
        auth = self.cal.RULES["garnishment-claim"][3]
        self.assertIn("18-4-20", auth)
        self.assertNotIn("18-4-93", auth)

    def test_leap_day_start_into_a_leap_year_keeps_february_29_without_warning(self):
        # Four years from Thu Feb 29, 2024 is Tue Feb 29, 2028 (a court day): no move, no note.
        self.assertEqual(self.rule(D(2024, 2, 29), "sol-open-account"), D(2028, 2, 29))
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2024-02-29", "--rule", "sol-open-account"],
                                capture_output=True, text=True, check=True)
        self.assertNotIn("starts on February 29", result.stdout)

    def test_leap_day_start_counts_to_march_first_and_warns(self):
        # Feb 29, 2024 + 1 year -> Mar 1, 2025 (a Saturday) -> Mon Mar 3, 2025.
        self.assertEqual(self.rule(D(2024, 2, 29), "sol-fdcpa"), D(2025, 3, 3))
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2024-02-29", "--rule", "sol-fdcpa"],
                                capture_output=True, text=True, check=True)
        self.assertIn("starts on February 29", result.stdout)

    def test_every_year_rule_is_a_named_rule(self):
        self.assertLessEqual(set(self.cal.YEAR_RULES), set(self.cal.RULES))

    # --- command-line behaviour ---
    def test_cli_unknown_rule_exits_2(self):
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2026-11-17", "--rule", "nope"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)

    def test_cli_bad_date_exits_2(self):
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "11/17/2026", "--days", "30"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)

    def test_cli_rule_output_names_authority(self):
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2026-11-17", "--rule", "answer-due"],
                                capture_output=True, text=True, check=True)
        self.assertIn("Thursday, December 17, 2026", result.stdout)
        self.assertIn("O.C.G.A. § 9-11-12(a)", result.stdout)


W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PR = "http://schemas.openxmlformats.org/package/2006/relationships"


def make_docx(path: Path, *, width=12240, height=15840, margin=1440, size=24, line=480,
              footer: str | None = "Motion — Civil Action File No. 1 Page {PAGE} of {NUMPAGES}",
              color: str | None = None, line_numbers=False, second_section: str | None = None,
              orphan_footer=False, direct=True, styles: str | None = None) -> Path:
    """Synthetic .docx. `second_section` is extra sectPr content for a trailing section
    (the first section then sits in the last paragraph's pPr); `direct=False` leaves
    spacing and size to `styles` (a styles.xml body)."""
    ln = '<w:lnNumType w:countBy="1" w:restart="newPage"/>' if line_numbers else ""
    rpr = '<w:rFonts w:ascii="Times New Roman"/>' + (f'<w:sz w:val="{size}"/>' if direct else "") + (
        f'<w:color w:val="{color}"/>' if color else "")
    ppr = f'<w:pPr><w:spacing w:line="{line}" w:lineRule="auto"/></w:pPr>' if direct else ""
    para = f'<w:p>{ppr}<w:r><w:rPr>{rpr}</w:rPr><w:t>Body</w:t></w:r></w:p>'
    fref = '<w:footerReference w:type="default" r:id="rIdF1"/>' if footer is not None and not orphan_footer else ""
    sect = (f'{fref}<w:pgSz w:w="{width}" w:h="{height}"/>'
            f'<w:pgMar w:top="{margin}" w:right="{margin}" w:bottom="{margin}" w:left="{margin}"/>{ln}')
    if second_section is None:
        body = f'{para * 3}<w:sectPr>{sect}</w:sectPr>'
    else:
        body = (f'{para * 2}<w:p><w:pPr><w:sectPr>{sect}</w:sectPr></w:pPr></w:p>{para}'
                f'<w:sectPr>{second_section}</w:sectPr>')
    document = f'<w:document xmlns:w="{W}" xmlns:r="{R}"><w:body>{body}</w:body></w:document>'
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", document)
        if styles is not None:
            zf.writestr("word/styles.xml", f'<w:styles xmlns:w="{W}">{styles}</w:styles>')
        if footer is not None and not orphan_footer:
            zf.writestr("word/_rels/document.xml.rels",
                        f'<Relationships xmlns="{PR}"><Relationship Id="rIdF1" Type="{R}/footer" '
                        'Target="footer1.xml"/></Relationships>')
        if footer is not None:
            runs = ""
            for chunk in footer.replace("{", "|{").replace("}", "}|").split("|"):
                if chunk in ("{PAGE}", "{NUMPAGES}"):
                    runs += f'<w:r><w:instrText>{chunk.strip("{}")}</w:instrText></w:r>'
                elif chunk:
                    runs += f'<w:r><w:t xml:space="preserve">{chunk}</w:t></w:r>'
            zf.writestr("word/footer1.xml", f'<w:ftr xmlns:w="{W}"><w:p>{runs}</w:p></w:ftr>')
    return path


@unittest.skipUnless(FORMAT_CHECK.is_file(), "ga-statewide-format package not present")
class GeorgiaFormatCheckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fc = load(FORMAT_CHECK, "ga_format_check")

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def statuses(self, path: Path) -> dict[str, str]:
        return {r.name: r.status for r in self.fc.run_checks(path)}

    def test_baseline_document_passes(self):
        result = self.statuses(make_docx(self.dir / "ok.docx"))
        self.assertEqual(set(result.values()), {"PASS"}, result)

    def test_each_baseline_departure_fails(self):
        cases = {
            "Paper size": dict(width=11906, height=16838),  # A4
            "Margins": dict(margin=720),                     # 0.5 inch
            "Font size": dict(size=20),                      # 10 pt
            "Line spacing": dict(line=240),                  # single
            "Footer pagination": dict(footer=None),
        }
        for check, kwargs in cases.items():
            with self.subTest(check=check):
                result = self.statuses(make_docx(self.dir / f"{check}.docx", **kwargs))
                self.assertEqual(result[check], "FAIL", result)

    def test_page_without_total_fails(self):
        result = self.statuses(make_docx(self.dir / "p.docx", footer="Motion Page {PAGE}"))
        self.assertEqual(result["Footer pagination"], "FAIL")

    def test_colored_text_is_flagged(self):
        result = self.statuses(make_docx(self.dir / "c.docx", color="FF0000"))
        self.assertIn(result["No color markings"], {"WARN", "FAIL"})

    def test_line_numbering_is_not_checked(self):
        # ga-quality-check says the script validates "continuous line numbering";
        # it does not. A document without <w:lnNumType> still passes every check.
        result = self.statuses(make_docx(self.dir / "noln.docx", line_numbers=False))
        self.assertEqual(set(result.values()), {"PASS"})

    def test_non_docx_and_missing_file_fail_cleanly(self):
        (self.dir / "x.pdf").write_bytes(b"%PDF")
        self.assertEqual(self.fc.run_checks(self.dir / "x.pdf")[0].status, "FAIL")
        self.assertEqual(self.fc.run_checks(self.dir / "missing.docx")[0].status, "FAIL")

    def test_cli_exit_codes(self):
        ok = make_docx(self.dir / "ok.docx")
        bad = make_docx(self.dir / "bad.docx", margin=720)
        run = lambda p: subprocess.run([sys.executable, "-I", str(FORMAT_CHECK), str(p)], capture_output=True, text=True)
        self.assertEqual(run(ok).returncode, 0)
        self.assertEqual(run(bad).returncode, 1)

    # --- Codex review findings on PR #21 (2026-11-25) ---
    LETTER_SECTION = ('<w:footerReference w:type="default" r:id="rIdF1"/><w:pgSz w:w="12240" w:h="15840"/>'
                      '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/>')

    def test_every_section_is_checked(self):
        ok = self.statuses(make_docx(self.dir / "two.docx", second_section=self.LETTER_SECTION))
        self.assertEqual(set(ok.values()), {"PASS"}, ok)
        a4 = self.LETTER_SECTION.replace('w:w="12240" w:h="15840"', 'w:w="11906" w:h="16838"')
        self.assertEqual(self.statuses(make_docx(self.dir / "a4.docx", second_section=a4))["Paper size"], "FAIL")
        narrow = self.LETTER_SECTION.replace('w:left="1440"', 'w:left="720"')
        self.assertEqual(self.statuses(make_docx(self.dir / "m.docx", second_section=narrow))["Margins"], "FAIL")

    def test_orphaned_footer_part_does_not_pass(self):
        result = self.statuses(make_docx(self.dir / "orphan.docx", orphan_footer=True))
        self.assertEqual(result["Footer pagination"], "FAIL", result)

    def test_inherited_styles_are_resolved(self):
        single_10pt = ('<w:docDefaults><w:rPrDefault><w:rPr><w:sz w:val="20"/></w:rPr></w:rPrDefault>'
                       '<w:pPrDefault><w:pPr><w:spacing w:line="240" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
                       '</w:docDefaults>')
        bad = self.statuses(make_docx(self.dir / "s1.docx", direct=False, styles=single_10pt))
        self.assertEqual((bad["Line spacing"], bad["Font size"]), ("FAIL", "FAIL"), bad)
        normal = ('<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:pPr>'
                  '<w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:rPr><w:sz w:val="24"/></w:rPr></w:style>')
        good = self.statuses(make_docx(self.dir / "s2.docx", direct=False, styles=single_10pt + normal))
        self.assertEqual((good["Line spacing"], good["Font size"]), ("PASS", "PASS"), good)
        none = self.statuses(make_docx(self.dir / "s3.docx", direct=False))  # Word default: single, 10 pt
        self.assertEqual((none["Line spacing"], none["Font size"]), ("FAIL", "FAIL"), none)

    def test_navy_text_is_a_color_marking(self):
        for navy in ("000080", "00008B"):
            result = self.statuses(make_docx(self.dir / f"{navy}.docx", color=navy))
            self.assertNotEqual(result["No color markings"], "PASS", navy)

    def test_malformed_docx_fails_cleanly(self):
        (self.dir / "trunc.docx").write_bytes(b"PK\x03\x04 not really a zip")
        self.assertEqual(self.fc.run_checks(self.dir / "trunc.docx")[0].status, "FAIL")
        with zipfile.ZipFile(self.dir / "badxml.docx", "w") as zf:
            zf.writestr("word/document.xml", "<w:document")
        r = self.fc.run_checks(self.dir / "badxml.docx")
        self.assertEqual((r[0].name, r[0].status), ("Structure", "FAIL"))
        run = subprocess.run([sys.executable, "-I", str(FORMAT_CHECK), str(self.dir / "badxml.docx")],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 1)
        self.assertNotIn("Traceback", run.stderr)

    def test_identical_copies_in_every_package(self):
        copies = sorted(LEGAL.glob("*/scripts/format-check.py"))
        self.assertEqual(len(copies), 6)
        self.assertEqual({p.read_bytes() for p in copies}, {FORMAT_CHECK.read_bytes()})


if __name__ == "__main__":
    unittest.main()
