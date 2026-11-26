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
        "kind": "APPEARANCE",
        "tier": 1,
        "status": "Proposed",
        "source_locator": "order p.1 ¶2",
        "verification_request": "Open signed order; confirm hearing datetime",
        "date_class": "court-stated",
        "court_stated_datetime": "2026-12-15T09:00:00-05:00",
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

    def test_blank_not_allowed(self):
        errors = vr.validate_rows([proposed_row(source_locator="")])
        self.assertTrue(any("blank" in e for e in errors))

    def test_unknown_kind(self):
        errors = vr.validate_rows([proposed_row(kind="HEARING")])
        self.assertTrue(any("kind" in e for e in errors))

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

    def test_entered_requires_calendar_id(self):
        row = proposed_row(
            status="Entered",
            entered_authorized_by="A. Attorney",
        )
        errors = vr.validate_rows([row])
        self.assertTrue(any("calendar_entry_id" in e for e in errors))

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
