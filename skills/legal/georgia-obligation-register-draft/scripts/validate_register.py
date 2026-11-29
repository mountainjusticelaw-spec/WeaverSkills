#!/usr/bin/env python3
"""Validate draft obligation-register JSON rows (schema only; no day counting).

Usage:
  python3 validate_register.py path/to/rows.json

Exit 0 when every row passes. Exit 1 on validation failures. Exit 2 on usage/IO errors.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

KINDS = {
    "DEADLINE-COURT",
    "DEADLINE-RULE",
    "DEADLINE-JURISDICTIONAL",
    "APPEARANCE",
    "CLIENT-COMPLIANCE",
    "COUNTERPARTY",
    "WINDOW",
    "CONDITIONAL",
    "INTERNAL-TARGET",
    "REMINDER",
}

TIERS = {1, 2, 3}

STATUSES = {
    "Identified",
    "Proposed",
    "Verified",
    "Entered",
    "Completed",
    "Superseded",
}

# Fields that must be present (value may be the string "UNKNOWN").
# Mirrors references/obligation-schema.md "Minimum row fields" JSON keys.
REQUIRED = (
    "obl_id",
    "version",
    "matter_id",
    "court",
    "county",
    "kind",
    "tier",
    "status",
    "trigger_fact",
    "clock_type",
    "trigger_datetime",
    "how_known",
    "source_system",
    "source_document",
    "source_version",
    "source_locator",
    "court_stated_datetime",
    "computed_datetime",
    "computation_trace",
    "independent_calculations",
    "protective_date",
    "time_zone",
    "conflicts",
    "performance_owner",
    "verification_request",
    "analytical_cutoff",
)

STRING_FIELDS = {
    "obl_id",
    "matter_id",
    "court",
    "county",
    "kind",
    "status",
    "trigger_fact",
    "clock_type",
    "trigger_datetime",
    "how_known",
    "source_system",
    "source_document",
    "source_version",
    "source_locator",
    "court_stated_datetime",
    "computed_datetime",
    "computation_trace",
    "independent_calculations",
    "protective_date",
    "time_zone",
    "conflicts",
    "performance_owner",
    "verification_request",
    "analytical_cutoff",
    "verifier_name",
    "verifier_accepted_at",
    "calendar_entry_id",
    "entered_authorized_by",
    "entry_comparison_evidence",
    "completion_evidence",
    "supersession_evidence",
    "date_class",
}

# Statuses that require human or system evidence fields.
# Entered retains Verified evidence plus entry authorization and comparison.
STATUS_EVIDENCE = {
    "Verified": ("verifier_name", "verifier_accepted_at"),
    "Entered": (
        "verifier_name",
        "verifier_accepted_at",
        "calendar_entry_id",
        "entered_authorized_by",
        "entry_comparison_evidence",
    ),
    "Completed": ("completion_evidence",),
    "Superseded": ("supersession_evidence",),
}


def _load_rows(path: Path) -> list[dict[str, Any]]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "rows" in raw:
        raw = raw["rows"]
    if not isinstance(raw, list):
        raise ValueError("JSON root must be a list of rows or an object with a 'rows' list")
    for i, row in enumerate(raw):
        if not isinstance(row, dict):
            raise ValueError(f"row {i} is not an object")
    return raw


def _require_present(row: dict[str, Any], field: str, label: str, obl: Any) -> list[str]:
    if field not in row:
        return [f"{label} ({obl}): missing required field '{field}'"]
    if row[field] in (None, ""):
        return [
            f"{label} ({obl}): field '{field}' is blank; use the string UNKNOWN if unknown"
        ]
    return []


def _check_string(row: dict[str, Any], field: str, label: str, obl: Any) -> list[str]:
    if field not in row:
        return []
    value = row[field]
    if value is None:
        return []
    if not isinstance(value, str):
        return [
            f"{label} ({obl}): field '{field}' must be a string, got {type(value).__name__}"
        ]
    return []


def validate_row(row: dict[str, Any], index: int) -> list[str]:
    errors: list[str] = []
    label = f"row {index}"
    obl = row.get("obl_id", "?")

    for field in REQUIRED:
        errors.extend(_require_present(row, field, label, obl))

    for field in STRING_FIELDS:
        errors.extend(_check_string(row, field, label, obl))

    if "obl_id" in row and row["obl_id"] is not None and not isinstance(row["obl_id"], str):
        errors.append(
            f"{label} ({obl}): obl_id must be a string, got {type(row['obl_id']).__name__}"
        )

    if "version" in row and row["version"] is not None:
        if not isinstance(row["version"], int) or isinstance(row["version"], bool):
            errors.append(
                f"{label} ({obl}): version must be an integer, "
                f"got {type(row['version']).__name__}"
            )

    kind = row.get("kind")
    if kind is not None:
        if not isinstance(kind, str):
            errors.append(
                f"{label} ({obl}): kind must be a string, got {type(kind).__name__}"
            )
        elif kind not in KINDS:
            errors.append(f"{label} ({obl}): kind '{kind}' is not in the schema")

    tier = row.get("tier")
    if tier is not None:
        if not isinstance(tier, int) or isinstance(tier, bool):
            errors.append(
                f"{label} ({obl}): tier must be an integer, got {type(tier).__name__}"
            )
        elif tier not in TIERS:
            errors.append(f"{label} ({obl}): tier '{tier}' must be 1, 2, or 3")

    status = row.get("status")
    if status is not None:
        if not isinstance(status, str):
            errors.append(
                f"{label} ({obl}): status must be a string, got {type(status).__name__}"
            )
        elif status not in STATUSES:
            errors.append(f"{label} ({obl}): status '{status}' is not in the schema")

    if isinstance(status, str) and status in STATUS_EVIDENCE:
        for field in STATUS_EVIDENCE[status]:
            errors.extend(_check_string(row, field, label, obl))
            value = row.get(field)
            if value in (None, "", "UNKNOWN") or field not in row:
                errors.append(
                    f"{label} ({obl}): status {status} requires non-empty '{field}' "
                    f"(human or system evidence); agents must not invent it"
                )

    court_stated = row.get("court_stated_datetime")
    computed = row.get("computed_datetime")
    date_class = row.get("date_class")
    if date_class == "court-stated" and computed not in (None, "", "UNKNOWN") and (
        court_stated in (None, "", "UNKNOWN")
    ):
        errors.append(
            f"{label} ({obl}): date_class court-stated but only computed_datetime is set"
        )
    if date_class == "computed" and court_stated not in (None, "", "UNKNOWN") and (
        computed in (None, "", "UNKNOWN")
    ):
        errors.append(
            f"{label} ({obl}): date_class computed but only court_stated_datetime is set"
        )

    return errors


def validate_rows(rows: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for i, row in enumerate(rows):
        errors.extend(validate_row(row, i))
        obl = row.get("obl_id")
        if isinstance(obl, str) and obl:
            if obl in seen:
                errors.append(f"duplicate obl_id '{obl}'")
            seen.add(obl)
        elif obl is not None and not isinstance(obl, str):
            # Type error already reported per-row; skip uniqueness on non-strings.
            pass
    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: validate_register.py path/to/rows.json", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        rows = _load_rows(path)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    errors = validate_rows(rows)
    if errors:
        for err in errors:
            print(err, file=sys.stderr)
        print(f"{len(errors)} validation error(s)", file=sys.stderr)
        return 1
    print(f"OK: {len(rows)} row(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
