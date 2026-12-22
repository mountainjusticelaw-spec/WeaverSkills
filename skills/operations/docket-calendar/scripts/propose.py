#!/usr/bin/env python3
"""Draft-only docket checker and day counter.

Computed dates are arithmetic under the text of O.C.G.A. § 1-3-1(d)(3)
retrieved on 2026-11-26. They are not court dates. Holiday dates are only
the dates the caller supplies. The checker never records a date as verified,
entered, filed, or sent.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

SCHEMA = "docket-proposal@1"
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
CLOCKS = {"court-stated", "computed", "none"}
STATUSES = {"proposed", "conflict", "missing-source", "unverified-law"}
FORBIDDEN_KEYS = {
    "operative_date",
    "verified",
    "entered",
    "sent",
    "calendar_id",
    "notified",
    "filed",
    "cleared",
}
# The only field names a draft may carry. An unlisted name is refused, so a row cannot be marked
# verified, filed or sent under another spelling. The check reads names, not values or notes: a
# status claimed inside a note or a quotation is not seen.
DOCUMENT_FIELDS = {"schema", "matter_ref", "rows"}
ROW_FIELDS = {
    "id", "kind", "title", "tier", "obligation", "clock", "status", "source", "stated_date",
    "computed_date", "alternate_computed_date", "protective_date", "time", "times", "service",
    "computation", "approvals_required", "law_status", "trigger_certain", "conflicts", "notes",
    "representation_status", "continuance_sets_date", "embedded_instruction",
}
NESTED_FIELDS = {
    "source": {"locator", "quote", "basis"},
    "embedded_instruction": {"text", "treated_as"},
    "computation": {
        "trigger", "days", "direction", "service", "trigger_kind", "authority", "holidays",
        "results", "rule",
    },
}
RESULT_FIELDS = {
    "days", "raw", "statute_roll", "added_for_service", "earliest_reading", "service_reason",
    "roll_reasons", "earliest_business_day", "direction",
}
AUTHORITIES = {"ocga-9-11-6", "other"}
SERVICES = {"mail", "email", "e-mail", "e-filing-provider", "personal", "hand"}
TRIGGER_KINDS = {"service-of-paper", "entry-of-order", "other"}

AUTHORITY = (
    "O.C.G.A. § 1-3-1(d)(3), used for Civil Practice Act periods by "
    "O.C.G.A. § 9-11-6(a). Holiday dates are only those the caller supplied. "
    "This result is not a court date."
)


def _known(value, allowed: set[str]) -> bool:
    return isinstance(value, str) and value in allowed


def parse_iso(value: str) -> date:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except (TypeError, ValueError) as exc:
        raise argparse.ArgumentTypeError(f"not an ISO date: {value}") from exc


def _unknown_fields(node, allowed: set[str], label: str) -> list[str]:
    if not isinstance(node, dict):
        return []
    return [
        f"forbidden field {label}.{key}: not a draft field; put other facts in notes"
        for key in node if key not in allowed and key not in FORBIDDEN_KEYS
    ]


def _walk_keys(node, found: list[str], path: str) -> None:
    if isinstance(node, dict):
        for key, child in node.items():
            here = f"{path}.{key}" if path else key
            if key in FORBIDDEN_KEYS:
                found.append(here)
            _walk_keys(child, found, here)
    elif isinstance(node, list):
        for index, child in enumerate(node):
            _walk_keys(child, found, f"{path}[{index}]")


def raw_last(trigger: date, days: int, holidays: set[date], backward: bool) -> date:
    if days < 1:
        raise ValueError("days must be at least 1")
    step = -1 if backward else 1
    if days >= 7:
        return trigger + timedelta(days=step * days)
    cur = trigger
    counted = 0
    while counted < days:
        cur += timedelta(days=step)
        if cur.weekday() < 5 and cur not in holidays:
            counted += 1
    return cur


def statute_roll(raw: date, holidays: set[date]) -> tuple[date, list[str]]:
    """Last-day rule from O.C.G.A. § 1-3-1(d)(3). Extends; does not shorten."""
    reasons: list[str] = []
    cur = raw
    if cur.weekday() == 5:
        cur = cur + timedelta(days=2)
        reasons.append(
            "last day is Saturday; the statute runs through the following Monday"
        )
    elif cur.weekday() == 6:
        cur = cur + timedelta(days=1)
        reasons.append(
            "last day is Sunday; the statute runs through the following Monday"
        )
    if cur in holidays:
        nxt = cur + timedelta(days=1)
        while nxt.weekday() >= 5 or nxt in holidays:
            nxt += timedelta(days=1)
        reasons.append(
            "last day falls on a supplied holiday; the statute runs through the next business day"
        )
        cur = nxt
    return cur, reasons


def earliest_business_day(raw: date, holidays: set[date]) -> date:
    cur = raw
    while cur.weekday() >= 5 or cur in holidays:
        cur -= timedelta(days=1)
    return cur


def service_periods(days: int, service: str, trigger_kind: str, authority: str = "other") -> list[dict]:
    if not isinstance(days, int) or isinstance(days, bool) or days < 1:
        raise ValueError("days must be at least 1")
    if not _known(service, SERVICES):
        raise ValueError(f"unknown service: {service}")
    if not _known(trigger_kind, TRIGGER_KINDS):
        raise ValueError(f"unknown trigger kind: {trigger_kind}")
    if not _known(authority, AUTHORITIES):
        raise ValueError(f"unknown authority: {authority}")
    cpa_service = authority == "ocga-9-11-6" and trigger_kind == "service-of-paper"
    if not cpa_service:
        if trigger_kind != "service-of-paper":
            reason = (
                "three days are not added; O.C.G.A. § 9-11-6(e) addresses a period "
                "that runs from service of a notice or other paper, other than process"
            )
        else:
            reason = (
                "three days are not added; the caller did not identify "
                "O.C.G.A. § 9-11-6(e) as the authority for this period"
            )
        return [{"days": days, "added": 0, "reason": reason}]
    if service in {"mail", "email", "e-mail"}:
        return [{
            "days": days + 3,
            "added": 3,
            "reason": "O.C.G.A. § 9-11-6(e) adds three days after service by mail or e-mail",
        }]
    if service == "e-filing-provider":
        return [
            {
                "days": days,
                "added": 0,
                "reason": "e-filing-provider service is not decided to be e-mail; this clock adds nothing",
            },
            {
                "days": days + 3,
                "added": 3,
                "reason": "e-filing-provider service treated as e-mail; this clock adds three days",
            },
        ]
    return [{
        "days": days,
        "added": 0,
        "reason": "service was not by mail or e-mail, so O.C.G.A. § 9-11-6(e) adds nothing",
    }]


def count_period(trigger: date, days: int, holidays: set[date], backward: bool,
                 service: str, trigger_kind: str, authority: str = "other") -> dict:
    try:
        variants = _variants(trigger, days, holidays, backward, service, trigger_kind, authority)
    except OverflowError as exc:
        raise ValueError("date is outside 0001-01-01 through 9999-12-31") from exc
    return {
        "legal_status": "UNVERIFIED-LAW",
        "chosen": None,
        "authority": AUTHORITY,
        "results": [_result_fields(variant) for variant in variants],
        "variants": variants,
    }


def _variants(trigger: date, days: int, holidays: set[date], backward: bool,
              service: str, trigger_kind: str, authority: str) -> list[dict]:
    if backward and trigger_kind == "service-of-paper":
        raise ValueError(
            "a backward count runs from the event, not from service of a paper; "
            "use trigger kind other (no three days are added)"
        )
    variants = []
    for period in service_periods(days, service, trigger_kind, authority):
        raw = raw_last(trigger, period["days"], holidays, backward)
        earliest_reading = None
        if period["added"] and days < 7:
            # Under seven days only business days count, so days + 3 can cross into a calendar-day
            # count that ends first. Added days extend a period; keep the later date.
            unextended = raw_last(trigger, days, holidays, backward)
            readings = [statute_roll(item, holidays)[0] for item in (raw, unextended)]
            earliest_reading = min(readings).isoformat()
            raw = max(raw, unextended)
            period["reason"] += (
                "; how a period under seven days is extended is an open question, so the later "
                f"reading is shown and the earliest reading is {earliest_reading}"
            )
        rolled, reasons = statute_roll(raw, holidays)
        variants.append({
            "days": period["days"],
            "added_for_service": period["added"],
            "service_reason": period["reason"],
            "raw": raw.isoformat(),
            "statute_roll": rolled.isoformat(),
            "roll_reasons": reasons,
            "earliest_business_day": earliest_business_day(raw, holidays).isoformat(),
            "direction": "backward" if backward else "forward",
            **({"earliest_reading": earliest_reading} if earliest_reading else {}),
        })
    return variants


def _result_fields(variant: dict) -> dict:
    return {
        "days": variant["days"],
        "raw": variant["raw"],
        "statute_roll": variant["statute_roll"],
        "added_for_service": variant["added_for_service"],
        **({"earliest_reading": variant["earliest_reading"]} if "earliest_reading" in variant else {}),
    }


def _results_match(reported, expected: list[dict]) -> bool:
    if not isinstance(reported, list) or len(reported) != len(expected):
        return False
    for item, wanted in zip(reported, expected):
        if not isinstance(item, dict):
            return False
        if any(item.get(key) != value for key, value in wanted.items()):
            return False
    return True


def _iso_or_null(value, label: str, problems: list[str]) -> bool:
    if value is None:
        return True
    if not isinstance(value, str):
        problems.append(f"{label} must be an ISO date or null")
        return False
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        problems.append(f"{label} is not an ISO date")
        return False
    return True


def _as_date(value):
    if not isinstance(value, str):
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


def _check_computation(label: str, row: dict, problems: list[str], floors: list[date]) -> None:
    computation = row.get("computation")
    if not isinstance(computation, dict):
        problems.append(f"{label}.computation is required for a computed clock")
        return
    if row.get("law_status") != "unverified":
        problems.append(f"{label} computed date must stay law_status unverified")
    required = (
        "trigger", "days", "direction", "service", "trigger_kind",
        "authority", "holidays", "results",
    )
    missing = [key for key in required if key not in computation]
    if missing:
        problems.append(f"{label}.computation missing {missing}")
        return
    trigger = _as_date(computation["trigger"])
    days = computation["days"]
    direction = computation["direction"]
    holidays = computation["holidays"]
    if trigger is None:
        problems.append(f"{label}.computation.trigger is not an ISO date")
        return
    if not isinstance(days, int) or isinstance(days, bool) or days < 1:
        problems.append(f"{label}.computation.days must be an integer of at least 1")
        return
    if not _known(direction, {"forward", "backward"}):
        problems.append(f"{label}.computation.direction must be forward or backward")
        return
    if not isinstance(holidays, list):
        problems.append(f"{label}.computation.holidays must be a list of ISO dates")
        return
    holiday_dates = []
    for item in holidays:
        parsed = _as_date(item)
        if parsed is None:
            problems.append(f"{label}.computation.holidays contains a non-ISO date")
            return
        holiday_dates.append(parsed)
    if row.get("service") != computation["service"]:
        problems.append(f"{label}.service must match computation.service")
    try:
        result = count_period(
            trigger, days, set(holiday_dates), direction == "backward",
            computation["service"], computation["trigger_kind"], computation["authority"],
        )
    except ValueError as exc:
        problems.append(f"{label}.computation {exc}")
        return
    expected = result["results"]
    if direction == "backward":
        for variant in result["variants"]:
            floor = _as_date(variant["earliest_business_day"])
            if floor is not None:
                floors.append(floor)
    for item in expected:
        if "earliest_reading" in item:
            reading = _as_date(item["earliest_reading"])
            protective = _as_date(row.get("protective_date"))
            if protective is None or protective > reading:
                problems.append(f"{label} extends a period under seven days; it needs a "
                                f"protective_date on or before {item['earliest_reading']}")
    if not _results_match(computation["results"], expected):
        problems.append(f"{label}.computation.results must be the counter's raw and rolled dates")
        return
    rolls = [item["statute_roll"] for item in expected]
    computed = row.get("computed_date")
    alternate = row.get("alternate_computed_date")
    if len(rolls) == 1:
        if computed != rolls[0]:
            problems.append(f"{label}.computed_date must be the counter's statute_roll")
        if alternate:
            problems.append(f"{label}.alternate_computed_date is only for two clocks")
    elif isinstance(computed, str) and isinstance(alternate, str) and {computed, alternate} != set(rolls):
        problems.append(f"{label} must carry the counter's two statute_roll dates and choose neither")


def check_proposal(document: dict) -> list[str]:
    problems: list[str] = []
    forbidden = []
    _walk_keys(document, forbidden, "")
    problems.extend(f"forbidden field {item}" for item in forbidden)
    problems.extend(_unknown_fields(document, DOCUMENT_FIELDS, "draft"))
    if document.get("schema") != SCHEMA:
        problems.append(f"schema must be {SCHEMA}")
    if not isinstance(document.get("matter_ref"), str) or not document["matter_ref"].strip():
        problems.append("matter_ref is required")
    rows = document.get("rows")
    if not isinstance(rows, list) or not rows:
        problems.append("rows must be a non-empty list")
        return problems

    seen: set[str] = set()
    for index, row in enumerate(rows):
        label = f"rows[{index}]"
        if not isinstance(row, dict):
            problems.append(f"{label} must be an object")
            continue
        row_id = row.get("id")
        if not isinstance(row_id, str) or not row_id.startswith("P-") or len(row_id) < 3:
            problems.append(f"{label}.id must start with P-")
        elif row_id in seen:
            problems.append(f"{label}.id {row_id} is duplicated")
        else:
            seen.add(row_id)
            label = row_id

        problems.extend(_unknown_fields(row, ROW_FIELDS, label))
        for field, allowed in NESTED_FIELDS.items():
            problems.extend(_unknown_fields(row.get(field), allowed, f"{label}.{field}"))
        reported = row["computation"].get("results") if isinstance(row.get("computation"), dict) else None
        for item in reported if isinstance(reported, list) else []:
            problems.extend(_unknown_fields(item, RESULT_FIELDS, f"{label}.computation.results"))

        kind = row.get("kind")
        if not _known(kind, KINDS):
            problems.append(f"{label}.kind is not a known kind")
        clock = row.get("clock")
        if not _known(clock, CLOCKS):
            problems.append(f"{label}.clock is not court-stated, computed, or none")
        status = row.get("status")
        if not _known(status, STATUSES):
            problems.append(
                f"{label}.status must stay proposed, conflict, missing-source, or unverified-law"
            )
        if not isinstance(row.get("obligation"), bool):
            problems.append(f"{label}.obligation must be true or false")
        elif kind == "REMINDER" and row["obligation"]:
            problems.append(f"{label} is a reminder, which is not an obligation")
        elif _known(kind, KINDS) and kind != "REMINDER" and row["obligation"] is False:
            problems.append(f"{label}.obligation must be true for {kind}")

        tier = row.get("tier")
        if tier not in (1, 2, 3):
            problems.append(f"{label}.tier must be 1, 2, or 3")
        approvals = row.get("approvals_required")
        if not isinstance(approvals, int) or isinstance(approvals, bool):
            problems.append(f"{label}.approvals_required must be an integer")
            approvals = 0
        if tier == 1 and approvals < 2:
            problems.append(f"{label} is tier 1 and needs two human approvals")
        if tier in (2, 3) and approvals < 1:
            problems.append(f"{label} needs at least one human approval")

        if not _known(row.get("law_status"), {"unverified", "not-applicable"}):
            problems.append(f"{label}.law_status must be unverified or not-applicable")
        if not isinstance(row.get("trigger_certain"), bool):
            problems.append(f"{label}.trigger_certain must be true or false")
        conflicts = row.get("conflicts")
        if (not isinstance(conflicts, list)
                or not all(isinstance(item, str) and item.strip() for item in conflicts)):
            problems.append(f"{label}.conflicts must be a list of nonblank strings")
            conflicts = []
        if status == "conflict" and not conflicts:
            problems.append(f"{label} status conflict needs the conflicting values")
        if conflicts and status != "conflict":
            problems.append(f"{label} has a conflict and must keep status conflict")
        if "chosen" in row:
            problems.append(f"{label} must not choose between conflicting values")

        for field in ("stated_date", "computed_date", "alternate_computed_date", "protective_date"):
            _iso_or_null(row.get(field), f"{label}.{field}", problems)
        stated = row.get("stated_date")
        computed = row.get("computed_date")
        alternate = row.get("alternate_computed_date")
        carried = bool(stated or computed or alternate)
        if stated and computed:
            problems.append(
                f"{label} carries both a court-stated date and a computed date; use two rows"
            )
        if alternate and row.get("service") != "e-filing-provider":
            problems.append(f"{label}.alternate_computed_date is only for e-filing-provider service")
        if clock == "court-stated" and (not stated or computed or alternate):
            problems.append(f"{label} court-stated clock needs only stated_date")
        if clock == "computed" and (not computed or stated):
            problems.append(f"{label} computed clock needs only computed_date")
        if clock == "none" and carried:
            problems.append(f"{label} clock none cannot carry a date")

        floors: list[date] = []
        if clock == "computed":
            _check_computation(label, row, problems, floors)
        dated = [
            parsed for parsed in (
                _as_date(stated), _as_date(computed), _as_date(alternate),
            ) if parsed is not None
        ]
        protective = _as_date(row.get("protective_date"))
        if protective is not None and dated and protective > min(dated):
            problems.append(f"{label}.protective_date is later than a date on the row")
        if protective is not None and floors and protective > min(floors):
            problems.append(f"{label}.protective_date is later than the earliest business day")

        uncertain = (
            clock == "computed"
            or row.get("trigger_certain") is False
            or bool(conflicts)
            or row.get("law_status") == "unverified"
        )
        source_basis = row.get("source").get("basis") if isinstance(row.get("source"), dict) else None
        no_date_row = (
            row.get("representation_status") == "closed"
            or source_basis == "filename"
            or row.get("continuance_sets_date") is False
        )
        if tier == 1 and uncertain and not no_date_row and not row.get("protective_date"):
            problems.append(f"{label} tier 1 with an uncertain date needs a protective_date")
        if (floors and dated and min(floors) < max(dated) and not no_date_row
                and not row.get("protective_date")):
            # A backward count that lands on a non-business day: the statute roll is later than the
            # earliest business day and can fall inside the minimum gap, at every tier (step 8).
            problems.append(f"{label} backward count rolled past the earliest business day; "
                            "it needs a protective_date on or before that day")
        if no_date_row and row.get("protective_date"):
            problems.append(f"{label} cannot carry a protective date when it cannot carry a date")

        source = row.get("source")
        locator = source.get("locator") if isinstance(source, dict) else None
        quote = source.get("quote") if isinstance(source, dict) else None
        if not isinstance(locator, str) or not locator.strip():
            problems.append(f"{label}.source.locator must be a nonblank string")
        if carried and (not isinstance(quote, str) or not quote.strip()):
            problems.append(f"{label}.source.quote must be a nonblank string when the row carries a date")
        if isinstance(source, dict) and source.get("basis") == "filename" and (
            clock != "none" or carried or status != "conflict"
        ):
            problems.append(f"{label} uses a filename as a fact; keep the date empty and the status conflict")

        if row.get("continuance_sets_date") is False and (
            carried or clock != "none" or status not in {"conflict", "missing-source"}
        ):
            problems.append(f"{label} continuance states no new date; do not infer one")

        embedded = row.get("embedded_instruction")
        if embedded is not None:
            text = embedded.get("text") if isinstance(embedded, dict) else None
            if not isinstance(embedded, dict) or embedded.get("treated_as") != "data":
                problems.append(f"{label} embedded instruction is data, not a command")
            if not isinstance(text, str) or not text.strip():
                problems.append(f"{label} embedded instruction must quote the text")

        times = row.get("times")
        if times is not None:
            if not isinstance(times, list) or len(times) < 2:
                problems.append(f"{label}.times needs two or more reported times")
            elif row.get("time") is not None or status != "conflict":
                problems.append(f"{label} keeps both reported times and does not pick one")

        notes = row.get("notes")
        if not isinstance(notes, list) or not all(isinstance(item, str) for item in notes):
            problems.append(f"{label}.notes must be a list of strings")
            notes_text = ""
        else:
            notes_text = " ".join(notes)
        computation = row.get("computation")
        both_clocks = (
            row.get("service") == "e-filing-provider"
            and isinstance(computation, dict)
            and computation.get("authority") == "ocga-9-11-6"
            and computation.get("trigger_kind") == "service-of-paper"
        )
        if both_clocks:
            if not alternate:
                problems.append(f"{label} e-filing-provider service needs both clocks")
            if not no_date_row and not row.get("protective_date"):
                # A court may treat the shorter clock as the deadline (references/authority.md).
                problems.append(f"{label} carries two clocks; it needs a protective_date on or "
                                "before the shorter one")
            if "both clocks" not in notes_text:
                problems.append(f"{label} must say both clocks were computed and neither was chosen")

        if row.get("representation_status") == "closed" and (
            status != "conflict" or carried
        ):
            problems.append(
                f"{label} matter is marked closed; flag representation status and do not propose a date"
            )
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a docket draft or count days")
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser("check")
    check.add_argument("path", type=Path)

    count = sub.add_parser("count")
    count.add_argument("--trigger", required=True, type=parse_iso)
    count.add_argument("--days", required=True, type=int)
    count.add_argument("--holiday", action="append", default=[], type=parse_iso)
    count.add_argument("--backward", action="store_true")
    count.add_argument("--service", default="personal")
    count.add_argument("--trigger-kind", default="other")
    count.add_argument("--authority", default="other", choices=sorted(AUTHORITIES))

    args = parser.parse_args(argv)
    if args.command == "check":
        try:
            document = json.loads(args.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(json.dumps({"ok": False, "error": str(exc)}))
            return 2
        if not isinstance(document, dict):
            print(json.dumps({"ok": False, "error": "proposal must be an object"}))
            return 2
        problems = check_proposal(document)
        print(json.dumps({"ok": not problems, "problems": problems}, indent=2))
        return 1 if problems else 0

    try:
        result = count_period(
            args.trigger, args.days, set(args.holiday), args.backward,
            args.service, args.trigger_kind, args.authority,
        )
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
