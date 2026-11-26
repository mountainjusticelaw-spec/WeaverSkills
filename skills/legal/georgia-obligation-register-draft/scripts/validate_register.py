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
REQUIRED = (
    "obl_id",
    "version",
    "matter_id",
    "kind",
    "tier",
    "status",
    "source_locator",
    "verification_request",
)

# Statuses that require human or system evidence fields.
STATUS_EVIDENCE = {
    "Verified": ("verifier_name", "verifier_accepted_at"),
    "Entered": ("calendar_entry_id", "entered_authorized_by"),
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


def validate_row(row: dict[str, Any], index: int) -> list[str]:
    errors: list[str] = []
    label = f"row {index}"
    obl = row.get("obl_id", "?")

    for field in REQUIRED:
        if field not in row:
            errors.append(f"{label} ({obl}): missing required field '{field}'")
        elif row[field] in (None, ""):
            errors.append(
                f"{label} ({obl}): field '{field}' is blank; use the string UNKNOWN if unknown"
            )

    kind = row.get("kind")
    if kind is not None and kind not in KINDS:
        errors.append(f"{label} ({obl}): kind '{kind}' is not in the schema")

    tier = row.get("tier")
    if tier is not None and tier not in TIERS:
        errors.append(f"{label} ({obl}): tier '{tier}' must be 1, 2, or 3")

    status = row.get("status")
    if status is not None and status not in STATUSES:
        errors.append(f"{label} ({obl}): status '{status}' is not in the schema")

    if status in STATUS_EVIDENCE:
        for field in STATUS_EVIDENCE[status]:
            value = row.get(field)
            if value in (None, "", "UNKNOWN"):
                errors.append(
                    f"{label} ({obl}): status {status} requires non-empty '{field}' "
                    f"(human or system evidence); agents must not invent it"
                )

    court_stated = row.get("court_stated_datetime")
    computed = row.get("computed_datetime")
    date_class = row.get("date_class")
    if date_class == "court-stated" and computed and not court_stated:
        errors.append(
            f"{label} ({obl}): date_class court-stated but only computed_datetime is set"
        )
    if date_class == "computed" and court_stated and not computed:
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
