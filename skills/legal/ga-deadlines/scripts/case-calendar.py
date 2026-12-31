#!/usr/bin/env python3
"""
case-calendar.py — Compute Georgia court deadlines.

Supports calendar-day and court-day counting with Georgia legal
holidays (O.C.G.A. § 1-4-1) excluded for court-day mode, and the
Georgia time-computation rules (O.C.G.A. § 1-3-1(d)(3), incorporated
into the Civil Practice Act by O.C.G.A. § 9-11-6(a)):

  - The first day is not counted; the last day is counted.
  - If the last day is a Saturday, Sunday, or § 1-4-1 legal holiday,
    the period runs through the next business day.
  - When the prescribed period is LESS THAN seven days, intermediate
    Saturdays, Sundays, and legal holidays are excluded from the count.

The +3-days-for-mail/e-mail rule (O.C.G.A. § 9-11-6(e)): when a party
must act within a prescribed period after SERVICE OF A PAPER (not
process) and that paper was served by mail or e-mail, three days are
added to the prescribed period. Pass --mail-service to apply it. It
does NOT apply to service of the original summons and complaint, and
it is not relevant to statutes of limitation.

Usage:
    case-calendar.py --from YYYY-MM-DD --days N --mode [calendar|court]
    case-calendar.py --from YYYY-MM-DD --rule RULE_KEY [--mail-service]
    case-calendar.py --rules
    Any of the above: --holiday YYYY-MM-DD (repeatable) adds a closed day.

Examples:
    # Answer due — 30 days from service 2025-04-15
    case-calendar.py --from 2025-04-15 --rule answer-due

    # SOL on a credit-card debt — 6 years from default 2019-03-15
    case-calendar.py --from 2019-03-15 --rule sol-credit-card

    # List known rules
    case-calendar.py --rules

NOTE ON HOLIDAYS: O.C.G.A. § 1-4-1 recognizes the federal public
holidays designated as of January 1, 2022, and the days the Governor
proclaims; the Governor's yearly schedule (published at georgia.gov)
names the 13 days state offices close. A built-in day cannot be
reopened if a year's schedule omits it (for example the day after
Thanksgiving); check the schedule. The predictable days are computed
here, including the day after Thanksgiving, which is a holiday only
because it is proclaimed each year. Days that move from year to year are
NOT computed:
  - Washington's Birthday, whose observance the schedule moves to late
    December (2026: Thursday, December 24).
  - The spring "State Holiday", which has no fixed date
    (2026: Good Friday, April 3).
Pass each such day, and any local court closure, with --holiday
YYYY-MM-DD; check every computed date against that year's schedule.
(WeaverSkills 0.3.5: the published 2026 and 2027 floating days are kept in
PUBLISHED_FLOATING. They are not applied; a WARNING names any of them that
would change the result and gives the earlier, safe date, and a deadline in
another year says no schedule is on file. Friday, December 31, 2027 stays closed as the observed New Year's
Day 2028, with a WARNING giving the earlier date, because the 2027 memo omits
it.)
(WeaverSkills 0.3.4: § 1-4-1(a)(2) requires at least one of January 19,
April 26 or June 3 "or a suitable date in lieu thereof", so none of the
three is a fixed holiday and none is computed here.)
"""

import argparse
import calendar
import datetime
import sys
from typing import Optional


# Georgia legal holidays with predictable dates (O.C.G.A. § 1-4-1,
# incorporating the federal holidays as of Jan. 1, 2022). Saturday
# observance shifts to Friday; Sunday to Monday (federal practice).
FIXED_HOLIDAYS = [
    (1, 1),    # New Year's Day
    (6, 19),   # Juneteenth (observed in Georgia)
    (7, 4),    # Independence Day
    (11, 11),  # Veterans Day
    (12, 25),  # Christmas Day
]

# Week-based holidays (n-th weekday of month)
WEEK_HOLIDAYS = [
    # (month, weekday [0=Mon], ordinal [1=first, -1=last])
    (1, 0, 3),   # MLK Jr.'s Birthday — 3rd Monday of January
    (5, 0, -1),  # Memorial Day — last Monday of May
    (9, 0, 1),   # Labor Day — 1st Monday of September
    (10, 0, 2),  # Columbus Day — 2nd Monday of October (observed)
    (11, 3, 4),  # Thanksgiving Day — 4th Thursday of November
]


# Named rules: (days, mode, description, authority)
# Year-based rules are listed in YEAR_RULES and computed in calendar years;
# month-based rules are listed in MONTH_RULES and computed in calendar months
# (WeaverSkills adaptation; see CHANGES.md). Their day counts below are kept
# only as upstream recorded them and are not used for computation. Always
# check tolling or revival (O.C.G.A. §§ 9-3-110, 9-3-112) before relying on
# an SOL.
RULES = {
    # --- Initial response (Civil Practice Act) ---
    "answer-due": (
        30, "calendar",
        "Answer due — 30 days after service of summons and complaint",
        "O.C.G.A. § 9-11-12(a)",
    ),
    # § 9-11-12(a)(2), as amended by SB 68 (2025): unless the court sets a
    # different time, a § 9-11-12 motion alters the answer time. Run --from the
    # date of notice of the ruling (denial or postponement to trial) or the date
    # the more definite statement is served. --mail-service is not applied.
    "answer-after-motion-ruling": (
        15, "calendar",
        "Answer after a § 9-11-12 motion is denied or postponed to trial — 15 days "
        "after notice of the ruling (or after a more definite statement is served), "
        "unless the court sets a different time",
        "O.C.G.A. § 9-11-12(a)(2)",
    ),
    "open-default-as-of-right": (
        15, "calendar",
        "Open default as a matter of right (pay costs) — 15 days after "
        "the case goes into default; run from the day after answer was due",
        "O.C.G.A. § 9-11-55(a)",
    ),
    "amended-pleading-response": (
        15, "calendar",
        "Plead to an amended pleading — required only when the court "
        "orders it; then within 15 days after service of the amended "
        "pleading unless the order says otherwise",
        "O.C.G.A. § 9-11-15(a)",
    ),

    # --- Discovery (Civil Practice Act) ---
    "interrogatory-response": (
        30, "calendar",
        "Interrogatory answers due (30 days after service)",
        "O.C.G.A. § 9-11-33(a)",
    ),
    "interrogatory-response-with-summons": (
        45, "calendar",
        "Defendant's interrogatory answers — 45 days after service of the "
        "summons and complaint (use that date as --from); the later of this "
        "and interrogatory-response governs",
        "O.C.G.A. § 9-11-33(a)",
    ),
    "rfp-response": (
        30, "calendar",
        "Response to Request for Production due (30 days after service)",
        "O.C.G.A. § 9-11-34(b)",
    ),
    "rfp-response-with-summons": (
        45, "calendar",
        "Defendant's RFP response — 45 days after service of the summons "
        "and complaint (use that date as --from); the later of this and "
        "rfp-response governs",
        "O.C.G.A. § 9-11-34(b)",
    ),
    "rfa-response": (
        30, "calendar",
        "Response to Request for Admission due (30 days); unanswered "
        "matters are DEEMED ADMITTED",
        "O.C.G.A. § 9-11-36(a)",
    ),
    "rfa-response-with-summons": (
        45, "calendar",
        "Defendant's RFA response — not due before 45 days after service "
        "of the summons and complaint (use that date as --from); the later "
        "of this and rfa-response governs; unanswered matters are DEEMED "
        "ADMITTED",
        "O.C.G.A. § 9-11-36(a)",
    ),
    "discovery-period": (
        180, "calendar",
        "Default discovery period — 6 months from the filing of the "
        "answer (extendable by order/local rule)",
        "USCR 5",
    ),

    # --- Summary judgment + motion practice ---
    "sj-motion-before-hearing": (
        -30, "calendar",
        "Summary-judgment motion must be served at least 30 days before "
        "the hearing",
        "O.C.G.A. § 9-11-56(c)",
    ),
    "motion-response": (
        30, "calendar",
        "Response to a motion due (typical) — 30 days after service of "
        "the motion",
        "USCR 6.2",
    ),

    # --- Dispossessory (landlord-tenant) ---
    "dispossessory-answer": (
        7, "calendar",
        "Answer to a dispossessory (eviction) summons — 7 days from "
        "actual service",
        "O.C.G.A. § 44-7-51(b)",
    ),
    "dispossessory-writ": (
        7, "calendar",
        "Writ of possession effective 7 days after judgment for the "
        "landlord",
        "O.C.G.A. § 44-7-55(a)",
    ),
    "dispossessory-appeal": (
        7, "calendar",
        "Dispossessory judgment: petition for review or notice of appeal, "
        "copy filed with the trial court's clerk — 7 days after the "
        "judgment was entered",
        "O.C.G.A. § 44-7-56(b)(1)",
    ),

    # --- Post-judgment ---
    "motion-new-trial": (
        30, "calendar",
        "Motion for new trial — 30 days after entry of judgment",
        "O.C.G.A. § 5-5-40(a)",
    ),
    "motion-jnov": (
        30, "calendar",
        "Motion for judgment notwithstanding the verdict — 30 days "
        "after entry of judgment",
        "O.C.G.A. § 9-11-50(b)",
    ),
    "notice-of-appeal": (
        30, "calendar",
        "Notice of appeal (direct appeal) — 30 days after entry of the "
        "appealable order or judgment; 7 days in a dispossessory case "
        "(use dispossessory-appeal)",
        "O.C.G.A. § 5-6-38(a)",
    ),
    "set-aside-judgment": (
        1096, "calendar",  # 3 years
        "Motion to set aside (non-amendable defect / certain grounds) — "
        "within 3 years of judgment",
        "O.C.G.A. § 9-11-60(f)",
    ),
    "judgment-dormancy": (
        2557, "calendar",  # 7 years
        "Earliest dormancy — 7 years after the judgment if no execution is "
        "issued and entered on the general execution docket. Each recorded "
        "execution, levy entry, or entered notice of public enforcement "
        "effort starts a new 7-year period: rerun with the latest entry as "
        "--from. Not applicable to child- or spousal-support judgments",
        "O.C.G.A. § 9-12-60(a), (b), (d)",
    ),
    "revive-dormant-judgment": (
        1096, "calendar",  # 3 years
        "Revive a dormant judgment (scire facias / renewal) — within 3 "
        "years of dormancy",
        "O.C.G.A. § 9-12-61",
    ),

    # --- Garnishment (post-2016 chapter) ---
    "garnishment-claim": (
        20, "calendar",
        "Defendant's garnishment claim — NOT a safe deadline. A claim may be "
        "filed until a judgment is entered, a disbursement order issues, or "
        "the court distributes the money, whichever is first; with no claim "
        "or traverse within 20 days after the garnishee's answer is filed, "
        "the clerk may pay the plaintiff. Use the answer's filing date as "
        "--from; this date is the latest point, so file at once",
        "O.C.G.A. §§ 18-4-15(a), (h), 18-4-20(a)",
    ),

    # --- FBPA pre-suit demand ---
    "fbpa-demand": (
        -30, "calendar",
        "FBPA written demand for relief must be delivered at least 30 "
        "days BEFORE filing suit (statutory prerequisite; does not toll "
        "the SOL)",
        "O.C.G.A. § 10-1-399(b)",
    ),

    # --- Statutes of limitation (defenses) ---
    "sol-written-contract": (
        2191, "calendar",  # 6 years
        "SOL — simple written contract (6 years from due and payable)",
        "O.C.G.A. § 9-3-24",
    ),
    "sol-credit-card": (
        2191, "calendar",  # 6 years
        "SOL — credit-card debt on a written cardmember agreement "
        "(6 years; Hill v. American Express; Phoenix Recovery v. Mehta)",
        "O.C.G.A. § 9-3-24",
    ),
    "sol-open-account": (
        1461, "calendar",  # 4 years
        "SOL — open account / oral contract / implied promise (4 years); "
        "the better classification where no written agreement is produced",
        "O.C.G.A. § 9-3-25",
    ),
    "sol-contract-catchall": (
        1461, "calendar",  # 4 years
        "SOL — other contracts not otherwise provided for (4 years)",
        "O.C.G.A. § 9-3-26",
    ),
    "sol-personal-injury": (
        730, "calendar",  # 2 years
        "SOL — injuries to the person (2 years)",
        "O.C.G.A. § 9-3-33",
    ),
    "sol-defamation": (
        365, "calendar",  # 1 year
        "SOL — injury to reputation / defamation (1 year)",
        "O.C.G.A. § 9-3-33",
    ),
    "sol-realty": (
        1461, "calendar",  # 4 years
        "SOL — trespass upon or damage to realty (4 years)",
        "O.C.G.A. § 9-3-30",
    ),
    "sol-personalty": (
        1461, "calendar",  # 4 years
        "SOL — injury to / conversion / recovery of personalty (4 years)",
        "O.C.G.A. §§ 9-3-31, 9-3-32",
    ),
    "sol-fbpa": (
        730, "calendar",  # 2 years
        "SOL — Fair Business Practices Act (2 years)",
        "O.C.G.A. § 10-1-401",
    ),
    "sol-fdcpa": (
        365, "calendar",
        "SOL — FDCPA (1 year from violation)",
        "15 U.S.C. § 1692k(d)",
    ),
    "sol-fcra-discovery": (
        730, "calendar",
        "SOL — FCRA (2 years from discovery; 5-year repose)",
        "15 U.S.C. § 1681p",
    ),
    "sol-tila": (
        365, "calendar",
        "SOL — TILA (1 year from violation)",
        "15 U.S.C. § 1640(e)",
    ),

    # --- FDCPA / Reg F window ---
    "fdcpa-validation-period": (
        30, "calendar",
        "Consumer's window to dispute the debt (FDCPA validation)",
        "15 U.S.C. § 1692g; 12 C.F.R. § 1006.34",
    ),
}


# Rules whose period is stated in years (WeaverSkills adaptation): counted to
# the anniversary date, then rolled forward off a weekend or holiday under
# O.C.G.A. § 1-3-1(d)(3). A February 29 start is counted to March 1.
YEAR_RULES = {
    "set-aside-judgment": 3, "judgment-dormancy": 7, "revive-dormant-judgment": 3,
    "sol-written-contract": 6, "sol-credit-card": 6, "sol-open-account": 4,
    "sol-contract-catchall": 4, "sol-personal-injury": 2, "sol-defamation": 1,
    "sol-realty": 4, "sol-personalty": 4, "sol-fbpa": 2, "sol-fdcpa": 1,
    "sol-fcra-discovery": 2, "sol-tila": 1,
}

# Rules whose period is stated in months (WeaverSkills adaptation): counted to
# the same day of the later month; when that month is shorter, to its last
# day; then rolled forward off a weekend or holiday.
MONTH_RULES = {"discovery-period": 6}

# Dispossessory judgments have their own seven-day filing time, § 44-7-56(b)(1).
# The section does not say what happens when the seventh day is a closed day, so
# main() prints the last open day inside the seven days as a SAFE DATE next to
# the date rolled forward under § 1-3-1(d)(3). It treats the built-in, --holiday
# and PUBLISHED_FLOATING days as closed; it cannot know of a local closure that
# was not passed with --holiday.
UNROLLED_SAFE_RULES = {"dispossessory-appeal"}

NOTICE_OF_APPEAL_NOTE = (
    "  NOT for a dispossessory judgment (use dispossessory-appeal: 7 days, § 44-7-56).\n"
    "  NOT for a discretionary application (§ 5-6-35), an interlocutory order (§ 5-6-34(b): 10-day\n"
    "  certificate, then 10 days to apply) or a petition for review from a lower court (§ 5-3-7).\n"
    "  A motion for reconsideration does not extend the time (§ 5-6-38(a) lists what does).")

DISPOSSESSORY_APPEAL_NOTE = (
    "  A copy of the petition for review or notice of appeal must be filed with the TRIAL court's clerk\n"
    "  within this time (§ 44-7-56(b)(1)). No appeal lies from a magistrate default judgment; review is\n"
    "  by petition for review (§ 15-10-41(b)(2)). Check the rent-registry conditions, § 44-7-56(b).")


def last_open_day_within(start: datetime.date, days: int) -> datetime.date:
    """Latest court day, published floating days excluded, no later than `days` calendar days after `start`."""
    end = start + datetime.timedelta(days=days)
    while not is_court_day(end) or end in PUBLISHED_FLOATING:
        end -= datetime.timedelta(days=1)
    return end


LEAP_DAY_NOTE = ("  NOTE: the period starts on February 29 and ends in a year without one; it was counted to March 1. "
                 "Verify the correct anniversary before relying on it.")


def add_years(start: datetime.date, years: int) -> datetime.date:
    """Anniversary date `years` later, rolled forward off a non-court day."""
    try:
        end = start.replace(year=start.year + years)
    except ValueError:  # February 29 in a non-leap target year
        end = datetime.date(start.year + years, 3, 1)
    while not is_court_day(end):
        end += datetime.timedelta(days=1)
    return end


def add_months(start: datetime.date, months: int) -> datetime.date:
    """Same day `months` later (last day of a shorter month), rolled forward off a non-court day."""
    y, m = divmod(start.month - 1 + months, 12)
    year, month = start.year + y, m + 1
    nxt = datetime.date(year + (month == 12), month % 12 + 1, 1)
    end = min(start.day, (nxt - datetime.timedelta(days=1)).day)
    end = datetime.date(year, month, end)
    while not is_court_day(end):
        end += datetime.timedelta(days=1)
    return end


# Named rules whose period runs from service of a paper other than process, the
# only periods O.C.G.A. § 9-11-6(e) extends by three days for mail or e-mail
# service (WeaverSkills 0.3.0). Periods that run from service of the summons and
# complaint (answer-due, the -with-summons rules, dispossessory-answer), from
# entry of a judgment or order, from default, or from accrual are not extended.
MAIL_SERVICE_RULES = {
    "amended-pleading-response", "interrogatory-response", "rfp-response",
    "rfa-response", "motion-response",
}

MAIL_NOT_APPLIED_NOTE = ("  --mail-service not applied: this period does not run from service of a "
                         "paper other than process (O.C.G.A. § 9-11-6(e))")


def compute_rule(start: datetime.date, key: str, mail: bool = False):
    """Deadline for a named rule. Returns (deadline, applied_mail_bool)."""
    days, mode, _desc, _auth = RULES[key]
    if key in YEAR_RULES:
        return add_years(start, YEAR_RULES[key]), False
    if key in MONTH_RULES:
        return add_months(start, MONTH_RULES[key]), False
    return compute_with_service(start, days, mode, mail and key in MAIL_SERVICE_RULES)


def _nth_weekday(year: int, month: int, weekday: int, n: int) -> datetime.date:
    """Return date of nth (1..5) or last (-1) weekday in a month."""
    if n > 0:
        first = datetime.date(year, month, 1)
        offset = (weekday - first.weekday()) % 7
        day = 1 + offset + (n - 1) * 7
        return datetime.date(year, month, day)
    else:
        if month == 12:
            next_month_first = datetime.date(year + 1, 1, 1)
        else:
            next_month_first = datetime.date(year, month + 1, 1)
        last_day = next_month_first - datetime.timedelta(days=1)
        offset = (last_day.weekday() - weekday) % 7
        return last_day - datetime.timedelta(days=offset)


def ga_holidays(year: int) -> set:
    """Return the set of predictable Georgia legal holidays for a year
    (O.C.G.A. § 1-4-1). See the module docstring: the floating
    "State Holiday" days and the deferred Washington's Birthday
    observance are proclamation-driven and are NOT included here."""
    holidays = set()

    for m, d in FIXED_HOLIDAYS:
        date = datetime.date(year, m, d)
        if date.weekday() == 5:    # Saturday → Friday
            date -= datetime.timedelta(days=1)
        elif date.weekday() == 6:  # Sunday → Monday
            date += datetime.timedelta(days=1)
        holidays.add(date)

    for m, wd, n in WEEK_HOLIDAYS:
        holidays.add(_nth_weekday(year, m, wd, n))

    # Day after Thanksgiving — published as a "State Holiday" and a
    # routine court-closure day in Georgia.
    thanksgiving = _nth_weekday(year, 11, 3, 4)
    holidays.add(thanksgiving + datetime.timedelta(days=1))

    return holidays


# Closed days supplied by the caller (--holiday): proclaimed "State Holiday"
# days, the moved Washington's Birthday, and local court closures.
EXTRA_HOLIDAYS: set = set()

# Floating closed days in the Governor's published schedules (team.georgia.gov,
# "State of Georgia Holiday Schedule", read 2026-12-30; the 2027 list is the
# memo dated September 4, 2026). They are NOT applied to a deadline: main()
# recomputes with them and prints a WARNING when the date would change, so the
# caller decides and passes --holiday. Add a year only from its published memo.
PUBLISHED_FLOATING: dict = {
    datetime.date(2026, 4, 3): "2026 schedule: State Holiday (Good Friday)",
    datetime.date(2026, 12, 24): "2026 schedule: Washington's Birthday observed",
    datetime.date(2027, 3, 26): "2027 schedule: State Holiday (Good Friday)",
    datetime.date(2027, 12, 23): "2027 schedule: Washington's Birthday observed",
}
PUBLISHED_YEARS = frozenset(d.year for d in PUBLISHED_FLOATING)

# Built-in closed days that a published schedule does not list. Friday,
# December 31, 2027 is the federal observance of New Year's Day 2028, but the
# 2027 memo omits it (BACKLOG B-228, open). main() recomputes as if it were open
# and prints the earlier date when the deadline changes.
DISPUTED_BUILTIN: dict = {
    datetime.date(2027, 12, 31): "built in as New Year's Day 2028 observed; "
                                 "the Governor's 2027 schedule does not list it",
}

# Days treated as open for a what-if recomputation (see disputed_builtin_warnings).
REOPENED: set = set()


def is_court_day(d: datetime.date) -> bool:
    """True if d is a court day (not a weekend or Georgia legal holiday)."""
    if d.weekday() >= 5:
        return False
    if d in REOPENED:
        return True
    if d in EXTRA_HOLIDAYS:
        return False
    if d in ga_holidays(d.year):
        return False
    # A Saturday New Year's Day is observed on Friday, December 31 of
    # the prior year; ga_holidays files that date under the next year.
    if d.month == 12 and d.day == 31 and d in ga_holidays(d.year + 1):
        return False
    return True


def add_calendar_days(start: datetime.date, n: int) -> datetime.date:
    """Add calendar days under O.C.G.A. § 1-3-1(d)(3).

    For a period of 7 or more days: count calendar days, then if the
    last day is a weekend or holiday extend to the next business day.
    For a period of FEWER than 7 days: exclude intermediate weekends
    and holidays from the count (effectively count business days)."""
    if n == 0:
        return start
    if abs(n) < 7:
        # Sub-7-day periods exclude intermediate Sat/Sun/holidays.
        return add_court_days(start, n)
    end = start + datetime.timedelta(days=n)
    step = 1 if n > 0 else -1
    while not is_court_day(end):
        end += datetime.timedelta(days=step)
    return end


def add_court_days(start: datetime.date, n: int) -> datetime.date:
    """Count n court days forward (n>0) or backward (n<0)."""
    if n == 0:
        return start
    step = 1 if n > 0 else -1
    remaining = abs(n)
    current = start
    while remaining > 0:
        current += datetime.timedelta(days=step)
        if is_court_day(current):
            remaining -= 1
    return current


def compute_deadline(start: datetime.date, days: int, mode: str) -> datetime.date:
    if mode == "calendar":
        return add_calendar_days(start, days)
    elif mode == "court":
        return add_court_days(start, days)
    else:
        raise ValueError(f"Unknown mode: {mode}")


def format_result(
    start: datetime.date,
    days: int,
    mode: str,
    deadline: datetime.date,
    description: Optional[str] = None,
    authority: Optional[str] = None,
    span: Optional[str] = None,
    as_of: Optional[datetime.date] = None,
) -> str:
    direction = "after" if days >= 0 else "before"
    n = abs(days)
    header = f"Deadline: {deadline.strftime('%A, %B %d, %Y')}"
    if description:
        header = f"{description}\n{header}"
    lines = [header]
    lines.append(f"  From: {start.strftime('%A, %B %d, %Y')}")
    lines.append(span or f"  {n} {mode} day{'s' if n != 1 else ''} {direction}")
    if authority:
        lines.append(f"  Authority: {authority}")
    # The status line counts from a reference date. Without --as-of that is the
    # computer's clock, which misleads when the question is asked as of another day,
    # so the line always says which date it used and where that date came from.
    if as_of is None:
        ref, ref_label = datetime.date.today(), "today, from the computer's clock"
    else:
        ref, ref_label = as_of, "--as-of"
    delta = (deadline - ref).days
    basis = f"as of {ref.isoformat()} ({ref_label})"
    if delta == 0:
        lines.append(f"  Status: DUE ON THE REFERENCE DATE, {basis}")
    elif delta < 0:
        lines.append(f"  Status: {abs(delta)} day(s) before the reference date "
                     f"(OVERDUE if not done), {basis}")
    else:
        lines.append(f"  Status: {delta} day(s) away, {basis}")
    return "\n".join(lines)


def list_rules():
    print("Known rules:")
    print()
    for key, (days, mode, desc, auth) in sorted(RULES.items()):
        direction = "" if days == 0 else (f"+{days}" if days > 0 else f"{days}")
        print(f"  {key}")
        print(f"    {desc}")
        if key in YEAR_RULES:
            print(f"    +{YEAR_RULES[key]} calendar year(s)")
        elif key in MONTH_RULES:
            print(f"    +{MONTH_RULES[key]} calendar month(s)")
        else:
            print(f"    {direction} {mode} days")
        print(f"    {auth}")
        print()


def parse_date(s: str) -> datetime.date:
    try:
        return datetime.datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        print(f"Error: date '{s}' is not in YYYY-MM-DD format", file=sys.stderr)
        sys.exit(2)


def compute_with_service(start: datetime.date, days: int, mode: str, mail: bool):
    """Compute a deadline, applying the O.C.G.A. § 9-11-6(e) +3-days-for-
    mail/e-mail rule when `mail` is set and the period is a forward
    response period (days > 0). The three days extend the prescribed
    period (added before the end-of-period weekend/holiday rollover).
    Returns (deadline, applied_mail_bool)."""
    if mail and days > 0:
        if mode == "calendar":
            # A period under 7 days becomes 7+ days with the three added and is
            # then counted in calendar days, which can land EARLIER than the
            # unextended business-day count. Mail service never shortens a
            # period, so return the later of the two (WeaverSkills audit fix).
            return max(compute_deadline(start, days + 3, mode),
                       compute_deadline(start, days, mode)), True
        # Court-day period: add 3 calendar days, then roll to a court day.
        base = add_court_days(start, days) + datetime.timedelta(days=3)
        while not is_court_day(base):
            base += datetime.timedelta(days=1)
        return base, True
    return compute_deadline(start, days, mode), False


def fmt_date(d: datetime.date) -> str:
    return d.strftime('%A, %B %d, %Y')


def published_floating_warnings(compute, start: datetime.date, deadline: datetime.date) -> list:
    """Return WARNING lines when a published floating closed day that was not
    passed with --holiday would change the deadline.

    `compute` is a no-argument function that recomputes the deadline from the
    current EXTRA_HOLIDAYS. The published days are added to EXTRA_HOLIDAYS only
    for the recomputation and removed afterwards, so the printed deadline is
    never changed by this check. Also returns a line when the deadline falls
    in a year with no published schedule on file."""
    lines = []
    missing = {d for d in PUBLISHED_FLOATING if d not in EXTRA_HOLIDAYS}

    def with_closed(days: set) -> datetime.date:
        EXTRA_HOLIDAYS.update(days)
        try:
            return compute()
        finally:
            EXTRA_HOLIDAYS.difference_update(days)

    if missing:
        alternative = with_closed(missing)
        if alternative != deadline:
            # Name only the days that change the result on their own; if none
            # does alone (several together), name every one inside the span.
            relevant = sorted(d for d in missing if with_closed({d}) != deadline)
            if not relevant:
                low, high = sorted((start, deadline, alternative))[::2]
                relevant = sorted(d for d in missing if low <= d <= high)
            named = "; ".join(f"{d.isoformat()} ({PUBLISHED_FLOATING[d]})" for d in relevant)
            lines.append(f"  WARNING: published closed day(s) not applied: {named}.")
            lines.append(f"  With them the date is {fmt_date(alternative)}. "
                         "Pass --holiday for each to apply them.")
            lines.append(f"  SAFE DATE (the earlier of the two): {fmt_date(min(deadline, alternative))}.")
    # A closure matters where the count ends (and, for periods under 7 days,
    # just before it), so the notice looks at the deadline's year.
    if deadline.year < min(PUBLISHED_YEARS) or deadline.year > max(PUBLISHED_YEARS):
        lines.append(f"  No published floating days on file for {deadline.year}; "
                     "read that year's schedule at georgia.gov.")
    return lines


def disputed_builtin_warnings(compute, deadline: datetime.date) -> list:
    """Return WARNING lines when treating a disputed built-in closed day as open
    changes the deadline. REOPENED is set only for the recomputation."""
    lines = []
    candidates = {d for d in DISPUTED_BUILTIN if d not in EXTRA_HOLIDAYS}
    if not candidates:
        return lines
    REOPENED.update(candidates)
    try:
        alternative = compute()
    finally:
        REOPENED.difference_update(candidates)
    if alternative != deadline:
        for d in sorted(candidates):
            lines.append(f"  WARNING: {d.isoformat()} is {DISPUTED_BUILTIN[d]}.")
        lines.append(f"  If that day is open, the date is {fmt_date(alternative)}.")
        lines.append(f"  SAFE DATE (the earlier of the two): {fmt_date(min(deadline, alternative))}; "
                     "use it unless the closure is confirmed.")
    return lines


def main():
    parser = argparse.ArgumentParser(description="Compute Georgia court deadlines")
    parser.add_argument("--from", dest="from_date", help="Triggering date (YYYY-MM-DD)")
    parser.add_argument("--days", type=int, help="Number of days (negative = before)")
    parser.add_argument(
        "--mode",
        choices=["calendar", "court"],
        default="calendar",
        help="Calendar days (default) or court days",
    )
    parser.add_argument("--rule", help="Named rule (see --rules)")
    parser.add_argument("--rules", action="store_true", help="List known rules")
    parser.add_argument(
        "--mail-service",
        action="store_true",
        help="Add 3 days for service by mail/e-mail (O.C.G.A. § 9-11-6(e); "
        "response periods only, not process or SOLs)",
    )
    parser.add_argument(
        "--as-of",
        dest="as_of",
        metavar="YYYY-MM-DD",
        help="Date the status line counts from (default: the computer's date); "
        "does not change the deadline itself",
    )
    parser.add_argument(
        "--holiday",
        action="append",
        default=[],
        metavar="YYYY-MM-DD",
        help="A closed day the built-in set lacks (proclaimed State Holiday, "
        "moved Washington's Birthday, local closure); repeatable",
    )
    args = parser.parse_args()
    EXTRA_HOLIDAYS.update(parse_date(h) for h in args.holiday)
    as_of = parse_date(args.as_of) if args.as_of is not None else None
    if EXTRA_HOLIDAYS:
        holiday_note = ("  Also closed (--holiday): " + ", ".join(
            d.isoformat() for d in sorted(EXTRA_HOLIDAYS))
            + "; any other floating State Holiday day was not applied")
    else:
        holiday_note = ("  Holidays: built-in predictable set only; floating State Holiday "
                        "days not applied (check the year's schedule; pass --holiday)")

    if args.rules:
        list_rules()
        return 0

    if not args.from_date:
        parser.error("--from is required")

    start = parse_date(args.from_date)
    mail_note = ("  +3 days added for service by mail/e-mail (O.C.G.A. § 9-11-6(e))\n"
                 "  If the paper came through an e-filing portal, whether the 3 days apply is "
                 "unsettled:\n  use the date without --mail-service")

    if args.rule:
        if args.rule not in RULES:
            print(f"Error: unknown rule '{args.rule}'. Run --rules to list.", file=sys.stderr)
            return 2
        days, mode, desc, auth = RULES[args.rule]
        deadline, applied = compute_rule(start, args.rule, args.mail_service)
        span = None
        if args.rule in YEAR_RULES:
            years = YEAR_RULES[args.rule]
            span = f"  {years} calendar year{'s' if years != 1 else ''} after"
        elif args.rule in MONTH_RULES:
            months = MONTH_RULES[args.rule]
            span = f"  {months} calendar month{'s' if months != 1 else ''} after"
        print(format_result(start, days, mode, deadline, desc, auth, span, as_of))
        print(holiday_note)
        recompute = lambda: compute_rule(start, args.rule, args.mail_service)[0]
        for line in (published_floating_warnings(recompute, start, deadline)
                     + disputed_builtin_warnings(recompute, deadline)):
            print(line)
        if args.rule in UNROLLED_SAFE_RULES:
            safe = last_open_day_within(start, days)
            if safe != deadline:
                print("  WARNING: day 7 is a closed day and § 44-7-56 has no roll-forward words of its own.\n"
                      f"  SEVEN-DAY SAFE DATE (last open day within the seven days): {fmt_date(safe)}.\n"
                      "  Use it over any later SAFE DATE above.")
            print(DISPOSSESSORY_APPEAL_NOTE)
        elif args.rule == "notice-of-appeal":
            print(NOTICE_OF_APPEAL_NOTE)
        if applied:
            print(mail_note)
        elif args.mail_service and args.rule == "answer-after-motion-ruling":
            print("  --mail-service not applied: whether § 9-11-6(e) adds three days to the 15 days "
                  "(notice of the ruling,\n  or a more definite statement served by mail) is not settled "
                  "here; the date without them is the safe one")
        elif args.mail_service:
            print(MAIL_NOT_APPLIED_NOTE)
        if (args.rule in YEAR_RULES and start.month == 2 and start.day == 29
                and not calendar.isleap(start.year + YEAR_RULES[args.rule])):
            print(LEAP_DAY_NOTE)
        return 0

    if args.days is None:
        parser.error("Either --days or --rule is required")

    deadline, applied = compute_with_service(start, args.days, args.mode, args.mail_service)
    print(format_result(start, args.days, args.mode, deadline, as_of=as_of))
    print(holiday_note)
    recompute = lambda: compute_with_service(start, args.days, args.mode, args.mail_service)[0]
    for line in (published_floating_warnings(recompute, start, deadline)
                 + disputed_builtin_warnings(recompute, deadline)):
        print(line)
    if applied:
        print(mail_note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
