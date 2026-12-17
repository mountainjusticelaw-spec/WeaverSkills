"""Unit tests for validate_register.py (schema only; no day counting)."""

from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_register.py"


def load_module():
    spec = importlib.util.spec_from_file_location("validate_register", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


vr = load_module()


def proposed_row(**overrides):
    row = {
        "obl_id": "OBL-001",
        "version": 1,
        "matter_id": "PROV-2026-11-26-1",
        "court": "Superior Court",
        "county": "Fulton",
        "kind": "APPEARANCE",
        "tier": 1,
        "status": "Proposed",
        "trigger_fact": "signed scheduling order sets hearing",
        "clock_type": "event",
        "trigger_datetime": "2026-11-01T00:00:00-04:00",
        "how_known": "order body",
        "source_system": "PeachCourt",
        "source_document": "scheduling-order.pdf",
        "source_version": "sha256:deadbeef",
        "source_locator": "order p.1 ¶2",
        "court_stated_datetime": "2026-12-15T09:00:00-05:00",
        "computed_datetime": "UNKNOWN",
        "computation_trace": "UNKNOWN — court-stated date",
        "independent_calculations": "UNKNOWN",
        "protective_date": "UNKNOWN",
        "time_zone": "America/New_York",
        "conflicts": "UNKNOWN",
        "performance_owner": "UNKNOWN",
        "verification_request": "Open signed order; confirm hearing datetime",
        "analytical_cutoff": "2026-11-26T09:00:00-05:00",
        "date_class": "court-stated",
    }
    row.update(overrides)
    return row


class ValidateRegisterTests(unittest.TestCase):
    def test_valid_proposed_row(self):
        self.assertEqual(vr.validate_rows([proposed_row()]), [])

    def test_missing_required_field(self):
        row = proposed_row()
        del row["verification_request"]
        errors = vr.validate_rows([row])
        self.assertTrue(any("verification_request" in e for e in errors))

    def test_missing_minimum_schema_field(self):
        row = proposed_row()
        del row["trigger_fact"]
        errors = vr.validate_rows([row])
        self.assertTrue(any("trigger_fact" in e for e in errors))

    def test_blank_not_allowed(self):
        errors = vr.validate_rows([proposed_row(source_locator="")])
        self.assertTrue(any("blank" in e for e in errors))

    def test_unknown_kind(self):
        errors = vr.validate_rows([proposed_row(kind="HEARING")])
        self.assertTrue(any("kind" in e for e in errors))

    def test_kind_must_be_string(self):
        errors = vr.validate_rows([proposed_row(kind=["APPEARANCE"])])
        self.assertTrue(any("kind must be a string" in e for e in errors))
        self.assertFalse(any("TypeError" in e for e in errors))

    def test_numeric_obl_id_rejected(self):
        errors = vr.validate_rows([proposed_row(obl_id=1)])
        self.assertTrue(any("obl_id must be a string" in e for e in errors))

    def test_verified_without_evidence_fails(self):
        errors = vr.validate_rows([proposed_row(status="Verified")])
        self.assertTrue(any("verifier_name" in e for e in errors))

    def test_verified_with_evidence_passes(self):
        row = proposed_row(
            status="Verified",
            verifier_name="A. Attorney",
            verifier_accepted_at="2026-11-26T10:00:00-05:00",
        )
        self.assertEqual(vr.validate_rows([row]), [])

    def test_entered_requires_verified_and_comparison(self):
        row = proposed_row(
            status="Entered",
            calendar_entry_id="cal-123",
            entered_authorized_by="A. Attorney",
        )
        errors = vr.validate_rows([row])
        self.assertTrue(any("verifier_name" in e for e in errors))
        self.assertTrue(any("entry_comparison_evidence" in e for e in errors))

    def test_entered_with_full_evidence_passes(self):
        row = proposed_row(
            status="Entered",
            verifier_name="A. Attorney",
            verifier_accepted_at="2026-11-26T10:00:00-05:00",
            calendar_entry_id="cal-123",
            entered_authorized_by="A. Attorney",
            entry_comparison_evidence="Proposed 2026-12-15 09:00 matches Clio entry cal-123",
        )
        self.assertEqual(vr.validate_rows([row]), [])

    def test_duplicate_obl_id(self):
        errors = vr.validate_rows([proposed_row(), proposed_row()])
        self.assertTrue(any("duplicate" in e for e in errors))

    def test_cli_ok(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "rows.json"
            path.write_text(json.dumps([proposed_row()]), encoding="utf-8")
            self.assertEqual(vr.main(["validate_register.py", str(path)]), 0)

    def test_cli_fails_on_bad_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "rows.json"
            path.write_text(json.dumps([proposed_row(status="Entered")]), encoding="utf-8")
            self.assertEqual(vr.main(["validate_register.py", str(path)]), 1)


def computed_row(**overrides):
    """A rule-computed row with one clock, a trace and a protective date."""
    row = proposed_row(
        kind="DEADLINE-RULE",
        court_stated_datetime="UNKNOWN",
        computed_datetime="2026-12-02",
        computation_trace="ga-deadlines: Deadline: Wednesday, December 2, 2026",
        protective_date="2026-12-02",
        date_class="computed",
    )
    row.update(overrides)
    return row


class RowHonestyTests(unittest.TestCase):
    """Each rejected row here passed version 0.1.1 of the script."""

    def assertFails(self, row, text):
        errors = vr.validate_rows([row])
        self.assertTrue(any(text in e for e in errors), errors)

    def test_single_clock_row_passes(self):
        self.assertEqual(vr.validate_rows([computed_row()]), [])

    def test_two_clock_row_with_protective_date_passes(self):
        row = computed_row(alternate_computed_datetime="2026-12-07")
        self.assertEqual(vr.validate_rows([row]), [])

    def test_unlisted_field_names_fail(self):
        for name in ("verified_by", "filed_on", "sent_at", "operative_date"):
            with self.subTest(name=name):
                self.assertFails(proposed_row(**{name: "2026-12-01"}), f"'{name}' is not in the schema")

    def test_listed_optional_fields_pass(self):
        row = proposed_row(custody_status="in custody", notes="two sources", linked_obl_ids=["OBL-002"])
        self.assertEqual(vr.validate_rows([row]), [])

    def test_evidence_field_on_proposed_row_fails(self):
        for name in sorted(vr.EVIDENCE_FIELDS):
            with self.subTest(name=name):
                self.assertFails(proposed_row(**{name: "x"}), "does not belong on a row with status")

    def test_placeholder_is_not_evidence(self):
        for value in ("unknown", "N/A", "tbd", "UNKNOWN - waiting", "  "):
            with self.subTest(value=value):
                row = proposed_row(status="Verified", verifier_name=value,
                                   verifier_accepted_at="2026-11-26T10:00:00-05:00")
                self.assertFails(row, "requires non-empty 'verifier_name'")

    def test_whitespace_is_blank(self):
        self.assertFails(proposed_row(source_locator="   "), "blank")

    def test_computed_date_needs_trace(self):
        self.assertFails(computed_row(computation_trace="UNKNOWN"), "without a computation_trace")

    def test_proposed_needs_verification_request(self):
        self.assertFails(proposed_row(verification_request="UNKNOWN"), "requires a verification_request")

    def test_two_clocks_need_protective_date(self):
        row = computed_row(alternate_computed_datetime="2026-12-07", protective_date="UNKNOWN")
        self.assertFails(row, "require a protective_date")

    def test_alternate_needs_first_clock(self):
        row = proposed_row(alternate_computed_datetime="2026-12-07", protective_date="2026-12-02")
        self.assertFails(row, "without computed_datetime")

    def test_protective_date_is_the_earliest(self):
        self.assertFails(computed_row(protective_date="2026-12-07"), "later than computed_datetime")
        row = computed_row(computed_datetime="2026-12-07", alternate_computed_datetime="2026-12-02",
                           protective_date="2026-12-07")
        self.assertFails(row, "later than alternate_computed_datetime")
        self.assertFails(row, "reversed")
        self.assertFails(proposed_row(protective_date="2026-12-16"), "later than court_stated_datetime")

    def test_dates_are_iso(self):
        for value in ("Dec. 2, 2026", "2026-12-07 or 2026-12-02", "20261202", "2026-W49-3"):
            with self.subTest(value=value):
                self.assertFails(computed_row(computed_datetime=value), "must be one ISO date")
        for value in ("2026-12-02", "2026-12-02T17:00:00-05:00", "2026-12-02T17:00:00"):
            self.assertEqual(vr.validate_rows([computed_row(computed_datetime=value)]), [])

    def test_protective_time_is_compared_on_the_same_day(self):
        # The fixture's court-stated hearing is 2026-12-15T09:00:00-05:00.
        late = "protective_date is later than court_stated_datetime"
        self.assertFails(proposed_row(protective_date="2026-12-15T17:00:00-05:00"), late)
        self.assertFails(proposed_row(protective_date="2026-12-15T17:00:00"), late)
        # 09:30-04:00 is 08:30-05:00: later by the clock as written, earlier as an instant.
        for value in ("2026-12-15T08:00:00-05:00", "2026-12-15T09:00:00-05:00",
                      "2026-12-15T09:30:00-04:00", "2026-12-15T08:00:00", "2026-12-15"):
            with self.subTest(value=value):
                self.assertEqual(vr.validate_rows([proposed_row(protective_date=value)]), [])

    def test_timestamps_are_eastern(self):
        # 2026-12-03T02:00Z is the evening of December 2 in Georgia.
        for value in ("2026-12-03T02:00:00Z", "2026-12-02T17:00:00+01:00"):
            with self.subTest(value=value):
                self.assertFails(computed_row(computed_datetime=value), "must be in Eastern time")

    def test_period_set_by_an_order_is_labeled_computed(self):
        # "Respond within 20 days of entry of this order": set by the court, counted by the firm.
        self.assertEqual(vr.validate_rows([computed_row(kind="DEADLINE-COURT")]), [])
        row = computed_row(kind="DEADLINE-COURT")
        del row["date_class"]
        self.assertFails(row, "needs date_class computed")

    def test_unknown_date_class_fails(self):
        self.assertFails(proposed_row(date_class="court"), "must be court-stated or computed")


if __name__ == "__main__":
    unittest.main()
