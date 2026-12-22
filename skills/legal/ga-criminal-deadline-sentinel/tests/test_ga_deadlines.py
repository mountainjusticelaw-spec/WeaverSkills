"""Tests for ga_deadlines.py. Holiday and term dates here are synthetic fixtures,
not statements about any real court calendar or the State's holiday list."""
import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "ga_deadlines.py"
sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPT.parent))

import ga_deadlines as gd  # noqa: E402


def rolled(row):
    return row["rolled_date"][:10] if isinstance(row, dict) else row.rolled_date[:10]


class TimeComputation(unittest.TestCase):
    def test_first_day_not_counted_last_day_counted(self):
        # Tue 2026-03-03 + 30 = Thu 2026-04-02
        row = gd.make_row("x", "r", "t", date(2026, 3, 3), 30, set())
        self.assertEqual(rolled(row), "2026-04-02")
        self.assertEqual(row.roll_reason, "none")

    def test_saturday_rolls_to_monday(self):
        # Thu 2026-01-01 + 30 = Sat 2026-01-31 -> Mon 2026-02-02
        row = gd.make_row("x", "r", "t", date(2026, 1, 1), 30, set())
        self.assertTrue(row.raw_date.startswith("2026-01-31"))
        self.assertEqual(rolled(row), "2026-02-02")

    def test_holiday_rolls_to_next_business_day(self):
        holidays = {date(2026, 4, 2)}  # synthetic
        row = gd.make_row("x", "r", "t", date(2026, 3, 3), 30, holidays)
        self.assertEqual(rolled(row), "2026-04-03")

    def test_weekend_then_monday_holiday_is_flagged(self):
        holidays = {date(2026, 2, 2)}  # synthetic Monday holiday
        row = gd.make_row("x", "r", "t", date(2026, 1, 1), 30, holidays)
        self.assertEqual(rolled(row), "2026-02-03")
        self.assertIn("ATTORNEY CONFIRM", row.roll_reason)

    def test_short_period_excludes_intermediate_weekend(self):
        # Fri 2026-03-06 + 5 business days = Fri 2026-03-13
        row = gd.make_row("x", "r", "t", date(2026, 3, 6), 5, set())
        self.assertEqual(rolled(row), "2026-03-13")

    def test_backward_count_rolls_earlier_never_later(self):
        # Mon 2026-03-16 - 10 = Fri 2026-03-06 (business day, no roll)
        self.assertEqual(rolled(gd.make_row("x", "r", "t", date(2026, 3, 16), 10, set(), backward=True)), "2026-03-06")
        # Wed 2026-03-18 - 10 = Sun 2026-03-08 -> Fri 2026-03-06
        row = gd.make_row("x", "r", "t", date(2026, 3, 18), 10, set(), backward=True)
        self.assertEqual(rolled(row), "2026-03-06")
        self.assertIn("ATTORNEY CONFIRM", row.roll_reason)

    def test_leap_day_anniversary_flagged(self):
        day, notes = gd.add_years(date(2028, 2, 29), 1)
        self.assertEqual(day, date(2029, 2, 28))
        self.assertTrue(notes)


class Als(unittest.TestCase):
    def test_mailed_notice_adds_three_days_before_counting(self):
        rows = gd.als_rows({"dds_notice_method": "mailed", "dds_mailing_date": "2026-03-02"}, set())
        # deemed received Thu 2026-03-05; +30 = Sat 2026-04-04 -> Mon 2026-04-06
        self.assertEqual(rolled(rows[0]), "2026-04-06")
        self.assertIn("2026-03-05", rows[0].trigger)

    def test_personal_service_also_reports_permit_expiry(self):
        rows = gd.als_rows({"dds_notice_method": "personal", "dds_service_date": "2026-03-03"}, set())
        self.assertEqual(rolled(rows[0]), "2026-04-02")
        self.assertEqual(rows[1].rolled_date, "2026-04-17")

    def test_bad_method_stops(self):
        result = gd.compute({"dds_notice_method": "email"}, set(), [])
        self.assertEqual(result["rows"], [])
        self.assertTrue(result["stopped"])


def terms_fixture():
    def term(name, start, regular=True):
        return gd.Term(name=name, start=date.fromisoformat(start), regular=regular, source_url="https://example.test")
    terms = [term("Jan", "2026-01-05"), term("Special", "2026-02-15", regular=False), term("Mar", "2026-03-02"),
             term("May", "2026-05-04"), term("Jul", "2026-07-06")]
    for current, following in zip(terms, terms[1:]):
        current.end = date.fromordinal(following.start.toordinal() - 1)
    return terms


class SpeedyTrial(unittest.TestCase):
    def test_filing_window_is_end_of_next_regular_term(self):
        rows = gd.speedy_rows({"charging_document_filed_date": "2026-01-20"}, terms_fixture())
        # filed in Jan; next regular term is Mar (Special skipped); Mar ends 2026-05-03
        self.assertEqual(rows[0].rolled_date, "2026-05-03")

    def test_clock_expires_at_end_of_second_term(self):
        rows = gd.speedy_rows({"charging_document_filed_date": "2026-01-20",
                               "speedy_demand_filed_date": "2026-03-10"}, terms_fixture())
        self.assertEqual(rows[1].rolled_date, "2026-07-05")
        self.assertTrue(any("juries" in note for note in rows[1].notes))

    def test_premature_demand_stops(self):
        result = gd.compute({"charging_document_filed_date": "2026-03-10",
                             "speedy_demand_filed_date": "2026-03-01"}, set(), terms_fixture())
        self.assertTrue(any("nullity" in item for item in result["stopped"]))

    def test_missing_terms_stop_instead_of_guessing(self):
        result = gd.compute({"charging_document_filed_date": "2026-01-20"}, set(), [])
        self.assertEqual(result["rows"], [])
        self.assertTrue(any("term calendar" in item for item in result["stopped"]))

    def test_premature_demand_keeps_filing_window_row(self):
        result = gd.compute({"charging_document_filed_date": "2026-03-10",
                             "speedy_demand_filed_date": "2026-03-01"}, set(), terms_fixture())
        self.assertTrue(any(row["rule"] == "O.C.G.A. 17-7-170(a)" for row in result["rows"]))

    def test_term_without_end_stops(self):
        result = gd.compute({"charging_document_filed_date": "2026-07-10"}, set(), terms_fixture())
        self.assertTrue(result["stopped"])

    def test_misdemeanor_clock_skips_civil_term(self):
        # Regression (audit SENT-1): 17-7-170(b) excludes civil terms for a misdemeanor.
        terms = terms_fixture()
        for term, kind in zip(terms, ["both", "both", "criminal", "civil", "criminal"]):
            term.term_type = kind
        terms.append(gd.Term(name="Sep", start=date(2026, 9, 7), regular=True, source_url="https://example.test",
                             term_type="criminal"))
        terms[-2].end = date(2026, 9, 6)
        rows = gd.speedy_rows({"charging_document_filed_date": "2026-01-20", "felony": False,
                               "speedy_demand_filed_date": "2026-03-10"}, terms)
        # Demand in Mar (criminal); May is civil and treated as not held; next regular is Jul, ending 2026-09-06.
        self.assertEqual(rows[1].rolled_date, "2026-09-06")
        self.assertTrue(any("May" in note and "17-7-170(b)" in note for note in rows[1].notes))
        # The same demand on a felony still ends with the May term.
        felony = gd.speedy_rows({"charging_document_filed_date": "2026-01-20", "felony": True,
                                 "speedy_demand_filed_date": "2026-03-10"}, terms)
        self.assertEqual(felony[1].rolled_date, "2026-07-05")

    def test_misdemeanor_without_term_type_stops(self):
        # Regression (audit SENT-1): without term types the civil-term exclusion cannot be applied.
        result = gd.compute({"charging_document_filed_date": "2026-01-20", "felony": False,
                             "speedy_demand_filed_date": "2026-03-10"}, set(), terms_fixture())
        self.assertFalse(any(row["rule"] == "O.C.G.A. 17-7-170(b)" for row in result["rows"]))
        self.assertTrue(any("term_type" in item for item in result["stopped"]))
        self.assertTrue(any(row["rule"] == "O.C.G.A. 17-7-170(a)" for row in result["rows"]))

    def test_competency_proceedings_stop_the_clock(self):
        # Regression (audit SENT-1): 17-7-170(f) excludes time a competency plea or trial is pending.
        result = gd.compute({"charging_document_filed_date": "2026-01-20", "competency_proceedings": True,
                             "speedy_demand_filed_date": "2026-03-10"}, set(), terms_fixture())
        self.assertFalse(any(row["rule"] == "O.C.G.A. 17-7-170(b)" for row in result["rows"]))
        self.assertTrue(any("17-7-170(f)" in item for item in result["stopped"]))

    def test_unknown_charge_class_warns(self):
        rows = gd.speedy_rows({"charging_document_filed_date": "2026-01-20",
                               "speedy_demand_filed_date": "2026-03-10"}, terms_fixture())
        self.assertTrue(any("charge class not given" in note for note in rows[1].notes))

    def test_term_type_column_loaded(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "terms.csv"
            path.write_text("county,court,term_name,start_date,regular,source_url,term_type\n"
                            "Example,State Court,May 2026,2026-05-04,yes,https://example.test,Civil\n",
                            encoding="utf-8")
            terms = gd.load_terms(path, "Example", "State Court")
        self.assertEqual(terms[0].term_type, "civil")

    def test_capital_case_not_computed(self):
        result = gd.compute({"charging_document_filed_date": "2026-01-20", "capital_case": True}, set(), terms_fixture())
        self.assertTrue(any("17-7-171" in item for item in result["stopped"]))


class NinetyDayClock(unittest.TestCase):
    def test_flags_when_bail_refusal_not_given(self):
        # Regression (audit SENT-3): 17-7-50 covers a person refused bail; a bond-set detainee is not assumed eligible.
        rows = gd.custody_rows({"in_custody": True, "indicted": False, "confinement_date": "2026-01-10"})
        self.assertTrue(any("refused bail" in note for note in rows[0].notes))
        rows = gd.custody_rows({"in_custody": True, "indicted": False, "confinement_date": "2026-01-10",
                                "bail_refused": True})
        self.assertFalse(any("refused bail" in note for note in rows[0].notes))


class CommandLine(unittest.TestCase):
    def test_usage_does_not_document_missing_option(self):
        # Regression (audit SENT-2): the docstring listed --as-of, which argparse does not define.
        self.assertNotIn("--as-of", gd.__doc__)


class OtherBlocks(unittest.TestCase):
    def test_motions_ten_days_after_arraignment(self):
        rows = gd.motions_rows({"arraignment_date": "2026-03-03"}, set())
        self.assertEqual(rolled(rows[0]), "2026-03-13")

    def test_recusal_rows_name_uscr_25_1_and_good_cause(self):
        # 2026-12-13 review: rule was named only "Uniform Superior Court Rules (recusal)".
        rows = gd.motions_rows({"grounds_learned_date": "2026-03-02", "hearing_or_trial_date": "2026-03-20"}, set())
        self.assertEqual([row.rule for row in rows], ["USCR 25.1", "USCR 25.1"])
        # 5 days, under 7, so intermediate weekend excluded: Mon 03-02 -> Mon 03-09
        self.assertEqual(rolled(rows[0]), "2026-03-09")
        # 10 days before Fri 03-20 -> Tue 03-10 (backward count)
        self.assertEqual(rolled(rows[1]), "2026-03-10")
        for row in rows:
            self.assertTrue(any("good cause" in note for note in row.notes))

    def test_discovery_only_for_felony_with_opt_in(self):
        self.assertTrue(gd.compute({"trial_date": "2026-03-16"}, set(), [])["stopped"])
        self.assertTrue(gd.compute({"trial_date": "2026-03-16", "felony": True}, set(), [])["stopped"])

    def test_discovery_controlling_date_is_earlier(self):
        rows = gd.discovery_rows({"trial_date": "2026-03-16", "felony": True, "discovery_opt_in_date": "2026-01-10",
                                  "state_compliance_date": "2026-03-02"}, set())
        # compliance +10 = Thu 2026-03-12; trial -5 business days = Mon 2026-03-09
        controls = [row for row in rows if row.deadline.endswith("(controls)")][0]
        self.assertEqual(controls.rolled_date[:10], "2026-03-09")

    def test_compliance_date_without_trial_date_still_computed(self):
        rows = gd.discovery_rows({"felony": True, "discovery_opt_in_date": "2026-01-10",
                                  "state_compliance_date": "2026-03-02"}, set())
        self.assertEqual([rolled(row) for row in rows], ["2026-03-12"])
        self.assertTrue(any("No trial date" in note for note in rows[0].notes))

    def test_one_bad_date_does_not_drop_sibling_rows(self):
        result = gd.compute({"arraignment_date": "2026-03-03", "grounds_learned_date": "not a date",
                             "trial_date": "2026-03-16", "felony": True, "discovery_opt_in_date": "2026-01-10",
                             "state_compliance_date": "garbage"}, set(), [])
        names = [row["deadline"] for row in result["rows"]]
        self.assertIn("Pretrial motions, demurrers, special pleas", names)
        self.assertIn("State's discovery due", names)
        self.assertIn("Defense reciprocal discovery (outer limit)", names)
        self.assertEqual(len(result["stopped"]), 2)

    def test_ninety_day_clock_only_when_unindicted_and_in_custody(self):
        self.assertEqual(gd.custody_rows({"in_custody": True, "indicted": True, "confinement_date": "2026-01-01"}), [])
        rows = gd.custody_rows({"in_custody": True, "confinement_date": "2026-01-01"})
        self.assertEqual(rows[0].rolled_date, "2026-04-01")


class PostConviction(unittest.TestCase):
    def test_untimely_mnt_does_not_extend_notice_of_appeal(self):
        rows = gd.post_conviction_rows({"judgment_entered_date": "2026-03-03", "mnt_filed_date": "2026-04-20",
                                        "mnt_ruling_date": "2026-06-01"}, set())
        noa = [row for row in rows if row.deadline.startswith("Notice of appeal")][0]
        self.assertEqual(rolled(noa), "2026-04-02")

    def test_timely_mnt_runs_notice_from_ruling(self):
        rows = gd.post_conviction_rows({"judgment_entered_date": "2026-03-03", "mnt_filed_date": "2026-03-20",
                                        "mnt_ruling_date": "2026-06-01"}, set())
        noa = [row for row in rows if row.deadline.startswith("Notice of appeal")][0]
        self.assertEqual(rolled(noa), "2026-07-01")

    def test_timely_mnt_pending_ruling_keeps_appeal_row_open(self):
        rows = gd.post_conviction_rows({"judgment_entered_date": "2026-03-03", "mnt_filed_date": "2026-03-20"}, set())
        noa = [row for row in rows if row.deadline.startswith("Notice of appeal")]
        self.assertEqual(len(noa), 1)
        self.assertEqual(noa[0].rolled_date, "not yet triggered")

    def test_untimely_mnt_pending_ruling_runs_from_judgment(self):
        rows = gd.post_conviction_rows({"judgment_entered_date": "2026-03-03", "mnt_filed_date": "2026-04-20"}, set())
        noa = [row for row in rows if row.deadline.startswith("Notice of appeal")][0]
        self.assertEqual(rolled(noa), "2026-04-02")

    def test_ruling_without_filing_date_stops_but_keeps_other_rows(self):
        result = gd.compute({"judgment_entered_date": "2026-03-03", "mnt_ruling_date": "2026-06-01",
                             "conviction_final_date": "2026-03-03", "conviction_class": "traffic_misdemeanor"},
                            set(), [])
        names = [row["deadline"] for row in result["rows"]]
        self.assertIn("Motion for new trial", names)
        self.assertFalse(any(name.startswith("Notice of appeal") for name in names))
        self.assertTrue(any("40-13-33" in row["rule"] for row in result["rows"]))
        self.assertTrue(any("MNT filing date" in item for item in result["stopped"]))

    def test_bad_mnt_filing_date_keeps_mnt_row(self):
        result = gd.compute({"judgment_entered_date": "2026-03-03", "mnt_filed_date": "garbage"}, set(), [])
        names = [row["deadline"] for row in result["rows"]]
        self.assertEqual(names, ["Motion for new trial"])
        self.assertTrue(any("mnt_filed_date" in item for item in result["stopped"]))

    def test_bad_habeas_class_does_not_drop_appeal_rows(self):
        result = gd.compute({"judgment_entered_date": "2026-03-03", "conviction_final_date": "2026-03-03",
                             "conviction_class": "unknown"}, set(), [])
        names = [row["deadline"] for row in result["rows"]]
        self.assertIn("Motion for new trial", names)
        self.assertIn("Notice of appeal", names)
        self.assertTrue(any("conviction_class" in item for item in result["stopped"]))

    def test_sentence_modification_takes_later_period(self):
        rows = gd.post_conviction_rows({"sentence_date": "2026-01-05", "remittitur_received_date": "2026-12-01"}, set())
        # 1 year = 2027-01-05; remittitur +120 = 2027-03-31 (Wed) -> later controls
        self.assertEqual(rolled(rows[0]), "2027-03-31")

    def test_traffic_misdemeanor_uses_180_days(self):
        rows = gd.post_conviction_rows({"conviction_final_date": "2026-03-03",
                                        "conviction_class": "traffic_misdemeanor"}, set())
        self.assertIn("40-13-33", rows[0].rule)
        self.assertEqual(rolled(rows[0]), "2026-08-31")  # 2026-08-30 is a Sunday


class PleaConviction(unittest.TestCase):
    """O.C.G.A. 5-6-35(a)(5.3), 17-7-93(d) and 5-6-39.1 (H.B. 176, 2025). Synthetic dates and terms."""

    def rows(self, facts, terms=None):
        return gd.post_conviction_rows(facts, set(), None, terms)

    def named(self, rows, start):
        return [row for row in rows if row.deadline.startswith(start)]

    def test_plea_appeal_is_by_application_not_notice(self):
        rows = self.rows({"judgment_entered_date": "2026-03-03", "conviction_by_plea": True})
        application = self.named(rows, "Application for discretionary appeal")
        self.assertEqual([rolled(row) for row in application], ["2026-04-02"])
        self.assertIn("5-6-35(a)(5.3)", application[0].rule)
        self.assertEqual(self.named(rows, "Notice of appeal"), [])

    def test_effective_date_boundary(self):
        on_the_day = self.rows({"judgment_entered_date": "2025-05-14", "conviction_by_plea": True})
        self.assertEqual(len(self.named(on_the_day, "Application")), 1)
        result = gd.compute({"judgment_entered_date": "2025-05-13", "conviction_by_plea": True}, set(), [])
        names = [row["deadline"] for row in result["rows"]]
        self.assertIn("Notice of appeal", names)
        self.assertFalse(any(name.startswith(("Application", "Motion to withdraw")) for name in names))
        self.assertTrue(any("17-7-93(d)" in item for item in result["stopped"]))

    def test_plea_before_and_judgment_after_gives_the_protective_application(self):
        rows = self.rows({"judgment_entered_date": "2025-06-02", "plea_entered_date": "2025-05-01"})
        row = self.named(rows, "Application")[0]
        self.assertTrue(any("protective filing" in note for note in row.notes))
        self.assertEqual(rolled(row), "2025-07-02")

    def test_new_trial_dates_never_extend_the_plea_application(self):
        rows = self.rows({"judgment_entered_date": "2026-03-03", "conviction_by_plea": True,
                          "mnt_filed_date": "2026-03-20", "mnt_ruling_date": "2026-06-01"})
        row = self.named(rows, "Application")[0]
        self.assertEqual(rolled(row), "2026-04-02")
        self.assertTrue(any("not used to extend" in note for note in row.notes))

    def test_unknown_plea_or_trial_warns_on_every_notice_row(self):
        for extra in ({}, {"mnt_filed_date": "2026-03-20"},
                      {"mnt_filed_date": "2026-03-20", "mnt_ruling_date": "2026-06-01"},
                      {"mnt_filed_date": "2026-04-20"}):
            row = self.named(self.rows({"judgment_entered_date": "2026-03-03", **extra}), "Notice of appeal")[0]
            self.assertTrue(any("5-6-35(a)(5.3)" in note for note in row.notes), extra)
        trial = self.named(self.rows({"judgment_entered_date": "2026-03-03", "conviction_by_plea": False}),
                           "Notice of appeal")[0]
        self.assertFalse(any("5-6-35(a)(5.3)" in note for note in trial.notes))

    def test_conflicting_or_bad_plea_facts_stop_the_appeal_row(self):
        for facts in ({"conviction_by_plea": "yes"},
                      {"conviction_by_plea": False, "plea_withdrawal_ruling_date": "2026-06-01"},
                      {"conviction_by_plea": False, "plea_entered_date": "2026-03-02"},
                      {"conviction_by_plea": True, "plea_entered_date": "2026-03-04"}):
            result = gd.compute({"judgment_entered_date": "2026-03-03", **facts}, set(), [])
            names = [row["deadline"] for row in result["rows"]]
            self.assertEqual(names, ["Motion for new trial"], facts)
            self.assertEqual(len(result["stopped"]), 1, facts)

    def test_withdrawal_reports_the_later_term_end_beside_the_30_day_date(self):
        terms = [gd.Term("March", date(2026, 3, 2), True, "u", date(2026, 5, 3)), gd.Term("May", date(2026, 5, 4), True, "u")]
        facts = {"judgment_entered_date": "2026-03-03", "plea_entered_date": "2026-03-03"}
        found = self.named(self.rows(facts, terms), "Motion to withdraw")
        self.assertEqual([rolled(row) for row in found], ["2026-04-02", "2026-05-03"])

    def test_withdrawal_term_ending_first_leaves_the_30_day_date(self):
        terms = [gd.Term("January", date(2026, 1, 5), True, "u", date(2026, 3, 8)), gd.Term("March", date(2026, 3, 9), True, "u")]
        facts = {"judgment_entered_date": "2026-03-03", "plea_entered_date": "2026-03-03"}
        found = self.named(self.rows(facts, terms), "Motion to withdraw")
        self.assertEqual([rolled(row) for row in found], ["2026-04-02"])

    def test_withdrawal_keeps_the_30_day_date_when_the_term_is_unknown(self):
        uncovered = [gd.Term("Later", date(2027, 1, 4), True, "u")]
        for facts, terms in (({"conviction_by_plea": True}, None), ({"plea_entered_date": "2026-03-03"}, None),
                             ({"plea_entered_date": "2026-03-03"}, uncovered)):
            found = self.named(self.rows({"judgment_entered_date": "2026-03-03", **facts}, terms), "Motion to withdraw")
            self.assertEqual([rolled(row) for row in found], ["2026-04-02"])
            self.assertTrue(any("Term end not computed" in note for note in found[0].notes))

    def test_term_table_reaches_the_withdrawal_row_through_compute(self):
        terms = [gd.Term("March", date(2026, 3, 2), True, "u", date(2026, 5, 3)), gd.Term("May", date(2026, 5, 4), True, "u")]
        result = gd.compute({"judgment_entered_date": "2026-03-03", "plea_entered_date": "2026-03-03"}, set(), terms)
        self.assertIn("2026-05-03", [row["rolled_date"] for row in result["rows"]])

    def test_order_on_withdrawal_motion_runs_a_notice_of_appeal(self):
        rows = self.rows({"judgment_entered_date": "2026-03-03", "plea_withdrawal_ruling_date": "2026-06-01"})
        order = self.named(rows, "Notice of appeal from the order")
        self.assertEqual([(row.rule, rolled(row)) for row in order], [("O.C.G.A. 5-6-38(a)", "2026-07-01")])
        self.assertTrue(any("left the question open" in note for note in order[0].notes))
        # The order itself shows a plea, so the appeal from the judgment is an application.
        self.assertEqual([rolled(row) for row in self.named(rows, "Application")], ["2026-04-02"])
        self.assertEqual(len(self.named(rows, "Notice of appeal")), 1)

    def test_order_before_judgment_stops(self):
        result = gd.compute({"judgment_entered_date": "2026-03-03", "plea_withdrawal_ruling_date": "2026-02-01"},
                            set(), [])
        self.assertFalse(any(row["deadline"].startswith("Notice of appeal") for row in result["rows"]))
        self.assertTrue(any("before judgment_entered_date" in item for item in result["stopped"]))

    def test_plea_facts_without_the_judgment_date_stop(self):
        for facts in ({"conviction_by_plea": True}, {"plea_entered_date": "2026-03-03"},
                      {"mnt_filed_date": "2026-03-20"}, {"plea_withdrawal_ruling_date": "2026-06-01"}):
            result = gd.compute(facts, set(), [])
            self.assertTrue(any("NOT computed" in item for item in result["stopped"]), facts)
        sentence = gd.compute({"sentence_date": "2026-03-03"}, set(), [])["rows"][0]
        self.assertTrue(any("NOT computed" in note for note in sentence["notes"]))

    def test_application_row_carries_the_extension_and_source_flags(self):
        row = self.named(self.rows({"judgment_entered_date": "2026-03-03", "conviction_by_plea": True}),
                         "Application")[0]
        self.assertTrue(any("on or before this date (5-6-39(a)(5)" in note for note in row.notes))
        self.assertIn(gd.SOURCE_NOTE, row.notes)

    def test_special_term_does_not_end_the_pleas_regular_term(self):
        terms = [gd.Term("March", date(2026, 3, 2), True, "u", date(2026, 3, 15)),
                 gd.Term("Special", date(2026, 3, 16), False, "u", date(2026, 5, 3)),
                 gd.Term("May", date(2026, 5, 4), True, "u")]
        facts = {"judgment_entered_date": "2026-03-03", "plea_entered_date": "2026-03-03"}
        found = self.named(self.rows(facts, terms), "Motion to withdraw")
        self.assertEqual([rolled(row) for row in found], ["2026-04-02", "2026-05-03"])
        self.assertTrue(any("special term falls inside" in note for note in found[1].notes))
        in_special = self.named(self.rows({"judgment_entered_date": "2026-03-20", "plea_entered_date": "2026-03-20"},
                                          terms), "Motion to withdraw")
        self.assertEqual(len(in_special), 1)
        self.assertTrue(any("special term 'Special' began" in note for note in in_special[0].notes))

    def test_term_end_says_how_it_was_derived(self):
        terms = [gd.Term("March", date(2026, 3, 2), True, "u", date(2026, 9, 6)),
                 gd.Term("September", date(2026, 9, 7), True, "u")]
        facts = {"judgment_entered_date": "2026-03-03", "plea_entered_date": "2026-03-03"}
        row = self.named(self.rows(facts, terms), "Motion to withdraw")[1]
        self.assertTrue(any("wrong if the table omits a term" in note for note in row.notes))

    def test_out_of_time_relief_is_for_trial_convictions(self):
        row = self.rows({"missed_deadline_date": "2026-03-03"})[0]
        self.assertEqual(rolled(row), "2026-06-11")
        self.assertIn(gd.PLEA_OR_TRIAL, row.notes)
        leave = self.rows({"out_of_time_leave_granted_date": "2026-03-03"})[0]
        self.assertEqual((leave.rule, rolled(leave)), ("O.C.G.A. 5-6-39.1(a)(2)", "2026-04-02"))
        self.assertIn(gd.PLEA_OR_TRIAL, leave.notes)

    def test_no_out_of_time_date_for_a_plea_of_any_date(self):
        # The pattern in Charles: an old plea, leave granted, notice filed, appeal dismissed.
        for extra in ({"out_of_time_leave_granted_date": "2026-12-01"}, {"missed_deadline_date": "2026-03-03"}):
            for judgment in ("1997-03-03", "2026-03-03"):
                result = gd.compute({"judgment_entered_date": judgment, "conviction_by_plea": True, **extra}, set(), [])
                self.assertFalse(any("5-6-39.1" in row["rule"] for row in result["rows"]), extra)
                self.assertTrue(any("does not bring back" in item for item in result["stopped"]), extra)


class ActsOf2025(unittest.TestCase):
    """H.B. 176 finality with dead-docketed counts; S.B. 244 fee motion. Synthetic dates."""

    def notes(self, facts, deadline):
        rows = [row for row in gd.compute(facts, set(), [])["rows"] if row["deadline"].startswith(deadline)]
        self.assertEqual(len(rows), 1, deadline)
        return rolled(gd.Row(**rows[0])), " ".join(rows[0]["notes"])

    def test_dead_docketed_counts_do_not_move_the_dates(self):
        facts = {"judgment_entered_date": "2026-03-03", "conviction_by_plea": False}
        for deadline in ("Motion for new trial", "Notice of appeal"):
            before, plain = self.notes(facts, deadline)
            after, noted = self.notes({**facts, "dead_docketed_counts": True}, deadline)
            self.assertEqual((before, after), ("2026-04-02", "2026-04-02"))
            self.assertIn("If any count was dead-docketed or left open, say so", plain)
            self.assertIn("Do not wait for those counts", noted)
            self.assertIn("filed written disposition or dead-docket order", noted)
            _, silent = self.notes({**facts, "dead_docketed_counts": False}, deadline)
            self.assertNotIn("dead-docketed", silent)

    def test_dead_docket_note_reaches_the_plea_application(self):
        facts = {"judgment_entered_date": "2026-03-03", "conviction_by_plea": True, "dead_docketed_counts": True}
        for deadline in ("Application for discretionary appeal", "Motion to withdraw guilty plea"):
            self.assertIn("5-6-34(a)(1)(A)", self.notes(facts, deadline)[1])

    def test_dead_docket_before_the_act_is_left_to_the_attorney(self):
        _, noted = self.notes({"judgment_entered_date": "2025-05-13", "dead_docketed_counts": True},
                              "Notice of appeal")
        self.assertIn("Seals v. State", noted)
        self.assertNotIn("is final when the rest", noted)

    def test_dead_docket_flag_without_a_judgment_stops(self):
        stopped = gd.compute({"dead_docketed_counts": True}, set(), [])["stopped"]
        self.assertTrue(any("judgment_entered_date not given" in item for item in stopped))
        self.assertEqual(gd.compute({"dead_docketed_counts": False}, set(), [])["stopped"], [])

    def test_fee_motion_is_45_days_and_rolls(self):
        day, noted = self.notes({"prosecutor_disqualified_for_conduct": True,
                                 "case_terminated_date": "2026-03-04"}, "Motion for attorney's fees")
        self.assertEqual(day, "2026-04-20")  # raw 2026-04-18 is a Saturday
        self.assertIn("improper", noted)

    def test_fee_motion_stops(self):
        for facts, reason in (({"prosecutor_disqualified_for_conduct": True}, "without case_terminated_date"),
                              ({"prosecutor_disqualified_for_conduct": True, "case_terminated_date": "2025-05-13"},
                               "pending on or after"),
                              ({"prosecutor_disqualified_for_conduct": "yes"}, "must be true or false"),
                              ({"prosecutor_disqualified_for_conduct": 1}, "must be true or false"),
                              ({"dead_docketed_counts": 1, "judgment_entered_date": "2026-03-03"},
                               "must be true or false"),
                              ({"dead_docketed_counts": "yes", "judgment_entered_date": "2026-03-03"},
                               "must be true or false")):
            result = gd.compute(facts, set(), [])
            self.assertTrue(any(reason in item for item in result["stopped"]), facts)
            self.assertFalse(any("17-11-6" in row["rule"] for row in result["rows"]), facts)

    def test_no_fee_motion_without_disqualification(self):
        self.assertEqual(gd.compute({"case_terminated_date": "2026-03-04"}, set(), [])["rows"], [])


class Cli(unittest.TestCase):
    def test_markdown_output_marks_everything_proposed_and_warns_without_holidays(self):
        with tempfile.TemporaryDirectory() as tmp:
            facts = Path(tmp) / "facts.json"
            facts.write_text(json.dumps({"dds_notice_method": "personal", "dds_service_date": "2026-03-03",
                                         "arraignment_date": "2026-03-03"}), encoding="utf-8")
            out = subprocess.run([sys.executable, "-B", str(SCRIPT), "--facts", str(facts)],
                                 capture_output=True, text=True, check=True).stdout
        self.assertIn("PROPOSED", out)
        self.assertIn("no holiday table loaded", out)
        self.assertNotIn("CONFIRMED", out)

    def test_holiday_and_term_csv_loading(self):
        with tempfile.TemporaryDirectory() as tmp:
            hol = Path(tmp) / "h.csv"
            hol.write_text("date,name,source\n2026-04-02,Synthetic,fixture\n", encoding="utf-8")
            terms = Path(tmp) / "t.csv"
            terms.write_text("county,court,term_name,start_date,regular,source_url\n"
                             "Testing,State Court,Jan,2026-01-05,yes,https://example.test\n"
                             "Testing,State Court,Mar,2026-03-02,yes,https://example.test\n"
                             "Other,State Court,Feb,2026-02-01,yes,https://example.test\n", encoding="utf-8")
            self.assertEqual(gd.load_holidays(hol), {date(2026, 4, 2)})
            loaded = gd.load_terms(terms, "testing", "state court")
            self.assertEqual([term.name for term in loaded], ["Jan", "Mar"])
            self.assertEqual(loaded[0].end, date(2026, 3, 1))
            self.assertIsNone(loaded[1].end)


if __name__ == "__main__":
    unittest.main()
