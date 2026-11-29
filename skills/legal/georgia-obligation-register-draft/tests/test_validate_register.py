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


if __name__ == "__main__":
    unittest.main()
