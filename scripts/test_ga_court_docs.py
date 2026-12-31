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
import re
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

    def test_supplied_holiday_rolls_a_deadline(self):
        # 2026 schedule (georgia.gov, read 2026-12-04): the spring "State Holiday"
        # was Good Friday, April 3, which the built-in set does not compute.
        # 30 days from Wed Mar 4, 2026 is Fri Apr 3.
        self.assertEqual(self.cal.compute_deadline(D(2026, 3, 4), 30, "calendar"), D(2026, 4, 3))
        try:
            self.cal.EXTRA_HOLIDAYS.add(D(2026, 4, 3))
            self.assertFalse(self.cal.is_court_day(D(2026, 4, 3)))
            self.assertEqual(self.cal.compute_deadline(D(2026, 3, 4), 30, "calendar"), D(2026, 4, 6))
        finally:
            self.cal.EXTRA_HOLIDAYS.clear()

    def test_cli_holiday_option_is_applied_and_reported(self):
        base = [sys.executable, "-I", str(CALENDAR), "--from", "2026-03-04", "--days", "30"]
        plain = subprocess.run(base, capture_output=True, text=True, check=True).stdout
        self.assertIn("Friday, April 03, 2026", plain)
        self.assertIn("floating", plain)  # says proclaimed days were not applied
        supplied = subprocess.run(base + ["--holiday", "2026-04-03", "--holiday", "2026-12-24"],
                                  capture_output=True, text=True, check=True).stdout
        self.assertIn("Monday, April 06, 2026", supplied)
        self.assertIn("2026-04-03", supplied)
        self.assertIn("2026-12-24", supplied)
        bad = subprocess.run(base + ["--holiday", "April 3"], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)

    def test_published_floating_day_is_warned_not_applied(self):
        # Detects a published 2027 closing (Good Friday, March 26; team.georgia.gov,
        # read 2026-12-30) passing silently: 30 days from Wed Feb 24, 2027 is
        # Fri Mar 26. The printed deadline must stay unchanged (the day is not
        # applied) and a WARNING must name the day and the later date.
        base = [sys.executable, "-I", str(CALENDAR), "--from", "2027-02-24", "--rule", "answer-due",
                "--as-of", "2026-12-30"]
        plain = subprocess.run(base, capture_output=True, text=True, check=True).stdout
        self.assertIn("Deadline: Friday, March 26, 2027", plain)
        self.assertIn("WARNING: published closed day(s) not applied: 2027-03-26", plain)
        self.assertIn("With them the date is Monday, March 29, 2027", plain)
        self.assertIn("SAFE DATE (the earlier of the two): Friday, March 26, 2027", plain)
        # Backward count (independent review 2026-12-30): 30 days before a hearing on
        # Sun Apr 25, 2027 prints Fri Mar 26, a published closed day; the safe date is
        # the earlier Thu Mar 25, and it must be named.
        back = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2027-04-25", "--rule",
                               "sj-motion-before-hearing", "--as-of", "2026-12-30"],
                              capture_output=True, text=True, check=True).stdout
        self.assertIn("SAFE DATE (the earlier of the two): Thursday, March 25, 2027", back)
        supplied = subprocess.run(base + ["--holiday", "2027-03-26"],
                                  capture_output=True, text=True, check=True).stdout
        self.assertIn("Deadline: Monday, March 29, 2027", supplied)
        self.assertNotIn("WARNING", supplied)
        # A sub-7-day count passing through Washington's Birthday observed (Dec 23, 2027).
        short = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2027-12-20",
                                "--days", "5", "--as-of", "2026-12-30"],
                               capture_output=True, text=True, check=True).stdout
        self.assertIn("Deadline: Tuesday, December 28, 2027", short)
        self.assertIn("2027-12-23", short)
        self.assertIn("Wednesday, December 29, 2027", short)

    def test_warning_checks_leave_holiday_state_unchanged(self):
        # Detects a what-if recomputation leaking into later computations: after
        # both checks, EXTRA_HOLIDAYS and REOPENED are as before, so the
        # unextended 2027 date is unchanged.
        compute = lambda: self.cal.compute_deadline(D(2027, 2, 24), 30, "calendar")
        before = compute()
        self.assertEqual(before, D(2027, 3, 26))
        warned = self.cal.published_floating_warnings(compute, D(2027, 2, 24), before)
        self.assertTrue(any("2027-03-26" in line for line in warned))
        self.cal.disputed_builtin_warnings(compute, before)
        self.assertEqual(self.cal.EXTRA_HOLIDAYS, set())
        self.assertEqual(self.cal.REOPENED, set())
        self.assertEqual(compute(), before)

    def test_answer_after_motion_ruling_is_15_days(self):
        # Detects a missing or miscounted § 9-11-12(a)(2) rule (SB 68, 2025): 15 days
        # after notice of a ruling on Mon Jan 4, 2027 is Tue Jan 19; from Wed Nov 10,
        # 2027 day 15 is Thanksgiving, so the answer rolls to Mon Nov 29. Mail service is
        # not applied: whether § 9-11-6(e) adds three days is not settled here, and the
        # unextended date is the earlier, safe one.
        self.assertEqual(self.rule(D(2027, 1, 4), "answer-after-motion-ruling"), D(2027, 1, 19))
        self.assertEqual(self.rule(D(2027, 11, 10), "answer-after-motion-ruling"), D(2027, 11, 29))
        self.assertEqual(self.rule(D(2027, 1, 4), "answer-after-motion-ruling", mail=True),
                         D(2027, 1, 19))
        self.assertIn("9-11-12(a)(2)", self.cal.RULES["answer-after-motion-ruling"][3])

    def test_disputed_december_31_2027_gives_the_earlier_date(self):
        # Detects the late-date risk of B-228: the built-in table closes Fri Dec 31,
        # 2027 (New Year's Day 2028 observed) but the Governor's 2027 memo does not
        # list it. The deadline keeps the built-in roll to Mon Jan 3, 2028, and a
        # WARNING gives Fri Dec 31, 2027 as the date if the day is open.
        out = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2027-12-01",
                              "--days", "30", "--as-of", "2026-12-30"],
                             capture_output=True, text=True, check=True).stdout
        self.assertIn("Deadline: Monday, January 03, 2028", out)
        self.assertIn("WARNING: 2027-12-31 is built in", out)
        self.assertIn("the date is Friday, December 31, 2027", out)
        self.assertIn("SAFE DATE (the earlier of the two): Friday, December 31, 2027", out)
        self.assertIn("No published floating days on file for 2028", out)

    def test_status_line_counts_from_as_of_and_names_its_reference(self):
        base = [sys.executable, "-I", str(CALENDAR), "--from", "2026-11-17", "--rule", "answer-due"]
        before = subprocess.run(base + ["--as-of", "2026-12-10"],
                                capture_output=True, text=True, check=True).stdout
        self.assertIn("Thursday, December 17, 2026", before)  # deadline unchanged
        self.assertIn("7 day(s) away, as of 2026-12-10 (--as-of)", before)
        same = subprocess.run(base + ["--as-of", "2026-12-17"],
                              capture_output=True, text=True, check=True).stdout
        self.assertIn("DUE ON THE REFERENCE DATE, as of 2026-12-17 (--as-of)", same)
        after = subprocess.run(base + ["--as-of", "2026-12-21"],
                               capture_output=True, text=True, check=True).stdout
        self.assertIn("4 day(s) before the reference date (OVERDUE if not done)", after)
        plain = subprocess.run(base, capture_output=True, text=True, check=True).stdout
        self.assertIn("(today, from the computer's clock)", plain)
        bad = subprocess.run(base + ["--as-of", "Dec 18"], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 2)
        days = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2026-11-17", "--days", "10",
                               "--as-of", "2026-11-20"], capture_output=True, text=True, check=True).stdout
        self.assertIn("Monday, November 30, 2026", days)  # Nov 27 is the day after Thanksgiving
        self.assertIn("10 day(s) away, as of 2026-11-20 (--as-of)", days)

    def test_amended_pleading_rule_states_georgia_text(self):
        # O.C.G.A. § 9-11-15(a): a response is required only when the court orders one,
        # within 15 days after service of the amended pleading. No "whichever is longer"
        # comparison with the original answer period (that is Fed. R. Civ. P. 15(a)(3)).
        _days, _mode, desc, auth = self.cal.RULES["amended-pleading-response"]
        self.assertIn("order", desc)
        self.assertNotIn("whichever", desc)
        self.assertEqual(auth, "O.C.G.A. § 9-11-15(a)")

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

    def test_dispossessory_appeal_is_seven_days_with_an_unrolled_safe_date(self):
        # Asserts 7 days from entry (§ 44-7-56(b)(1)), no mail days, and a safe date inside
        # the seven days when day 7 is closed. Detects the earlier gap, where the only appeal
        # rule was 30 days. It does not decide whether § 1-3-1(d)(3) rolls the period.
        self.assertEqual(self.rule(D(2027, 1, 12), "dispossessory-appeal", mail=True), D(2027, 1, 19))
        # Day 7 from Fri Dec 18, 2026 is Christmas; Thu Dec 24 is a published floating day.
        self.assertEqual(self.rule(D(2026, 12, 18), "dispossessory-appeal"), D(2026, 12, 28))
        self.assertEqual(self.cal.last_open_day_within(D(2026, 12, 18), 7), D(2026, 12, 23))
        base = [sys.executable, "-I", str(CALENDAR), "--as-of", "2026-12-30", "--rule"]
        rolled = subprocess.run(base + ["dispossessory-appeal", "--from", "2026-12-18"],
                                capture_output=True, text=True, check=True).stdout
        self.assertIn("SEVEN-DAY SAFE DATE (last open day within the seven days): Wednesday, December 23, 2026", rolled)
        plain = subprocess.run(base + ["dispossessory-appeal", "--from", "2027-01-12"],
                               capture_output=True, text=True, check=True).stdout
        self.assertNotIn("SEVEN-DAY SAFE DATE", plain)
        self.assertIn("TRIAL court's clerk", plain)
        appeal = subprocess.run(base + ["notice-of-appeal", "--from", "2027-01-12"],
                                capture_output=True, text=True, check=True).stdout
        self.assertIn("NOT for a dispossessory judgment", appeal)

    # --- periods under 7 days exclude intermediate weekends and holidays ---
    def test_five_day_period_skips_weekend_and_thanksgiving(self):
        # From Fri Nov 20: Mon 23, Tue 24, Wed 25, (Thu 26, Fri 27 holidays), Mon 30, Tue Dec 1
        self.assertEqual(self.cal.compute_deadline(D(2026, 11, 20), 5, "calendar"), D(2026, 12, 1))

    # --- § 9-11-6(e) three days for mail or e-mail service ---
    def test_mail_service_adds_three_days_before_rollover(self):
        # 30 + 3 = 33 days from Mon Nov 2 is Sat Dec 5 -> Mon Dec 7
        self.assertEqual(self.rule(D(2026, 11, 2), "rfp-response", mail=True), D(2026, 12, 7))

    def test_mail_service_never_shortens_a_period_under_seven_days(self):
        # Audit 2026-12-10: 6 + 3 = 9 days is a 7-day-or-more period, so weekends
        # count; from Wed Nov 25, 2026 that gave Fri Dec 4, earlier than the
        # unextended 6-day period (Thu 26 and Fri 27 holidays, weekend excluded:
        # Mon 30, Tue 1, Wed 2, Thu 3, Fri 4, Mon Dec 7). The later date is returned.
        self.assertEqual(self.cal.compute_with_service(D(2026, 11, 25), 6, "calendar", True)[0], D(2026, 12, 7))

    def test_dormancy_and_garnishment_rules_state_georgia_text(self):
        # Audit 2026-12-10: § 18-4-93 does not exist (chapter 4 of title 18 ends at
        # § 18-4-90); the 20-day payout is § 18-4-20(a). Dormancy restarts on each
        # docket entry and does not apply to support judgments (§ 9-12-60(b), (d)).
        _d, _m, desc, auth = self.cal.RULES["garnishment-claim"]
        self.assertNotIn("18-4-93", auth)
        self.assertIn("18-4-20", auth)
        self.assertIn("NOT a safe deadline", desc)
        _d, _m, desc, auth = self.cal.RULES["judgment-dormancy"]
        self.assertIn("new 7-year period", desc)
        self.assertIn("support", desc)
        self.assertIn("9-12-60", auth)

    def test_mail_service_not_applied_to_periods_that_run_from_process(self):
        # § 9-11-6(e) adds three days only after service of a paper other than process.
        # The 45-day defendant rules and the answer run from service of the summons and
        # complaint, so --mail-service must not move them (independent review, 2026-12-04).
        # 45 days from Mon Mar 2, 2026 is Thu Apr 16 (upstream logic gave Mon Apr 20).
        self.assertEqual(self.rule(D(2026, 3, 2), "rfa-response-with-summons", mail=True), D(2026, 4, 16))
        self.assertEqual(self.rule(D(2026, 11, 17), "answer-due", mail=True), D(2026, 12, 17))
        result = subprocess.run([sys.executable, "-I", str(CALENDAR), "--from", "2026-03-02",
                                 "--rule", "rfa-response-with-summons", "--mail-service"],
                                capture_output=True, text=True, check=True)
        self.assertIn("Thursday, April 16, 2026", result.stdout)
        self.assertIn("not applied", result.stdout)

    def test_mail_service_not_applied_to_backward_periods(self):
        with_mail = self.rule(D(2026, 12, 30), "sj-motion-before-hearing", mail=True)
        without = self.rule(D(2026, 12, 30), "sj-motion-before-hearing")
        self.assertEqual(with_mail, without)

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


def make_docx(path: Path, *, width=12240, height=15840, margin=1440, size=24, line=480,
              footer: str | None = "Motion — Civil Action File No. 1 Page {PAGE} of {NUMPAGES}",
              color: str | None = None, line_numbers=False) -> Path:
    ln = '<w:lnNumType w:countBy="1" w:restart="newPage"/>' if line_numbers else ""
    rpr = f'<w:rFonts w:ascii="Times New Roman"/><w:sz w:val="{size}"/>' + (f'<w:color w:val="{color}"/>' if color else "")
    para = f'<w:p><w:pPr><w:spacing w:line="{line}" w:lineRule="auto"/></w:pPr><w:r><w:rPr>{rpr}</w:rPr><w:t>Body</w:t></w:r></w:p>'
    document = (f'<w:document xmlns:w="{W}"><w:body>{para * 3}<w:sectPr>'
                f'<w:pgSz w:w="{width}" w:h="{height}"/>'
                f'<w:pgMar w:top="{margin}" w:right="{margin}" w:bottom="{margin}" w:left="{margin}"/>{ln}'
                '</w:sectPr></w:body></w:document>')
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", document)
        if footer is not None:
            runs = ""
            for chunk in footer.replace("{", "|{").replace("}", "}|").split("|"):
                if chunk in ("{PAGE}", "{NUMPAGES}"):
                    runs += f'<w:r><w:instrText>{chunk.strip("{}")}</w:instrText></w:r>'
                elif chunk:
                    runs += f'<w:r><w:t xml:space="preserve">{chunk}</w:t></w:r>'
            zf.writestr("word/footer1.xml", f'<w:ftr xmlns:w="{W}"><w:p>{runs}</w:p></w:ftr>')
    return path


def write_docx(path: Path, paragraphs: str, footer: str, styles: str | None = None) -> Path:
    """Write a .docx from raw body paragraphs, a footer body and optional styles.xml."""
    document = (f'<w:document xmlns:w="{W}"><w:body>{paragraphs}<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
                '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440"/></w:sectPr></w:body></w:document>')
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", document)
        zf.writestr("word/footer1.xml", f'<w:ftr xmlns:w="{W}">{footer}</w:ftr>')
        if styles is not None:
            zf.writestr("word/styles.xml", styles)
    return path


def field(instr: str, cached: str) -> str:
    """A complex field (fldChar begin/separate/end) with its cached result."""
    return (f'<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText> {instr} </w:instrText></w:r>'
            f'<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>{cached}</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r>')


def simple_field(instr: str, cached: str) -> str:
    return f'<w:fldSimple w:instr=" {instr} "><w:r><w:t>{cached}</w:t></w:r></w:fldSimple>'


TITLED_FOOTER = ('<w:p><w:r><w:t xml:space="preserve">Motion Page </w:t></w:r>' + simple_field("PAGE", "1")
                 + '<w:r><w:t xml:space="preserve"> of </w:t></w:r>' + simple_field("NUMPAGES", "2") + '</w:p>')
STYLES = (f'<w:styles xmlns:w="{W}"><w:docDefaults><w:rPrDefault><w:rPr><w:sz w:val="20"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:spacing w:after="160" w:line="259" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
          '<w:style w:type="paragraph" w:styleId="Body"><w:basedOn w:val="Normal"/>'
          '<w:pPr><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:rPr><w:sz w:val="24"/></w:rPr></w:style>'
          '</w:styles>')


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

    def test_identical_copies_in_every_package(self):
        copies = sorted(LEGAL.glob("*/scripts/format-check.py"))
        self.assertEqual(len(copies), 6)
        self.assertEqual({p.read_bytes() for p in copies}, {FORMAT_CHECK.read_bytes()})

    # Audit 2026-12-10 (findings FPK-2, QC-1, SWF-1, QC-4 and the spacing and size
    # inheritance defects): each case below passed every check before the repair.

    def test_footer_with_only_field_results_fails(self):
        # "Page 1 of 3" with no title: the cached field results "1" and "3" are
        # not a document title. The checker read them as one and passed.
        footer = ('<w:p><w:r><w:t xml:space="preserve">Page </w:t></w:r>' + field("PAGE", "1")
                  + '<w:r><w:t xml:space="preserve"> of </w:t></w:r>' + field("NUMPAGES", "3") + '</w:p>')
        para = '<w:p><w:pPr><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:sz w:val="24"/></w:rPr><w:t>Body</w:t></w:r></w:p>'
        result = self.statuses(write_docx(self.dir / "notitle.docx", para * 3, footer))
        self.assertEqual(result["Footer pagination"], "FAIL", result)

    def test_titled_footer_with_simple_fields_passes(self):
        para = '<w:p><w:pPr><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:sz w:val="24"/></w:rPr><w:t>Body</w:t></w:r></w:p>'
        result = self.statuses(write_docx(self.dir / "titled.docx", para * 3, TITLED_FOOTER))
        self.assertEqual(result["Footer pagination"], "PASS", result)

    def test_title_from_a_docproperty_field_passes(self):
        # Codex review on PR #117: a title shown by a DOCPROPERTY Title (complex)
        # or STYLEREF (simple) field is a document title; only pagination field
        # results are excluded.
        para = '<w:p><w:pPr><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:sz w:val="24"/></w:rPr><w:t>Body</w:t></w:r></w:p>'
        for title in (field("DOCPROPERTY Title", "Motion to Compel"), simple_field("STYLEREF Title", "Motion to Compel")):
            footer = ('<w:p>' + title + '<w:r><w:t xml:space="preserve"> Page </w:t></w:r>' + field("PAGE", "1")
                      + '<w:r><w:t xml:space="preserve"> of </w:t></w:r>' + field("NUMPAGES", "3") + '</w:p>')
            result = self.statuses(write_docx(self.dir / "fieldtitle.docx", para * 3, footer))
            self.assertEqual(result["Footer pagination"], "PASS", (title, result))

    def test_only_first_paragraph_double_spaced_fails(self):
        # Two of three paragraphs carry no spacing and inherit single spacing.
        double = '<w:p><w:pPr><w:spacing w:line="480" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:sz w:val="24"/></w:rPr><w:t>Body</w:t></w:r></w:p>'
        single = '<w:p><w:r><w:rPr><w:sz w:val="24"/></w:rPr><w:t>Body</w:t></w:r></w:p>'
        result = self.statuses(write_docx(self.dir / "mixed.docx", double + single * 2, TITLED_FOOTER))
        self.assertEqual(result["Line spacing"], "FAIL", result)

    def test_spacing_and_size_from_a_paragraph_style_pass(self):
        para = '<w:p><w:pPr><w:pStyle w:val="Body"/></w:pPr><w:r><w:t>Body</w:t></w:r></w:p>'
        result = self.statuses(write_docx(self.dir / "styled.docx", para * 3, TITLED_FOOTER, STYLES))
        self.assertEqual(result["Line spacing"], "PASS", result)
        self.assertEqual(result["Font size"], "PASS", result)

    def test_document_defaults_below_baseline_fail(self):
        # No direct formatting: docDefaults give 10 pt and 1.08 spacing.
        para = '<w:p><w:r><w:t>Body</w:t></w:r></w:p>'
        result = self.statuses(write_docx(self.dir / "defaults.docx", para * 3, TITLED_FOOTER, STYLES))
        self.assertEqual(result["Line spacing"], "FAIL", result)
        self.assertEqual(result["Font size"], "FAIL", result)

    def test_navy_and_dark_blue_text_are_flagged(self):
        # Black ink only (ga-statewide-format, ga-quality-check); 000080 and
        # 00008B were whitelisted as if they were black.
        for color in ("000080", "00008B"):
            with self.subTest(color=color):
                result = self.statuses(make_docx(self.dir / f"{color}.docx", color=color))
                self.assertIn(result["No color markings"], {"WARN", "FAIL"}, result)


class GeorgiaDraftingTextTests(unittest.TestCase):
    """Guards for statements repaired in the daily reviews from 2026-12-05 on.

    These read the SKILL.md text, so they catch a repaired error coming back (for
    example from a re-import of upstream), not whether an agent applies the rule.
    """

    def read(self, skill: str) -> str:
        path = LEGAL / skill / "SKILL.md"
        if not path.is_file():
            self.skipTest(f"{skill} package not present")
        return path.read_text(encoding="utf-8")

    def test_declaration_cites_the_unsworn_declarations_act_and_its_limit(self):
        text = self.read("ga-draft-declaration")
        self.assertIn("§ 9-1-1", text)
        self.assertIn("physically located", text)  # § 9-1-1(c) and (f): declarant outside the U.S.
        self.assertIn("28 U.S.C. § 1746", text)
        # § 9-10-111 (verified answer) and § 24-1-2 (Evidence Code scope) authorize no
        # unsworn declaration; they may appear only in the sentence that says so.
        # Earlier text: "permitted by the O.C.G.A. § 9-10-111 / § 24-1-2 framework" (any wrapping).
        self.assertIsNone(re.search(r"permitted\s+by\s+the\s+O\.C\.G\.A\.\s+§\s*9-10-111", text))
        self.assertIsNone(re.search(r"9-10-111\s*/\s*§\s*24-1-2\s+framework\s+\(state\)", text))

    def test_motion_states_uscr_6_3_request_timing_and_6_5(self):
        text = self.read("ga-draft-motion")
        self.assertIn("Request for Oral Hearing", text)
        self.assertIn("five days after the time for response", text)
        self.assertIn("USCR 6.5", text)
        self.assertIsNone(re.search(r"within\s+the\s+response\s+period", text, re.I))
        self.assertIn("9-11-60", text)  # default judgment, distinct from § 9-11-55(b)

    def test_note_no_longer_cites_uscr_6_4_for_hearings(self):
        text = self.read("ga-draft-note")
        self.assertIsNone(re.search(r"6\.3\s*/\s*6\.4", text))
        self.assertIsNone(re.search(r"within\s+the\s+response\s+period", text, re.I))
        self.assertIn("REQUEST FOR ORAL HEARING", text)

    # 2026-12-06 daily review.

    def test_order_states_entry_rule_and_default_judgment_predicates(self):
        text = self.read("ga-draft-order")
        # § 9-11-58(b): entry needs the civil case disposition form.
        self.assertIn("civil case disposition form", text)
        # § 9-11-55(a) unliquidated damages and 50 U.S.C. § 3931 affidavit.
        self.assertRegex(text, r"unliquidated")
        self.assertIn("50 U.S.C. § 3931", text)
        self.assertIn("either party may demand a jury", text)  # § 9-11-55(a)
        self.assertIn("no genuine issue", text)  # § 9-11-56(c) summary-judgment form
        # Earlier text: "effective only when it is **signed by the judge and filed
        # with the clerk** (entry by filing, O.C.G.A. § 9-11-58)" — no form.
        self.assertIsNone(re.search(r"entry\s+by\s+filing,\s+O\.C\.G\.A\.\s+§\s*9-11-58\)", text))

    def test_fact_check_grades_misses_and_drops_anchor_and_copyright_claims(self):
        text = self.read("ga-fact-check")
        self.assertIn("NOT FOUND", text)
        self.assertIn("Rule 24(d)", text)
        self.assertIn("SB 255", text)
        # Earlier text: "These citations are verified and may be relied on as anchors"
        # and "paywalled/copyrighted"; and a CourtListener miss reported as
        # "no such case found".
        self.assertIsNone(re.search(r"verified\s+and\s+may\s+be\s+relied\s+on", text))
        self.assertIsNone(re.search(r"paywalled\s*/\s*copyrighted", text))
        self.assertIsNone(re.search(r"no\s+such\s+case\s+found", text))

    # 2026-12-10 audit.

    def test_note_states_hearing_notice_periods(self):
        text = self.read("ga-draft-note")
        self.assertIn("9-11-6(d)", text)  # five days before the hearing
        self.assertIn("9-11-56(c)", text)  # summary judgment: 30 days

    # 2026-12-22, B-214.

    def test_rent_above_the_magistrate_cap_is_stated_as_unsettled(self):
        # Asserts that each skill says the reach of the § 15-10-2(a)(5) cap over a
        # dispossessory rent judgment is unsettled. Detects the return of the earlier text,
        # which said the cap "does not limit" the judgment on the strength of Atlanta J's,
        # 237 Ga. App. 415 (1999). Smith v. Bell, 346 Ga. App. 152 (2018), treats that case
        # as implicitly overruled on the cap.
        for skill in ("ga-magistrate", "ga-file-packet", "ga-pro-se", "ga-fulton",
                      "ga-gwinnett", "ga-hearings", "ga-cobb"):
            with self.subTest(skill=skill):
                text = re.sub(r"\s+", " ", self.read(skill))
                self.assertTrue(re.search(r"cap limits (?:the landlord's|a) rent judgment is unsettled", text),
                                "does not say that the cap on a rent judgment is unsettled")
                self.assertFalse("cap does not limit" in text, "says the cap does not limit rent")
        text = re.sub(r"\s+", " ", self.read("ga-magistrate"))
        for phrase in ("*Smith v. Bell*, 346 Ga. App. 152 (2018)",
                       # Atlanta J's barred a separate rent claim after a possession-only judgment.
                       "**Do not split the case.**"):
            self.assertTrue(phrase in text, f"ga-magistrate does not contain: {phrase}")

    def test_fact_check_names_no_bundled_servers_and_counts_add_up(self):
        text = self.read("ga-fact-check")
        # Earlier text: "the bundled **CourtListener**" MCP servers (not imported)
        # and a summary of "3 PASS / 2 WARN / 3 FAIL" over four FAIL rows.
        self.assertNotIn("bundled **CourtListener**", text)
        self.assertIn("3 PASS / 2 WARN / 4 FAIL", text)

    # 2026-12-30, B-245.

    def test_appeal_periods_are_not_stated_as_a_flat_thirty_days(self):
        # Asserts that both skills give the 7-day dispossessory period. Detects the return of
        # the earlier text, which gave every appeal 30 days.
        for skill in ("ga-deadlines", "ga-post-judgment"):
            with self.subTest(skill=skill):
                text = re.sub(r"\s+", " ", self.read(skill))
                self.assertIn("§ 44-7-56(b)(1)", text)
                self.assertIsNone(re.search(r"JNOV, and notice of appeal are each", text))
                self.assertIsNone(re.search(r"Notice of appeal — O\.C\.G\.A\. § 5-6-38\*\*: file \*\*within 30", text))

    def test_fact_check_does_not_claim_good_law_from_an_existence_check(self):
        # Asserts the existence verdict is not named VERIFIED (the firm status that needs a
        # citator run). Detects the earlier table row and the connector good-law claim.
        text = re.sub(r"\s+", " ", self.read("ga-fact-check"))
        self.assertNotIn("| VERIFIED |", text)
        self.assertIn("| EXISTS |", text)
        self.assertNotIn("check subsequent-history / good-law status", text)
        self.assertIn("Citator not run — attorney must check subsequent treatment", text)

    def test_consumer_debt_body_does_not_send_the_reader_to_missing_files(self):
        # Asserts that every references/ path before the "## References" list exists. The list
        # itself discloses files upstream never shipped and is not checked here.
        body = self.read("ga-consumer-debt").split("\n## References\n")[0]
        root = LEGAL / "ga-consumer-debt"
        for path in re.findall(r"`((?:\.\./[\w-]+/)?references/[^`]+)`", body):
            with self.subTest(path=path):
                self.assertTrue((root / path).exists(), f"missing: {path}")

    def test_cobb_page_setup_is_not_attributed_to_9_11_10(self):
        text = self.read("ga-cobb")
        # Earlier text: "follow `ga-statewide-format` and O.C.G.A. § 9-11-10" for
        # page setup; § 9-11-10 covers the caption, paragraphs and exhibits only.
        self.assertIsNone(re.search(r"`ga-statewide-format`\s+and\s+O\.C\.G\.A\.\s+§\s*9-11-10", text))
        self.assertIn("not statutory", text)
        self.assertIn("15-5A", text)  # State-wide Business Court

    def test_family_court_tpr_and_tpo_hearing_rules(self):
        text = self.read("ga-family-court")
        self.assertIn("§ 15-11-10", text)  # juvenile court: termination of parental rights
        self.assertIn("ten days", text)  # § 19-13-3(c) hearing
        self.assertIn("stands dismissed", text)
        self.assertIn("USCR 24.2", text)
        self.assertIn("§ 19-13-2(a)", text)  # subsection letters, not (1)/(2)
        # Earlier text: "| Termination of parental rights | **Yes** |" and
        # "mandatory hearing within ~30 days".
        self.assertIsNone(re.search(r"Termination of parental rights\s*\|\s*\*\*Yes\*\*", text))
        self.assertIsNone(re.search(r"within\s+~\s*30\s+days", text))

    def test_family_law_venue_tpo_and_support_rules(self):
        text = self.read("ga-family-law")
        self.assertIn("art. VI, § II, ¶ I", text)  # divorce venue is constitutional
        self.assertIn("ten days", text)  # § 19-13-3(c) hearing
        self.assertIn("§ 19-6-15(j)", text)  # involuntary loss of income
        self.assertIn("July 1, 2024", text)  # SB 454 BCSO table date
        # Earlier text: "(O.C.G.A. § 19-5-2; constitutional venue for divorce)",
        # "lasting **up to 30 days**" and the "GSCCCA" "SC-15 / SC-16" forms.
        self.assertNotIn("§ 19-5-2; constitutional venue", text)
        self.assertIsNone(re.search(r"lasting\s+\*\*up to 30 days", text))
        self.assertNotIn("SC-15", text)
        self.assertNotIn("§ 19-5-13 governs", text)

    def test_file_packet_service_and_efiling_rules(self):
        text = self.read("ga-file-packet")
        self.assertIn("§ 9-11-3(b)", text)  # civil case filing form
        self.assertIn("§ 15-6-11", text)  # e-filing mandate is on attorneys
        self.assertIn("certified process server", text)
        # Earlier text: "acknowledgment/waiver under **§ 9-11-4.1**" and
        # "(Tyler Odyssey backbone)" for PeachCourt.
        self.assertIsNone(re.search(r"waiver under \*\*§ 9-11-4\.1", text))
        self.assertNotIn("Tyler Odyssey backbone", text)

    def test_first_30_days_answer_clock_exceptions(self):
        text = self.read("ga-first-30-days")
        self.assertIn("§ 9-11-12(a)(2)", text)  # SB 68 (2025): a motion alters the answer date
        self.assertIn("§ 9-11-4(d)(5)", text)  # 60 days after a waiver request
        self.assertIn("§ 15-10-43(c)", text)  # magistrate answer within 30 days
        self.assertIn("§ 9-11-60", text)  # after final judgment
        # Earlier text: "answer per court's order", "often oral on the return
        # date" and "respond within remaining time".
        self.assertNotIn("answer per court's order", text)
        self.assertIsNone(re.search(r"oral(ly)?\s+(made\s+)?on\s+the\s+return\s+date", text))
        self.assertIsNone(re.search(r"often\s+made\s+orally\s+on\s+the\s+return\s+date", text))
        self.assertNotIn("respond within remaining time", text)

    def test_fulton_efiling_and_business_division_rules(self):
        text = self.read("ga-fulton")
        self.assertIn("§ 15-6-11", text)  # the e-filing mandate binds attorneys
        self.assertIn("§ 15-10-53", text)  # magistrate e-filing rests on the court's own rules
        self.assertIn("Rule 1004", text)  # MABCD entry by committee transfer
        self.assertIn("commercial real property", text)  # § 15-5A-3(a)(1)(B)(i)
        # Earlier text: PeachCourt "built on the Tyler Odyssey backbone", a
        # statutory e-file mandate for Magistrate cases, "no paper accepted"
        # and "No fixed dollar threshold" for MABCD.
        self.assertNotIn("Tyler Odyssey backbone", text)
        self.assertNotIn("Superior, State, and Magistrate civil", text)
        self.assertNotIn("no paper accepted", text)
        self.assertNotIn("No fixed dollar threshold", text)

    def test_gwinnett_post_judgment_discovery_and_transfer_rules(self):
        text = self.read("ga-gwinnett")
        self.assertIn("§ 15-10-50(g)", text)  # § 9-11-69 discovery in magistrate court
        self.assertIn("Uniform Transfer Rules", text)
        self.assertIn("January 2020", text)  # Fulton State joined MABCD
        # Earlier text: a $5,000 trigger for post-judgment discovery, Gwinnett
        # as the "only county" with both courts in MABCD, and Gwinnett-specific
        # "Superior Court Transfer Rules".
        self.assertNotIn("$5,000", text)
        self.assertNotIn("only county to enroll", text)
        self.assertNotIn("Superior Court Transfer Rules", text)

    def test_hearings_uscr_6_3_default_and_magistrate_appeals(self):
        text = self.read("ga-hearings")
        self.assertIn("Request for Oral Hearing", text)
        self.assertIn("decided without oral hearing", text)  # USCR 6.3 default
        self.assertIn("USCR 7.1", text)  # pretrial conference
        self.assertIn("§ 15-10-41(b)(2)", text)  # no appeal from a magistrate default
        self.assertIn("§ 44-7-56", text)  # 7-day dispossessory appeal
        self.assertIn("certificate of service", text)  # USCR 24.2
        # Earlier text: USCR 6.4 as the hearing-setting rule, USCR 5 for status
        # conferences, the affidavit "on file before the hearing" and relaxed
        # rules of evidence in magistrate court.
        self.assertIsNone(re.search(r"\|\s*USCR 6\.4\s*\|", text))
        self.assertNotIn("Rule Nisi under USCR 6.4", text)
        self.assertNotIn("Court-initiated; USCR 5", text)
        self.assertNotIn("must be on file before the hearing", text)
        self.assertIsNone(re.search(r"rules of evidence\s+are\s+\*\*relaxed", text))

    def test_law_references_service_exemption_and_garnishment_pointers(self):
        text = self.read("ga-law-references")
        self.assertIn("§ 9-11-4(d)", text)  # waiver of service
        self.assertIn("certified process servers", text)  # what § 9-11-4.1 is
        self.assertIn("§ 44-13-1", text)  # exemption outside bankruptcy
        # Detects the § 44-13-100 list presented as a general exemption. "bankruptcy-only" was
        # inaccurate: subsection (c) also reaches some intestate insolvent estates.
        self.assertIn("Do not use this list against a levy or\n  garnishment on a living debtor outside bankruptcy", text)
        self.assertIn("$217.50", text)  # § 18-4-5(a)(2)(B)
        # Earlier text: "§ 9-11-4.1 service by mail / waiver", the 30x federal
        # minimum wage formula, and Social Security listed in § 18-4-6.
        self.assertNotIn("9-11-4.1 service by mail", text)
        self.assertNotIn("30× the federal minimum wage", text)
        self.assertNotIn("exempt funds (retirement, Social Security", text)

    def test_magistrate_evidence_answer_and_appeal_rules(self):
        text = self.read("ga-magistrate")
        self.assertIn("§ 24-1-2", text)  # evidence rules apply
        self.assertIn("§ 15-10-43", text)  # 30-day answer
        self.assertIn("Uniform Magistrate Court Rule 31", text)  # entity agent
        self.assertIn("§ 15-10-41(b)(2)", text)  # no appeal from default
        self.assertIn("§ 5-3-7(b)", text)  # 30-day appeal clock
        # Earlier text: relaxed evidence rules, "since 1999" cap history, and
        # "confirm the current answer deadline" in place of the statute.
        self.assertIsNone(re.search(r"evidence\s+rules\s+relaxed", text))
        self.assertIsNone(re.search(r"rules of evidence are\s+relaxed", text))
        self.assertNotIn("since 1999", text)
        self.assertNotIn("Confirm the current\n  answer deadline", text)

    def test_post_judgment_garnishment_and_exemption_rules(self):
        text = self.read("ga-post-judgment")
        self.assertIn("§ 18-4-10", text)  # garnishee answer
        self.assertIn("§§ 18-4-40 to 18-4-43", text)  # continuing garnishment
        self.assertIn("§ 18-4-20", text)  # 20-day payout
        self.assertIn("31 C.F.R. Part 212", text)  # bank protection of benefits
        self.assertIn("§ 44-13-1", text)  # exemption outside bankruptcy
        self.assertIn("before final judgment", text)  # § 9-11-55(b)
        # Earlier text: a nonexistent § 18-4-93 deadline, continuing garnishment
        # at "§ 18-4-20 et seq.", Social Security listed in § 18-4-6, and the
        # bankruptcy list presented as Georgia's general exemptions.
        self.assertNotIn("Timing — O.C.G.A. § 18-4-93", text)
        self.assertNotIn("§ 18-4-20 et seq.", text)
        self.assertNotIn("Section 18-4-6 lists property", text)
        self.assertNotIn("Georgia is an opt-out state.** Under", text)


if __name__ == "__main__":
    unittest.main()
