#!/usr/bin/env python3
"""
ga_deadlines.py — Georgia criminal-practice deadline calculator (stdlib only).

Three output tiers (never conflate them):
  PRIMARY_SOURCE_CHECKED  forward-counted date whose rule is PRIMARY_TEXT_READ AND linked (Rule.ledger) to
               authority-ledger rows that themselves register as PRIMARY_TEXT_READ and are not
               quarantined (primary_source_support; no citator review), with the caller
               ATTESTING that the trigger date and a holiday/closure file covering every
               year touched (listing every weekday fixed § 1-4-1(a)(1) date) were checked.
  PROVISIONAL  calculation awaiting verification of the rule, trigger, calendar, counting
               convention (every backward count), or tolling.
  TARGET       internal target date (earlier than the deadline) for firm workflow.

No tier is a verified, attorney-approved, final, or certified deadline (acceptance-phase
control, Oct 30, 2026). Every result reports four SEPARATE dimensions:
  arithmetic_status      COMPUTED | STOPPED — the date arithmetic ran on valid inputs.
  source_verification    PRIMARY_TEXT_INSPECTED | TEXT_INSPECTED_OPERATIVE_VERSION_UNCONFIRMED (Phase 2E) |
                         TEXT_REPORTED_READ_NOT_INSPECTED | NOT_PRIMARY_VERIFIED — the rule's source status.
  inputs_attested_by_caller  what the caller asserted with --trigger-verified / --holidays-verified.
                         Caller flags are attestations about INPUTS only; they never establish
                         legal authority, attorney approval, or certification.
  attorney_approval      always NOT_APPROVED — this tool cannot record approval; any request to
                         mark a result approved or certified STOPS.
  release_certification  always NOT_CERTIFIED.

The calculator STOPS (exit code 2) instead of guessing when required inputs are
missing or invalid (court terms, plea date, court type, bad dates, unknown county...).

Counting rule — O.C.G.A. § 1-3-1(d)(3) [text read from the 2025 Code on Justia, 2026-10-30]:
  the first day is not counted and the last day is counted; if the last day falls on a
  Saturday or Sunday the party has through the following Monday; if it falls on a public
  and legal holiday under § 1-4-1, through the next business day. When the period is
  LESS THAN SEVEN DAYS, intermediate Saturdays, Sundays, and legal holidays are excluded.

Holidays — O.C.G.A. § 1-4-1(a) [2025 Code, Justia, read 2026-10-30]: (1) days designated as of
  Jan. 1, 2022 as public and legal holidays by the federal government; (2) other days the
  Governor designates and proclaims. A day that is neither gives no extension (Smith v.
  McTaggart (Ga. App. 2017), per the Justia annotation — opinion not read here).
  Three calendar modes:
    conservative (default, no file)  forward rolls ONLY over weekends and the fixed federal
        dates certain under (a)(1) (New Year's, MLK, Memorial, Juneteenth, Independence,
        Labor, Columbus, Veterans, Thanksgiving, Christmas — on their actual dates). Every
        Governor-designated or observed-shift day (Good Friday, day after Thanksgiving,
        December Washington's Birthday observance, last Monday in April, weekend-shift
        observances, February Washington's Birthday that Georgia observes in December) is a
        "possible holiday": NOT rolled over; a warning is attached instead.
    file     (--holidays FILE) exactly the dates in the file (plus weekends/closures).
    official (--use-official-holidays) per-year data/holidays/GA-YYYY.txt read from
        georgia.gov; STOPS if any year the computation touches has no file.
Backward periods ("N days before trial") have no settled Georgia roll rule; the tool rolls
EARLIER and treats possible holidays as closed (defense-conservative). For State duties it
also reports `state_duty_latest` — the latest date the State could argue — for judging
whether a State disclosure was late. Never use that date as a defense deadline.

Run:
  python3 scripts/ga_deadlines.py --list
  python3 scripts/ga_deadlines.py --rule mnt --trigger 2026-10-29
  python3 scripts/ga_deadlines.py --rule noa --trigger 2026-11-24 --use-official-holidays
  python3 scripts/ga_deadlines.py --rule state_discovery --trigger 2026-12-07 --json
  python3 scripts/ga_deadlines.py --rule plea_withdrawal --trigger 2026-10-01 --plea-date 2026-09-10 \
      --county Pickens --term-end 2026-09-13
  python3 scripts/ga_deadlines.py --rule speedy_trial_demand --trigger 2026-10-01 --court superior \
      --county Pickens --indictment-date 2026-04-01 --capital no
  python3 scripts/ga_deadlines.py --rule misd_report_letter --trigger 2026-10-29 \
      --holidays my_county_2026.txt --holidays-verified --trigger-verified
Tests:
  python3 -W error::ResourceWarning -m unittest discover -s tests -v
"""
from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import os
import re
import sys
from dataclasses import dataclass, field

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
HOLIDAY_DIR = os.path.join(DATA_DIR, "holidays")

POSSIBLE_HOLIDAY_WARNING = ("possible holiday — not assumed; deadline may be one business day later "
                            "if officially a holiday")

# ---------------------------------------------------------------------------
# Rule registry. status: PRIMARY_TEXT_READ | ANNOTATION | KNOWN | UNVERIFIED
#   PRIMARY_TEXT_READ statute/opinion text read this cycle (see references/00-authority-ledger.md);
#              NOT citator-checked and NOT attorney-approved (label was "VERIFIED" before Oct 30, 2026)
#   ANNOTATION verified only via annotation/official summary
#   KNOWN      stable rule not re-verified this cycle
#   UNVERIFIED conflicting or unconfirmed
# Only PRIMARY_TEXT_READ rules can reach the PRIMARY_SOURCE_CHECKED tier; nothing reaches "verified".
# quarantine: ids from data/quarantine.json — a rule carrying any id always STOPs.
# duty: "defense" | "state" | "mixed" — who must act (drives state_duty_latest for backward rules).
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Rule:
    rid: str
    label: str
    amount: int
    unit: str  # "days" | "years"
    direction: str  # "after" | "before"
    trigger: str
    authority: str
    status: str
    requires: tuple = ()
    notes: tuple = ()
    effective_from: str | None = None   # first date the rule's governing version applies (by `version_basis`)
    version_basis: str | None = None    # which date selects the version, e.g. "judgment_date" (Murphy rule)
    pre_version_note: str | None = None  # what governs before effective_from
    duty: str = "defense"
    quarantine: tuple = ()               # data/quarantine.json ids; non-empty → STOP
    ledger: tuple = ()                   # ledger row ids whose primary text supports the rule (PRIMARY_TEXT_READ gate)


RULES: dict[str, Rule] = {
    r.rid: r
    for r in [
        Rule("mnt", "Motion for new trial", 30, "days", "after",
             "entry (filing) of the judgment", "O.C.G.A. § 5-5-40(a)", "KNOWN",
             notes=("No extension of the initial MNT period (§ 5-6-39). Amend until ruling; after a substantial "
                    "defense amendment the State gets 10 days (§ 5-5-40, 2025).",)),
        Rule("noa", "Notice of appeal (direct appeal)", 30, "days", "after",
             "entry of the appealable judgment/order", "O.C.G.A. § 5-6-38(a)", "KNOWN",
             notes=("Confirm direct vs discretionary route (module 14).",
                    "Extension under § 5-6-39 must be sought before expiry.")),
        Rule("noa_after_mnt", "Notice of appeal after MNT ruling", 30, "days", "after",
             "entry of the order granting/denying a TIMELY motion for new trial",
             "O.C.G.A. § 5-6-38(a)", "KNOWN",
             notes=("Only a TIMELY MNT, motion in arrest of judgment, or JNOV motion shifts the trigger (§ 5-6-38(a)).",
                    "Any other post-judgment filing does not toll — STOP and research if relied on.")),
        Rule("discretionary_app", "Application for discretionary appeal (e.g., probation revocation)",
             30, "days", "after", "entry of the order", "O.C.G.A. § 5-6-35(a)(5), (d)", "ANNOTATION",
             notes=("Jurisdictional; no out-of-time application (Gable v. State, 290 Ga. 81 (2011)).",
                    "File in the appellate court, not the trial court.")),
        Rule("plea_appeal_application", "Discretionary application — appeal from judgment on a guilty plea",
             30, "days", "after", "entry of the judgment on the guilty plea",
             "O.C.G.A. § 5-6-35(a)(5.3), (d) (HB 176, 2025)", "ANNOTATION",
             notes=("A plain notice of appeal is a jurisdictional defect (Godfrey v. State, 934 S.E.2d 404).",
                    "No out-of-time application under § 5-6-39.1 (Burkett v. State, 324 Ga. 415).",
                    "Unresolved: whether a timely § 17-7-93 withdrawal motion extends this period — calendar both."),
             effective_from="2025-05-14", version_basis="judgment_date",
             pre_version_note="HB 176 (Ga. L. 2025, p. 621) eff. May 14, 2025; Murphy rule: procedure at time of judgment governs — earlier plea judgments: direct appeal (Clark, 378 Ga. App. 111 n.1); out-of-time posture unsettled (Charles) — ledger H176-1/H176-2"),
        Rule("noa_after_application_granted", "Notice of appeal after discretionary application granted", 10, "days",
             "after", "entry of order granting the application", "O.C.G.A. § 5-6-35(g)", "ANNOTATION",
             notes=("§ 5-6-35(g) 10-day NOA requirement confirmed by independent reviewer (D14) against 2020 Justia text — "
                    "re-read current text before treating as PRIMARY_TEXT_READ.",)),
        Rule("pretrial_motions", "Pretrial motions, demurrers, special pleas", 10, "days", "after",
             "arraignment, or FILING of the written waiver of arraignment",
             "O.C.G.A. § 17-7-110", "ANNOTATION",
             notes=("Waiver: 10 days run from filing of the written waiver (Bighams v. State, 296 Ga. 267, 270 n.4 (2014)).",
                    "Extension need not be written under the statute (Payton; Mojica) though USCR 31.1 says 'in writing' — get a written order anyway.")),
        Rule("state_discovery", "State's felony discovery production", 10, "days", "before",
             "trial", "O.C.G.A. § 17-16-4(a)(1)", "KNOWN", duty="state",
             notes=("'Trial' = when jury is sworn? Confirm local practice; compute from earliest possible trial date.",)),
        Rule("defense_discovery", "Defense reciprocal felony discovery", 5, "days", "before",
             "trial", "O.C.G.A. § 17-16-4(b)(1)", "KNOWN"),
        Rule("propensity_notice_413_414", "State's disclosure of prior sexual-assault / child-molestation offenses",
             10, "days", "before", "trial", "O.C.G.A. §§ 24-4-413(b), 24-4-414(b)", "ANNOTATION", duty="state",
             notes=("Disclosure must include witness statements or a summary of expected testimony.",
                    "Judge may shorten, lengthen, or excuse for good cause.",
                    "§ 24-4-404(b) has NO day count — 'reasonable notice before trial of the general nature'; not computable here.")),
        Rule("rape_shield_motion", "Defense motion to admit past sexual behavior (rape shield)", 3, "days", "before", "trial",
             "O.C.G.A. § 24-4-412(c)(1)(B) ('at least three days before trial')", "PROVISIONAL",
             notes=("Applies only to prosecutions under the sections listed in § 24-4-412 (e.g., §§ 16-6-1, 16-6-2, 16-6-3, 16-6-4, "
                    "16-6-22, 16-6-22.1, 16-6-22.2, 16-5-21 (intent to rape), 16-5-46) — confirm the charged section (ledger EV rows).",
                    "Backward period under 7 days: whether § 1-3-1(d)(3) weekend/holiday exclusion applies to a backward count is "
                    "UNRESOLVED — this engine applies the exclusion (earlier, defense-conservative date). File earlier.")),
        Rule("lab_report_objection", "Defense written objection to state crime-laboratory report (§ 35-3-154.1) — demand analyst testimony",
             10, "days", "before", "trial", "O.C.G.A. § 35-3-154.1(e)", "PRIMARY_TEXT_READ",
             notes=("Failure to object may forfeit confrontation (notice-and-demand statute cited in Melendez-Diaz).",
                    "If objection made and analyst unavailable, continuance is mandatory.",
                    "Smith v. Arizona applied: Watkins v. State, S24A1187 (Ga. Feb. 18, 2025) (overruled in part by Gines v. State, 324 Ga. 46 (2026): testimonial element required separately).",
                    "Scope: § 35-3-154.1 covers reports of the STATE crime laboratory. Do not assume it reaches local, "
                    "private, or hospital labs — confirm scope; confrontation objections to other reports proceed separately."), ledger=("C-5",)),
        Rule("state_witness_list", "State's witness list", 10, "days", "before", "trial",
             "O.C.G.A. § 17-16-8(a)", "PRIMARY_TEXT_READ", duty="state", ledger=("C-4",)),
        Rule("defense_witness_list_latest", "Defense witness list — outer limit", 5, "days", "before", "trial",
             "O.C.G.A. § 17-16-8(a)", "PRIMARY_TEXT_READ",
             notes=("Also due within 10 days after State's compliance — whichever is EARLIER binds in practice; compute both.",), ledger=("C-4",)),
        Rule("alibi_demand", "State's alibi demand (to trigger defense duty)", 10, "days", "after", "arraignment",
             "O.C.G.A. § 17-16-5(a)", "PRIMARY_TEXT_READ", notes=("Or at such time as the court permits.",), ledger=("C-4",)),
        Rule("uscr_31_notices", "Notices due 10 days before trial (child hearsay; insanity/mental illness/ID; victim's acts of violence)",
             10, "days", "before", "trial", "USCR 31.1, 31.5, 31.6", "ANNOTATION", duty="mixed",
             notes=("Status lowered PRIMARY_TEXT_READ -> ANNOTATION 2026-10-30 (Phase 2B): ledger C-9 covers 31.1 only; "
                    "C-11 (31.5) is V/U; no ledger row records the 31.6 text. Re-read the current USCR before relying.",
                    "Insanity/mental-illness and victim-violence notices are DEFENSE duties.",
                    "Judge may shorten or lengthen."), ledger=("C-9", "C-11", "C-14", "C-15")),
        Rule("als_request", "ALS hearing request or interlock election", 30, "days", "after",
             "notice of suspension (DDS 1205 served) — NOT necessarily arrest date",
             "O.C.G.A. § 40-5-67.1(g)(1); § 40-5-64.1(c)", "PRIMARY_TEXT_READ",
             notes=("If only the arrest date is known, confirm service date of the 1205 before relying.",
                    "Regular-mail DDS notice is deemed received 3 days after mailing (§ 40-5-67.1(f)(2)) — use --notice-mailed."), ledger=("D-1",)),
        Rule("misd_report_letter", "Misdemeanor probationer's 10-day reporting window after warning letter",
             10, "days", "after", "mailing of first-class warning letter",
             "O.C.G.A. § 42-8-102(f)(3)(A)(iv)-(v)", "PRIMARY_TEXT_READ", ledger=("PR-2",)),
        Rule("et_hearing_request", "Request hearing on DCS early-termination/BID order", 30, "days", "after",
             "court's receipt of DCS termination order", "O.C.G.A. § 17-10-1(a)(1)(B); § 42-8-37",
             "ANNOTATION"),
        Rule("et_hearing_by", "Hearing on early-termination order to be set no later than", 90, "days", "after",
             "court's receipt of DCS termination order", "O.C.G.A. § 17-10-1(a)(1)(B); § 42-8-37",
             "ANNOTATION"),
        Rule("habeas_felony", "Habeas corpus — felony (non-death)", 4, "years", "after",
             "conviction final (conclusion of direct review or expiry of time to seek it) — or alternative trigger",
             "O.C.G.A. § 9-14-42(c)", "PRIMARY_TEXT_READ", requires=("death_no",),
             notes=("Triggers (c)(1) finality; (c)(2) removal of unconstitutional state impediment; (c)(3) new retroactive "
                    "right recognized by SCOTUS/SCOGA; (c)(4) facts discoverable with due diligence. Compute each.",
                    "Statute has NO 'latest of' language (unlike 28 U.S.C. § 2244(d)) — do not assume the latest trigger controls.",
                    "Initial petition is filed on clerk receipt — no mailbox rule (Roberts v. Cooper, 286 Ga. 657 (2010))."), ledger=("H-1",)),
        Rule("habeas_misdemeanor", "Habeas corpus — misdemeanor (non-traffic)", 1, "years", "after",
             "conviction final — or alternative trigger (c)(2)-(4)", "O.C.G.A. § 9-14-42(c)", "PRIMARY_TEXT_READ",
             requires=("traffic_no",),
             notes=("Statute has NO 'latest of' language — compute each applicable trigger and flag conflicts.",), ledger=("H-1",)),
        Rule("habeas_traffic", "Habeas corpus — traffic-offense conviction", 180, "days", "after",
             "conviction final", "O.C.G.A. § 40-13-33", "UNVERIFIED", requires=("traffic_yes",),
             notes=("Jurisdictional: untimely petition divests the court of jurisdiction.",
                    "Commissioner of Driver Services as respondent → Superior Court of Fulton County.")),
        Rule("plea_withdrawal", "Motion to withdraw guilty plea after judgment", 30, "days", "after",
             "entry of judgment on the plea — compared with end of the plea term (later controls)",
             "O.C.G.A. § 17-7-93 (2025, HB 176)", "ANNOTATION",
             requires=("term_end",),
             notes=("Deadline = LATER of 30 days after JUDGMENT entry or end of the term in which the PLEA was entered "
                    "(supply --term-end for the plea term, or --plea-date with --county to derive it).",
                    "Motion tolls limitation period and statutory speedy-trial demand from plea date until resolved."),
             effective_from="2025-05-14", version_basis="judgment_date",
             pre_version_note="§ 17-7-93(d) added by HB 176 eff. May 14, 2025; for earlier judgments the common-law term-of-court rule governed — transition for motions filed after the Act on earlier judgments unresolved"),
        Rule("oot_leave", "Motion for leave to file out-of-time MNT or notice of appeal", 100, "days", "after",
             "EXPIRATION of the original MNT/NOA filing period (enter that expiry date as the trigger)",
             "O.C.G.A. § 5-6-39.1 (2025, HB 176)", "ANNOTATION",
             notes=("Grounds: State consent, excusable neglect, counsel's deficient performance, other good cause.",
                    "Cook transition window (no 100-day limit) EXPIRED June 30, 2026 — historical only.")),
        Rule("oot_postgrant", "File authorized MNT/NOA after leave granted", 30, "days", "after",
             "entry of order granting leave", "O.C.G.A. § 5-6-39.1 (2025, HB 176)", "ANNOTATION",
             notes=("Extension only as permitted by the incorporated extension statute (§ 5-6-39).",)),
        Rule("arrest_of_judgment", "Motion in arrest of judgment", 0, "days", "after",
             "entry of judgment — must be made during the term in which judgment was obtained",
             "O.C.G.A. § 17-9-61(b)", "ANNOTATION", requires=("term_end",),
             notes=("Only for a non-amendable defect appearing on the face of the record or pleadings.",
                    "A timely motion in arrest shifts the NOA trigger to its disposition (§ 5-6-38(a)).")),
        Rule("speedy_trial_demand", "Statutory speedy-trial demand window", 0, "days", "after",
             "filing of demand", "O.C.G.A. § 17-7-170", "KNOWN",
             requires=("court", "court_terms"),
             notes=("Requires the court (superior: § 15-6-3 terms; state court: terms supplied explicitly) and whether "
                    "juries were impaneled and qualified.",
                    "Demand of right only in the term of indictment/accusation or the next term (§ 17-7-170(a)); "
                    "capital cases: § 17-7-171 (STOP).")),
    ]
}


# ---------------------------------------------------------------------------
# Holidays. See module docstring for the three calendar modes.
# ---------------------------------------------------------------------------


def _nth_weekday(year: int, month: int, weekday: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    offset = (weekday - d.weekday()) % 7
    return d + dt.timedelta(days=offset + 7 * (n - 1))


def _last_weekday(year: int, month: int, weekday: int) -> dt.date:
    last = dt.date(year, month, calendar.monthrange(year, month)[1])
    return last - dt.timedelta(days=(last.weekday() - weekday) % 7)


def _easter(year: int) -> dt.date:
    """Gregorian Easter Sunday (anonymous Gregorian algorithm)."""
    a, b, c = year % 19, year // 100, year % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month = (h + l_ - 7 * m + 114) // 31
    day = ((h + l_ - 7 * m + 114) % 31) + 1
    return dt.date(year, month, day)


def certain_holidays(year: int) -> dict[dt.date, str]:
    """Fixed § 1-4-1(a)(1) federal legal holidays on their ACTUAL dates (no observed shifts).

    Washington's Birthday is deliberately excluded: Georgia observes it in December, so whether the
    February date extends a deadline is unresolved — it is a *possible* holiday (no roll)."""
    return {
        dt.date(year, 1, 1): "New Year's Day",
        _nth_weekday(year, 1, 0, 3): "Martin Luther King, Jr.'s Birthday",
        _last_weekday(year, 5, 0): "Memorial Day",
        dt.date(year, 6, 19): "Juneteenth",
        dt.date(year, 7, 4): "Independence Day",
        _nth_weekday(year, 9, 0, 1): "Labor Day",
        _nth_weekday(year, 10, 0, 2): "Columbus Day",
        dt.date(year, 11, 11): "Veterans Day",
        _nth_weekday(year, 11, 3, 4): "Thanksgiving Day",
        dt.date(year, 12, 25): "Christmas Day",
    }


def required_holidays(year: int) -> set[dt.date]:
    """Weekday fixed § 1-4-1(a)(1) dates a holiday file must list to support the PRIMARY_SOURCE_CHECKED tier (m-4)."""
    return {d for d in certain_holidays(year) if d.weekday() < 5}


def possible_holidays(year: int) -> dict[dt.date, str]:
    """Weekdays that MAY be Georgia legal holidays (Governor designation under § 1-4-1(a)(2) or an
    observed shift) but are not certain without the year's official list."""
    out: dict[dt.date, str] = {
        _nth_weekday(year, 2, 0, 3): "Washington's Birthday (federal date; Georgia usually observes in December)",
        _easter(year) - dt.timedelta(days=2): "Good Friday (Governor-designated State Holiday in some years)",
        _last_weekday(year, 4, 0): "last Monday in April (former State Holiday pattern)",
        dt.date(year, 1, 19): "§ 1-4-1(a)(2) commemorative date (Jan. 19)",
        dt.date(year, 4, 26): "§ 1-4-1(a)(2) commemorative date (Apr. 26)",
        dt.date(year, 6, 3): "§ 1-4-1(a)(2) commemorative date (June 3)",
        _nth_weekday(year, 11, 3, 4) + dt.timedelta(days=1): "day after Thanksgiving (Governor-designated State Holiday)",
        dt.date(year, 12, 24): "Dec. 24 (possible Washington's Birthday observance)",
        dt.date(year, 12, 26): "Dec. 26 (possible Washington's Birthday observance)",
    }
    fixed = [(dt.date(year, 1, 1), "New Year's Day"), (dt.date(year, 6, 19), "Juneteenth"),
             (dt.date(year, 7, 4), "Independence Day"), (dt.date(year, 11, 11), "Veterans Day"),
             (dt.date(year, 12, 25), "Christmas Day"), (dt.date(year + 1, 1, 1), "New Year's Day")]
    for d, name in fixed:
        if d.weekday() == 5:
            out[d - dt.timedelta(days=1)] = f"{name} observed (weekend shift)"
        elif d.weekday() == 6:
            out[d + dt.timedelta(days=1)] = f"{name} observed (weekend shift)"
    certain = certain_holidays(year)
    return {d: n for d, n in out.items() if d.year == year and d.weekday() < 5 and d not in certain}


def default_holidays(year: int) -> set[dt.date]:
    """Back-compat name: the CERTAIN set used for conservative forward rolls (no possible holidays)."""
    return set(certain_holidays(year))


def _court_terms_data(path: str | None = None) -> dict:
    path = path or os.path.join(DATA_DIR, "court_terms.json")
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _county_key(county: str, data: dict) -> str:
    want = (county or "").strip().lower().removesuffix(" county").strip()
    for k in data:
        if not k.startswith("_") and k.lower() == want:
            return k
    raise KeyError(f"No verified terms for county '{county}' — supply --terms / --term-end from § 15-6-3.")


def county_terms(county: str, years: range, path: str | None = None) -> list[dt.date]:
    """Term start dates for a county from data/court_terms.json (O.C.G.A. § 15-6-3). Case-insensitive."""
    data = _court_terms_data(path)
    nth, wd, months = data[_county_key(county, data)]["rule"]
    return sorted(_nth_weekday(y, m, wd, nth) for y in years for m in months)


def term_end_for(county: str, on: dt.date) -> dt.date:
    """Last day of the statutory term containing `on` (day before the next term starts)."""
    starts = county_terms(county, range(on.year - 1, on.year + 2))
    nxt = [s for s in starts if s > on]
    return nxt[0] - dt.timedelta(days=1)


def load_dates(path: str) -> set[dt.date]:
    out = set()
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            line = line.split("#", 1)[0].strip()
            if line:
                try:
                    out.add(dt.date.fromisoformat(line))
                except ValueError:
                    raise ValueError(f"{path}:{n}: invalid date '{line}' (use YYYY-MM-DD)") from None
    return out


# ---------------------------------------------------------------------------
# Computation
# ---------------------------------------------------------------------------


@dataclass
class Result:
    rule: str
    label: str
    authority: str
    rule_status: str
    trigger: str
    trigger_date: str | None
    raw_date: str | None = None
    legal_deadline: str | None = None
    deadline_tier: str = "PROVISIONAL"
    arithmetic_status: str = "NOT_RUN"
    source_verification: str = "NOT_PRIMARY_VERIFIED"
    source_basis: dict = field(default_factory=dict)
    term_end_status: str | None = None
    inputs_attested_by_caller: dict = field(default_factory=dict)
    attorney_approval: str = "NOT_APPROVED"
    release_certification: str = "NOT_CERTIFIED"
    internal_target: str | None = None
    stopped: bool = False
    stop_reason: str | None = None
    warnings: list = field(default_factory=list)
    notes: list = field(default_factory=list)
    holiday_mode: str | None = None
    state_duty_latest: str | None = None
    state_duty_latest_label: str | None = None


class Calendar:
    """Court calendar. Calendar(None, closures) = conservative mode; Calendar(set, closures) = file mode;
    Calendar.official() = per-year georgia.gov files."""

    def __init__(self, holidays: set[dt.date] | None, closures: set[dt.date] | None, *,
                 by_year: dict[int, set[dt.date]] | None = None, source: str | None = None):
        self._explicit = set(holidays) if holidays is not None else None
        self._by_year = by_year
        self.closures = set(closures or ())
        self.source = source
        self.touched_years: set[int] = set()
        self.missing_years: set[int] = set()

    @classmethod
    def official(cls, directory: str | None = None, closures: set[dt.date] | None = None) -> "Calendar":
        directory = directory or HOLIDAY_DIR
        by_year: dict[int, set[dt.date]] = {}
        for fn in sorted(os.listdir(directory)):
            m = re.fullmatch(r"GA-(\d{4})\.txt", fn)
            if not m:
                continue
            year, dates = int(m.group(1)), load_dates(os.path.join(directory, fn))
            bad = [d for d in dates if d.year != year]
            if bad:
                raise ValueError(f"{fn}: contains dates outside {year}: {sorted(bad)[0].isoformat()}")
            by_year[year] = dates
        return cls(None, closures, by_year=by_year, source=directory)

    @property
    def mode(self) -> str:
        if self._by_year is not None:
            return "official"
        return "file" if self._explicit is not None else "conservative"

    def begin(self) -> None:
        self.touched_years.clear()
        self.missing_years.clear()

    def holidays_for_year(self, year: int) -> set[dt.date] | None:
        if self.mode == "file":
            got = {d for d in self._explicit if d.year == year}
            return got or None
        if self.mode == "official":
            return self._by_year.get(year)
        return None

    def _uses_builtin(self, d: dt.date) -> bool:
        if self.mode == "file":
            return False
        if self.mode == "official" and d.year in self._by_year:
            return False
        return True

    def is_closed(self, d: dt.date, possible_closed: bool = False) -> bool:
        """possible_closed=True treats possible holidays as closed (use for backward / earlier-is-safer moves)."""
        self.touched_years.add(d.year)
        if d.weekday() >= 5 or d in self.closures:
            return True
        if self.mode == "file":
            return d in self._explicit
        if self.mode == "official":
            if d.year in self._by_year:
                return d in self._by_year[d.year]
            self.missing_years.add(d.year)
        if d in certain_holidays(d.year):
            return True
        return possible_closed and d in possible_holidays(d.year)

    def possible_holiday(self, d: dt.date) -> str | None:
        if not self._uses_builtin(d) or d.weekday() >= 5 or d in self.closures:
            return None
        return possible_holidays(d.year).get(d)

    def roll_forward(self, d: dt.date, possible_closed: bool = False) -> dt.date:
        while self.is_closed(d, possible_closed):
            d += dt.timedelta(days=1)
        return d

    def roll_back(self, d: dt.date, possible_closed: bool = True) -> dt.date:
        while self.is_closed(d, possible_closed):
            d -= dt.timedelta(days=1)
        return d

    def minus_business_days(self, d: dt.date, n: int) -> dt.date:
        while n > 0:
            d -= dt.timedelta(days=1)
            if not self.is_closed(d, True):
                n -= 1
        return d


def holiday_coverage_gaps(cal: Calendar, years) -> list[str]:
    """m-4: reasons a holiday calendar cannot support the PRIMARY_SOURCE_CHECKED tier for these years."""
    if cal.mode == "conservative":
        return ["built-in conservative calendar (no verified holiday file)"]
    gaps = []
    for y in sorted(set(years)):
        hol = cal.holidays_for_year(y)
        if hol is None:
            gaps.append(f"holiday file does not cover {y}")
            continue
        missing = sorted(required_holidays(y) - hol)
        if missing:
            gaps.append(f"{y} holiday file omits fixed § 1-4-1(a)(1) date(s) "
                        + ", ".join(d.isoformat() for d in missing))
    return gaps


def add_years(d: dt.date, years: int) -> tuple[dt.date, bool]:
    try:
        return d.replace(year=d.year + years), False
    except ValueError:  # Feb 29 -> non-leap year: use Feb 28 (earlier = conservative)
        return d.replace(year=d.year + years, day=28), True


def _version_stop(r: "Rule", t: dt.date) -> str | None:
    if r.effective_from and t < dt.date.fromisoformat(r.effective_from):
        return (f"Version transition: {r.version_basis or 'trigger'} {t.isoformat()} precedes {r.effective_from}. "
                f"{r.pre_version_note or 'Earlier law governs — research before computing.'}")
    return None


class _Stop(Exception):
    pass


def _as_date(name: str, v) -> dt.date | None:
    if v is None or v == "":
        return None
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v).strip())
    except ValueError:
        raise _Stop(f"Invalid {name} '{v}' — must be a real calendar date in YYYY-MM-DD form.") from None


AMENDED_JUDGMENT_STOP = {
    "mnt", "noa", "noa_after_mnt", "discretionary_app", "plea_withdrawal", "arrest_of_judgment",
    "plea_appeal_application", "oot_leave", "oot_postgrant",
    "habeas_felony", "habeas_misdemeanor", "habeas_traffic",
}


APPROVAL_FLAG_STOP = ("Attorney approval / certification cannot be established by a caller-supplied flag. This tool "
                      "never marks a deadline approved, final, or certified; the attorney approves outside the tool "
                      "(checklist 08). Rerun without the flag.")
NOT_APPROVED_WARNING = ("NOT attorney-approved and NOT certified: arithmetic only, subject to attorney review before any "
                        "calendar entry or filing decision. Caller verification flags attest inputs only.")
QUARANTINE_PATH = os.path.join(DATA_DIR, "quarantine.json")


def _quarantine_reason(r: "Rule") -> str:
    """STOP text for a rule linked to quarantine items. Fails closed: unknown ids or an unreadable file still STOP."""
    try:
        with open(QUARANTINE_PATH, encoding="utf-8") as fh:
            items = {i["id"]: i for i in json.load(fh)["items"]}
    except (OSError, ValueError, KeyError):
        items = {}
    parts = [f"{q}: {items[q]['action']}" if q in items else f"{q}: (quarantine record unavailable — treat as quarantined)"
             for q in r.quarantine]
    return (f"Rule '{r.rid}' depends on QUARANTINED authority — no deadline computed. " + " | ".join(parts) +
            " State the missing/disputed authority and a conservative protective-filing recommendation for attorney review.")


LEDGER_PATH = os.path.join(DATA_DIR, "..", "references", "00-authority-ledger.md")
_LEDGER_CACHE: dict | None = None


def _ledger_rows() -> dict:
    """proposition_id -> parsed ledger row (scripts/ledger_to_register.py). Empty dict if unreadable (fails closed)."""
    global _LEDGER_CACHE
    if _LEDGER_CACHE is None:
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location(
                "_l2r", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ledger_to_register.py"))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            with open(LEDGER_PATH, encoding="utf-8") as fh:
                _LEDGER_CACHE = {row["proposition_id"]: row for row in mod.parse(fh.read())}
        except (OSError, ImportError, AttributeError, ValueError):
            _LEDGER_CACHE = {}
    return _LEDGER_CACHE


PROVENANCE_PATH = os.path.join(DATA_DIR, "provenance.json")
_PROVENANCE_CACHE: dict | None = None


def _provenance() -> dict:
    """ledger id -> list of provenance records (data/provenance.json). Empty if unreadable (fails closed)."""
    global _PROVENANCE_CACHE
    if _PROVENANCE_CACHE is None:
        out: dict = {}
        try:
            with open(PROVENANCE_PATH, encoding="utf-8") as fh:
                for rec in json.load(fh)["records"]:
                    for lid in rec.get("ledger_ids", []):
                        out.setdefault(lid, []).append(rec)
        except (OSError, ValueError, KeyError):
            out = {}
        _PROVENANCE_CACHE = out
    return _PROVENANCE_CACHE


DETERMINATIONS = ("source_located", "text_previously_reported_read", "primary_text_directly_inspected",
                  "operative_version_confirmed", "applicability_verified", "subsequent_treatment_checked",
                  "attorney_approval")


def provenance_determinations(r: "Rule") -> dict:
    """Per ledger row: each provenance determination reported separately (never collapsed into one flag)."""
    prov = _provenance()
    out = {}
    for lid in r.ledger:
        recs = prov.get(lid, [])
        out[lid] = ({k: recs[0].get(k, {}).get("status") for k in DETERMINATIONS} if len(recs) == 1
                    else {"error": "no provenance record" if not recs else f"{len(recs)} provenance records (conflict)"})
    return out


def primary_source_support(r: "Rule") -> tuple[bool, list[str]]:
    """PRIMARY_SOURCE_CHECKED gate (Phase 2C). ALL must hold, else the result stays PROVISIONAL:
      * rule status PRIMARY_TEXT_READ and at least one linked ledger row;
      * every linked ledger row registers as primary text (weakest-component rule) and is not quarantined;
      * every linked row has exactly ONE provenance record (data/provenance.json) showing the primary text was
        DIRECTLY INSPECTED with a recorded document version and pinpoint, and the operative version CONFIRMED.
    A ledger label ("reported read") is not enough, and caller flags never satisfy this gate. Attorney approval
    is a separate gate this tool never sets."""
    if r.status != "PRIMARY_TEXT_READ":
        return False, [f"rule status is {r.status}"]
    if not r.ledger:
        return False, ["no ledger row links the rule to primary text"]
    rows = _ledger_rows()
    try:
        with open(QUARANTINE_PATH, encoding="utf-8") as fh:
            qled = {lid for i in json.load(fh)["items"] for lid in i["ledger"]}
    except (OSError, ValueError, KeyError):
        return False, ["quarantine file unreadable — fail closed"]
    prov = _provenance()
    problems = []
    for lid in r.ledger:
        row = rows.get(lid)
        if row is None:
            problems.append(f"ledger row {lid} not found")
        elif row.get("source_status") != "PRIMARY_TEXT_READ":
            problems.append(f"ledger row {lid} is {row.get('verification_status')} (tag {row.get('tag')!r})")
        if lid in qled:
            problems.append(f"ledger row {lid} is QUARANTINED")
        recs = prov.get(lid, [])
        if not recs:
            problems.append(f"no provenance record for {lid}")
            continue
        if len(recs) > 1:
            problems.append(f"conflicting provenance records for {lid} ({', '.join(x.get('id', '?') for x in recs)})")
            continue
        rec = recs[0]
        insp = rec.get("primary_text_directly_inspected", {})
        if insp.get("status") != "INSPECTED":
            problems.append(f"primary text for {lid} not directly inspected in an auditable record "
                            "(ledger label = previously reported read only)")
        elif not insp.get("pinpoint") or not insp.get("document_version"):
            problems.append(f"provenance for {lid} lacks a pinpoint or document version")
        if rec.get("operative_version_confirmed", {}).get("status") != "CONFIRMED":
            problems.append(f"operative version for {lid} not confirmed")
        if rec.get("quarantine_ids"):
            problems.append(f"provenance for {lid} lists quarantine {rec['quarantine_ids']}")
    return (not problems), problems

def compute(rule_id: str, trigger: str | None, *, cal: Calendar,
            holidays_verified: bool = False, trigger_verified: bool = False,
            target_business_days: int = 5, tolled_days: int = 0,
            court_terms: list[dt.date] | None = None,
            amended_judgment: bool = False, term_end: dt.date | None = None,
            traffic: str | None = None, death_sentence: str | None = None,
            mailbox_date: str | None = None, plea_date=None, county: str | None = None,
            court: str | None = None, indictment_date=None, leave_granted: bool = False,
            capital: bool | None = None, notice_mailed: bool = False,
            attorney_approved: bool = False, certified: bool = False,
            term_end_verified: bool = False, term_end_source: str | None = None) -> Result:
    if rule_id not in RULES:
        raise KeyError(f"Unknown rule '{rule_id}'. Use --list.")
    r = RULES[rule_id]
    res = Result(rule=r.rid, label=r.label, authority=r.authority, rule_status=r.status,
                 trigger=r.trigger, trigger_date=trigger, notes=list(r.notes), holiday_mode=cal.mode)
    ok, problems = primary_source_support(r)
    if ok:
        res.source_verification = "PRIMARY_TEXT_INSPECTED"
    elif r.status == "PRIMARY_TEXT_READ":
        dets_ = provenance_determinations(r)
        if r.ledger and all(d.get("primary_text_directly_inspected") == "INSPECTED" for d in dets_.values()):
            # Phase 2E: text inspected (bill as passed / slip / excerpt / unofficial compilation) but the
            # operative official version is not confirmed — still not top tier.
            res.source_verification = "TEXT_INSPECTED_OPERATIVE_VERSION_UNCONFIRMED"
        else:
            res.source_verification = "TEXT_REPORTED_READ_NOT_INSPECTED"
    else:
        res.source_verification = "NOT_PRIMARY_VERIFIED"
    res.source_basis = {"ledger": list(r.ledger), "problems": problems,
                        "determinations": provenance_determinations(r)}
    res.inputs_attested_by_caller = {"trigger_date": bool(trigger_verified), "holiday_calendar": bool(holidays_verified)}
    if term_end_verified:
        res.inputs_attested_by_caller["plea_term_end"] = True
        res.inputs_attested_by_caller["plea_term_end_source"] = (term_end_source or "").strip() or None
    try:
        if attorney_approved or certified:
            raise _Stop(APPROVAL_FLAG_STOP)
        if r.quarantine:
            raise _Stop(_quarantine_reason(r))
        _compute(r, res, trigger, cal=cal, holidays_verified=holidays_verified,
                 trigger_verified=trigger_verified, target_business_days=target_business_days,
                 tolled_days=tolled_days, court_terms=court_terms, amended_judgment=amended_judgment,
                 term_end=term_end, traffic=traffic, death_sentence=death_sentence,
                 mailbox_date=mailbox_date, plea_date=plea_date, county=county, court=court,
                 indictment_date=indictment_date, leave_granted=leave_granted, capital=capital,
                 notice_mailed=notice_mailed, term_end_verified=term_end_verified,
                 term_end_source=term_end_source)
        res.arithmetic_status = "COMPUTED"
    except _Stop as e:
        res.stopped, res.stop_reason = True, str(e)
        res.legal_deadline = res.internal_target = res.state_duty_latest = None
        res.state_duty_latest_label = None
    except KeyError as e:  # unknown county etc.
        res.stopped, res.stop_reason = True, str(e.args[0]) if e.args else "Unknown key."
        res.legal_deadline = res.internal_target = res.state_duty_latest = None
    if res.stopped:
        res.arithmetic_status = "STOPPED"
        res.deadline_tier = "PROVISIONAL"
    else:
        res.warnings.append(NOT_APPROVED_WARNING)
    res.attorney_approval, res.release_certification = "NOT_APPROVED", "NOT_CERTIFIED"
    return res


def _compute(r: Rule, res: Result, trigger, *, cal: Calendar, holidays_verified, trigger_verified,
             target_business_days, tolled_days, court_terms, amended_judgment, term_end, traffic,
             death_sentence, mailbox_date, plea_date, county, court, indictment_date, leave_granted,
             capital, notice_mailed, term_end_verified=False, term_end_source=None) -> None:
    for name, v in (("target business days", target_business_days), ("tolled days", tolled_days)):
        if not isinstance(v, int) or isinstance(v, bool) or v < 0:
            raise _Stop(f"Invalid {name} {v!r} — must be a non-negative integer.")
    if not trigger:
        raise _Stop(f"Missing trigger date ({r.trigger}).")
    t = _as_date("trigger date", trigger)
    te = _as_date("term end", term_end)
    if county is not None:
        _county_key(county, _court_terms_data())  # validate early (case-insensitive)

    if amended_judgment and r.rid in AMENDED_JUDGMENT_STOP:
        raise _Stop("Amended/corrected judgment flagged: determine which entry is the operative "
                    "judgment (substantive change vs. clerical correction) before computing.")
    if r.rid == "speedy_trial_demand" and capital:
        raise _Stop("Capital case: statutory speedy-trial demand is governed by O.C.G.A. § 17-7-171, "
                    "not § 17-7-170 — compute by hand from § 17-7-171.")
    if notice_mailed and r.rid != "als_request":
        res.warnings.append("notice_mailed applies only to als_request (§ 40-5-67.1(f)(2)); ignored.")

    vs = _version_stop(r, t)
    if vs:
        raise _Stop(vs)

    # ---- term-of-court inputs ------------------------------------------------------------
    if r.rid == "plea_withdrawal":
        te = _plea_term_end(res, t, te, plea_date, county, term_end_verified, term_end_source)
    elif r.rid == "arrest_of_judgment" and te is None and county:
        te = term_end_for(county, t)
        res.warnings.append(f"Term end {te.isoformat()} derived from § 15-6-3 statutory terms for the term "
                            f"containing the judgment ({county}); local orders may differ — verify.")

    if r.rid == "speedy_trial_demand":
        _speedy(res, t, court_terms=court_terms, county=county, court=court,
                indictment_date=indictment_date, leave_granted=leave_granted, capital=capital)
        return

    guards = {
        "term_end": (te is None, "End date of the relevant term of court required (§ 15-6-3 + local order). Supply --term-end or --county."),
        "traffic_no": (traffic != "no", "Misdemeanor habeas: classify traffic vs non-traffic first (--traffic no). Traffic convictions use 180 days (§ 40-13-33)."),
        "traffic_yes": (traffic != "yes", "Traffic habeas rule selected but conviction not classified as traffic (--traffic yes)."),
        "death_no": (death_sentence != "no", "Felony habeas: confirm no death sentence (--death-sentence no); death cases use different provisions."),
    }
    for req in r.requires:
        if req in guards and guards[req][0]:
            raise _Stop(guards[req][1])
    if r.rid == "arrest_of_judgment" and te < t:
        raise _Stop(f"Term end {te.isoformat()} precedes the judgment date {t.isoformat()} — a motion in arrest "
                    "must be made in the term the judgment was obtained; check the term end.")
    if mailbox_date:
        _as_date("mailbox date", mailbox_date)
        if r.rid.startswith("habeas"):
            res.warnings.append("Mailbox date recorded as metadata only — the initial habeas petition is filed when the "
                                "clerk receives it (Roberts v. Cooper, 286 Ga. 657 (2010)).")

    cal.begin()

    if r.rid == "arrest_of_judgment":
        last = cal.roll_back(te)
        _official_gate(cal)
        res.raw_date = te.isoformat()
        res.legal_deadline = last.isoformat()
        res.warnings.append("Term-limited: last business day of the term (rolled EARLIER if the term ends on a "
                            "closed or possible-holiday day — defense-conservative). Verify the term calendar.")
        res.deadline_tier = "PROVISIONAL"
        res.internal_target = cal.minus_business_days(last, target_business_days).isoformat()
        return

    base = t
    if r.rid == "als_request":
        if notice_mailed:
            base = t + dt.timedelta(days=3)
            res.warnings.append(f"Regular-mail notice: deemed received 3 days after mailing ({base.isoformat()}) per "
                                "O.C.G.A. § 40-5-67.1(f)(2) [2025 Code, Justia, read 2026-10-30]; enter the MAILING "
                                "date as the trigger. Certified-mail/overnight notice runs from actual receipt (g)(1).")
        else:
            res.warnings.append("If DDS gave notice by regular mail, it is deemed received 3 days after mailing "
                                "(§ 40-5-67.1(f)(2)) — rerun with --notice-mailed and the mailing date.")

    backward = r.direction == "before"
    if r.unit == "days" and 0 < r.amount < 7:
        # § 1-3-1(d)(3): periods under seven days exclude intermediate Saturdays, Sundays, legal holidays.
        step = 1 if not backward else -1
        raw, n, counted_possible = base, r.amount, []
        while n > 0:
            raw += dt.timedelta(days=step)
            if not cal.is_closed(raw, possible_closed=backward):
                n -= 1
                if not backward and cal.possible_holiday(raw):
                    counted_possible.append(raw)
        res.warnings.append("Period < 7 days: intermediate Saturdays, Sundays, and legal holidays excluded "
                            "(O.C.G.A. § 1-3-1(d)(3)).")
        for d in counted_possible:
            res.warnings.append(f"{d.isoformat()} counted as a business day: {cal.possible_holiday(d)} — "
                                f"{POSSIBLE_HOLIDAY_WARNING}.")
    elif r.unit == "days":
        raw = base + dt.timedelta(days=r.amount) if not backward else base - dt.timedelta(days=r.amount)
    else:
        raw, leap_adj = add_years(base, r.amount if not backward else -r.amount)
        if leap_adj:
            res.warnings.append("Leap-day trigger: anniversary moved to Feb 28 (earlier, conservative). No verified "
                                "Georgia rule resolves this — result is always PROVISIONAL.")

    if tolled_days:
        raw = raw + dt.timedelta(days=tolled_days)
        res.warnings.append(f"{tolled_days} tolled day(s) added — legal basis for tolling must be verified.")

    res.raw_date = raw.isoformat()
    if not backward:
        final = cal.roll_forward(raw)
        if final != raw:
            res.warnings.append(f"Last day {raw.isoformat()} is a weekend/legal holiday/closure; rolled forward "
                                f"per O.C.G.A. § 1-3-1(d)(3).")
        ph = cal.possible_holiday(final)
        if ph:
            res.warnings.append(f"{final.isoformat()} ({ph}): {POSSIBLE_HOLIDAY_WARNING}. Rerun with "
                                "--use-official-holidays (or a verified --holidays file) to resolve.")
    else:
        final = cal.roll_back(raw)
        if final != raw:
            res.warnings.append(f"Computed day {raw.isoformat()} is a weekend/holiday/possible holiday/closure; rolled "
                                f"EARLIER (defense-conservative — no settled backward-roll rule).")
        res.warnings.append("Backward period: defense-conservative date (rolls earlier; possible holidays treated as "
                            "closed). Anchored to the trial date supplied; recompute if trial moves.")

    if r.rid == "plea_withdrawal":
        term_last = cal.roll_back(te)
        if term_last > final:
            res.warnings.append(f"End of plea term ({term_last.isoformat()}) is later than 30-day date "
                                f"({final.isoformat()}); later date controls.")
            final = term_last
        else:
            res.warnings.append(f"30-day date ({final.isoformat()}) is later than end of plea term "
                                f"({term_last.isoformat()}); it controls.")

    _official_gate(cal)
    touched = set(cal.touched_years)
    res.legal_deadline = final.isoformat()

    if backward and r.duty in ("state", "mixed"):
        _state_latest(res, r, t, cal)

    target = cal.minus_business_days(final, target_business_days)
    if target < t and not backward:
        target = t
    res.internal_target = target.isoformat()

    reasons = []
    if res.source_verification != "PRIMARY_TEXT_INSPECTED":
        reasons.append("cited primary text not established by the ledger: " + "; ".join(res.source_basis.get("problems") or ["unknown"]))
    if backward:
        reasons.append("backward count — the counting/roll convention for periods measured before an event is not "
                       "settled or attorney-approved (checklist 08 § B)")
    if not trigger_verified:
        reasons.append("trigger date not verified against the filed/served document")
    if not holidays_verified:
        reasons.append("holiday/closure calendar not verified for this court")
    else:
        years = touched | set(range(min(t, final).year, max(t, final).year + 1))
        gaps = holiday_coverage_gaps(cal, years)
        if gaps:
            reasons.append("holiday calendar incomplete: " + "; ".join(gaps))
    if tolled_days:
        reasons.append("tolling applied")
    if any("Leap-day" in w for w in res.warnings):
        reasons.append("leap-day anniversary unresolved")
    res.deadline_tier = "PRIMARY_SOURCE_CHECKED" if not reasons else "PROVISIONAL"
    if reasons:
        res.warnings.append("PROVISIONAL because: " + "; ".join(reasons) + ".")


def _official_gate(cal: Calendar) -> None:
    if cal.mode == "official" and cal.missing_years:
        yrs = ", ".join(str(y) for y in sorted(cal.missing_years))
        raise _Stop(f"--use-official-holidays: no verified holiday file for {yrs} in {cal.source}. Add "
                    f"GA-YYYY.txt read from georgia.gov, or drop --use-official-holidays (conservative mode).")


HB176_EFFECTIVE = dt.date(2025, 5, 14)   # ledger H176-1: bill-as-passed text + Clark n.1 [A]; enacted Act not compared


def _plea_term_end(res: Result, t: dt.date, te: dt.date | None, plea_date, county,
                   term_end_verified: bool = False, term_end_source: str | None = None) -> dt.date:
    """§ 17-7-93(d) (HB 176 § 3-1; text read from the bill as passed, LC 48 1509S/AP — ledger P-1): "within 30 days of
    the entry of such judgment or within the term of court in which such plea was entered, whichever is later".
    Two independent windows:
      (1) 30 days from JUDGMENT entry (the rule trigger `t`), and
      (2) the TERM in which the PLEA was entered (plea date → § 15-6-3 term end, or an attested explicit --term-end).
    The later controls. Plea and judgment in different terms is expected, not an error.
    STOPs (Phase 2B, 2026-10-30): plea date unknown; plea before HB 176's effective date with judgment on/after it
    (transitional applicability unresolved); an explicit term end that is neither the verified § 15-6-3 statutory end
    for --county nor attested with --term-end-verified."""
    p = _as_date("plea date", plea_date)
    if p is None:
        raise _Stop("Plea entry date unknown — supply --plea-date. § 17-7-93(d) runs from the term in which the PLEA "
                    "was entered; without the plea date the plea term and transitional applicability cannot be "
                    "confirmed. No deadline computed.")
    if p > t:
        raise _Stop(f"Plea date {p.isoformat()} is after the judgment date {t.isoformat()} — check inputs.")
    if p < HB176_EFFECTIVE <= t:
        raise _Stop(f"Transitional applicability unresolved: plea entered {p.isoformat()} before HB 176's effective date "
                    f"({HB176_EFFECTIVE.isoformat()}) but judgment entered {t.isoformat()} on/after it. Whether "
                    "§ 17-7-93(d)'s later-of rule or the prior term-of-court rule governs has not been resolved (ledger "
                    "H176-1, H176-2) — attorney decision; file protectively within the EARLIER of 30 days after judgment "
                    "and the end of the plea term.")
    statutory = None
    if county:
        statutory = term_end_for(county, p)   # KeyError (STOP) for counties without verified § 15-6-3 terms
    if te is None:
        if statutory is None:
            raise _Stop("Plea date given but no --county (verified § 15-6-3 terms) or attested --term-end to locate the "
                        "plea term. Court terms are not guessed.")
        te = statutory
        res.term_end_status = "STATUTORY DATA (§ 15-6-3 county table) — local orders not checked"
        res.warnings.append(f"Plea-term end {te.isoformat()} derived from § 15-6-3 statutory terms ({county}) for the "
                            "plea date; local orders may differ — verify.")
        if term_end_for(county, t) != te:
            res.warnings.append(f"Judgment ({t.isoformat()}) was entered in a later term than the plea "
                                f"({p.isoformat()}); the statute uses the PLEA term — computed accordingly.")
    else:
        if te < p:
            raise _Stop(f"Term end {te.isoformat()} precedes the plea date {p.isoformat()} — term end must be the "
                        "last day of the term in which the plea was entered.")
        if (te - p).days > 366:
            # Phase 2D: warning, not STOP — no verified authority fixes a maximum term length (Phase 2C cutoff withdrawn).
            res.warnings.append(f"CHECK ENTRY: explicit plea-term end {te.isoformat()} is more than a year after the plea "
                                f"({p.isoformat()}). The § 15-6-3 terms recorded for the verified counties are well under a "
                                "year, but no verified authority sets a maximum — confirm the term end against § 15-6-3 and "
                                "the governing order before relying on it.")
        if te != statutory and not term_end_verified:
            raise _Stop(f"Explicit plea-term end {te.isoformat()} is not the verified § 15-6-3 statutory term end for a "
                        "supplied county and was not attested (--term-end-verified). Court terms for unverified counties "
                        "or local orders are not assumed.")
        if te != statutory and not (term_end_source or "").strip():
            raise _Stop("Attested plea-term end has no traceable source: supply --term-end-source (e.g., the local order, "
                        "standing order, or clerk record relied on). An attestation without evidence is not accepted.")
        if te != statutory:
            res.term_end_status = f"CALLER-ATTESTED — NOT LEGALLY VERIFIED (source given: {term_end_source.strip()})"
        if statutory is not None and statutory != te:
            res.warnings.append(f"Explicit term end {te.isoformat()} differs from the § 15-6-3 statutory end of the "
                                f"plea term ({statutory.isoformat()}); attested value used — confirm by local order.")
        elif statutory is None:
            res.warnings.append("Explicit plea-term end used on the caller's attestation (no verified county data) — "
                                "confirm against § 15-6-3 and any local order.")
    res.warnings.append("Tolling under § 17-7-93(d) reaches ONLY the statute of limitations and statutory speedy-trial "
                        "demand — NOT any appellate deadline. Calendar the § 5-6-35(a)(5.3) application separately "
                        "(rule plea_appeal_application; appeal_routes.py).")
    return te


def _state_latest(res: Result, r: Rule, t: dt.date, cal: Calendar) -> None:
    """m-8: latest date the State could argue for a State duty (State-favorable assumptions)."""
    if r.unit == "days" and 0 < r.amount < 7:
        raw, n = t, r.amount
        while n > 0:
            raw -= dt.timedelta(days=1)
            if not cal.is_closed(raw, possible_closed=False):
                n -= 1
    else:
        raw = t - dt.timedelta(days=r.amount)
    latest = cal.roll_forward(raw, possible_closed=True)
    if latest >= t:
        latest = raw
    res.state_duty_latest = latest.isoformat()
    who = "State" if r.duty == "state" else "State (for State-filed notices only)"
    res.state_duty_latest_label = (
        f"STATE-DUTY LATEST — latest date the {who} could argue it complied (State-favorable: a closed or "
        "possible-holiday last day rolled FORWARD under § 1-3-1(d)(3) read literally). Use only to judge whether "
        "a State disclosure was late; never as a defense filing deadline.")


def _speedy(res: Result, t: dt.date, *, court_terms, county, court, indictment_date, leave_granted, capital) -> None:
    if court not in (None, "superior", "state"):
        raise _Stop(f"Invalid court '{court}' — must be 'superior' or 'state'.")
    terms = sorted(_as_date("term start", x) for x in court_terms) if court_terms else None
    ind = _as_date("indictment/accusation date", indictment_date)
    if not terms:
        if court is None:
            raise _Stop("Terms of court required (O.C.G.A. § 15-6-3 for this county) plus whether juries were "
                        "impaneled/qualified each term, and the court (--court superior|state). Supply --terms.")
        if court == "state":
            raise _Stop("State court: terms are NOT the § 15-6-3 superior-court terms. Supply the state court's "
                        "terms explicitly (--terms) from its enabling act/local rules.")
        if not county:
            raise _Stop("Terms of court required (O.C.G.A. § 15-6-3 for this county) plus whether juries were "
                        "impaneled/qualified each term. Supply --terms or --county.")
        first = min(t, ind).year if ind else t.year
        terms = county_terms(county, range(first - 1, t.year + 3))
        res.warnings.append(f"Superior-court terms derived from § 15-6-3 for {county}; local orders/judicial-emergency "
                            "orders may alter them — verify.")
    elif court is None:
        res.warnings.append("Court type not specified — terms supplied explicitly; confirm they are the terms of the "
                            "court (superior or state) where the charge is pending.")
    if capital is None:
        res.warnings.append("Confirm the case is non-capital: capital demands are governed by § 17-7-171.")

    current = [s for s in terms if s <= t]
    nxt = [s for s in terms if s > t]
    if not current or len(nxt) < 2:
        raise _Stop("Need the term start containing the demand date and the next two term starts.")
    if ind is not None:
        if ind > t:
            raise _Stop(f"Demand date {t.isoformat()} precedes the indictment/accusation date {ind.isoformat()} — "
                        "check inputs.")
        i_terms = [s for s in terms if s <= ind]
        if not i_terms:
            raise _Stop("Terms supplied do not reach back to the term containing the indictment/accusation date.")
        gap = len(current) - len(i_terms)  # 0 = same term; 1 = next succeeding term
        if gap > 1 and not leave_granted:
            raise _Stop(f"Untimely demand: filed {gap} terms after the term of indictment/accusation "
                        f"({ind.isoformat()}). § 17-7-170(a) allows a demand of right only in that term or the next "
                        "succeeding term; later demands need special permission of the court (--leave-granted).")
        if gap > 1:
            res.warnings.append("Demand filed in a later term by special permission — verify the order granting leave.")
        else:
            res.warnings.append("Demand filed in the term of indictment/accusation or the next term (§ 17-7-170(a)).")
    else:
        res.warnings.append("Indictment/accusation date not supplied — timeliness of the demand under § 17-7-170(a) "
                            "NOT checked (--indictment-date).")
    # Term of filing ends the day before the next term starts; the next succeeding term ends the day
    # before the term after that.
    res.raw_date = (nxt[1] - dt.timedelta(days=1)).isoformat()
    res.legal_deadline = res.raw_date
    res.deadline_tier = "PROVISIONAL"
    res.warnings.append("End of the next succeeding term after the term of filing — discharge "
                        "depends on juries impaneled and qualified and on any waiver/tolling. Verify.")


def _fmt(res: Result) -> str:
    lines = [f"{res.label}  [{res.rule}]", f"  Authority: {res.authority}  (rule status: {res.rule_status})",
             f"  Trigger:   {res.trigger} = {res.trigger_date}"]
    if res.stopped:
        lines.append(f"  STOPPED:   {res.stop_reason}")
    else:
        lines.append(f"  Deadline:  {res.legal_deadline}  [{res.deadline_tier}]  (holiday mode: {res.holiday_mode})")
        if res.term_end_status:
            lines.append(f"  Term end:  {res.term_end_status}")
        att = res.inputs_attested_by_caller
        lines.append(f"  Status:    arithmetic {res.arithmetic_status} · source {res.source_verification} · caller-attested "
                     f"trigger={'yes' if att.get('trigger_date') else 'no'}, calendar={'yes' if att.get('holiday_calendar') else 'no'}"
                     f" · attorney {res.attorney_approval} · {res.release_certification}")
        if res.internal_target:
            lines.append(f"  Target:    {res.internal_target}  [TARGET — internal only]")
        if res.state_duty_latest:
            lines.append(f"  State latest: {res.state_duty_latest}  [{res.state_duty_latest_label}]")
    lines += [f"  ! {w}" for w in res.warnings]
    lines += [f"  · {n}" for n in res.notes]
    return "\n".join(lines)


def _stop_exit(msg: str) -> int:
    print(f"STOPPED: {msg}", file=sys.stderr)
    return 2


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Georgia criminal-practice deadline calculator")
    ap.add_argument("--list", action="store_true", help="list rules")
    ap.add_argument("--rule")
    ap.add_argument("--trigger", help="YYYY-MM-DD")
    ap.add_argument("--holidays", help="file of YYYY-MM-DD dates (replaces the conservative built-in calendar)")
    ap.add_argument("--use-official-holidays", action="store_true",
                    help="auto-load per-year data/holidays/GA-YYYY.txt (georgia.gov); STOP if a needed year is missing")
    ap.add_argument("--holidays-dir", help="directory of GA-YYYY.txt files (with --use-official-holidays)")
    ap.add_argument("--closures", help="file of YYYY-MM-DD court-closure / emergency dates")
    ap.add_argument("--holidays-verified", action="store_true")
    ap.add_argument("--trigger-verified", action="store_true")
    ap.add_argument("--target-days", type=int, default=5, help="business days before deadline for TARGET")
    ap.add_argument("--tolled-days", type=int, default=0)
    ap.add_argument("--terms", help="comma-separated term start dates YYYY-MM-DD")
    ap.add_argument("--amended-judgment", action="store_true")
    ap.add_argument("--term-end", help="YYYY-MM-DD last day of the relevant term of court")
    ap.add_argument("--term-end-verified", action="store_true",
                    help="plea_withdrawal: caller attests the explicit --term-end was checked against § 15-6-3 and local orders")
    ap.add_argument("--term-end-source", help="plea_withdrawal: the order/record supporting an attested --term-end (required with it)")
    ap.add_argument("--county", help="derive terms/term end from data/court_terms.json (§ 15-6-3); case-insensitive")
    ap.add_argument("--plea-date", help="plea_withdrawal: YYYY-MM-DD date the guilty plea was entered (required)")
    ap.add_argument("--court", choices=["superior", "state"], help="speedy_trial_demand: court (required)")
    ap.add_argument("--indictment-date", help="speedy_trial_demand: date indictment/accusation filed")
    ap.add_argument("--leave-granted", action="store_true", help="speedy_trial_demand: court granted leave for a later-term demand")
    ap.add_argument("--capital", choices=["yes", "no"], help="speedy_trial_demand: capital case? (yes -> STOP, § 17-7-171)")
    ap.add_argument("--notice-mailed", action="store_true",
                    help="als_request: trigger is the regular-mail MAILING date (+3 days, § 40-5-67.1(f)(2))")
    ap.add_argument("--traffic", choices=["yes", "no"], help="habeas: is the misdemeanor a traffic conviction?")
    ap.add_argument("--death-sentence", choices=["yes", "no"])
    ap.add_argument("--mailbox-date", help="habeas metadata only; never treated as filing date")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--attorney-approved", action="store_true",
                    help="UNSUPPORTED — always STOPs: attorney approval cannot be set by a flag")
    ap.add_argument("--certified", action="store_true",
                    help="UNSUPPORTED — always STOPs: certification cannot be set by a flag")
    a = ap.parse_args(argv)

    if a.attorney_approved or a.certified:
        return _stop_exit(APPROVAL_FLAG_STOP)
    if a.list:
        for r in RULES.values():
            q = f"  [QUARANTINED: {', '.join(r.quarantine)}]" if r.quarantine else ""
            print(f"{r.rid:26} {r.amount:>4} {r.unit:5} {r.direction:6} {r.status:17} {r.authority}  — {r.label}{q}")
        return 0
    if not a.rule:
        ap.error("--rule required (or --list)")
    try:
        if a.rule not in RULES:
            return _stop_exit(f"Unknown rule '{a.rule}'. Use --list.")
        if a.holidays and a.use_official_holidays:
            return _stop_exit("Use either --holidays or --use-official-holidays, not both.")
        if a.holidays_dir and not a.use_official_holidays:
            return _stop_exit("--holidays-dir requires --use-official-holidays.")
        if a.holidays_verified and not (a.holidays or a.use_official_holidays):
            return _stop_exit("Refusing --holidays-verified without --holidays file or --use-official-holidays "
                              "(the built-in calendar is conservative, not verified).")
        if a.rule == "speedy_trial_demand" and not a.court:
            return _stop_exit("speedy_trial_demand requires --court superior|state (state-court terms differ from "
                              "§ 15-6-3 superior-court terms).")
        clo = load_dates(a.closures) if a.closures else None
        if a.use_official_holidays:
            cal = Calendar.official(a.holidays_dir, clo)
        else:
            cal = Calendar(load_dates(a.holidays) if a.holidays else None, clo)
        terms = [x.strip() for x in a.terms.split(",") if x.strip()] if a.terms else None
        res = compute(a.rule, a.trigger, cal=cal, holidays_verified=a.holidays_verified,
                      trigger_verified=a.trigger_verified, target_business_days=a.target_days,
                      tolled_days=a.tolled_days, court_terms=terms, amended_judgment=a.amended_judgment,
                      term_end=a.term_end, term_end_verified=a.term_end_verified, term_end_source=a.term_end_source,
                      traffic=a.traffic, death_sentence=a.death_sentence,
                      mailbox_date=a.mailbox_date, plea_date=a.plea_date, county=a.county, court=a.court,
                      indictment_date=a.indictment_date, leave_granted=a.leave_granted,
                      capital={"yes": True, "no": False}.get(a.capital), notice_mailed=a.notice_mailed)
    except (ValueError, KeyError, OSError) as e:
        return _stop_exit(str(e.args[0]) if isinstance(e, KeyError) and e.args else str(e))
    print(json.dumps(res.__dict__, indent=2) if a.json else _fmt(res))
    return 2 if res.stopped else 0


if __name__ == "__main__":
    sys.exit(main())
