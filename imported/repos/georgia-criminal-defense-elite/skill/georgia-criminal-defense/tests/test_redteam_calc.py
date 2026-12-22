"""Regression tests for the D14 red-team calculator defects in scripts/ga_deadlines.py.

Covers B-2 (holidays), B-3 (plea term), M-8 (speedy-trial demand), m-1, m-2, m-3, m-4, m-7, m-8,
m-9, m-12. Holiday facts come from georgia.gov year pages (see data/holidays/GA-YYYY.txt headers).

Run from the skill root:
  python3 -W error::ResourceWarning -m unittest tests.test_redteam_calc -v
"""
import contextlib
import datetime as dt
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SCRIPT = os.path.join(ROOT, "scripts", "ga_deadlines.py")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import ga_deadlines as g  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from provenance_fixture import inspected  # noqa: E402  (test-only synthetic INSPECTED record)

CAL = g.Calendar(None, None)  # conservative mode
D = dt.date.fromisoformat


def official():
    return g.Calendar.official()


def cli(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = g.main(list(args))
        except SystemExit as e:  # argparse errors
            code = e.code
    return code, out.getvalue(), err.getvalue()


# ---------------------------------------------------------------------------------------------
# B-2: conservative holiday handling
# ---------------------------------------------------------------------------------------------
class B2ConservativeHolidays(unittest.TestCase):
    def test_noa_2026_03_28_is_april_27(self):
        r = g.compute("noa", "2026-03-28", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-04-27")
        self.assertTrue(any("possible holiday — not assumed" in w for w in r.warnings))

    def test_mnt_2024_03_30_is_april_29(self):
        self.assertEqual(g.compute("mnt", "2024-03-30", cal=CAL).legal_deadline, "2024-04-29")

    def test_day_after_thanksgiving_not_rolled_in_conservative_mode(self):
        # 2026-10-27 + 30 = Thu 11-26 (Thanksgiving, certain) -> Fri 11-27 (possible) -> stop + warn
        r = g.compute("noa", "2026-10-27", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-27")
        self.assertTrue(any("2026-11-27" in w and "possible holiday" in w for w in r.warnings))

    def test_fixed_federal_holiday_still_rolls(self):
        # 2026-12-02 + 30 = Fri 2027-01-01 (New Year's Day, certain) -> Mon 2027-01-04
        self.assertEqual(g.compute("discretionary_app", "2026-12-02", cal=CAL).legal_deadline, "2027-01-04")

    def test_washingtons_birthday_february_not_rolled(self):
        # 2026-01-17 + 30 = Mon 2026-02-16 (federal date; Georgia observes 12/24) -> no roll
        r = g.compute("noa", "2026-01-17", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-02-16")
        self.assertTrue(any("possible holiday" in w for w in r.warnings))

    def test_weekend_shift_observance_not_rolled(self):
        # July 4 2026 is Saturday; Fri 7/3 is only a possible holiday in conservative mode
        r = g.compute("noa", "2026-06-03", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-07-03")
        self.assertTrue(any("possible holiday" in w for w in r.warnings))

    def test_discretionary_app_dec_24_conservative(self):
        r = g.compute("discretionary_app", "2026-11-24", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-12-24")
        self.assertTrue(any("possible holiday" in w for w in r.warnings))

    def test_certain_set_excludes_governor_days(self):
        cert = g.certain_holidays(2026)
        for d in ("2026-04-03", "2026-04-27", "2026-11-27", "2026-12-24", "2026-02-16"):
            self.assertNotIn(D(d), cert, d)
        self.assertIn(D("2026-04-03"), g.possible_holidays(2026))  # Good Friday 2026
        self.assertIn(D("2024-03-29"), g.possible_holidays(2024))  # Good Friday 2024

    def test_backward_still_rolls_earlier_and_is_labeled(self):
        r = g.compute("defense_discovery", "2026-12-07", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-30")
        self.assertTrue(any("defense-conservative" in w for w in r.warnings))
        r = g.compute("state_discovery", "2026-12-07", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-25")  # 11-27 possible + 11-26 certain treated closed
        self.assertTrue(any("EARLIER" in w and "defense-conservative" in w for w in r.warnings))


class B2OfficialHolidayFiles(unittest.TestCase):
    def test_files_shipped_with_source_header(self):
        for y in (2024, 2025, 2026):
            path = os.path.join(ROOT, "data", "holidays", f"GA-{y}.txt")
            with open(path, encoding="utf-8") as fh:
                head = fh.read()
            self.assertIn(f"https://georgia.gov/georgia-state-holidays-{y}", head)
            self.assertIn("Retrieved 2026-10-30", head)
            dates = g.load_dates(path)
            self.assertEqual(len(dates), 13, y)
            self.assertTrue(all(d.year == y and d.weekday() < 5 for d in dates), y)
            self.assertFalse(g.required_holidays(y) - dates, f"{y} file omits a fixed § 1-4-1(a)(1) date")

    def test_no_unverified_year_files(self):
        names = sorted(os.listdir(os.path.join(ROOT, "data", "holidays")))
        self.assertEqual(names, ["GA-2024.txt", "GA-2025.txt", "GA-2026.txt"])

    def test_2026_official_dates(self):
        cal = official()
        for d in ("2026-04-03", "2026-07-03", "2026-11-27", "2026-12-24"):
            self.assertTrue(cal.is_closed(D(d)), d)
        for d in ("2026-04-27", "2026-02-16"):
            self.assertFalse(cal.is_closed(D(d)), d)

    def test_discretionary_app_dec_24_official_rolls_to_dec_28(self):
        r = g.compute("discretionary_app", "2026-11-24", cal=official())
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertEqual(r.legal_deadline, "2026-12-28")
        self.assertEqual(r.holiday_mode, "official")

    def test_noa_official_still_april_27(self):
        self.assertEqual(g.compute("noa", "2026-03-28", cal=official()).legal_deadline, "2026-04-27")

    def test_official_mode_stops_for_uncovered_year(self):
        r = g.compute("discretionary_app", "2026-12-10", cal=official())  # lands in 2027
        self.assertTrue(r.stopped)
        self.assertIn("2027", r.stop_reason)
        self.assertIsNone(r.legal_deadline)

    def test_cli_official_flag(self):
        code, out, _ = cli("--rule", "discretionary_app", "--trigger", "2026-11-24", "--use-official-holidays", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["legal_deadline"], "2026-12-28")
        code, _, err = cli("--rule", "discretionary_app", "--trigger", "2026-12-10", "--use-official-holidays")
        self.assertEqual(code, 2)

    def test_cli_rejects_mixed_holiday_sources(self):
        code, _, err = cli("--rule", "mnt", "--trigger", "2026-10-01", "--use-official-holidays", "--holidays", "x.txt")
        self.assertEqual(code, 2)
        self.assertIn("not both", err)


# ---------------------------------------------------------------------------------------------
# m-4: VERIFIED tier requires a complete holiday file
# ---------------------------------------------------------------------------------------------
class M4VerifiedTier(unittest.TestCase):
    def _cal(self, dates):
        return g.Calendar(set(map(D, dates)), None)

    def test_empty_file_never_verified(self):
        r = g.compute("misd_report_letter", "2026-10-29", cal=g.Calendar(set(), None),
                      holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertTrue(any("does not cover 2026" in w for w in r.warnings))

    def test_partial_file_never_verified(self):
        r = g.compute("misd_report_letter", "2026-10-29", cal=self._cal(["2026-11-11", "2026-11-26", "2026-11-27"]),
                      holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertTrue(any("omits fixed § 1-4-1(a)(1)" in w for w in r.warnings))

    def test_official_file_supports_verified(self):
        with inspected(g, "PR-2"):   # Phase 2C synthetic fixture — real provenance is NOT_INSPECTED
            r = g.compute("misd_report_letter", "2026-10-29", cal=official(), holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.legal_deadline, "2026-11-09")
        self.assertEqual(r.deadline_tier, "PRIMARY_SOURCE_CHECKED")  # renamed from VERIFIED 2026-10-30
        self.assertEqual(r.attorney_approval, "NOT_APPROVED")

    def test_multi_year_needs_every_year(self):
        with inspected(g, "H-1"):    # Phase 2C synthetic fixture
            r = g.compute("habeas_misdemeanor", "2025-03-10", cal=official(), traffic="no",
                          holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.legal_deadline, "2026-03-10")
        self.assertEqual(r.deadline_tier, "PRIMARY_SOURCE_CHECKED")  # renamed from VERIFIED 2026-10-30
        only_2026 = g.Calendar(g.load_dates(os.path.join(ROOT, "data", "holidays", "GA-2026.txt")), None)
        r = g.compute("habeas_misdemeanor", "2025-03-10", cal=only_2026, traffic="no",
                      holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")

    def test_cli_verified_requires_file(self):
        code, _, err = cli("--rule", "misd_report_letter", "--trigger", "2026-10-29", "--holidays-verified")
        self.assertEqual(code, 2)


# ---------------------------------------------------------------------------------------------
# m-8: State-duty latest date reported separately
# ---------------------------------------------------------------------------------------------
class M8StateDutyLatest(unittest.TestCase):
    def test_state_rules_report_latest(self):
        for rid in ("state_discovery", "state_witness_list", "propensity_notice_413_414"):
            r = g.compute(rid, "2026-12-07", cal=CAL)
            self.assertEqual(r.legal_deadline, "2026-11-25", rid)
            self.assertEqual(r.state_duty_latest, "2026-11-30", rid)
            self.assertIn("STATE-DUTY LATEST", r.state_duty_latest_label)
            self.assertIn("never as a defense filing deadline", r.state_duty_latest_label)

    def test_no_latest_when_no_roll_needed(self):
        r = g.compute("state_witness_list", "2026-12-14", cal=CAL)  # raw Fri 12-04
        self.assertEqual(r.legal_deadline, "2026-12-04")
        self.assertEqual(r.state_duty_latest, "2026-12-04")

    def test_defense_rules_have_no_state_latest(self):
        for rid in ("defense_discovery", "lab_report_objection", "defense_witness_list_latest"):
            self.assertIsNone(g.compute(rid, "2026-12-07", cal=CAL).state_duty_latest, rid)

    def test_mixed_rule_labeled(self):
        r = g.compute("uscr_31_notices", "2026-12-07", cal=CAL)
        self.assertIn("State-filed notices only", r.state_duty_latest_label)


# ---------------------------------------------------------------------------------------------
# B-3: plea withdrawal uses the PLEA term
# ---------------------------------------------------------------------------------------------
class B3PleaWithdrawal(unittest.TestCase):
    def test_plea_date_required(self):
        # Phase 2B (2026-10-30, attorney directive): plea entry unknown -> STOP even with an explicit term end
        # (previously: "explicit plea-term end suffices; plea date optional").
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, term_end=D("2026-09-13"), term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertTrue(r.stopped)
        self.assertIn("Plea entry date unknown", r.stop_reason)
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, term_end=D("2026-09-13"), plea_date="2026-09-10",
                      term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertEqual(r.legal_deadline, "2026-11-02")

    def test_pickens_terms_math(self):
        # Pickens: 2nd Mon Mar/Sep. 2026 terms start 3/9 and 9/14 -> plea 9/10 is in the March term ending 9/13.
        self.assertEqual(g.term_end_for("Pickens", D("2026-09-10")).isoformat(), "2026-09-13")
        self.assertEqual(g.term_end_for("Pickens", D("2026-10-01")).isoformat(), "2027-03-07")

    def test_acceptance_pickens_plea_0910_judgment_1001(self):
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", county="Pickens",
                      term_end=D("2026-09-13"))
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertEqual(r.legal_deadline, "2026-11-02")  # 10/31 Sat -> Mon 11/2; plea term already over

    def test_different_terms_uses_plea_term(self):
        # (updated 2026-10-30): the statute names the PLEA term — cross-term is computed, not stopped
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", county="Pickens")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertEqual(r.legal_deadline, "2026-11-02")
        self.assertTrue(any("later term than the plea" in w for w in r.warnings))

    def test_same_term_derives_from_plea(self):
        # plea 9/15 and judgment 10/1 both in the Sept-2026 term (ends Sun 2027-03-07 -> Fri 3/5)
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-15", county="pickens")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertEqual(r.legal_deadline, "2027-03-05")

    def test_explicit_term_end_mismatch_warns(self):
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", county="Pickens",
                      term_end=D("2027-03-07"), term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertTrue(any("differs from the § 15-6-3" in w for w in r.warnings))
        unattested = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", county="Pickens",
                               term_end=D("2027-03-07"))
        self.assertTrue(unattested.stopped)   # Phase 2B: unverified explicit term end -> STOP

    def test_plea_after_judgment_stops(self):
        self.assertTrue(g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-10-02",
                                  term_end=D("2027-03-07")).stopped)

    def test_term_end_before_plea_stops(self):
        self.assertTrue(g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10",
                                  term_end=D("2026-09-01")).stopped)

    def test_cli_acceptance(self):
        code, out, _ = cli("--rule", "plea_withdrawal", "--trigger", "2026-10-01", "--plea-date", "2026-09-10",
                           "--county", "Pickens", "--term-end", "2026-09-13", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["legal_deadline"], "2026-11-02")
        code, _, _ = cli("--rule", "plea_withdrawal", "--trigger", "2026-10-01", "--county", "Pickens")
        self.assertEqual(code, 2)   # neither plea date nor term end → STOP


# ---------------------------------------------------------------------------------------------
# M-8: speedy-trial demand
# ---------------------------------------------------------------------------------------------
class M8SpeedyTrial(unittest.TestCase):
    TERMS = [D("2026-01-12"), D("2026-05-11"), D("2026-09-14"), D("2027-01-11"), D("2027-05-10")]

    def test_state_court_without_explicit_terms_stops(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, county="Pickens", court="state")
        self.assertTrue(r.stopped)
        self.assertIn("State court", r.stop_reason)

    def test_state_court_with_explicit_terms_computes(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="state", court_terms=self.TERMS,
                      capital=False)
        self.assertEqual(r.legal_deadline, "2027-05-09")

    def test_county_derivation_requires_court(self):
        self.assertTrue(g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, county="Pickens").stopped)

    def test_invalid_court_stops(self):
        self.assertTrue(g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="magistrate",
                                  court_terms=self.TERMS).stopped)

    def test_untimely_demand_stops(self):
        # indictment in Jan-2026 term; demand in Sept-2026 term = two terms later
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="superior", court_terms=self.TERMS,
                      indictment_date="2026-02-01")
        self.assertTrue(r.stopped)
        self.assertIn("Untimely demand", r.stop_reason)

    def test_untimely_demand_with_leave_computes(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="superior", court_terms=self.TERMS,
                      indictment_date="2026-02-01", leave_granted=True)
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertTrue(any("special permission" in w for w in r.warnings))

    def test_next_term_demand_timely(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="superior", court_terms=self.TERMS,
                      indictment_date="2026-06-01")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertEqual(r.legal_deadline, "2027-05-09")

    def test_missing_indictment_date_flagged(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="superior", court_terms=self.TERMS)
        self.assertTrue(any("NOT checked" in w for w in r.warnings))

    def test_capital_stops(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="superior", court_terms=self.TERMS,
                      capital=True)
        self.assertTrue(r.stopped)
        self.assertIn("17-7-171", r.stop_reason)

    def test_pickens_superior_county_derivation(self):
        r = g.compute("speedy_trial_demand", "2026-10-01", cal=CAL, court="superior", county="PICKENS",
                      indictment_date="2026-04-01", capital=False)
        self.assertEqual(r.legal_deadline, "2027-09-12")

    def test_cli_requires_court(self):
        code, _, err = cli("--rule", "speedy_trial_demand", "--trigger", "2026-10-01", "--county", "Pickens")
        self.assertEqual(code, 2)
        self.assertIn("--court", err)
        code, _, _ = cli("--rule", "speedy_trial_demand", "--trigger", "2026-10-01", "--county", "Pickens",
                         "--court", "superior", "--capital", "yes")
        self.assertEqual(code, 2)


# ---------------------------------------------------------------------------------------------
# m-1 / m-2 / m-3
# ---------------------------------------------------------------------------------------------
class M1AmendedJudgment(unittest.TestCase):
    def test_amended_judgment_stops_each_rule(self):
        kw = {"habeas_felony": {"death_sentence": "no"}, "habeas_misdemeanor": {"traffic": "no"},
              "habeas_traffic": {"traffic": "yes"}}
        for rid in ("mnt", "noa", "noa_after_mnt", "discretionary_app", "plea_withdrawal", "arrest_of_judgment",
                    "plea_appeal_application", "oot_leave", "oot_postgrant",
                    "habeas_felony", "habeas_misdemeanor", "habeas_traffic"):
            r = g.compute(rid, "2026-10-01", cal=CAL, amended_judgment=True, **kw.get(rid, {}))
            self.assertTrue(r.stopped, rid)
            self.assertIn("Amended/corrected judgment", r.stop_reason, rid)


class M2TermEnd(unittest.TestCase):
    def test_arrest_term_end_before_judgment_stops(self):
        r = g.compute("arrest_of_judgment", "2026-10-01", cal=CAL, term_end=D("2026-09-01"))
        self.assertTrue(r.stopped)
        self.assertIsNone(r.legal_deadline)

    def test_arrest_county_derives_from_judgment(self):
        r = g.compute("arrest_of_judgment", "2026-10-20", cal=CAL, county="pickens")
        self.assertEqual(r.legal_deadline, "2027-03-05")


class M3InputValidation(unittest.TestCase):
    def test_bad_date_api_stops(self):
        r = g.compute("noa", "2026-02-30", cal=CAL)
        self.assertTrue(r.stopped)
        self.assertIn("Invalid trigger date", r.stop_reason)

    def test_bad_date_cli_exit_2_no_traceback(self):
        p = subprocess.run([sys.executable, SCRIPT, "--rule", "noa", "--trigger", "2026-02-30"],
                           capture_output=True, text=True, check=False)
        self.assertEqual(p.returncode, 2)
        self.assertNotIn("Traceback", p.stdout + p.stderr)
        self.assertIn("STOPPED", p.stdout + p.stderr)

    def test_bad_secondary_dates_stop(self):
        self.assertTrue(g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-13-01",
                                  term_end=D("2027-01-01")).stopped)
        code, _, _ = cli("--rule", "arrest_of_judgment", "--trigger", "2026-10-01", "--term-end", "2026-09-31")
        self.assertEqual(code, 2)
        code, _, _ = cli("--rule", "speedy_trial_demand", "--trigger", "2026-10-01", "--court", "superior",
                         "--terms", "2026-01-12,2026-99-01")
        self.assertEqual(code, 2)

    def test_county_case_insensitive(self):
        self.assertEqual(g.county_terms("pickens", range(2026, 2027)), g.county_terms("Pickens", range(2026, 2027)))
        self.assertEqual(g.county_terms("Pickens County", range(2026, 2027))[0].isoformat(), "2026-03-09")

    def test_unknown_county_clean_stop(self):
        r = g.compute("arrest_of_judgment", "2026-10-01", cal=CAL, county="Fulton")
        self.assertTrue(r.stopped)
        self.assertIn("Fulton", r.stop_reason)
        code, _, err = cli("--rule", "arrest_of_judgment", "--trigger", "2026-10-01", "--county", "Fulton")
        self.assertEqual(code, 2)
        self.assertNotIn("Traceback", err)

    def test_negative_values_stop(self):
        self.assertTrue(g.compute("mnt", "2026-10-01", cal=CAL, tolled_days=-20).stopped)
        self.assertTrue(g.compute("mnt", "2026-10-01", cal=CAL, target_business_days=-10).stopped)
        self.assertEqual(cli("--rule", "mnt", "--trigger", "2026-10-01", "--tolled-days", "-20")[0], 2)
        self.assertEqual(cli("--rule", "mnt", "--trigger", "2026-10-01", "--target-days", "-10")[0], 2)

    def test_unknown_rule_and_bad_files_cli_exit_2(self):
        self.assertEqual(cli("--rule", "nope", "--trigger", "2026-10-01")[0], 2)
        self.assertEqual(cli("--rule", "mnt", "--trigger", "2026-10-01", "--holidays", "/nonexistent/x.txt")[0], 2)
        with tempfile.TemporaryDirectory() as td:
            bad = os.path.join(td, "h.txt")
            with open(bad, "w", encoding="utf-8") as fh:
                fh.write("2026-02-30\n")
            code, _, err = cli("--rule", "mnt", "--trigger", "2026-10-01", "--holidays", bad)
            self.assertEqual(code, 2)
            self.assertIn("invalid date", err)


# ---------------------------------------------------------------------------------------------
# m-7 / m-9 / m-12
# ---------------------------------------------------------------------------------------------
class M7AlsMailed(unittest.TestCase):
    def test_mailed_notice_adds_three_days(self):
        # mailed 2026-10-05 -> deemed received 10-08 -> +30 = Sat 11-07 -> Mon 11-09
        r = g.compute("als_request", "2026-10-05", cal=CAL, notice_mailed=True)
        self.assertEqual(r.legal_deadline, "2026-11-09")
        self.assertTrue(any("40-5-67.1(f)(2)" in w for w in r.warnings))

    def test_personal_notice_unchanged_but_warned(self):
        r = g.compute("als_request", "2026-10-05", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-04")
        self.assertTrue(any("--notice-mailed" in w for w in r.warnings))


class M9M12Docs(unittest.TestCase):
    def test_docstring_counting_rule(self):
        doc = g.__doc__
        self.assertIn("§ 1-3-1(d)(3)", doc)
        self.assertIn("LESS THAN SEVEN DAYS", doc)
        self.assertNotIn("[K — verify text before relying]", doc)

    def test_stale_subsection_g_note_removed(self):
        self.assertFalse(any("not confirmed" in n for n in g.RULES["noa_after_application_granted"].notes))

    def test_lab_report_scope(self):
        r = g.RULES["lab_report_objection"]
        self.assertIn("state crime-laboratory report (§ 35-3-154.1)", r.label)
        self.assertTrue(any("Scope" in n and "STATE crime laboratory" in n for n in r.notes))


if __name__ == "__main__":
    unittest.main()


class Plea93dMatrix(unittest.TestCase):
    """§ 17-7-93(d) bill-as-passed text (LC 48 1509S/AP; previously mislabeled "enrolled"): 'within 30 days of the entry of such judgment or within the term of court in which
    such plea was entered, whichever is later'. Inputs tested independently: judgment entry, plea date, court term, later-of."""

    def test_term_later_than_30_days(self):          # same-day plea/judgment early in a long term
        r = g.compute("plea_withdrawal", "2026-09-15", cal=CAL, plea_date="2026-09-15", county="Pickens")
        self.assertEqual(r.legal_deadline, "2027-03-05")   # term ends Sun 3/7 → rolled back to Fri 3/5

    def test_30_days_later_than_term(self):          # plea late in the term; term ends before day 30
        r = g.compute("plea_withdrawal", "2026-09-01", cal=CAL, plea_date="2026-09-01", county="Pickens")
        self.assertEqual(r.legal_deadline, "2026-10-01")

    def test_judgment_entry_drives_30_days(self):    # moving only the judgment moves the 30-day window
        kw = dict(term_end=D("2026-09-13"), plea_date="2026-09-10", term_end_verified=True, term_end_source="test: stipulated plea-term end")
        a = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, **kw)
        b = g.compute("plea_withdrawal", "2026-10-08", cal=CAL, **kw)
        self.assertEqual((a.legal_deadline, b.legal_deadline), ("2026-11-02", "2026-11-09"))

    def test_plea_date_drives_term(self):            # moving only the plea date across a term boundary moves the term window
        early = g.compute("plea_withdrawal", "2026-09-15", cal=CAL, plea_date="2026-09-10", county="Pickens")
        late = g.compute("plea_withdrawal", "2026-09-15", cal=CAL, plea_date="2026-09-15", county="Pickens")
        self.assertEqual(early.legal_deadline, "2026-10-15")
        self.assertEqual(late.legal_deadline, "2027-03-05")

    def test_pre_act_judgment_stops(self):
        self.assertTrue(g.compute("plea_withdrawal", "2025-05-13", cal=CAL, term_end=D("2025-09-01")).stopped)

    def test_tolling_kept_separate_from_appeal(self):
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, term_end=D("2026-09-13"), plea_date="2026-09-10",
                      term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertTrue(any("NOT any appellate deadline" in w for w in r.warnings))
        app = g.compute("plea_appeal_application", "2026-10-01", cal=CAL)
        self.assertEqual(app.legal_deadline, "2026-11-02")   # runs from judgment regardless of the withdrawal motion
