#!/usr/bin/env python3
"""Justification-immunity router (§ 16-3-24.2) — routing only; attorney decides.

Ledger: IM-1..IM-8 (State v. Bunn, 288 Ga. 20; Bunn, 284 Ga. 410; Crane, 281 Ga. 635; Hipp, 293 Ga. 415;
Hylton, 321 Ga. 292; McCoy, 324 Ga. 817; Faison, 324 Ga. 315; Mitchell, S26A0419; Yapo, 296 Ga. App. 158).

Run: python3 scripts/immunity_rules.py --posture pretrial --arraignment 2026-09-01 --filed 2026-09-20
Exit: 0 ok · 2 STOP
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

# SB 517 (2024) added §§ 16-3-20 and 17-4-20 to the § 16-3-24.2 list. Effective date from trackers only
# (agent read the introduced bill, not the enacted Act) → treated as UNVERIFIED; offense-date selection STOPs.
SB517_EFFECTIVE: dt.date | None = None
SB517_TRACKER_DATE = dt.date(2024, 5, 2)
POSTURES = {"pretrial", "during_trial", "post_verdict_pre_judgment", "post_judgment"}


def _d(s):
    return dt.date.fromisoformat(s) if s else None


def timing(posture: str, arraignment: str | None = None, filed: str | None = None,
           extension_order: bool = False, same_term: bool | None = None) -> dict:
    if posture not in POSTURES:
        return {"status": "STOP", "reason": f"unknown posture {posture}"}
    out = {"posture": posture, "burden": "defendant — preponderance (Bunn, 284 Ga. 410; State v. Bunn, 288 Ga. 20, 22)",
           "if_denied": "justification remains a trial defense; State must disprove it beyond a reasonable doubt (Hipp, 293 Ga. at 418)",
           "warnings": []}
    if posture == "pretrial":
        a, f = _d(arraignment), _d(filed)
        if not a or not f:
            return {**out, "status": "STOP", "reason": "arraignment and filing dates required (§ 17-7-110 trigger)"}
        if (f - a).days <= 10 or extension_order:
            out.update(status="TIMELY_MUST_BE_DECIDED_PRETRIAL", authority="§ 17-7-110; Mitchell, S26A0419")
        else:
            out.update(status="LATE_DISCRETIONARY", authority="Mitchell, S26A0419: court may, but need not, consider",
                       note="Seek extension/leave; record the request and ruling")
        out["warnings"].append("verify calendar arithmetic with ga_deadlines.py --rule pretrial_motions (weekend/holiday roll)")
    elif posture == "during_trial":
        out.update(status="LATE_DISCRETIONARY", authority="Mitchell, S26A0419",
                   note="No categorical statutory bar; court has discretion; no mandatory pretrial-style ruling")
    elif posture == "post_verdict_pre_judgment":
        if same_term is None:
            return {**out, "status": "STOP", "reason": "term of court unknown — Hipp reconsideration requires the same term"}
        out.update(status="RECONSIDERATION_AVAILABLE_DISCRETIONARY" if same_term else "TERM_EXPIRED_NO_RECONSIDERATION",
                   authority="Hipp, 293 Ga. 415, 418–419")
    else:
        out.update(status="NO_RECONSIDERATION_AFTER_FINAL_JUDGMENT", authority="Hipp, 293 Ga. 415 (term limit)",
                   note="Review only by appeal from final judgment / post-conviction")
    return out


def findings(order_identifies_ground: bool | None, ground_presumable_from_record: bool | None) -> dict:
    """Hylton/McCoy: explicit findings not required, implicit findings presumed. Faison: vacate when the
    statutory basis cannot be presumed from the record."""
    if order_identifies_ground:
        return {"status": "OK", "note": "request express findings anyway to aid review"}
    if ground_presumable_from_record is None:
        return {"status": "STOP", "reason": "whether the statutory basis can be presumed from the record is required"}
    if ground_presumable_from_record:
        return {"status": "IMPLICIT_FINDINGS_PRESUMED", "authority": "Hylton, 321 Ga. 292; McCoy, 324 Ga. 817",
                "note": "no automatic reversal for missing express findings"}
    return {"status": "VACATUR_ARGUABLE", "authority": "Faison, 324 Ga. 315 (basis not presumable)"}


def review(who: str, ruling: str, posture: str = "pretrial") -> dict:
    if who == "state" and ruling == "grant":
        return {"route": "State appeal — § 5-7-1(a)(1) (grant operates as dismissal)", "authority": "Yapo, 296 Ga. App. 158, 159",
                "standard": "any evidence on facts/credibility; de novo on law (State v. Bunn, 288 Ga. at 23; Faison)"}
    if who == "defense" and ruling == "deny":
        if posture == "pretrial":
            return {"route": "NO direct appeal; interlocutory only via § 5-6-34(b) certificate + application; otherwise after final judgment",
                    "authority": "Crane, 281 Ga. 635, 636; Hipp, 293 Ga. at 419",
                    "preservation": "review limited to evidence at the immunity hearing"}
        return {"route": "Raise on appeal from final judgment", "authority": "Crane; Hipp"}
    return {"route": "STOP — combination not modeled", "status": "STOP"}


def statute_version(offense_date: str | None, ground: str) -> dict:
    """§ 16-3-20 / § 17-4-20 grounds exist only for offenses on/after SB 517's effective date."""
    if ground not in {"16-3-20", "17-4-20"}:
        return {"status": "OK", "note": "ground in pre-2024 list (§§ 16-3-21, -23, -23.1, -24)"}
    if not offense_date:
        return {"status": "STOP", "reason": "offense date required (substantive amendment; offense-date law)"}
    if SB517_EFFECTIVE is None:
        return {"status": "STOP", "reason": f"SB 517 effective date unverified (trackers: {SB517_TRACKER_DATE}); read enacted Act"}
    return {"status": "OK" if _d(offense_date) >= SB517_EFFECTIVE else "GROUND_UNAVAILABLE_PRE_AMENDMENT"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--posture", required=True, choices=sorted(POSTURES))
    ap.add_argument("--arraignment"); ap.add_argument("--filed")
    ap.add_argument("--extension-order", action="store_true")
    ap.add_argument("--same-term", choices=["yes", "no"])
    a = ap.parse_args(argv)
    r = timing(a.posture, a.arraignment, a.filed, a.extension_order, None if a.same_term is None else a.same_term == "yes")
    print(json.dumps(r, indent=2))
    return 2 if r.get("status") == "STOP" else 0


if __name__ == "__main__":
    sys.exit(main())
