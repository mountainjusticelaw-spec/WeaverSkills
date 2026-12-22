"""Validation scenarios for scripts/ga_deadlines.py.

Run from the skill root:  python3 -m unittest discover -s tests -v
Expected dates follow O.C.G.A. § 1-3-1(d)(3) forward rolling and the tool's
documented conservative backward roll. Holiday-dependent cases use the built-in
approximate calendar, so they are PROVISIONAL by design.
"""
import datetime as dt
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import ga_deadlines as g  # noqa: E402
sys.path.insert(0, os.path.dirname(__file__))
from provenance_fixture import inspected  # noqa: E402  (test-only synthetic INSPECTED record)
ROOT_DIR = os.path.join(os.path.dirname(__file__), "..")

CAL = g.Calendar(None, None)


class Forward(unittest.TestCase):
    def test_weekend_roll(self):
        # 2026-10-29 + 30 = Sat 2026-11-28 -> Mon 2026-11-30
        r = g.compute("mnt", "2026-10-29", cal=CAL)
        self.assertEqual(r.raw_date, "2026-11-28")
        self.assertEqual(r.legal_deadline, "2026-11-30")
        self.assertEqual(r.deadline_tier, "PROVISIONAL")

    def test_thanksgiving_chain(self):
        # D14 B-2 (updated 2026-10-30): conservative mode rolls over certain holiday Thu 11-26 only;
        # Fri 11-27 is Governor-designated → not assumed → deadline 11-27 with a warning.
        r = g.compute("noa", "2026-10-27", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-27")
        # With the official 2026 list (georgia.gov), the chain rolls to Mon 11-30.
        cal = g.Calendar(g.load_dates(os.path.join(ROOT_DIR, "data", "holidays", "GA-2026.txt")), None)
        self.assertEqual(g.compute("noa", "2026-10-27", cal=cal, holidays_verified=True).legal_deadline, "2026-11-30")

    def test_no_roll(self):
        r = g.compute("noa", "2026-10-26", cal=CAL)  # Wed 2026-11-25
        self.assertEqual(r.legal_deadline, "2026-11-25")

    def test_leap_day_counted(self):
        r = g.compute("mnt", "2028-01-30", cal=CAL)  # Tue 2028-02-29
        self.assertEqual(r.legal_deadline, "2028-02-29")

    def test_cross_year_new_year(self):
        # 2026-12-02 + 30 = Fri 2027-01-01 (New Year) -> Mon 2027-01-04
        r = g.compute("discretionary_app", "2026-12-02", cal=CAL)
        self.assertEqual(r.legal_deadline, "2027-01-04")

    def test_target_before_deadline(self):
        r = g.compute("mnt", "2026-10-29", cal=CAL, target_business_days=5)
        self.assertLess(r.internal_target, r.legal_deadline)


class Backward(unittest.TestCase):
    def test_backward_rolls_earlier(self):
        # Trial Mon 2026-12-07; 10 days before = Fri 11-27 (holiday) -> Thu 11-26 (holiday) -> Wed 11-25
        r = g.compute("state_discovery", "2026-12-07", cal=CAL)
        self.assertEqual(r.raw_date, "2026-11-27")
        self.assertEqual(r.legal_deadline, "2026-11-25")
        self.assertTrue(any("EARLIER" in w for w in r.warnings))


class ShortPeriods(unittest.TestCase):
    """§ 1-3-1(d)(3) verbatim: periods < 7 days exclude intermediate Sat/Sun/holidays."""

    def test_defense_discovery_5_business_days_back(self):
        # trial Mon 2026-12-07; back 5 business days: 12-04,03,02,01, 11-30 -> 2026-11-30
        r = g.compute("defense_discovery", "2026-12-07", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-30")

    def test_defense_witness_list_over_thanksgiving(self):
        # trial Wed 2026-12-02; back: 12-01, 11-30, (11-29 Sun, 28 Sat, 27 hol, 26 hol skipped) 11-25, 11-24, 11-23
        r = g.compute("defense_witness_list_latest", "2026-12-02", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-23")


class CountyTerms(unittest.TestCase):
    def test_pickens_terms(self):
        starts = g.county_terms("Pickens", range(2026, 2027))
        self.assertEqual([d.isoformat() for d in starts], ["2026-03-09", "2026-09-14"])

    def test_cherokee_term_end(self):
        # Cherokee terms 2nd Mon Jan/May/Sep; 2026-10-29 is in Sept term; next = 2027-01-11 -> end 2027-01-10
        self.assertEqual(g.term_end_for("Cherokee", dt.date(2026, 10, 29)).isoformat(), "2027-01-10")

    def test_unknown_county_raises(self):
        with self.assertRaises(KeyError):
            g.county_terms("Fulton", range(2026, 2027))

    def test_gilmer_plea_withdrawal_via_term(self):
        # Gilmer terms 2nd Mon Apr/Oct; judgment 2026-10-20 (Oct term 2026-10-12..2027-04-11);
        # term end Sun 2027-04-11 -> rolled back to Fri 2027-04-09; later than 30-day date -> controls
        te = g.term_end_for("Gilmer", dt.date(2026, 10, 20))
        r = g.compute("plea_withdrawal", "2026-10-20", cal=CAL, term_end=te, plea_date="2026-10-20", county="Gilmer")
        self.assertEqual(r.legal_deadline, "2027-04-09")


class Years(unittest.TestCase):
    def test_leap_trigger_one_year(self):
        r = g.compute("habeas_misdemeanor", "2024-02-29", cal=CAL, traffic="no")
        self.assertEqual(r.raw_date, "2025-02-28")
        self.assertTrue(any("Leap-day" in w for w in r.warnings))

    def test_four_years_leap_to_leap(self):
        r = g.compute("habeas_felony", "2024-02-29", cal=CAL, death_sentence="no")
        self.assertEqual(r.legal_deadline, "2028-02-29")
        self.assertEqual(r.deadline_tier, "PROVISIONAL")  # calendar/trigger unverified

    def test_leap_anniversary_never_verified(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
            fh.write("2025-01-01\n")
            path = fh.name
        cal = g.Calendar(g.load_dates(path), None)
        r = g.compute("habeas_misdemeanor", "2024-02-29", cal=cal, traffic="no",
                      holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        os.unlink(path)

    def test_habeas_verified_when_inputs_verified(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
            fh.write("2027-01-01\n")
            path = fh.name
        cal = g.Calendar(g.load_dates(path), None)
        # finality 2026-03-10 + 1 yr = Wed 2027-03-10
        r = g.compute("habeas_misdemeanor", "2026-03-10", cal=cal, traffic="no",
                      holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.legal_deadline, "2027-03-10")
        # D14 m-4 (updated): a one-date file does not cover 2026–2027 → never VERIFIED
        self.assertNotEqual(r.deadline_tier, "VERIFIED")
        os.unlink(path)


class Stops(unittest.TestCase):
    def test_missing_trigger(self):
        self.assertTrue(g.compute("mnt", None, cal=CAL).stopped)

    def test_speedy_needs_terms(self):
        self.assertTrue(g.compute("speedy_trial_demand", "2026-10-29", cal=CAL).stopped)

    def test_amended_judgment_stops(self):
        self.assertTrue(g.compute("noa", "2026-10-29", cal=CAL, amended_judgment=True).stopped)

    def test_speedy_with_terms(self):
        terms = [dt.date(2026, 7, 13), dt.date(2026, 10, 12), dt.date(2027, 1, 11), dt.date(2027, 4, 12)]
        r = g.compute("speedy_trial_demand", "2026-10-29", cal=CAL, court_terms=terms)
        self.assertFalse(r.stopped)
        self.assertEqual(r.legal_deadline, "2027-04-11")
        self.assertEqual(r.deadline_tier, "PROVISIONAL")


class PostJudgment2025(unittest.TestCase):
    """HB 176 (2025) rules per O.C.G.A. §§ 17-7-93, 5-6-39.1 (status ANNOTATION until primary text logged)."""

    def test_plea_withdrawal_term_later(self):
        # judgment 2026-10-29 -> 30 days = 2026-11-30 (Mon, after weekend roll); term ends 2027-01-08 (Fri)
        r = g.compute("plea_withdrawal", "2026-10-29", cal=CAL, term_end=dt.date(2027, 1, 8), plea_date="2026-10-29",
                      term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertEqual(r.legal_deadline, "2027-01-08")

    def test_plea_withdrawal_30_days_later(self):
        r = g.compute("plea_withdrawal", "2026-10-29", cal=CAL, term_end=dt.date(2026, 11, 6), plea_date="2026-10-29",
                      term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertEqual(r.legal_deadline, "2026-11-30")

    def test_plea_withdrawal_needs_term(self):
        self.assertTrue(g.compute("plea_withdrawal", "2026-10-29", cal=CAL).stopped)

    def test_oot_leave_100_days(self):
        # original NOA period expired 2026-06-01 (Mon); +100 = 2026-09-09 (Wed)
        r = g.compute("oot_leave", "2026-06-01", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-09-09")

    def test_arrest_of_judgment_term_end_on_weekend(self):
        r = g.compute("arrest_of_judgment", "2026-10-29", cal=CAL, term_end=dt.date(2027, 1, 10))  # Sunday
        self.assertEqual(r.legal_deadline, "2027-01-08")


class PleaAppeal(unittest.TestCase):
    def test_plea_application_30_days(self):
        # plea judgment 2026-10-29 -> 2026-11-28 (Sat) -> 2026-11-30
        r = g.compute("plea_appeal_application", "2026-10-29", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-11-30")
        self.assertTrue(any("Godfrey" in n for n in r.notes))

    def test_noa_after_grant_10_days(self):
        # grant 2026-12-21 -> 12-31 (Thu) -> 2026-12-31
        r = g.compute("noa_after_application_granted", "2026-12-21", cal=CAL)
        self.assertEqual(r.legal_deadline, "2026-12-31")


class HabeasClassification(unittest.TestCase):
    def test_misdemeanor_unclassified_stops(self):
        self.assertTrue(g.compute("habeas_misdemeanor", "2026-01-15", cal=CAL).stopped)

    def test_traffic_180(self):
        # 2026-01-15 + 180 = 2026-07-14 (Tue)
        r = g.compute("habeas_traffic", "2026-01-15", cal=CAL, traffic="yes")
        self.assertEqual(r.legal_deadline, "2026-07-14")

    def test_felony_death_unknown_stops(self):
        self.assertTrue(g.compute("habeas_felony", "2026-01-15", cal=CAL).stopped)

    def test_mailbox_never_filing(self):
        r = g.compute("habeas_traffic", "2026-01-15", cal=CAL, traffic="yes", mailbox_date="2026-07-10")
        self.assertEqual(r.legal_deadline, "2026-07-14")
        self.assertTrue(any("Roberts v. Cooper" in w for w in r.warnings))


class Tiers(unittest.TestCase):
    def test_verified_only_when_everything_verified(self):
        # D14 m-4 (updated): VERIFIED requires a holiday file covering the year — use the official 2026 list
        cal = g.Calendar(g.load_dates(os.path.join(ROOT_DIR, "data", "holidays", "GA-2026.txt")), None)
        # 2026-10-29 + 10 = Sun 11-08 -> Mon 11-09
        with inspected(g, "PR-2"):   # Phase 2C: top tier needs direct-inspection provenance (synthetic fixture)
            r = g.compute("misd_report_letter", "2026-10-29", cal=cal,
                          holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.legal_deadline, "2026-11-09")
        # Acceptance control 2026-10-30: top tier renamed; never attorney-approved or certified
        self.assertEqual(r.deadline_tier, "PRIMARY_SOURCE_CHECKED")
        self.assertEqual(g.compute("misd_report_letter", "2026-10-29", cal=cal, holidays_verified=True,
                                   trigger_verified=True).deadline_tier, "PROVISIONAL")   # real provenance
        self.assertEqual((r.attorney_approval, r.release_certification), ("NOT_APPROVED", "NOT_CERTIFIED"))
        r2 = g.compute("misd_report_letter", "2026-10-29", cal=cal, holidays_verified=True)
        self.assertEqual(r2.deadline_tier, "PROVISIONAL")

    def test_known_rule_never_verified(self):
        r = g.compute("mnt", "2026-10-29", cal=CAL, holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")

    def test_tolling_forces_provisional(self):
        r = g.compute("misd_report_letter", "2026-10-29", cal=CAL, holidays_verified=True,
                      trigger_verified=True, tolled_days=3)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")

    def test_closure_file(self):
        cal = g.Calendar(None, {dt.date(2026, 11, 30)})  # emergency closure
        r = g.compute("mnt", "2026-10-29", cal=cal)
        self.assertEqual(r.legal_deadline, "2026-12-01")


if __name__ == "__main__":
    unittest.main()
