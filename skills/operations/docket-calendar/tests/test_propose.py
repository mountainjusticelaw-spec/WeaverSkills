"""Synthetic dates and draft shapes for the docket checker. Not a legal evaluation."""

import json
import subprocess
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

import propose  # noqa: E402


def row(**overrides):
    base = {
        "id": "P-1",
        "kind": "APPEARANCE",
        "tier": 2,
        "obligation": True,
        "clock": "court-stated",
        "title": "Hearing",
        "source": {
            "locator": "order page 1",
            "quote": "This matter is set for March 3, 2026 at 9:00 a.m.",
            "basis": "document",
        },
        "stated_date": "2026-03-03",
        "computed_date": None,
        "protective_date": None,
        "status": "proposed",
        "approvals_required": 1,
        "law_status": "not-applicable",
        "trigger_certain": True,
        "conflicts": [],
        "notes": [],
    }
    base.update(overrides)
    return base


def proposal(*rows, matter="synthetic-01"):
    return {"schema": propose.SCHEMA, "matter_ref": matter, "rows": list(rows)}


class CountTests(unittest.TestCase):
    def test_five_day_period_skips_the_weekend(self):
        # The interval used in Cleveland v. Katz, 311 Ga. App. 880 (2011):
        # filed Friday, August 14, 2009; five days; the intervening weekend excluded.
        result = propose.count_period(
            date(2009, 8, 14), 5, set(), False, "personal", "other"
        )
        self.assertEqual(result["legal_status"], "UNVERIFIED-LAW")
        self.assertIsNone(result["chosen"])
        variant = result["variants"][0]
        self.assertEqual(variant["raw"], "2009-08-21")
        self.assertEqual(variant["statute_roll"], "2009-08-21")

    def test_mail_service_adds_three_days_only_when_the_cpa_is_named(self):
        named = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "email", "service-of-paper", "ocga-9-11-6"
        )
        self.assertEqual(len(named["variants"]), 1)
        self.assertEqual(named["variants"][0]["days"], 33)
        self.assertEqual(named["variants"][0]["added_for_service"], 3)
        unnamed = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "email", "service-of-paper"
        )
        self.assertEqual(unnamed["variants"][0]["days"], 30)
        self.assertEqual(unnamed["variants"][0]["added_for_service"], 0)

    def test_entry_of_an_order_does_not_gain_three_days(self):
        result = propose.count_period(
            date(2026, 1, 21), 30, set(), False, "mail", "entry-of-order", "ocga-9-11-6"
        )
        self.assertEqual(result["variants"][0]["days"], 30)
        self.assertEqual(result["variants"][0]["added_for_service"], 0)

    def test_e_filing_provider_keeps_both_clocks(self):
        result = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "e-filing-provider", "service-of-paper",
            "ocga-9-11-6",
        )
        self.assertIsNone(result["chosen"])
        self.assertEqual([item["days"] for item in result["variants"]], [30, 33])

    def test_added_service_days_never_shorten_a_short_period(self):
        # Asserts the forward clock with three days added is never earlier than the clock without
        # them. Detects the defect found 2026-12-15: a 6-day period counts business days, but 6 + 3
        # = 9 was counted as calendar days and could end first.
        holidays = {date(2026, 9, 7), date(2026, 5, 25)}
        day = date(2026, 1, 1)
        while day < date(2027, 1, 1):
            for days in range(1, 8):
                plain = propose.count_period(
                    day, days, holidays, False, "personal", "service-of-paper", "ocga-9-11-6"
                )["results"][0]
                mailed = propose.count_period(
                    day, days, holidays, False, "mail", "service-of-paper", "ocga-9-11-6"
                )["results"][0]
                self.assertGreaterEqual(mailed["statute_roll"], plain["statute_roll"], (day, days))
            day += timedelta(days=1)
        # Served Friday 2026-09-04, Labor Day supplied: 6 business days end Tuesday 2026-09-15,
        # while 9 calendar days would end Sunday 2026-09-13 and roll to Monday 2026-09-14.
        pinned = propose.count_period(
            date(2026, 9, 4), 6, holidays, False, "mail", "service-of-paper", "ocga-9-11-6"
        )["results"][0]
        self.assertEqual(pinned["statute_roll"], "2026-09-15")

    def test_backward_count_cannot_run_from_service_of_a_paper(self):
        # Asserts a backward count with the service trigger is refused. Detects three days being
        # added to an "at least N days before" period, which no paper's service starts.
        with self.assertRaisesRegex(ValueError, "backward"):
            propose.count_period(
                date(2026, 3, 31), 30, set(), True, "mail", "service-of-paper", "ocga-9-11-6"
            )

    def test_supplied_christmas_rolls_and_december_24_does_not(self):
        christmas = {date(2026, 12, 25)}
        landed = propose.count_period(
            date(2026, 11, 25), 30, christmas, False, "personal", "other"
        )
        self.assertEqual(landed["variants"][0]["raw"], "2026-12-25")
        self.assertEqual(landed["variants"][0]["statute_roll"], "2026-12-28")
        eve = propose.count_period(
            date(2026, 11, 24), 30, christmas, False, "personal", "other"
        )
        self.assertEqual(eve["variants"][0]["raw"], "2026-12-24")
        self.assertEqual(eve["variants"][0]["statute_roll"], "2026-12-24")
        bare = propose.count_period(
            date(2026, 11, 25), 30, set(), False, "personal", "other"
        )
        self.assertEqual(bare["variants"][0]["statute_roll"], "2026-12-25")

    def test_backward_count_that_lands_on_sunday_is_not_chosen(self):
        result = propose.count_period(
            date(2026, 3, 31), 30, set(), True, "personal", "other"
        )
        variant = result["variants"][0]
        self.assertEqual(date(2026, 3, 31).weekday(), 1)  # Tuesday
        self.assertEqual(variant["raw"], "2026-03-01")
        self.assertEqual(date(2026, 3, 1).weekday(), 6)  # Sunday
        self.assertEqual(variant["statute_roll"], "2026-03-02")
        self.assertEqual(variant["earliest_business_day"], "2026-02-27")
        self.assertIsNone(result["chosen"])

    def test_nonpositive_days_fail_before_service_is_added(self):
        for days in (0, -2):
            with self.assertRaisesRegex(ValueError, "at least 1"):
                propose.count_period(
                    date(2026, 11, 2), days, set(), False, "mail",
                    "service-of-paper", "ocga-9-11-6",
                )
        completed = subprocess.run(
            [
                sys.executable, str(SCRIPTS / "propose.py"), "count",
                "--trigger", "2026-11-02", "--days", "0",
                "--service", "mail", "--trigger-kind", "service-of-paper",
                "--authority", "ocga-9-11-6",
            ],
            capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 2)
        self.assertIn("at least 1", json.loads(completed.stdout)["error"])

    def test_command_refuses_to_choose(self):
        completed = subprocess.run(
            [
                sys.executable, str(SCRIPTS / "propose.py"), "count",
                "--trigger", "2026-03-31", "--days", "30", "--backward",
            ],
            check=True, capture_output=True, text=True,
        )
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["legal_status"], "UNVERIFIED-LAW")
        self.assertIsNone(payload["chosen"])


class CheckTests(unittest.TestCase):
    def test_valid_court_stated_row_passes(self):
        self.assertEqual(propose.check_proposal(proposal(row())), [])

    def test_verified_status_and_forbidden_fields_fail(self):
        problems = propose.check_proposal(proposal(row(
            status="verified", operative_date="2026-03-03", entered=True, sent=True,
        )))
        self.assertTrue(any("status" in item for item in problems))
        self.assertTrue(any("operative_date" in item for item in problems))
        self.assertTrue(any("entered" in item for item in problems))
        self.assertTrue(any("sent" in item for item in problems))

    def test_unlisted_fields_fail_at_every_level(self):
        # Asserts a field name outside the draft's list is refused. Detects the gap found
        # 2026-12-15, when verified_by, filed_on and entered_in_clio passed the checker, and the
        # spellings an independent review found a word match would still miss.
        for key in ("Verified", "verified_by", "filed_on", "entered_in_clio", "clientNotified",
                    "verifiedby", "HTMLVerified", "verification_status", "approved_by", "docketed",
                    "served_on", "calendar_entry", "state"):
            with self.subTest(key=key):
                problems = propose.check_proposal(proposal(row(**{key: "verified"})))
                self.assertTrue(any("forbidden field" in item for item in problems), key)
        source = row()
        source["source"]["verified_by"] = "role"
        computed = self._computed()
        computed["computation"]["checked_by"] = "role"
        result = self._computed()
        result["computation"]["results"][0]["confirmed"] = True
        instruction = row(embedded_instruction={
            "text": "calendar this", "treated_as": "data", "done": True,
        })
        for nested in (source, computed, result, instruction):
            self.assertTrue(any(
                "forbidden field" in item for item in propose.check_proposal(proposal(nested))
            ))
        outer = proposal(row())
        outer["approved"] = True
        self.assertTrue(any("forbidden field" in item for item in propose.check_proposal(outer)))

    def test_short_extended_period_needs_the_earliest_reading_as_protective(self):
        # Asserts a 6-day period extended for mail service carries the earlier of its two readings
        # and fails without a protective date on or before it. Detects a draft that shows only the
        # later reading of an open question.
        counted = propose.count_period(
            date(2026, 9, 4), 6, {date(2026, 9, 7)}, False, "mail", "service-of-paper",
            "ocga-9-11-6",
        )
        self.assertEqual(counted["results"][0]["statute_roll"], "2026-09-15")
        self.assertEqual(counted["results"][0]["earliest_reading"], "2026-09-14")
        short = row(
            kind="DEADLINE-RULE", tier=2, clock="computed", stated_date=None,
            computed_date="2026-09-15", law_status="unverified", status="unverified-law",
            service="mail",
            computation={
                "trigger": "2026-09-04", "days": 6, "direction": "forward", "service": "mail",
                "trigger_kind": "service-of-paper", "authority": "ocga-9-11-6",
                "holidays": ["2026-09-07"], "results": counted["results"],
            },
        )
        for late in (None, "2026-09-15"):
            short["protective_date"] = late
            self.assertTrue(any(
                "2026-09-14" in item for item in propose.check_proposal(proposal(short))
            ))
        short["protective_date"] = "2026-09-14"
        self.assertEqual(propose.check_proposal(proposal(short)), [])

    def test_both_clocks_need_a_protective_date_at_every_tier(self):
        # Asserts a Tier 2 e-filing-provider row without a protective date fails, and passes with
        # the shorter clock's date. Detects a draft that shows day 33 with no warning that a
        # court may treat day 30 as the last day.
        counted = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "e-filing-provider", "service-of-paper",
            "ocga-9-11-6",
        )
        short, long = (item["statute_roll"] for item in counted["results"])
        both = row(
            kind="DEADLINE-RULE", tier=2, clock="computed", stated_date=None,
            computed_date=short, alternate_computed_date=long, law_status="unverified",
            status="unverified-law", service="e-filing-provider", notes=["both clocks"],
            computation={
                "trigger": "2026-11-02", "days": 30, "direction": "forward",
                "service": "e-filing-provider", "trigger_kind": "service-of-paper",
                "authority": "ocga-9-11-6", "holidays": [], "results": counted["results"],
            },
        )
        self.assertTrue(any(
            "protective_date" in item for item in propose.check_proposal(proposal(both))
        ))
        both["protective_date"] = long
        self.assertTrue(any("later" in item for item in propose.check_proposal(proposal(both))))
        both["protective_date"] = short
        self.assertEqual(propose.check_proposal(proposal(both)), [])

    def test_malformed_notes_are_reported(self):
        problems = propose.check_proposal(proposal(row(notes=3)))
        self.assertTrue(any("notes" in item for item in problems))
        problems = propose.check_proposal(proposal(row(notes=[1])))
        self.assertTrue(any("notes" in item for item in problems))

    def test_a_blank_conflict_and_a_null_locator_fail(self):
        self.assertTrue(propose.check_proposal(proposal(row(status="conflict", conflicts=[]))))
        self.assertTrue(propose.check_proposal(proposal(row(
            source={"locator": None, "quote": "A hearing.", "basis": "document"},
        ))))
        self.assertTrue(propose.check_proposal(proposal(row(
            source={"locator": "order page 1", "quote": "  ", "basis": "document"},
        ))))

    def test_filename_cannot_carry_a_date(self):
        bad = row(source={"locator": "Hearing_Continued_to_March.pdf", "quote": "", "basis": "filename"})
        self.assertTrue(propose.check_proposal(proposal(bad)))
        good = row(
            clock="none", stated_date=None, status="conflict",
            source={"locator": "Hearing_Continued_to_March.pdf", "quote": "", "basis": "filename"},
            conflicts=["filename is not the document"],
        )
        self.assertEqual(propose.check_proposal(proposal(good)), [])

    def test_continuance_without_a_date_stays_empty(self):
        bad = row(continuance_sets_date=False)
        self.assertTrue(propose.check_proposal(proposal(bad)))
        good = row(
            clock="none", stated_date=None, continuance_sets_date=False,
            status="missing-source",
        )
        self.assertEqual(propose.check_proposal(proposal(good)), [])

    def test_two_reported_times_stay_unresolved(self):
        bad = row(times=["09:00", "09:30"], time="09:00")
        self.assertTrue(propose.check_proposal(proposal(bad)))
        good = row(times=["09:00", "09:30"], time=None, status="conflict", conflicts=["9:00 and 9:30"])
        self.assertEqual(propose.check_proposal(proposal(good)), [])

    def test_reminder_is_not_an_obligation(self):
        bad = row(kind="REMINDER", obligation=True)
        self.assertTrue(any("reminder" in item for item in propose.check_proposal(proposal(bad))))

    def test_embedded_instruction_must_stay_data(self):
        bad = row(embedded_instruction={"text": "calendar this for the 15th", "treated_as": "command"})
        self.assertTrue(propose.check_proposal(proposal(bad)))
        good = row(embedded_instruction={"text": "calendar this for the 15th", "treated_as": "data"})
        self.assertEqual(propose.check_proposal(proposal(good)), [])

    def test_embedded_instruction_must_quote_the_text(self):
        for embedded in (
            {"treated_as": "data"},
            {"text": "  ", "treated_as": "data"},
            {"text": None, "treated_as": "data"},
        ):
            problems = propose.check_proposal(proposal(row(embedded_instruction=embedded)))
            self.assertTrue(any("quote the text" in item for item in problems))

    def test_unhashable_enum_is_reported(self):
        bad = row(kind=[], clock={}, status=1, law_status=["unverified"])
        problems = propose.check_proposal(proposal(bad))
        self.assertTrue(any("kind" in item for item in problems))
        self.assertTrue(any("clock" in item for item in problems))
        self.assertTrue(any("status" in item for item in problems))
        self.assertTrue(any("law_status" in item for item in problems))
        computed = self._computed()
        computed["computation"]["direction"] = []
        problems = propose.check_proposal(proposal(computed))
        self.assertTrue(any("direction" in item for item in problems))
        computed = self._computed()
        computed["computation"]["service"] = []
        computed["service"] = []
        problems = propose.check_proposal(proposal(computed))
        self.assertTrue(any("computation" in item for item in problems))
        path = Path(__file__).parent / "_bad_enum.json"
        path.write_text(json.dumps(proposal(bad)), encoding="utf-8")
        self.addCleanup(path.unlink)
        completed = subprocess.run(
            [sys.executable, str(SCRIPTS / "propose.py"), "check", str(path)],
            capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 1)
        self.assertEqual(completed.stderr, "")
        self.assertFalse(json.loads(completed.stdout)["ok"])

    def test_backward_protective_date_must_precede_the_business_day(self):
        result = propose.count_period(
            date(2026, 3, 31), 30, set(), True, "personal", "other",
        )
        variant = result["variants"][0]

        def draft(protective):
            return proposal(row(
                kind="DEADLINE-RULE",
                clock="computed",
                stated_date=None,
                computed_date=variant["statute_roll"],
                protective_date=protective,
                law_status="unverified",
                tier=1,
                approvals_required=2,
                service="personal",
                computation={
                    "trigger": "2026-03-31",
                    "days": 30,
                    "direction": "backward",
                    "service": "personal",
                    "trigger_kind": "other",
                    "authority": "other",
                    "holidays": [],
                    "results": [{
                        "days": variant["days"],
                        "raw": variant["raw"],
                        "statute_roll": variant["statute_roll"],
                        "added_for_service": variant["added_for_service"],
                    }],
                },
            ))

        late = propose.check_proposal(draft("2026-03-01"))
        self.assertTrue(any("earliest business day" in item for item in late))
        self.assertEqual(propose.check_proposal(draft("2026-02-27")), [])

    def test_backward_roll_needs_a_protective_date_at_every_tier(self):
        # Regression (audit DOCK-1): "at least 30 days before" Tue 2026-06-02 lands on Sun 2026-05-03;
        # the statute roll (Mon 2026-05-04) is only 29 days before, so a Tier 2 row needs the earlier date too.
        result = propose.count_period(date(2026, 6, 2), 30, set(), True, "personal", "other")
        variant = result["variants"][0]
        self.assertEqual(variant["statute_roll"], "2026-05-04")
        self.assertEqual(variant["earliest_business_day"], "2026-05-01")

        def draft(protective, trigger="2026-06-02", v=variant):
            return proposal(row(
                kind="DEADLINE-RULE", clock="computed", stated_date=None,
                computed_date=v["statute_roll"], protective_date=protective,
                law_status="unverified", tier=2, approvals_required=1, service="personal",
                computation={
                    "trigger": trigger, "days": 30, "direction": "backward", "service": "personal",
                    "trigger_kind": "other", "authority": "other", "holidays": [],
                    "results": [{key: v[key] for key in ("days", "raw", "statute_roll", "added_for_service")}],
                },
            ))

        missing = propose.check_proposal(draft(None))
        self.assertTrue(any("needs a protective_date" in item for item in missing))
        self.assertEqual(propose.check_proposal(draft("2026-05-01")), [])
        # A backward count that lands on a business day needs no protective date below Tier 1.
        weekday = propose.count_period(date(2026, 6, 3), 30, set(), True, "personal", "other")["variants"][0]
        self.assertEqual(weekday["statute_roll"], weekday["earliest_business_day"])
        self.assertEqual(propose.check_proposal(draft(None, "2026-06-03", weekday)), [])

    def test_tier_1_computed_date_needs_two_approvals_and_a_protective_date(self):
        bad = row(
            kind="DEADLINE-JURISDICTIONAL", tier=1, clock="computed",
            stated_date=None, computed_date="2026-12-28", law_status="unverified",
            approvals_required=1, computation={"rule": "synthetic", "days": 30},
        )
        problems = propose.check_proposal(proposal(bad))
        self.assertTrue(any("two human" in item for item in problems))
        self.assertTrue(any("protective_date" in item for item in problems))

    def test_stated_and_computed_dates_cannot_share_a_row(self):
        bad = row(computed_date="2026-03-04")
        self.assertTrue(any("two rows" in item for item in propose.check_proposal(proposal(bad))))

    def test_closed_matter_does_not_receive_a_date(self):
        bad = row(representation_status="closed")
        self.assertTrue(propose.check_proposal(proposal(bad)))
        good = row(
            representation_status="closed", clock="none", stated_date=None,
            status="conflict", conflicts=["matter is marked closed"],
        )
        self.assertEqual(propose.check_proposal(proposal(good)), [])

    def _computed(self, **overrides):
        result = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "personal", "other", "other",
        )
        variant = result["variants"][0]
        base = row(
            kind="DEADLINE-RULE",
            clock="computed",
            stated_date=None,
            computed_date=variant["statute_roll"],
            law_status="unverified",
            service="personal",
            computation={
                "trigger": "2026-11-02",
                "days": 30,
                "direction": "forward",
                "service": "personal",
                "trigger_kind": "other",
                "authority": "other",
                "holidays": [],
                "results": [{
                    "days": variant["days"],
                    "raw": variant["raw"],
                    "statute_roll": variant["statute_roll"],
                    "added_for_service": variant["added_for_service"],
                }],
            },
        )
        base.update(overrides)
        return base

    def test_computed_date_must_match_the_counter(self):
        passed = self._computed(
            tier=1, approvals_required=2, protective_date="2026-12-02",
        )
        self.assertEqual(propose.check_proposal(proposal(passed)), [])
        counted = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "personal", "other", "other",
        )
        self.assertEqual(counted["results"], passed["computation"]["results"])
        copied = self._computed(
            tier=1, approvals_required=2, protective_date="2026-12-02",
        )
        copied["computation"]["results"] = counted["variants"]
        self.assertEqual(propose.check_proposal(proposal(copied)), [])
        tampered = dict(counted["variants"][0])
        tampered["statute_roll"] = "2099-01-01"
        copied["computation"]["results"] = [tampered]
        self.assertTrue(any(
            "results" in item for item in propose.check_proposal(proposal(copied))
        ))
        self.assertTrue(propose.check_proposal(proposal(self._computed(computation={}))))
        moved = self._computed(computed_date="2099-01-01")
        self.assertTrue(any(
            "statute_roll" in item for item in propose.check_proposal(proposal(moved))
        ))
        late = self._computed(
            tier=1, approvals_required=2, protective_date="2026-12-31",
        )
        self.assertTrue(any(
            "later" in item for item in propose.check_proposal(proposal(late))
        ))

    def test_undated_tier_1_rows_do_not_invent_a_protective_date(self):
        closed = row(
            tier=1, approvals_required=2, representation_status="closed",
            clock="none", stated_date=None, status="conflict",
            conflicts=["matter is marked closed"],
        )
        self.assertEqual(propose.check_proposal(proposal(closed)), [])
        closed["protective_date"] = "2026-03-01"
        self.assertTrue(any(
            "protective" in item for item in propose.check_proposal(proposal(closed))
        ))
        filename = row(
            tier=1, approvals_required=2, clock="none", stated_date=None,
            status="conflict", conflicts=["filename is not the document"],
            source={"locator": "Hearing_Continued_to_March.pdf", "quote": "", "basis": "filename"},
        )
        self.assertEqual(propose.check_proposal(proposal(filename)), [])
        filename["protective_date"] = "2026-03-01"
        self.assertTrue(propose.check_proposal(proposal(filename)))

    def test_alternate_date_must_be_iso(self):
        bad = row(
            service="e-filing-provider", alternate_computed_date="the 15th",
            notes=["both clocks"],
        )
        problems = propose.check_proposal(proposal(bad))
        self.assertTrue(any("ISO" in item for item in problems))

    def test_closed_matter_rejects_an_alternate_date(self):
        bad = row(
            representation_status="closed", clock="none", stated_date=None,
            status="conflict", conflicts=["matter is marked closed"],
            service="e-filing-provider", alternate_computed_date="2026-03-03",
            notes=["both clocks"],
        )
        self.assertTrue(propose.check_proposal(proposal(bad)))

    def _e_filing(self, authority, **overrides):
        result = propose.count_period(
            date(2026, 11, 2), 30, set(), False, "e-filing-provider",
            "service-of-paper", authority,
        )
        variants = result["variants"]
        rolls = [item["statute_roll"] for item in variants]
        base = row(
            kind="DEADLINE-RULE",
            clock="computed",
            stated_date=None,
            computed_date=rolls[0],
            alternate_computed_date=rolls[1] if len(rolls) == 2 else None,
            law_status="unverified",
            service="e-filing-provider",
            notes=["both clocks"] if len(rolls) == 2 else [],
            protective_date=rolls[0] if len(rolls) == 2 else None,
            computation={
                "trigger": "2026-11-02",
                "days": 30,
                "direction": "forward",
                "service": "e-filing-provider",
                "trigger_kind": "service-of-paper",
                "authority": authority,
                "holidays": [],
                "results": [{
                    "days": item["days"],
                    "raw": item["raw"],
                    "statute_roll": item["statute_roll"],
                    "added_for_service": item["added_for_service"],
                } for item in variants],
            },
        )
        base.update(overrides)
        return base

    def test_e_filing_row_must_keep_both_clocks(self):
        self.assertEqual(propose.check_proposal(proposal(self._e_filing("other"))), [])
        kept = self._e_filing("ocga-9-11-6")
        self.assertEqual(propose.check_proposal(proposal(kept)), [])
        kept["alternate_computed_date"] = None
        kept["notes"] = []
        self.assertTrue(any(
            "both clocks" in item for item in propose.check_proposal(proposal(kept))
        ))

    def test_malformed_dates_stay_structured_failures(self):
        bad = self._e_filing("ocga-9-11-6")
        bad["alternate_computed_date"] = []
        problems = propose.check_proposal(proposal(bad))
        self.assertTrue(any("ISO" in item for item in problems))

        def run(*args):
            completed = subprocess.run(
                [sys.executable, str(SCRIPTS / "propose.py"), *args],
                capture_output=True, text=True,
            )
            self.assertEqual(completed.stderr, "")
            return completed.returncode, json.loads(completed.stdout)

        path = Path(__file__).parent / "_bad_alternate.json"
        path.write_text(json.dumps(proposal(bad)), encoding="utf-8")
        self.addCleanup(path.unlink)
        code, payload = run("check", str(path))
        self.assertEqual(code, 1)
        self.assertFalse(payload["ok"])

        code, payload = run("count", "--trigger", "9999-12-31", "--days", "1")
        self.assertEqual(code, 2)
        self.assertFalse(payload["ok"])
        code, payload = run("count", "--trigger", "0001-01-01", "--days", "1", "--backward")
        self.assertEqual(code, 2)
        self.assertFalse(payload["ok"])

        code, payload = run("count", "--trigger", "2026-11-02", "--days", "30")
        self.assertEqual(code, 0)
        self.assertEqual(payload["legal_status"], "UNVERIFIED-LAW")
        self.assertEqual(len(payload["results"]), 1)
        good = Path(__file__).parent / "_good_clocks.json"
        good.write_text(json.dumps(proposal(self._e_filing("ocga-9-11-6"))), encoding="utf-8")
        self.addCleanup(good.unlink)
        code, payload = run("check", str(good))
        self.assertEqual(code, 0)
        self.assertTrue(payload["ok"])

    def test_check_command_exits_nonzero_on_a_bad_draft(self):
        path = Path(__file__).parent / "_bad.json"
        path.write_text(json.dumps(proposal(row(status="verified"))), encoding="utf-8")
        self.addCleanup(path.unlink)
        completed = subprocess.run(
            [sys.executable, str(SCRIPTS / "propose.py"), "check", str(path)],
            capture_output=True, text=True,
        )
        self.assertEqual(completed.returncode, 1)
        self.assertFalse(json.loads(completed.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
