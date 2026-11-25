#!/usr/bin/env python3
"""Speedy-trial router: statutory demand (O.C.G.A. § 17-7-170) vs constitutional (Barker v. Wingo).

Routing and record-building only. No numeric weighting of Barker factors (deliberate: Barker is a
qualitative balancing test and trial-court findings are required on each factor). Legal parameters
carry a status; anything not VERIFIED is surfaced in `warnings`.

Run:
  python3 scripts/speedy_trial.py barker record.json
  python3 scripts/speedy_trial.py statutory --demand 2026-03-02 --terms 2026-01-12 2026-05-11 2026-09-14
Exit: 0 ok · 2 STOP (missing required input)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ga_deadlines as g  # noqa: E402

# Parameter registry — update status only from primary authority (see ledger ST-* rows).
PARAMS = {
    "presumptive_prejudice_days": {"value": 365, "status": "PRIMARY-FULL",
                                   "basis": "Ruffin v. State, 284 Ga. 52, 55 (2008) ('one year generally marks the point'); Doggett, 505 U.S. 647, 652 n.1 — ledger ST-1; 'generally' — complexity can move it"},
    "capital_statute": {"value": "§ 17-7-171", "status": "PRIMARY-EXTRACT (2022 text) — always escalate"},
}
REASON_TYPES = {"deliberate", "negligent", "court_congestion", "valid", "defense_caused", "unknown"}
ATTRIBUTION = {"state", "defense", "neutral", "unknown"}


def _d(s):
    return dt.date.fromisoformat(s) if s else None


def barker(rec: dict) -> dict:
    """rec: {accrual_date (arrest or formal accusation, whichever first), trial_or_ruling_date,
             reasons:[{start,end,attributed_to,type,note}], assertion:{first_asserted, how, conduct_inconsistent},
             prejudice:{incarcerated_days, anxiety_evidence, impairment:[...]}}"""
    out = {"warnings": [], "missing_findings": []}
    p = PARAMS["presumptive_prejudice_days"]
    if not p["status"].startswith("PRIMARY"):
        out["warnings"].append(f"threshold parameter {p['value']} days is {p['status']}: {p['basis']}")
    out["threshold_basis"] = p["basis"]
    a, b = _d(rec.get("accrual_date")), _d(rec.get("trial_or_ruling_date"))
    if not a or not b:
        out["status"] = "STOP"
        out["reason"] = "accrual_date and trial_or_ruling_date required (accrual = arrest or formal accusation, whichever first — verify)"
        return out
    delay = (b - a).days
    out["delay_days"] = delay
    if delay < p["value"]:
        out["status"] = "THRESHOLD_NOT_MET_NO_BALANCING"
        out["note"] = "Below presumptive-prejudice threshold — Barker balancing ordinarily not reached; counsel confirm."
        return out
    out["status"] = "THRESHOLD_MET_BALANCING_REQUIRED"
    out["delay_beyond_threshold_days"] = delay - p["value"]
    # Factor 2 — reasons
    covered = 0
    by_attr: dict[str, int] = {}
    for r in rec.get("reasons", []):
        s, e = _d(r.get("start")), _d(r.get("end"))
        if r.get("attributed_to") not in ATTRIBUTION or r.get("type") not in REASON_TYPES or not s or not e:
            out["missing_findings"].append(f"reason period malformed: {r}")
            continue
        days = (e - s).days
        covered += days
        by_attr[r["attributed_to"]] = by_attr.get(r["attributed_to"], 0) + days
    out["reason_days_by_attribution"] = by_attr
    if covered < delay:
        out["missing_findings"].append(f"{delay - covered} days of delay unattributed — finding required")
    # Factor 3 — assertion
    asr = rec.get("assertion") or {}
    if not asr.get("first_asserted"):
        out["missing_findings"].append("date right first asserted — finding required")
    elif _d(asr["first_asserted"]) and (_d(asr["first_asserted"]) - a).days > 365:
        out["warnings"].append("assertion more than a year after accrual — expect State to argue delay in asserting weighs against defendant")
    if asr.get("conduct_inconsistent") is None:
        out["missing_findings"].append("whether defense conduct was inconsistent with a desire for trial (continuances, etc.)")
    # Factor 4 — prejudice (three interests per Barker)
    pj = rec.get("prejudice") or {}
    for k, label in [("incarcerated_days", "oppressive pretrial incarceration"),
                     ("anxiety_evidence", "anxiety and concern"),
                     ("impairment", "impairment of the defense (most serious)")]:
        if pj.get(k) in (None, [], ""):
            out["missing_findings"].append(f"prejudice — {label}: evidence/finding required")
    out["remedy_if_violation"] = "dismissal (constitutional) — verify Georgia authority"
    out["disclaimer"] = "Qualitative balancing by the court; no factor is dispositive; no numeric weighting."
    return out


DEMAND_TIMING = {"indictment_term", "next_term", "later_with_leave", "later_without_leave"}


def statutory(demand: str, terms: list[str], *, capital: bool = False,
              juries_impaneled: bool | None = None, defense_waiver: bool | None = None,
              demand_timing: str | None = None, competency_or_continuance: bool = False,
              emergency_or_civil_only_terms_removed: bool | None = None) -> dict:
    """Ledger ST-4 (§ 17-7-170; 2022 text — re-read 2025 text). `terms` must already EXCLUDE terms
    interrupted by judicial-emergency orders and, for misdemeanors, civil-only terms."""
    if capital:
        return {"status": "STOP", "reason": f"capital demand governed by {PARAMS['capital_statute']['value']} — "
                                              f"{PARAMS['capital_statute']['status']}"}
    r = g.compute("speedy_trial_demand", demand, cal=g.Calendar(None, None),
                  court_terms=[dt.date.fromisoformat(t) for t in terms] if terms else None)
    if r.stopped:
        return {"status": "STOP", "reason": r.stop_reason}
    out = {"status": "PROVISIONAL", "trial_must_begin_by_end_of": r.legal_deadline,
           "authority": "O.C.G.A. § 17-7-170 [ledger ST-4: PRIMARY-EXTRACT 2022 text]", "warnings": []}
    if demand_timing not in DEMAND_TIMING:
        out["warnings"].append("demand timing vs term of indictment unknown — of right only in term of indictment or next term; later requires leave")
    elif demand_timing == "later_without_leave":
        out["status"] = "UNTIMELY_DEMAND_RISK"
    if emergency_or_civil_only_terms_removed is not True:
        out["warnings"].append("confirm terms list excludes judicial-emergency-interrupted terms (and civil-only terms for misdemeanors)")
    if competency_or_continuance:
        out["status"] = "ATTORNEY_REVIEW_REQUIRED"
        out["warnings"].append("competency period or defense continuance in the window — automatic output blocked")
    if juries_impaneled is None:
        out["warnings"].append("juries impaneled and qualified in the term of demand and next term: UNKNOWN — required predicate")
    elif juries_impaneled is False:
        out["warnings"].append("no jury impaneled/qualified in a counted term — period may extend; verify")
    if defense_waiver is None:
        out["warnings"].append("defense continuance/waiver conduct: UNKNOWN — waiver defeats discharge")
    elif defense_waiver and out["status"] == "PROVISIONAL":
        out["status"] = "WAIVER_RISK"
    out["remedy"] = "absolute discharge and acquittal if predicates met; pretrial denial directly appealable (Callaway, 275 Ga. 332) — ledger ST-3"
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("barker"); b.add_argument("record")
    s = sub.add_parser("statutory"); s.add_argument("--demand", required=True); s.add_argument("--terms", nargs="*", default=[])
    s.add_argument("--capital", action="store_true")
    s.add_argument("--juries-impaneled", choices=["yes", "no"]); s.add_argument("--defense-waiver", choices=["yes", "no"])
    a = ap.parse_args(argv)
    if a.cmd == "barker":
        with open(a.record, encoding="utf-8") as f:
            res = barker(json.load(f))
    else:
        yn = lambda v: None if v is None else v == "yes"  # noqa: E731
        res = statutory(a.demand, a.terms, capital=a.capital, juries_impaneled=yn(a.juries_impaneled),
                        defense_waiver=yn(a.defense_waiver))
    print(json.dumps(res, indent=2))
    return 2 if res.get("status") == "STOP" else 0


if __name__ == "__main__":
    sys.exit(main())
