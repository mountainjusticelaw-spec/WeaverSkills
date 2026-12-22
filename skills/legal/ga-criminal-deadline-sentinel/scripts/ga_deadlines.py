#!/usr/bin/env python3
"""Georgia criminal and DDS deadline calculator (ga-criminal-deadline-sentinel).

Every date this script produces is PROPOSED. It does the arithmetic so the
attorney can check the rule, the trigger and the count; it never decides that a
date is final. Standard library only.

Usage:
    python3 ga_deadlines.py --facts facts.json --holidays holidays.csv \
        [--terms terms.csv] [--format md|json]

facts.json keys (all optional; a missing key skips the deadlines that need it):
    court, county                      text; used to pick terms from terms.csv
    dds_notice_method                  "personal" or "mailed"
    dds_service_date, dds_mailing_date YYYY-MM-DD
    charging_document_filed_date       YYYY-MM-DD (accusation or indictment)
    speedy_demand_filed_date           YYYY-MM-DD
    capital_case                       true/false (speedy trial then not computed)
    competency_proceedings             true/false: a special plea of incompetency (17-7-130) or a
                                       competency trial (17-7-129) has been filed or held; the
                                       speedy trial clock is then not computed (17-7-170(f))
    arraignment_date                   YYYY-MM-DD (or arraignment_waived_date)
    grounds_learned_date, hearing_or_trial_date   YYYY-MM-DD (recusal)
    felony                             true/false (false = misdemeanor: civil terms are excluded
                                       from the speedy trial clock, 17-7-170(b))
    discovery_opt_in_date, trial_date, state_compliance_date   YYYY-MM-DD
    in_custody, indicted               true/false
    bail_refused                       true/false (17-7-50 row is flagged unless true)
    confinement_date                   YYYY-MM-DD
    judgment_entered_date, mnt_filed_date, mnt_ruling_date     YYYY-MM-DD
    conviction_by_plea                 true/false: the conviction rests on a guilty plea. On a judgment
                                       entered on or after 2025-05-14 the appeal is by application,
                                       not notice of appeal (5-6-35(a)(5.3)). Nolo contendere: leave
                                       it out and ask the attorney
    plea_entered_date                  YYYY-MM-DD (guilty plea; also picks the plea's term of court)
    plea_withdrawal_ruling_date        YYYY-MM-DD (order on a motion to withdraw the plea)
    out_of_time_leave_granted_date     YYYY-MM-DD (leave granted under 5-6-39.1(a)(2))
    dead_docketed_counts               true/false: some counts were adjudicated and the rest dead-docketed
                                       (5-6-34(a)(1)(A)). Adds a finality note, and changes no date, on the
                                       new-trial, appeal, plea-application and plea-withdrawal rows
    prosecutor_disqualified_for_conduct true/false: disqualified on the defendant's motion for improper
                                       conduct (17-11-6)
    case_terminated_date               YYYY-MM-DD (final termination of that case, after dismissal)
    revocation_order_date, discretionary_grant_date            YYYY-MM-DD
    sentence_date, remittitur_received_date                    YYYY-MM-DD
    missed_deadline_date               YYYY-MM-DD (out-of-time relief)
    conviction_final_date              YYYY-MM-DD
    conviction_class                   "traffic_misdemeanor", "misdemeanor" or "felony"

holidays.csv columns: date,name,source   (firm-maintained; O.C.G.A. 1-4-1 list
    plus court closure orders). Weekend rolls work without it; holiday rolls do not.
terms.csv columns: county,court,term_name,start_date,regular,source_url[,term_type]
    term_type (optional): civil, criminal or both; needed for a misdemeanor speedy trial clock.
    (firm-maintained from each court's published term calendar; one row per term).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from pathlib import Path

PROPOSED = "PROPOSED"
# Ga. L. 2025, p. 621 (H.B. 176), effective on approval: O.C.G.A. 5-6-35(a)(5.3) and 17-7-93(d).
PLEA_APPEAL_BY_APPLICATION = date(2025, 5, 14)
# The same act, for O.C.G.A. 5-6-34(a)(1)(A) (judgment final although the other counts are dead-docketed).
DEAD_DOCKET_FINALITY = date(2025, 5, 14)
# S.B. 244 (2025), Part I: O.C.G.A. 17-11-6, for criminal cases pending on or after this date.
PROSECUTOR_FEE_MOTION = date(2025, 5, 14)


class DeadlineError(ValueError):
    """Input that makes a computation impossible; the caller must stop and ask."""


@dataclass
class Row:
    deadline: str
    rule: str
    trigger: str
    count: str
    raw_date: str
    rolled_date: str
    roll_reason: str
    status: str = PROPOSED
    notes: list[str] = field(default_factory=list)


# --------------------------------------------------------------------------
# Inputs


def parse_date(value: str, label: str) -> date:
    try:
        return date.fromisoformat(str(value))
    except ValueError as exc:
        raise DeadlineError(f"{label}: '{value}' is not a YYYY-MM-DD date") from exc


def load_holidays(path: Path | None) -> set[date]:
    if path is None:
        return set()
    holidays: set[date] = set()
    with path.open(newline="", encoding="utf-8") as handle:
        for line_no, row in enumerate(csv.DictReader(handle), start=2):
            if not row.get("date"):
                raise DeadlineError(f"{path}:{line_no}: missing date")
            holidays.add(parse_date(row["date"], f"{path}:{line_no}"))
    return holidays


@dataclass
class Term:
    name: str
    start: date
    regular: bool
    source_url: str
    end: date | None = None  # day before the next listed term starts
    term_type: str = ""  # civil, criminal, both, or "" when the table does not say


def load_terms(path: Path | None, county: str | None, court: str | None) -> list[Term]:
    if path is None:
        return []
    terms: list[Term] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for line_no, row in enumerate(csv.DictReader(handle), start=2):
            if (row.get("county", "").strip().lower() != (county or "").strip().lower()
                    or row.get("court", "").strip().lower() != (court or "").strip().lower()):
                continue
            terms.append(Term(
                name=row["term_name"].strip(),
                start=parse_date(row["start_date"], f"{path}:{line_no}"),
                regular=row.get("regular", "yes").strip().lower() in ("yes", "y", "true", "1"),
                source_url=row.get("source_url", "").strip(),
                term_type=(row.get("term_type") or "").strip().lower(),
            ))
    terms.sort(key=lambda term: term.start)
    for current, following in zip(terms, terms[1:]):
        current.end = following.start - timedelta(days=1)
    return terms


# --------------------------------------------------------------------------
# O.C.G.A. 1-3-1(d)(3): computation of time


def is_business_day(day: date, holidays: set[date]) -> bool:
    return day.weekday() < 5 and day not in holidays


def roll_forward(day: date, holidays: set[date]) -> tuple[date, str]:
    """Last day on a weekend runs through the following Monday; on a legal holiday,
    to the next business day."""
    if day.weekday() >= 5:
        monday = day + timedelta(days=7 - day.weekday())
        if monday in holidays:
            nxt = monday
            while not is_business_day(nxt, holidays):
                nxt += timedelta(days=1)
            return nxt, (f"{day:%A} -> following Monday {monday} is a listed holiday -> {nxt}; "
                         "ATTORNEY CONFIRM (statute says 'through the following Monday')")
        return monday, f"{day:%A} -> following Monday (1-3-1(d)(3))"
    if day in holidays:
        nxt = day + timedelta(days=1)
        while not is_business_day(nxt, holidays):
            nxt += timedelta(days=1)
        return nxt, f"legal holiday -> next business day (1-3-1(d)(3))"
    return day, "none"


def roll_backward(day: date, holidays: set[date]) -> tuple[date, str]:
    """For 'no later than N days before' deadlines: move to the preceding business
    day, so the rolled date is never later than the statute allows."""
    if is_business_day(day, holidays):
        return day, "none"
    prev = day
    while not is_business_day(prev, holidays):
        prev -= timedelta(days=1)
    return prev, (f"{day:%A}{' (holiday)' if day in holidays else ''} -> preceding business day {prev}; "
                  "backward count, ATTORNEY CONFIRM")


def count_days(trigger: date, days: int, holidays: set[date], *, backward: bool = False,
               calendar_only: bool = False) -> date:
    """First day not counted, last day counted. Periods under 7 days exclude
    intermediate Saturdays, Sundays and legal holidays unless calendar_only."""
    step = -1 if backward else 1
    if days >= 7 or calendar_only:
        return trigger + timedelta(days=step * days)
    day, counted = trigger, 0
    while counted < days:
        day += timedelta(days=step)
        if is_business_day(day, holidays):
            counted += 1
    return day


def add_years(trigger: date, years: int) -> tuple[date, list[str]]:
    try:
        return trigger.replace(year=trigger.year + years), []
    except ValueError:  # 29 February
        return (trigger.replace(year=trigger.year + years, day=28),
                ["Trigger is 29 February; anniversary set to 28 February. ATTORNEY CONFIRM."])


def make_row(name: str, rule: str, trigger_label: str, trigger: date, days: int, holidays: set[date], *,
             backward: bool = False, calendar_only: bool = False, notes: list[str] | None = None) -> Row:
    raw = count_days(trigger, days, holidays, backward=backward, calendar_only=calendar_only)
    rolled, reason = (roll_backward if backward else roll_forward)(raw, holidays)
    direction = "-" if backward else "+"
    method = "calendar days" if (days >= 7 or calendar_only) else "excluding intermediate weekends/holidays"
    return Row(name, rule, f"{trigger_label} {trigger.isoformat()}", f"{direction}{days} days ({method})",
               f"{raw.isoformat()} ({raw:%a})", f"{rolled.isoformat()} ({rolled:%a})", reason, notes=notes or [])


# --------------------------------------------------------------------------
# Rule blocks


def als_rows(facts: dict, holidays: set[date]) -> list[Row]:
    method = facts.get("dds_notice_method")
    if not method:
        return []
    rows: list[Row] = []
    notes = ["Attorney decides: hearing request vs ignition interlock permit (permit issuance waives the hearing).",
             "Request + $150 fee; timely if received or postmarked within 30 days (DDS Rule 375-1-1-.06).",
             "Under-21, CDL and refusal vs per se consequences are not computed here."]
    if method == "personal":
        served = parse_date(facts.get("dds_service_date"), "dds_service_date")
        rows.append(make_row("ALS hearing request + $150 to DDS", "O.C.G.A. 40-5-67.1(g)(1)",
                             "personal service", served, 30, holidays, notes=notes))
        expiry = served + timedelta(days=45)
        rows.append(Row("Officer-issued temporary permit expires", "O.C.G.A. 40-5-67.1(f)(1)",
                        f"personal service {served.isoformat()}", "+45 days", expiry.isoformat(),
                        expiry.isoformat(), "not rolled (expiry, not a filing deadline)"))
    elif method == "mailed":
        mailed = parse_date(facts.get("dds_mailing_date"), "dds_mailing_date")
        received = mailed + timedelta(days=3)
        rows.append(make_row("ALS hearing request + $150 to DDS", "O.C.G.A. 40-5-67.1(f)(2), (g)(1)",
                             f"deemed receipt (mailed {mailed.isoformat()} + 3 days)", received, 30, holidays,
                             notes=notes))
    else:
        raise DeadlineError("dds_notice_method must be 'personal' or 'mailed'")
    return rows


def _term_containing(day: date, terms: list[Term]) -> Term:
    for term in terms:
        if term.start <= day and (term.end is None or day <= term.end):
            if term.end is None:
                raise DeadlineError(f"Term '{term.name}' has no end: add the next term to the term calendar")
            return term
    raise DeadlineError(f"No term in the term calendar contains {day.isoformat()}; add the court's terms")


def _next_regular(after: Term, terms: list[Term], *, skip_civil: bool = False) -> Term:
    for term in terms:
        if skip_civil and term.term_type == "civil":
            continue  # O.C.G.A. 17-7-170(b): for a misdemeanor, as if the civil term was not held
        if term.start > after.start and term.regular:
            if term.end is None:
                raise DeadlineError(f"Term '{term.name}' has no end: add the term that follows it")
            return term
    raise DeadlineError(f"No regular term after '{after.name}' in the term calendar")


def _run(parts, stopped: list[str] | None) -> list[Row]:
    """Run independent rule parts. With a stopped list, a part's DeadlineError is recorded
    and the other parts still produce their rows; without one, the first error raises."""
    rows: list[Row] = []
    for part in parts:
        try:
            rows.extend(part())
        except DeadlineError as exc:
            if stopped is None:
                raise
            stopped.append(str(exc))
    return rows


def speedy_rows(facts: dict, terms: list[Term], stopped: list[str] | None = None) -> list[Row]:
    filed = facts.get("charging_document_filed_date")
    if not filed:
        return []
    if facts.get("capital_case"):
        raise DeadlineError("Capital case: speedy trial is governed by O.C.G.A. 17-7-171; not computed")
    if not terms:
        raise DeadlineError("Speedy trial needs the court's term calendar (terms.csv) for this court and county")
    filed_d = parse_date(filed, "charging_document_filed_date")

    def window() -> list[Row]:
        filing_term = _term_containing(filed_d, terms)
        nxt = _next_regular(filing_term, terms)
        return [Row("Last day to file speedy trial demand without special permission", "O.C.G.A. 17-7-170(a)",
                    f"charging document filed {filed_d.isoformat()} in {filing_term.name}",
                    f"end of next regular term ({nxt.name})", nxt.end.isoformat(), nxt.end.isoformat(),
                    "none (term boundary from term calendar)",
                    notes=[f"Terms from: {filing_term.source_url or 'source missing'}; "
                           f"{nxt.source_url or 'source missing'}"]
                    + (["ATTORNEY CHECK: misdemeanor; whether a civil term counts toward this filing window "
                        "(17-7-170(b)) is not computed."] if facts.get("felony") is False else []))]

    def demand_clock() -> list[Row]:
        demand = facts.get("speedy_demand_filed_date")
        if not demand:
            return []
        demand_d = parse_date(demand, "speedy_demand_filed_date")
        if demand_d < filed_d:
            raise DeadlineError("Demand predates the charging document: a nullity (Shire v. State); attorney review")
        if facts.get("competency_proceedings"):
            raise DeadlineError("Competency plea or trial: O.C.G.A. 17-7-170(f) excludes the time it is pending "
                                "from the speedy trial computation; clock not computed, attorney computes")
        notes = ["VERIFY from clerk records: juries impaneled and qualified in BOTH terms.",
                 "Binds only the court where filed; capital cases excluded."]
        misdemeanor = facts.get("felony") is False
        demand_term = _term_containing(demand_d, terms)
        if misdemeanor:
            second = _next_regular(demand_term, terms, skip_civil=True)
            used = [t for t in terms if demand_term.start <= t.start <= second.start]
            if any(t.term_type not in ("civil", "criminal", "both") for t in used):
                raise DeadlineError("Misdemeanor demand: O.C.G.A. 17-7-170(b) excludes civil terms where civil and "
                                    "criminal terms are designated; add term_type (civil, criminal or both) to "
                                    "every term in the term calendar for this court; clock not computed")
            if demand_term.term_type == "civil":
                raise DeadlineError("Misdemeanor demand filed during a civil term, which 17-7-170(b) treats as "
                                    "not held; clock not computed, attorney decides the demand term")
            skipped = [t.name for t in used if t.term_type == "civil"]
            notes.append("Misdemeanor: civil terms excluded under 17-7-170(b)"
                         + (f" (skipped: {', '.join(skipped)})" if skipped else " (none in range)") + ".")
        else:
            second = _next_regular(demand_term, terms)
            if "felony" not in facts:
                notes.append("ATTORNEY CHECK: charge class not given; for a misdemeanor, civil terms are "
                             "excluded (17-7-170(b)) and this date may be early.")
        notes.append("ATTORNEY CHECK: time a competency plea or trial is pending is excluded (17-7-170(f)).")
        return [Row("Speedy trial clock expires (end of second term)", "O.C.G.A. 17-7-170(b)",
                    f"demand filed {demand_d.isoformat()} in {demand_term.name}",
                    f"demand term + next regular term ({second.name})", second.end.isoformat(),
                    second.end.isoformat(), "none (term boundary from term calendar)", notes=notes)]

    return _run([window, demand_clock], stopped)


RECUSAL_NOTES = [
    "USCR 25.1 excuses a late motion only if good cause is shown, and the motion may not delay the trial or proceeding.",
    "State Court matter: ATTORNEY CHECK which recusal rule the Uniform State Court Rules apply.",
]


def motions_rows(facts: dict, holidays: set[date], stopped: list[str] | None = None) -> list[Row]:
    def motions() -> list[Row]:
        arraigned = facts.get("arraignment_date") or facts.get("arraignment_waived_date")
        if not arraigned:
            return []
        label = "arraignment" if facts.get("arraignment_date") else "arraignment waived"
        return [make_row("Pretrial motions, demurrers, special pleas", "O.C.G.A. 17-7-110; USCR 31.1",
                         label, parse_date(arraigned, label), 10, holidays,
                         notes=["Check circuit standing order; the stricter date controls.",
                                "Any written extension order changes this date."])]

    def recusal_learned() -> list[Row]:
        learned = facts.get("grounds_learned_date")
        if not learned:
            return []
        return [make_row("Recusal motion (with affidavit)", "USCR 25.1",
                         "grounds learned", parse_date(learned, "grounds_learned_date"), 5, holidays,
                         notes=RECUSAL_NOTES)]

    def recusal_outer() -> list[Row]:
        if not (facts.get("grounds_learned_date") and facts.get("hearing_or_trial_date")):
            return []
        return [make_row("Recusal motion outer limit", "USCR 25.1", "hearing/trial",
                         parse_date(facts["hearing_or_trial_date"], "hearing_or_trial_date"), 10, holidays,
                         backward=True, notes=["The earlier of the two recusal dates controls."] + RECUSAL_NOTES)]

    return _run([motions, recusal_learned, recusal_outer], stopped)


def discovery_rows(facts: dict, holidays: set[date], stopped: list[str] | None = None) -> list[Row]:
    has_trial, has_compliance = bool(facts.get("trial_date")), bool(facts.get("state_compliance_date"))
    if not (has_trial or has_compliance):
        return []
    if not facts.get("felony"):
        raise DeadlineError("Discovery deadlines are computed for felony cases only; attorney confirms misdemeanor rules")
    if not facts.get("discovery_opt_in_date"):
        raise DeadlineError("No discovery opt-in date (O.C.G.A. 17-16-2): confirm the defense opted in")
    built: dict[str, Row] = {}

    def state_due() -> list[Row]:
        if not has_trial:
            return []
        trial = parse_date(facts["trial_date"], "trial_date")
        return [make_row("State's discovery due", "O.C.G.A. 17-16-4(a)", "trial", trial, 10, holidays, backward=True)]

    def compliance() -> list[Row]:
        if not has_compliance:
            return []
        row = make_row("Defense reciprocal discovery (10 days after State compliance)", "O.C.G.A. 17-16-4(b)",
                       "State compliance", parse_date(facts["state_compliance_date"], "state_compliance_date"),
                       10, holidays)
        if not has_trial:
            row.notes.append("No trial date: the 5-days-before-trial limit is not computed; recheck when trial is set.")
        built["compliance"] = row
        return [row]

    def outer() -> list[Row]:
        if not has_trial:
            return []
        row = make_row("Defense reciprocal discovery (outer limit)", "O.C.G.A. 17-16-4(b)", "trial",
                       parse_date(facts["trial_date"], "trial_date"), 5, holidays, backward=True)
        if not has_compliance:
            row.notes.append("State compliance date unknown; the 10-days-after-compliance date is not computed.")
        built["outer"] = row
        return [row]

    rows = _run([state_due, compliance, outer], stopped)
    if "compliance" in built and "outer" in built:
        rows.append(Row("Defense reciprocal discovery (controls)", "O.C.G.A. 17-16-4(b)", "earlier of the two above",
                        "min", "", min(built["compliance"].rolled_date, built["outer"].rolled_date), "see rows above"))
    return rows


def custody_rows(facts: dict) -> list[Row]:
    if not facts.get("in_custody") or facts.get("indicted") or not facts.get("confinement_date"):
        return []
    confined = parse_date(facts["confinement_date"], "confinement_date")
    day = confined + timedelta(days=90)
    return [Row("Bond application available if not indicted by", "O.C.G.A. 17-7-50", f"confinement {confined.isoformat()}",
                "+90 days", day.isoformat(), day.isoformat(), "not rolled (entitlement date, not a filing deadline)",
                notes=["Death-penalty case: one extension of up to 90 days is possible."]
                + ([] if facts.get("bail_refused") else
                   ["ATTORNEY CHECK: 17-7-50 covers a person arrested and refused bail; confirm bail was refused "
                    "(bail_refused not given)."]))]


SOURCE_NOTE = "Source-reported (references/rules.md 1L): read the statute and the opinions before filing."
NO_PLEA_REVIVAL = ("Guilty plea: no 5-6-39.1 date is given, because that section does not bring back an appeal from a "
                   "guilty plea of any date, even with leave (Burkett, S26A0395; Charles, S26A1046; Martin, S26A1488). "
                   "ATTORNEY: habeas corpus, and whether a motion to withdraw the plea is still open. If what was missed "
                   "is the appeal from an order on a motion to withdraw, the attorney computes it.")
PLEA_OR_TRIAL = ("For a trial conviction. If the conviction rests on a guilty plea of any date, this section does not bring "
                 "the appeal back, even with leave (Burkett, S26A0395; Charles, S26A1046): ask about habeas corpus.")
NEEDS_JUDGMENT = ("conviction_by_plea", "plea_entered_date", "plea_withdrawal_ruling_date", "mnt_filed_date",
                  "mnt_ruling_date", "dead_docketed_counts")


def _plea_known(facts: dict) -> bool:
    """True when the facts show a guilty plea, whether or not conviction_by_plea was given."""
    return bool(facts.get("conviction_by_plea") is True or facts.get("plea_entered_date")
                or facts.get("plea_withdrawal_ruling_date"))


def _plea_facts(facts: dict, judgment: date) -> tuple[bool | None, date | None]:
    """(conviction_by_plea, plea_entered_date), checked. None means the fact was not given."""
    not_computed = "so the appeal and plea-withdrawal dates are not computed"
    plea = facts.get("conviction_by_plea")
    if plea not in (None, True, False):
        raise DeadlineError("conviction_by_plea must be true or false: it decides whether the appeal is by "
                            f"application or by notice of appeal, {not_computed}")
    if plea is False and _plea_known(facts):
        raise DeadlineError("conviction_by_plea is false but a plea date or an order on a motion to withdraw a plea "
                            f"was given: conflicting, {not_computed}")
    entered = facts.get("plea_entered_date")
    entered_d = parse_date(entered, "plea_entered_date") if entered else None
    if entered_d and entered_d > judgment:
        raise DeadlineError(f"plea_entered_date is after judgment_entered_date: conflicting, {not_computed}")
    return (True if _plea_known(facts) else plea), entered_d


def _dead_docket_notes(facts: dict, judgment: date) -> list[str]:
    """Finality note for dates that run from the judgment when other counts were dead-docketed."""
    given = facts.get("dead_docketed_counts")
    if given is False:
        return []
    if given is not True:
        return ["If any count was dead-docketed or left open, say so (dead_docketed_counts): waiting on a dead-docketed "
                "count does not extend this date, and a count with no written disposition can make an appeal premature."]
    if judgment >= DEAD_DOCKET_FINALITY:
        return ["Dead-docketed counts do not hold this date open: since 2025-05-14 a judgment on fewer than all counts "
                "is final when every other count is dead-docketed (5-6-34(a)(1)(A)). Do not wait for those counts. "
                "ATTORNEY CHECK that each remaining count has a filed written disposition or dead-docket order: an "
                "oral nolle prosequi left the case open and the appeal was dismissed in Fields v. State, A26A0689 "
                "(Ga. Ct. App. Apr. 17, 2026) (unpublished order). If one has neither, or a count was dead-docketed "
                "later, keep this date as the protective one and look at 5-6-34(b). Source-reported "
                "(references/rules.md 1G)."]
    return ["Judgment before 2025-05-14 with counts dead-docketed: under Seals v. State, 311 Ga. 739 (2021), the case "
            "was not final. Whether and when the 2025 amendment made it final was not found. ATTORNEY CHECK before "
            "treating this date as passed or as open."]


def fee_motion_rows(facts: dict, holidays: set[date]) -> list[Row]:
    """O.C.G.A. 17-11-6(b): fee motion after the prosecutor is disqualified and the case ends."""
    disqualified = facts.get("prosecutor_disqualified_for_conduct")
    if disqualified is not None and not isinstance(disqualified, bool):
        raise DeadlineError("prosecutor_disqualified_for_conduct must be true or false: the attorney's-fee motion "
                            "date (17-11-6(b)) is not computed")
    if not disqualified:
        return []
    if not facts.get("case_terminated_date"):
        raise DeadlineError("prosecutor_disqualified_for_conduct given without case_terminated_date: the 45-day "
                            "attorney's-fee motion (17-11-6(b)) is not computed; it runs from the case's final "
                            "termination")
    ended = parse_date(facts["case_terminated_date"], "case_terminated_date")
    if ended < PROSECUTOR_FEE_MOTION:
        raise DeadlineError("Case ended before 2025-05-14: 17-11-6 applies to criminal cases pending on or after that "
                            "date; no fee-motion date is given")
    return [make_row("Motion for attorney's fees and costs (prosecutor disqualified)", "O.C.G.A. 17-11-6(b)",
                     "final termination of the case", ended, 45, holidays,
                     notes=["Requires disqualification on the defendant's motion for improper conduct, and dismissal "
                            "as a result. ATTORNEY CHECK both, and which order is the final termination.",
                            "Source-reported (references/rules.md 1M): read the act before filing."])]


def post_conviction_rows(facts: dict, holidays: set[date], stopped: list[str] | None = None,
                         terms: list[Term] | None = None) -> list[Row]:
    def judgment_missing() -> list[Row]:
        given = [key for key in NEEDS_JUDGMENT if facts.get(key) is not None]
        if facts.get("dead_docketed_counts") is False:
            given.remove("dead_docketed_counts")
        if given and not facts.get("judgment_entered_date"):
            raise DeadlineError(f"judgment_entered_date not given ({', '.join(given)} given): the 30-day dates for a "
                                "new trial, an appeal or application, and a motion to withdraw a plea are NOT "
                                "computed. They may be running")
        return []

    def flags() -> list[Row]:
        given = facts.get("dead_docketed_counts")
        if given is not None and not isinstance(given, bool):  # 1 == True in Python, so test the type
            raise DeadlineError("dead_docketed_counts must be true or false: the finality note was not applied")
        return []

    def mnt() -> list[Row]:
        if not facts.get("judgment_entered_date"):
            return []
        j = parse_date(facts["judgment_entered_date"], "judgment_entered_date")
        notes = (["ATTORNEY CHECK: whether a motion for new trial is available after a guilty plea."]
                 if _plea_known(facts) else []) + _dead_docket_notes(facts, j)
        return [make_row("Motion for new trial", "O.C.G.A. 5-5-40(a)", "judgment entered", j, 30, holidays,
                         notes=notes)]

    def appeal() -> list[Row]:
        if not facts.get("judgment_entered_date"):
            return []
        j = parse_date(facts["judgment_entered_date"], "judgment_entered_date")
        plea, plea_d = _plea_facts(facts, j)
        if plea and j >= PLEA_APPEAL_BY_APPLICATION:
            row = plea_application(j, plea_d)
            row.notes.extend(_dead_docket_notes(facts, j))
            return [row]
        rows = notice_of_appeal(j)
        for row in rows:
            row.notes.extend(_dead_docket_notes(facts, j))
        if plea:
            for row in rows:
                row.notes.append("Judgment before 2025-05-14, so by notice of appeal. If the judgment was entered again "
                                 "on or after that date, give the new date: the appeal is then by application "
                                 "(Godfrey, S26A0785).")
        if plea is None and j >= PLEA_APPEAL_BY_APPLICATION:
            for row in rows:
                row.notes.append("Trial conviction assumed. If it rests on a guilty plea, a notice of appeal is the "
                                 "wrong filing: an application is due within 30 days of the judgment "
                                 "(5-6-35(a)(5.3), (d)). Give conviction_by_plea.")
        return rows

    def plea_application(j: date, plea_d: date | None) -> Row:
        notes = ["Jurisdictional. Filed in the appellate court; a notice of appeal in its place is dismissed.",
                 "An extension is possible only by motion filed on or before this date (5-6-39(a)(5), (d); Ct. App. R. "
                 "31). ATTORNEY CONFIRM.",
                 "Once missed, 5-6-39.1 does not bring the appeal back (Burkett, S26A0395; Charles, S26A1046).",
                 "A motion to withdraw the plea is not shown to extend this date (17-7-93(d)): do not wait for a "
                 "ruling.", SOURCE_NOTE]
        if plea_d and plea_d < PLEA_APPEAL_BY_APPLICATION:
            notes.append("ATTORNEY CHECK: plea entered before 2025-05-14, judgment on or after it. Clark and Godfrey "
                         "look to the judgment, some Court of Appeals orders to the plea. A timely application is "
                         "the protective filing: it is granted if a notice of appeal was the right route "
                         "(5-6-35(j)).")
        if facts.get("mnt_filed_date") or facts.get("mnt_ruling_date"):
            notes.append("Motion-for-new-trial dates were given; they are not used to extend this date. ATTORNEY "
                         "CHECK.")
        return make_row("Application for discretionary appeal (guilty plea)", "O.C.G.A. 5-6-35(a)(5.3), (d)",
                        "judgment entered", j, 30, holidays, notes=notes)

    def notice_of_appeal(j: date) -> list[Row]:
        filed, ruling = facts.get("mnt_filed_date"), facts.get("mnt_ruling_date")
        if not filed and not ruling:
            return [make_row("Notice of appeal", "O.C.G.A. 5-6-38(a)", "judgment entered", j, 30, holidays,
                             notes=["Extension under 5-6-39: attorney confirms before relying on one."])]
        if not filed:
            raise DeadlineError("MNT ruling date given without the MNT filing date: cannot tell whether the MNT "
                                "was timely, so the notice-of-appeal date is not computed")
        filed_d = parse_date(filed, "mnt_filed_date")
        mnt_deadline, _ = roll_forward(count_days(j, 30, holidays), holidays)
        if filed_d > mnt_deadline:
            return [make_row("Notice of appeal (MNT untimely: runs from judgment)", "O.C.G.A. 5-6-38(a)",
                             "judgment entered", j, 30, holidays,
                             notes=["An untimely MNT does not extend the appeal deadline. ATTORNEY CONFIRM."])]
        if ruling:
            return [make_row("Notice of appeal", "O.C.G.A. 5-6-38(a)", "order disposing of MNT",
                             parse_date(ruling, "mnt_ruling_date"), 30, holidays)]
        return [Row("Notice of appeal (awaiting order on timely MNT)", "O.C.G.A. 5-6-38(a)",
                    f"MNT filed {filed_d.isoformat()}; no ruling yet", "+30 days after the order disposing of the MNT",
                    "not yet triggered", "not yet triggered", "n/a",
                    notes=["Recompute when the order on the MNT is entered."])]

    def plea_withdrawal() -> list[Row]:
        if not facts.get("judgment_entered_date"):
            return []
        j = parse_date(facts["judgment_entered_date"], "judgment_entered_date")
        try:
            plea, plea_d = _plea_facts(facts, j)
        except DeadlineError:
            return []  # appeal() reports it; one STOPPED line is enough
        if not plea:
            return []
        if j < PLEA_APPEAL_BY_APPLICATION:
            raise DeadlineError("Judgment entered before 2025-05-14: 17-7-93(d) was not yet in effect; the time to "
                                "move to withdraw the plea is not computed")
        first = make_row("Motion to withdraw guilty plea (30-day date)", "O.C.G.A. 17-7-93(d)", "judgment entered",
                         j, 30, holidays,
                         notes=["The period is the later of this date and the end of the term in which the plea was "
                                "entered; treat this date as the deadline unless the attorney confirms the term.",
                                "Covers a plea that results in a conviction. ATTORNEY CHECK: First Offender or "
                                "conditional discharge, and nolo contendere."])
        first.notes.append(SOURCE_NOTE)
        first.notes.extend(_dead_docket_notes(facts, j))
        if not plea_d or not terms:
            first.notes.append("Term end not computed: needs plea_entered_date and the court's term calendar.")
            return [first]
        try:
            term = _term_containing(plea_d, terms)
            if not term.regular:
                raise DeadlineError(f"the plea date falls after special term '{term.name}' began")
            following = next((item for item in terms if item.regular and item.start > term.start), None)
            if following is None:
                raise DeadlineError(f"no regular term after '{term.name}' in the term calendar")
        except DeadlineError as exc:
            first.notes.append(f"Term end not computed: {exc}. ATTORNEY CHECK.")
            return [first]
        end = following.start - timedelta(days=1)
        basis = (f"By the term calendar the plea's term ({term.name}) ends {end.isoformat()}, the day before the next "
                 f"regular term listed ({following.name}); wrong if the table omits a term.")
        special = [item.name for item in terms if not item.regular and term.start < item.start < following.start]
        if special:
            basis += f" A special term falls inside it ({', '.join(special)})."
        if end.isoformat() <= first.rolled_date[:10]:
            first.notes.append(f"{basis} Not later than this date, so this date controls. ATTORNEY CONFIRM.")
            return [first]
        return [first, Row("Motion to withdraw guilty plea (end of the plea's term)", "O.C.G.A. 17-7-93(d)",
                           f"plea entered {plea_d.isoformat()} in {term.name}", "end of that term", end.isoformat(),
                           end.isoformat(), "none (term boundary from term calendar)",
                           notes=[f"{basis} Term from: {term.source_url or 'source missing'}. ATTORNEY CONFIRM the "
                                  "term before relying on any date after the 30-day date."])]

    def plea_withdrawal_ruling() -> list[Row]:
        if not facts.get("plea_withdrawal_ruling_date"):
            return []
        ruled = parse_date(facts["plea_withdrawal_ruling_date"], "plea_withdrawal_ruling_date")
        if facts.get("conviction_by_plea") is False:
            return []  # conflicting facts; appeal() or judgment_missing() reports them
        if facts.get("judgment_entered_date") and ruled < parse_date(facts["judgment_entered_date"],
                                                                     "judgment_entered_date"):
            raise DeadlineError("plea_withdrawal_ruling_date is before judgment_entered_date: the order may not be "
                                "appealable on its own, so its appeal date is not computed. ATTORNEY CHECK")
        return [make_row("Notice of appeal from the order on the motion to withdraw the plea", "O.C.G.A. 5-6-38(a)",
                         "order entered", ruled, 30, holidays,
                         notes=["The Court of Appeals takes this by notice of appeal, not application (Peoples, 378 Ga. "
                                "App. 740, 741 n.1). The Supreme Court has left the question open (Godfrey, S26A0785, "
                                "n.1). A timely application in the same 30 days is the protective filing "
                                "(5-6-35(j)). ATTORNEY DECIDES.",
                                "A motion to reconsider does not extend it.", SOURCE_NOTE])]

    def out_of_time_leave() -> list[Row]:
        if not facts.get("out_of_time_leave_granted_date"):
            return []
        if _plea_known(facts):
            raise DeadlineError(NO_PLEA_REVIVAL + " A notice filed after leave was granted was dismissed in Charles")
        granted = parse_date(facts["out_of_time_leave_granted_date"], "out_of_time_leave_granted_date")
        return [make_row("Out-of-time MNT or notice of appeal after leave is granted", "O.C.G.A. 5-6-39.1(a)(2)",
                         "leave granted", granted, 30, holidays, notes=[PLEA_OR_TRIAL])]

    def discretionary() -> list[Row]:
        if not facts.get("revocation_order_date"):
            return []
        return [make_row("Discretionary application (probation revocation)", "O.C.G.A. 5-6-35(a)(5), (d)",
                         "revocation order entered", parse_date(facts["revocation_order_date"], "revocation_order_date"),
                         30, holidays, notes=["Jurisdictional. Filed in the appellate court."])]

    def after_grant() -> list[Row]:
        if not facts.get("discretionary_grant_date"):
            return []
        return [make_row("Notice of appeal after grant of application", "Court of Appeals guidance on 5-6-35",
                         "application granted", parse_date(facts["discretionary_grant_date"], "discretionary_grant_date"),
                         10, holidays)]

    def sentence_mod() -> list[Row]:
        if not facts.get("sentence_date"):
            return []
        sentenced = parse_date(facts["sentence_date"], "sentence_date")
        year_day, notes = add_years(sentenced, 1)
        candidates = [(year_day, f"sentence {sentenced.isoformat()} + 1 year")]
        if facts.get("remittitur_received_date"):
            rem = parse_date(facts["remittitur_received_date"], "remittitur_received_date")
            candidates.append((rem + timedelta(days=120), f"remittitur received {rem.isoformat()} + 120 days"))
        raw, basis = max(candidates)
        rolled, reason = roll_forward(raw, holidays)
        return [Row("Motion to modify sentence (later of the periods)", "O.C.G.A. 17-10-1(f)(1)", basis,
                    "later of 1 year / 120 days after remittitur", f"{raw.isoformat()} ({raw:%a})",
                    f"{rolled.isoformat()} ({rolled:%a})", reason,
                    notes=notes + ["Prosecutor must get notice and a chance to be heard."]
                    + ([] if facts.get("judgment_entered_date") else
                       ["judgment_entered_date not given: the 30-day new-trial, appeal and plea-withdrawal dates are "
                        "NOT computed and may be running."]))]

    def out_of_time() -> list[Row]:
        if not facts.get("missed_deadline_date"):
            return []
        if _plea_known(facts):
            raise DeadlineError(NO_PLEA_REVIVAL)
        return [make_row("Out-of-time MNT or notice of appeal (conditions apply)", "O.C.G.A. 5-6-39.1(a)",
                         "missed deadline", parse_date(facts["missed_deadline_date"], "missed_deadline_date"),
                         100, holidays,
                         notes=["Every condition of 5-6-39.1(a) is an ATTORNEY CHECK item.",
                                PLEA_OR_TRIAL])]

    def habeas() -> list[Row]:
        if not facts.get("conviction_final_date"):
            return []
        final = parse_date(facts["conviction_final_date"], "conviction_final_date")
        klass = facts.get("conviction_class")
        if klass == "traffic_misdemeanor":
            return [make_row("Collateral challenge to misdemeanor traffic conviction", "O.C.G.A. 40-13-33(a)",
                             "conviction final", final, 180, holidays)]
        if klass in ("misdemeanor", "felony"):
            raw, notes = add_years(final, 1 if klass == "misdemeanor" else 4)
            rolled, reason = roll_forward(raw, holidays)
            return [Row(f"Habeas corpus ({klass})", "O.C.G.A. 9-14-42(c)", f"conviction final {final.isoformat()}",
                        "+1 year" if klass == "misdemeanor" else "+4 years", f"{raw.isoformat()} ({raw:%a})",
                        f"{rolled.isoformat()} ({rolled:%a})", reason,
                        notes=notes + ["Later start dates possible (impediment, new retroactive right, new facts)."])]
        raise DeadlineError("conviction_class must be traffic_misdemeanor, misdemeanor or felony")

    return _run([judgment_missing, flags, mnt, appeal, plea_withdrawal, plea_withdrawal_ruling, discretionary, after_grant, sentence_mod,
                 out_of_time, out_of_time_leave, habeas], stopped)


# --------------------------------------------------------------------------


def compute(facts: dict, holidays: set[date], terms: list[Term]) -> dict:
    rows: list[Row] = []
    stopped: list[str] = []
    for block in (lambda: als_rows(facts, holidays), lambda: speedy_rows(facts, terms, stopped),
                  lambda: motions_rows(facts, holidays, stopped), lambda: discovery_rows(facts, holidays, stopped),
                  lambda: custody_rows(facts), lambda: fee_motion_rows(facts, holidays),
                  lambda: post_conviction_rows(facts, holidays, stopped, terms)):
        try:
            rows.extend(block())
        except DeadlineError as exc:
            stopped.append(str(exc))
    rows.sort(key=lambda row: row.rolled_date[:10] or "9999")
    return {"status": PROPOSED, "rows": [asdict(row) for row in rows], "stopped": stopped,
            "holiday_table_loaded": bool(holidays)}


def to_markdown(result: dict) -> str:
    lines = ["All dates PROPOSED until an attorney confirms them.", "",
             "| Deadline | Rule | Trigger | Count | Raw date | Rolled date | Roll reason | Status | Notes |",
             "|---|---|---|---|---|---|---|---|---|"]
    for row in result["rows"]:
        lines.append("| " + " | ".join([row["deadline"], row["rule"], row["trigger"], row["count"], row["raw_date"],
                                         row["rolled_date"], row["roll_reason"], row["status"],
                                         "; ".join(row["notes"])]) + " |")
    if not result["holiday_table_loaded"]:
        lines += ["", "WARNING: no holiday table loaded; holiday rolls were not applied."]
    if result["stopped"]:
        lines += ["", "STOPPED (missing or conflicting input):"] + [f"- {item}" for item in result["stopped"]]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--facts", type=Path, required=True)
    parser.add_argument("--holidays", type=Path)
    parser.add_argument("--terms", type=Path)
    parser.add_argument("--format", choices=("md", "json"), default="md")
    args = parser.parse_args(argv)
    try:
        facts = json.loads(args.facts.read_text(encoding="utf-8"))
        holidays = load_holidays(args.holidays)
        terms = load_terms(args.terms, facts.get("county"), facts.get("court"))
    except (OSError, json.JSONDecodeError, DeadlineError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    result = compute(facts, holidays, terms)
    print(json.dumps(result, indent=2) if args.format == "json" else to_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
