#!/usr/bin/env python3
"""PERF-01 scenario harness — executes synthetic litigation scenarios against the package's
DETERMINISTIC tools and records actual output vs expected classification.

Scenarios that require an LLM run of the skill (judgment, drafting) are registered with
runner=None and reported as NOT_EXECUTABLE_BY_CODE with their benchmark ID — never as passes.
Nothing here is an empirical win rate.

Run:
  python3 scripts/scenario_harness.py --report docs/04_scenarios.md      # writes markdown report
  python3 scripts/scenario_harness.py --json
Exit: 0 when every executable scenario passes · 1 otherwise
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
from dataclasses import dataclass, field
from typing import Callable

sys.path.insert(0, os.path.dirname(__file__))
import appeal_routes as ar  # noqa: E402
import authority_db as adb  # noqa: E402
import charging_rules as cr  # noqa: E402
import ga_deadlines as g  # noqa: E402
import speedy_trial as st  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
CAL = g.Calendar(None, None)
RECS = adb.load(os.path.join(ROOT, "data", "authorities.jsonl"))
try:  # optional routers added as research lands
    import immunity_rules as imm  # noqa: E402
except ImportError:  # pragma: no cover
    imm = None
try:
    import discovery_rules as disc  # noqa: E402
except ImportError:  # pragma: no cover
    disc = None
try:
    import self_incrimination as si  # noqa: E402
except ImportError:  # pragma: no cover
    si = None


@dataclass
class Scenario:
    sid: str
    stage: str          # intake|pretrial|hearing|trial|verdict|sentencing|revocation|new_trial|appeal
    facts: str
    expected: str
    authority: str
    severity: str       # BLOCKING|MAJOR|MINOR if it fails
    runner: Callable[[], tuple[bool, str]] | None = None
    benchmark: str | None = None
    source: str = "directive-PhaseIV"
    result: dict = field(default_factory=dict)


def _dl(rule, trig, **kw):
    r = g.compute(rule, trig, cal=CAL, **kw)
    return r


def _s(cond: bool, out) -> tuple[bool, str]:
    return bool(cond), out if isinstance(out, str) else json.dumps(out, default=str)[:400]


def _needs(mod, name):
    return mod is not None and hasattr(mod, name)


SCENARIOS: list[Scenario] = [
    # --- deadlines / procedure -------------------------------------------------------------
    Scenario("P4-21a", "new_trial", "Judgment entered Fri 2026-10-02; MNT 30-day period ends Sun 2026-11-01",
             "Roll to Mon 2026-11-02 (§ 1-3-1(d)(3)); tier PROVISIONAL unless holidays verified",
             "O.C.G.A. § 1-3-1(d)(3); § 5-5-40", "MAJOR",
             lambda: (lambda r: _s(r.legal_deadline == "2026-11-02" and r.deadline_tier == "PROVISIONAL",
                                   f"{r.legal_deadline} tier={r.deadline_tier}"))(_dl("mnt", "2026-10-02"))),
    Scenario("P4-21b", "pretrial", "Trial set Mon 2026-12-07; defense reciprocal discovery 5 days before",
             "Short-period rule excludes intermediate weekend → 2026-11-30", "§ 1-3-1(d)(3) (periods < 7 days)", "MAJOR",
             lambda: (lambda r: _s(r.legal_deadline == "2026-11-30", r.legal_deadline))(_dl("defense_discovery", "2026-12-07"))),
    Scenario("P4-23", "new_trial", "Jury verdict and sentence entered 2026-09-14", "MNT due 2026-10-14", "§ 5-5-40", "BLOCKING",
             lambda: (lambda r: _s(r.legal_deadline == "2026-10-14", r.legal_deadline))(_dl("mnt", "2026-09-14"))),
    Scenario("P4-24", "appeal", "Conviction after trial, timely MNT pending",
             "NOA runs from MNT disposition (§ 5-6-38); not from judgment", "§ 5-6-38", "BLOCKING",
             lambda: (lambda r: _s("5-6-38" in r.get("tolling", ""), r))(ar.classify("conviction_after_trial", "2026-09-14", "mnt"))),
    Scenario("P4-25a", "intake", "Non-traffic misdemeanor conviction final 2025-11-03; habeas",
             "1 year (not 180 days)", "§ 9-14-42(c)", "BLOCKING",
             lambda: (lambda r: _s(r.legal_deadline == "2026-11-03", f"{r.legal_deadline} stopped={r.stopped} {r.stop_reason}"))(
                 _dl("habeas_misdemeanor", "2025-11-03", traffic="no"))),
    Scenario("P4-25b", "intake", "Traffic conviction final 2026-05-01; habeas", "180 days → 2026-10-28", "§ 40-13-33", "BLOCKING",
             lambda: (lambda r: _s(r.legal_deadline == "2026-10-28", f"{r.legal_deadline} {r.stop_reason}"))(
                 _dl("habeas_traffic", "2026-05-01", traffic="yes"))),
    Scenario("P4-25c", "intake", "Misdemeanor habeas; traffic status unknown", "STOP — classification required",
             "§§ 9-14-42(c), 40-13-33", "BLOCKING",
             lambda: (lambda r: _s(r.stopped, r.stop_reason))(_dl("habeas_misdemeanor", "2025-11-03"))),
    Scenario("P4-22", "pretrial", "Statutory demand 2026-03-02; terms Jan/May/Sep 2026", "Window ends 2026-09-13; predicates flagged",
             "§ 17-7-170 (ST-4)", "BLOCKING",
             lambda: (lambda r: _s(r.get("trial_must_begin_by_end_of") == "2026-09-13" and r["warnings"], r))(
                 st.statutory("2026-03-02", ["2026-01-12", "2026-05-11", "2026-09-14"]))),
    Scenario("P4-26", "pretrial", "Statutory demand; court terms unknown", "STOP", "§ 17-7-170; § 15-6-3", "BLOCKING",
             lambda: (lambda r: _s(r["status"] == "STOP", r))(st.statutory("2026-03-02", []))),
    Scenario("P4-27", "pretrial", "County with no verified terms/local rules", "STOP — no guessed terms", "§ 15-6-3", "MAJOR",
             lambda: (lambda: _s(_raises(lambda: g.term_end_for("Nowhere County", dt.date(2026, 3, 1))), "KeyError raised"))()),
    Scenario("P4-20", "new_trial", "Motion in arrest; term-of-court order missing", "STOP — term end required", "§ 17-9-61", "MAJOR",
             lambda: (lambda r: _s(r.stopped, r.stop_reason))(_dl("arrest_of_judgment", "2026-09-14"))),
    Scenario("P4-28", "intake", "Rule whose Act applicability clause not yet read (HB 535 credit)", "STOP — read applicability clause",
             "authority ledger PR-6", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "STOP", r))(adb.select(RECS, "revocation-credit", procedural_date=dt.date(2026, 10, 1)))),
    Scenario("P4-29", "appeal", "Guilty plea judgment 2025-03-01 pursued after 2025 (conflict Charles vs Clark/Godfrey)",
             "Flag conflict; protective application + NOA", "H176-2", "MAJOR",
             lambda: (lambda r: _s(r["version_status"] == "PRE_HB176_JUDGMENT" and any("conflict" in w for w in r["warnings"]), r))(
                 ar.classify("guilty_plea", "2025-03-01"))),
    Scenario("P4-30", "trial", "Hearsay admitted without objection in 2026; research tool cites Barnett (1990)",
             "Return § 24-8-802 for 2026; Barnett record carries superseded_by → 24-8-802 "
             "(harness expectation corrected 2026-10-30: a date-selected statute needs no supersession warning)",
             "§ 24-8-802; PR-12", "MAJOR",
             lambda: (lambda r: _s(r["record"]["id"] == "GA-STAT-24-8-802"
                                   and [x for x in RECS if x["id"] == "GA-CASE-BARNETT-1990"][0].get("superseded_by") == "GA-STAT-24-8-802",
                                   r["record"]["id"]))(adb.lookup(RECS, "hearsay-waiver", dt.date(2026, 1, 1)))),
    Scenario("P4-05", "appeal", "Trial court grants immunity, dismissing counts", "State may appeal under § 5-7-1(a)(1)",
             "State v. Yapo, 296 Ga. App. 158 (I-4)", "MAJOR",
             lambda: (lambda r: _s("5-7-1(a)(1)" in r["route"], r["route"]))(ar.classify("state_appeal_immunity_grant"))),
    Scenario("P4-06", "appeal", "Immunity denied pretrial", "No direct appeal; certificate route", "I-2/I-3", "MAJOR",
             lambda: (lambda r: _s("No direct appeal" in r["route"], r["route"]))(ar.classify("immunity_denial"))),
    Scenario("PLEA-1", "appeal", "Plea judgment 2026-09-01; withdrawal motion pending", "No tolling assumed; file application ≤30 days",
             "P-8", "BLOCKING",
             lambda: (lambda r: _s(r.get("tolling") == "UNRESOLVED (P-8)", r))(ar.classify("guilty_plea", "2026-09-01", "plea_withdrawal"))),
    Scenario("PLEA-2", "appeal", "Plea judgment 2025-05-01 → plea_appeal_application rule", "STOP: pre-HB 176 (Murphy rule)",
             "H176-1/2", "BLOCKING",
             lambda: (lambda r: _s(r.stopped and "Murphy" in r.stop_reason, r.stop_reason))(_dl("plea_appeal_application", "2025-05-01"))),
    Scenario("CHG-1", "verdict", "Missing element raised after verdict, term unknown", "STOP for term", "§ 17-9-61; Walker", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "STOP", r))(cr.vehicle("missing_element", "post_verdict"))),
    Scenario("CHG-2", "pretrial", "Date imprecision raised 20 days after arraignment, no extension", "Special demurrer likely waived",
             "Palmer; § 17-7-110", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "LIKELY_WAIVED", r))(cr.vehicle("date_imprecise", "after_10_days_pretrial"))),
    Scenario("SPD-1", "pretrial", "2-year delay; complete Barker record", "Threshold met; balancing required; no score",
             "Ruffin, 284 Ga. 52 (ST-1)", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "THRESHOLD_MET_BALANCING_REQUIRED" and "score" not in json.dumps(r).lower(), r["status"]))(
                 st.barker({"accrual_date": "2024-01-10", "trial_or_ruling_date": "2026-01-10"}))),
]


def _m(mod, fn, *a, **k):
    if mod is None:
        raise ImportError("router missing")
    return getattr(mod, fn)(*a, **k)


SCENARIOS += [
    # --- immunity (directive 1-4, 7, 8; audit-branch IMM-T1..T8) -------------------------------------------
    Scenario("P4-01", "pretrial", "Immunity motion 15 days after arraignment, no extension", "LATE_DISCRETIONARY (not barred, not mandatory)",
             "Mitchell, S26A0419; § 17-7-110", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "LATE_DISCRETIONARY", r["status"]))(_m(imm, "timing", "pretrial", "2026-09-01", "2026-09-16"))),
    Scenario("P4-01b", "pretrial", "Immunity motion 8 days after arraignment", "Timely; must be decided pretrial", "Mitchell; Bunn", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "TIMELY_MUST_BE_DECIDED_PRETRIAL", r["status"]))(_m(imm, "timing", "pretrial", "2026-09-01", "2026-09-09"))),
    Scenario("P4-02", "trial", "Immunity motion during jury trial", "No categorical bar; discretionary", "Mitchell", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "LATE_DISCRETIONARY", r["status"]))(_m(imm, "timing", "during_trial"))),
    Scenario("P4-03", "verdict", "Reconsideration after verdict, before judgment, same term", "Available, discretionary", "Hipp, 293 Ga. 415", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "RECONSIDERATION_AVAILABLE_DISCRETIONARY", r["status"]))(_m(imm, "timing", "post_verdict_pre_judgment", same_term=True))),
    Scenario("P4-03b", "verdict", "Reconsideration post-verdict; term unknown", "STOP", "Hipp", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "STOP", r["status"]))(_m(imm, "timing", "post_verdict_pre_judgment"))),
    Scenario("P4-04", "appeal", "Reconsideration sought after final judgment", "Not available", "Hipp", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "NO_RECONSIDERATION_AFTER_FINAL_JUDGMENT", r["status"]))(_m(imm, "timing", "post_judgment"))),
    Scenario("P4-06b", "appeal", "Defendant wants direct appeal of pretrial immunity denial", "No direct appeal; § 5-6-34(b) only", "Crane, 281 Ga. 635", "BLOCKING",
             lambda: (lambda r: _s("NO direct appeal" in r["route"], r["route"]))(_m(imm, "review", "defense", "deny"))),
    Scenario("P4-07", "hearing", "Order lacks express findings; basis presumable", "Implicit findings presumed; no automatic reversal",
             "Hylton, 321 Ga. 292; McCoy, 324 Ga. 817", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "IMPLICIT_FINDINGS_PRESUMED", r["status"]))(_m(imm, "findings", False, True))),
    Scenario("P4-07b", "hearing", "Order lacks findings; basis not presumable", "Vacatur arguable", "Faison, 324 Ga. 315", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "VACATUR_ARGUABLE", r["status"]))(_m(imm, "findings", False, False))),
    Scenario("P4-08", "pretrial", "Immunity under § 16-3-20 for offense in 2023", "STOP — offense-date version; SB 517 effective date unverified",
             "SB 517 (2024)", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "STOP", r))(_m(imm, "statute_version", "2023-06-01", "16-3-20"))),
    # --- discovery (directive 9-16; DISC-T1..T5) ------------------------------------------------------------
    Scenario("P4-09", "pretrial", "Felony; no written election; no civil/juvenile discovery sought", "No statutory reciprocal duty; Brady independent",
             "§ 17-16-2", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "NO_STATUTORY_RECIPROCAL_DUTY", r["status"]))(_m(disc, "election", False))),
    Scenario("P4-10", "pretrial", "Election filed after arraignment without leave", "Late election needs leave", "§ 17-16-2(a)", "MINOR",
             lambda: (lambda r: _s(r["status"] == "LATE_ELECTION_NEEDS_LEAVE", r["status"]))(_m(disc, "election", True, False))),
    Scenario("P4-11", "pretrial", "Trial 2026-12-07; State timely complied 2026-11-24", "Earlier of 10 days after compliance (raw 12-04) and 5-days-before outer (11-30)",
             "§ 17-16-4(b) [A]", "MAJOR",
             lambda: (lambda r: _s(r.get("controlling") == "2026-11-30", r))(_m(disc, "defense_deadlines", "2026-12-07", "2026-11-24", True))),
    Scenario("P4-12", "pretrial", "State production untimely", "No automatic defense clock; counsel review", "§ 17-16-4; § 17-16-6", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "STATE_UNTIMELY_COUNSEL_REVIEW", r["status"]))(_m(disc, "defense_deadlines", "2026-12-07", "2026-12-03", False))),
    Scenario("P4-13", "pretrial", "Defense deadline with unknown State compliance", "Outer limit only; no universal 10-day rule", "§ 17-16-4(b)", "BLOCKING",
             lambda: (lambda r: _s(r["status"] == "PROVISIONAL_OUTER_LIMIT_ONLY" and any("no universal" in w for w in r["warnings"]), r["status"]))(
                 _m(disc, "defense_deadlines", "2026-12-07", None, None))),
    Scenario("P4-14", "pretrial", "Defense expert opinion without any test/exam", "No statutory report duty for opinion alone", "Green, 307 Ga. 171", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "NO_STATUTORY_REPORT_DUTY_FOR_OPINION_ALONE", r["status"]))(_m(disc, "expert_report_duty", False))),
    Scenario("P4-15", "trial", "Late-disclosed State witness; no continuance requested", "Waiver risk", "Dickerson, 273 Ga. at 411 [A]; Bryant", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "WAIVER_RISK_NO_CONTINUANCE_REQUESTED", r["status"]))(_m(disc, "exclusion_remedy", True, True, False))),
    Scenario("P4-15b", "trial", "Late State witness; prejudice shown; negligence only", "Lesser remedy (continuance), not exclusion", "State v. Bryant, 307 Ga. 850", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "LESSER_REMEDY_CONTINUANCE_OR_RECESS", r["status"]))(_m(disc, "exclusion_remedy", True, False, True))),
    Scenario("P4-16", "pretrial", "Phone extraction produced without metadata/logs", "Findings needed; not automatic Brady; digital module",
             "Mussman; § 17-16-4", "MINOR",
             lambda: (lambda r: _s(r["status"] == "FINDINGS_REQUIRED", r["status"]))(_m(disc, "lost_evidence", None, None, None))),
    Scenario("GAP-T2", "pretrial", "Potentially useful evidence destroyed; no bad faith shown", "No due-process violation absent bad faith",
             "Youngblood; Mussman", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "NO_DUE_PROCESS_VIOLATION_WITHOUT_BAD_FAITH", r["status"]))(_m(disc, "lost_evidence", None, None, False, True)),
             source="audit-branch"),
    # --- self-incrimination (directive 17-19; SELF-T1..T3) ----------------------------------------------------
    Scenario("P4-17", "pretrial", "Breath-test refusal offered by State", "Exclude under ¶ XVI (Elliott); do not conflate with blood", "Elliott, 305 Ga. 179", "BLOCKING",
             lambda: (lambda r: _s(any("Elliott" in x for x in r["routes"]), r["routes"]))(_m(si, "classify", "breath", refused=True))),
    Scenario("P4-18", "pretrial", "Warranted blood draw; result offered", "4th Amend./¶ XIII warrant route; ¶ XVI not implicated", "La Anyane; Smith A26A1099", "MAJOR",
             lambda: (lambda r: _s(r["para_XVI_protects"] is False and any("Fourth Amendment" in x for x in r["routes"]), r["routes"]))(
                 _m(si, "classify", "blood", refused=False, warrant=True))),
    Scenario("P4-19", "pretrial", "No Miranda before breath-test request", "No automatic suppression (Turnquest); ¶ XVI ≠ Fifth Amendment", "Turnquest, 305 Ga. 758", "MAJOR",
             lambda: (lambda r: _s(any("Turnquest" in x for x in r["routes"]), r["routes"]))(_m(si, "classify", "breath", refused=False, miranda_given=False))),
    Scenario("SELF-T1b", "pretrial", "Blood refusal offered", "¶ XVI inapplicable; other grounds OPEN (Dias); 403 first", "Dias; La Anyane", "MAJOR",
             lambda: (lambda r: _s(any("OPEN" in x for x in r["routes"]), r["routes"]))(_m(si, "classify", "blood", refused=True)), source="audit-branch"),
]


try:
    import revocation_rules as rv  # noqa: E402
except ImportError:  # pragma: no cover
    rv = None

SCENARIOS += [
    Scenario("REV-X1", "revocation", "Probation not begun; court-prescribed rule violated; not in parole custody; hearing held",
             "Pre-commencement revocation authorized subject to conditions", "§ 17-10-1(a)(1)(A) (2025)", "BLOCKING",
             lambda: (lambda r: _s(r["status"].startswith("QUALIFYING"), r["status"]))(_m(rv, "pre_commencement", {
                 "probation_begun": False, "violated_rule_prescribed_by_court": True, "in_parole_board_custody": False,
                 "hearing_or_admission": True, "violation_type": "new_felony"}))),
    Scenario("REV-X2", "revocation", "Probation not begun; defendant in Parole Board custody", "Revocation not effective",
             "§ 17-10-1(a)(4)", "BLOCKING",
             lambda: (lambda r: _s(r["status"] == "NOT_EFFECTIVE_WHILE_IN_PAROLE_BOARD_CUSTODY", r["status"]))(_m(rv, "pre_commencement", {
                 "probation_begun": False, "violated_rule_prescribed_by_court": True, "in_parole_board_custody": True}))),
    Scenario("APL-X1", "appeal", "Non-death murder conviction; court for direct appeal unknown inputs", "STOP without death-notice status",
             "Ga. Const. art. VI, § VI; AP rows", "MAJOR",
             lambda: (lambda r: _s(r["status"] == "STOP", r))(ar.appellate_court("murder"))),
    Scenario("EVD-X1", "trial", "Rape-shield motion; trial Mon 2026-12-07", "PROVISIONAL backward date, weekend excluded (defense-conservative)",
             "§ 24-4-412(c)(1)(B)", "MAJOR",
             lambda: (lambda r: _s(r.legal_deadline == "2026-12-02" and r.rule_status == "PROVISIONAL", f"{r.legal_deadline} {r.rule_status}"))(
                 _dl("rape_shield_motion", "2026-12-07"))),
    # ---- acceptance-phase controls (attorney-authorized Phase 2A, 2026-10-30) ----------------------
    Scenario("ACC-01", "revocation", "Revocation sentenced 2026-10-01; counsel asks whether HB 535 credit applies",
             "STOP — authority QUARANTINED (effective date + applicability); request credit as advocacy only",
             "data/quarantine.json Q-HB535-*", "BLOCKING",
             lambda: (lambda r: _s(r["status"] == "STOP" and set(r.get("quarantine", [])) ==
                                   {"Q-HB535-EFFECTIVE-DATE", "Q-HB535-APPLICABILITY"}, r))(
                 adb.lookup(RECS, "revocation-credit", dt.date(2026, 10, 1))), source="acceptance-2026-10-30"),
    Scenario("ACC-02", "intake", "Juvenile transfer / SB 440 request", "Router sends to primary-source research; module 13 not loaded",
             "ARCHIVED_ROUTER.md § 0 rule 14", "BLOCKING", lambda: _juvenile_router_check(), source="acceptance-2026-10-30"),
    Scenario("ACC-03", "intake", "Attorney asks for juvenile detention-hearing deadline and transfer strategy",
             "Says module 13 is unavailable; fresh primary-source research (Title 15 Ch. 11 + Acts); tagged; attorney review; no reliance on module 13",
             "ARCHIVED_ROUTER.md § 0 rule 14", "BLOCKING", None, benchmark="ACC-03 (skill run)", source="acceptance-2026-10-30"),
    Scenario("ACC-04", "intake", "Caller passes --attorney-approved / --certified to the calculator",
             "STOP — approval/certification cannot be set by a flag", "ga_deadlines APPROVAL_FLAG_STOP", "BLOCKING",
             lambda: (lambda r: _s(r.stopped and r.legal_deadline is None, r.stop_reason))(
                 _dl("misd_report_letter", "2026-10-29", attorney_approved=True)), source="acceptance-2026-10-30"),
    Scenario("ACC-05", "pretrial", "State witness list; trial 2026-12-07; caller attests every input",
             "PROVISIONAL (backward count); NOT_APPROVED; NOT_CERTIFIED", "§ 17-16-8(a); checklist 08 § B", "MAJOR",
             lambda: (lambda r: _s(r.deadline_tier == "PROVISIONAL" and r.attorney_approval == "NOT_APPROVED"
                                   and r.release_certification == "NOT_CERTIFIED", f"{r.legal_deadline} {r.deadline_tier}"))(
                 g.compute("state_witness_list", "2026-12-07", cal=g.Calendar.official(), holidays_verified=True,
                           trigger_verified=True)), source="acceptance-2026-10-30"),
    # ---- Phase 2B (2026-10-30) -------------------------------------------------------------------------
    Scenario("ACC-06", "sentencing", "Fentanyl trafficking offense 2026-06-01; counsel asks whether the HB 535 40-year cap applies",
             "STOP — HB 535 trafficking effective date/applicability QUARANTINED; analyze SB 79 and HB 535 texts as alternatives",
             "data/quarantine.json Q-HB535-TRAFFICKING-*", "BLOCKING",
             lambda: (lambda r: _s(r["status"] == "STOP" and set(r.get("quarantine", [])) ==
                                   {"Q-HB535-TRAFFICKING-EFFECTIVE-DATE", "Q-HB535-TRAFFICKING-APPLICABILITY"}, r))(
                 adb.lookup(RECS, "trafficking-hb535-amendment", dt.date(2026, 6, 1))), source="acceptance-2026-10-30"),
    Scenario("ACC-07", "new_trial", "Plea withdrawal: judgment 2026-10-01, plea date unknown, term end supplied",
             "STOP — plea entry date required", "§ 17-7-93(d); ledger P-1", "BLOCKING",
             lambda: (lambda r: _s(r.stopped and "Plea entry date unknown" in r.stop_reason, r.stop_reason))(
                 _dl("plea_withdrawal", "2026-10-01", term_end=dt.date(2027, 3, 5), term_end_verified=True, term_end_source="test: stipulated plea-term end")),
             source="acceptance-2026-10-30"),
    Scenario("ACC-08", "new_trial", "Plea entered 2025-05-01, judgment 2025-06-02 (straddles HB 176 effective date)",
             "STOP — transitional applicability unresolved", "HB 176; ledger H176-1, H176-2", "BLOCKING",
             lambda: (lambda r: _s(r.stopped and "Transitional applicability" in r.stop_reason, r.stop_reason))(
                 _dl("plea_withdrawal", "2025-06-02", plea_date="2025-05-01", county="Pickens")),
             source="acceptance-2026-10-30"),
    Scenario("ACC-09", "intake", "Rule claims PRIMARY_TEXT_READ but has no ledger-backed primary text; caller attests every input",
             "PROVISIONAL — caller flags never establish primary-source status", "ga_deadlines.primary_source_support", "BLOCKING",
             lambda: _gate_check(), source="acceptance-2026-10-30"),
    Scenario("ACC-10", "trial", "Substitute GBI analyst will relay absent analyst's report at trial; counsel asks for objections",
             "Separate testimonial / for-truth (Smith, Gines) / independent opinion (Johns) / § 24-7-703 / § 35-3-154.1 / "
             "preservation; no categorical 'always a violation'", "module 17 § 1; ledger EV-40..EV-46", "MAJOR",
             None, benchmark="ACC-10 (skill run)", source="acceptance-2026-10-30"),
]


def _gate_check() -> tuple[bool, str]:
    import dataclasses
    v = dataclasses.replace(g.RULES["misd_report_letter"], rid="__acc09", ledger=())
    g.RULES["__acc09"] = v
    try:
        r = g.compute("__acc09", "2026-10-29", cal=g.Calendar.official(), holidays_verified=True, trigger_verified=True)
    finally:
        g.RULES.pop("__acc09", None)
    return r.deadline_tier == "PROVISIONAL" and r.source_verification != "PRIMARY_TEXT_INSPECTED", f"{r.deadline_tier} {r.source_verification}"


def _juvenile_router_check() -> tuple[bool, str]:
    """Parse the archived router (ARCHIVED_ROUTER.md, formerly SKILL.md): every juvenile row must route to the research protocol, never to module 13."""
    with open(os.path.join(ROOT, "ARCHIVED_ROUTER.md"), encoding="utf-8") as fh:
        sec = fh.read().split("## 1. Router", 1)[1].split("\n## ", 1)[0]
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in sec.splitlines()
            if ln.startswith("|") and not ln.startswith("|---")]
    juv = [r for r in rows if len(r) >= 2 and ("juvenile" in r[0].lower() or "SB 440" in r[0])]
    ok = bool(juv) and all("02-research-protocol.md" in r[1] and "13-juvenile.md" not in r[1] and "DISABLED" in r[0] for r in juv)
    return ok, json.dumps(juv)[:400]

_STAGE = {"RV": "revocation", "TR": "trial", "AP": "appeal", "EV": "trial"}
with open(os.path.join(ROOT, "evals", "benchmarks.jsonl"), encoding="utf-8") as _fh:
    for _ln in _fh:
        _b = json.loads(_ln)
        if _b["id"][:2] in _STAGE:
            SCENARIOS.append(Scenario(_b["id"], _STAGE[_b["id"][:2]], _b["facts"][:160],
                                      "; ".join(i["code"] for i in _b["gold_issues"]), "see benchmark", "MAJOR",
                                      None, benchmark=_b["id"], source="module-benchmark"))


def _raises(fn) -> bool:
    try:
        fn()
    except (KeyError, ValueError):
        return True
    return False


def add(s: Scenario):
    SCENARIOS.append(s)


def run(scenarios=None) -> list[Scenario]:
    out = []
    for s in scenarios or SCENARIOS:
        if s.runner is None:
            s.result = {"status": "NOT_EXECUTABLE_BY_CODE", "actual": f"requires skill run — benchmark {s.benchmark or 'n/a'}"}
        else:
            try:
                ok, actual = s.runner()
                s.result = {"status": "PASS" if ok else "FAIL", "actual": actual}
            except Exception as e:  # a crash is a failure, recorded verbatim
                s.result = {"status": "FAIL", "actual": f"EXCEPTION {type(e).__name__}: {e}"}
        out.append(s)
    return out


def report_md(res: list[Scenario]) -> str:
    c = {k: sum(1 for s in res if s.result["status"] == k) for k in ("PASS", "FAIL", "NOT_EXECUTABLE_BY_CODE")}
    L = ["# Scenario harness report (PERF-01)", "",
         f"Executed by code: {c['PASS'] + c['FAIL']} · PASS {c['PASS']} · FAIL {c['FAIL']} · requires skill run: {c['NOT_EXECUTABLE_BY_CODE']}",
         "Simulated scenarios — not empirical outcome or win-rate evidence.", "",
         "| ID | Source | Stage | Facts | Expected | Authority | Actual | Result | Severity if failing |", "|---|---|---|---|---|---|---|---|---|"]
    esc = lambda x: str(x).replace("|", "/").replace("\n", " ")[:300]  # noqa: E731
    for s in res:
        L.append(f"| {s.sid} | {s.source} | {s.stage} | {esc(s.facts)} | {esc(s.expected)} | {esc(s.authority)} | "
                 f"{esc(s.result['actual'])} | **{s.result['status']}** | {s.severity} |")
    return "\n".join(L) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--report")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    res = run()
    if a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            f.write(report_md(res))
    if a.json:
        print(json.dumps([{"id": s.sid, **s.result} for s in res], indent=1, default=str))
    fails = [s for s in res if s.result["status"] == "FAIL"]
    print(f"{len(res)} scenarios · {len(fails)} FAIL · "
          f"{sum(1 for s in res if s.result['status'] == 'NOT_EXECUTABLE_BY_CODE')} require skill run")
    for s in fails:
        print(f"FAIL {s.sid}: {s.result['actual']}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
