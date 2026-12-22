#!/usr/bin/env python3
"""Validate draft obligation-register JSON rows (schema only; no day counting).

Usage:
  python3 validate_register.py path/to/rows.json

Exit 0 when every row passes. Exit 1 on validation failures. Exit 2 on usage/IO errors.
"""

from __future__ import annotations

import json
import sys
from datetime import date, datetime, timedelta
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
    "alternate_computed_datetime",
}

# Optional descriptive fields. Their values are not checked.
OPTIONAL = {
    "date_class",
    "alternate_computed_datetime",
    "additional_sources",
    "appearance_required",
    "custody_status",
    "excuse_evidence",
    "consequence",
    "linked_obl_ids",
    "next_action",
    "representation_status",
    "embedded_instruction",
    "notes",
}

DATE_CLASSES = {"court-stated", "computed"}
DATE_FIELDS = (
    "court_stated_datetime",
    "computed_datetime",
    "alternate_computed_datetime",
)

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
EVIDENCE_FIELDS = {name for names in STATUS_EVIDENCE.values() for name in names}

# A row may carry only these names. An unlisted name fails, so a row cannot claim
# verification, filing or sending under another spelling. Names are checked, not values:
# a claim written inside notes or another free-text field is not detected.
ALLOWED = set(REQUIRED) | OPTIONAL | EVIDENCE_FIELDS

PLACEHOLDERS = {"", "UNKNOWN", "N/A", "NA", "NONE", "TBD", "PENDING"}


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


def _is_unknown(value: Any) -> bool:
    """True for an absent value, a placeholder, or UNKNOWN followed by a reason.

    Any text after UNKNOWN is taken as the reason and is not read, including a date.
    """
    if value is None:
        return True
    if not isinstance(value, str):
        return False
    text = value.strip().upper()
    return text in PLACEHOLDERS or text.startswith("UNKNOWN")


EASTERN_OFFSETS = (timedelta(hours=-5), timedelta(hours=-4))


def _iso_moment(value: str) -> date | datetime | None:
    """A date when the value is one ISO date, a datetime when it is one timestamp, else None."""
    text = value.strip()
    if len(text) < 10 or text[4] != "-" or text[7] != "-":
        return None
    try:
        if len(text) == 10:
            return date.fromisoformat(text)
        return datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None


def _is_later(first: date | datetime, second: date | datetime) -> bool:
    """True when first falls after second.

    Two timestamps that both carry an offset are compared as instants. If one has no offset,
    both are compared by the Eastern clock time as written. If either is a date with no time,
    only the days are compared, so a same-day order of times is not checked.
    """
    if isinstance(first, datetime) and isinstance(second, datetime):
        if first.tzinfo and second.tzinfo:
            return first > second
        return first.replace(tzinfo=None) > second.replace(tzinfo=None)
    days = [item.date() if isinstance(item, datetime) else item for item in (first, second)]
    return days[0] > days[1]


def _check_dates(row: dict[str, Any], label: str, obl: Any) -> list[str]:
    errors: list[str] = []
    moments: dict[str, date | datetime] = {}
    for field in (*DATE_FIELDS, "protective_date"):
        value = row.get(field)
        if not isinstance(value, str) or _is_unknown(value):
            continue
        moment = _iso_moment(value)
        if moment is None:
            errors.append(
                f"{label} ({obl}): {field} must be one ISO date (YYYY-MM-DD) or timestamp, or UNKNOWN"
            )
        elif isinstance(moment, datetime) and moment.tzinfo and moment.utcoffset() not in EASTERN_OFFSETS:
            errors.append(
                f"{label} ({obl}): {field} must be in Eastern time (offset -05:00 or -04:00), "
                "so that its calendar day is the Georgia day"
            )
        else:
            moments[field] = moment
    if "computed_datetime" in moments and _is_unknown(row.get("computation_trace")):
        errors.append(f"{label} ({obl}): computed_datetime is set without a computation_trace")
    if "alternate_computed_datetime" in moments:
        if "computed_datetime" not in moments:
            errors.append(
                f"{label} ({obl}): alternate_computed_datetime is set without computed_datetime"
            )
        elif _is_later(moments["computed_datetime"], moments["alternate_computed_datetime"]):
            errors.append(
                f"{label} ({obl}): computed_datetime is the shorter clock; the two dates are reversed"
            )
        if _is_unknown(row.get("protective_date")):
            errors.append(
                f"{label} ({obl}): two candidate dates require a protective_date"
            )
    protective = moments.get("protective_date")
    for field in DATE_FIELDS:
        if protective and field in moments and _is_later(protective, moments[field]):
            errors.append(f"{label} ({obl}): protective_date is later than {field}")
    return errors


def _require_present(row: dict[str, Any], field: str, label: str, obl: Any) -> list[str]:
    if field not in row:
        return [f"{label} ({obl}): missing required field '{field}'"]
    if row[field] is None or (isinstance(row[field], str) and not row[field].strip()):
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

    for field in sorted(STRING_FIELDS):
        errors.extend(_check_string(row, field, label, obl))

    for field in row:
        if field not in ALLOWED:
            errors.append(
                f"{label} ({obl}): field '{field}' is not in the schema; put other facts in notes"
            )

    errors.extend(_check_dates(row, label, obl))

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
            if _is_unknown(row.get(field)):
                errors.append(
                    f"{label} ({obl}): status {status} requires non-empty '{field}' "
                    f"(human or system evidence); agents must not invent it"
                )

    if isinstance(status, str) and status in ("Identified", "Proposed"):
        for field in sorted(EVIDENCE_FIELDS & set(row)):
            errors.append(
                f"{label} ({obl}): '{field}' does not belong on a row with status {status}"
            )
    if status == "Proposed" and _is_unknown(row.get("verification_request")):
        errors.append(
            f"{label} ({obl}): status Proposed requires a verification_request naming what to open"
        )

    court_stated = row.get("court_stated_datetime")
    computed = row.get("computed_datetime")
    date_class = row.get("date_class")
    if isinstance(date_class, str) and date_class not in DATE_CLASSES:
        errors.append(f"{label} ({obl}): date_class '{date_class}' must be court-stated or computed")
    only_computed = not _is_unknown(computed) and _is_unknown(court_stated)
    only_stated = not _is_unknown(court_stated) and _is_unknown(computed)
    if date_class == "court-stated" and only_computed:
        errors.append(
            f"{label} ({obl}): date_class court-stated but only computed_datetime is set"
        )
    if date_class == "computed" and only_stated:
        errors.append(
            f"{label} ({obl}): date_class computed but only court_stated_datetime is set"
        )
    if kind == "DEADLINE-COURT" and only_computed and date_class != "computed":
        errors.append(
            f"{label} ({obl}): a DEADLINE-COURT row with only a computed date (a period set by an "
            "order, counted from its entry) needs date_class computed"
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
