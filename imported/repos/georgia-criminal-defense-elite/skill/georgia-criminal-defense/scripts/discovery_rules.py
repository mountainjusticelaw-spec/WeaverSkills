#!/usr/bin/env python3
"""Felony statutory discovery router (O.C.G.A. Ch. 16, Art. 2) — routing only.

Ledger DV-1..DV-8. Statute text is from a verbatim unofficial mirror + SCOGA quotations — read the
official current Code before relying (status ANNOTATION). Never emits a universal 10-day defense deadline.

Run: python3 scripts/discovery_rules.py --elected yes --trial 2026-12-07 --state-complied 2026-11-25
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import ga_deadlines as g  # noqa: E402

STATUS = "ANNOTATION (unofficial verbatim mirror + SCOGA quotations; official text not read)"


def _d(s):
    return dt.date.fromisoformat(s) if s else None


def election(elected: bool | None, at_or_before_arraignment: bool | None = None, court_allowed_late: bool = False,
             sought_civil_or_juvenile_discovery: bool = False, codefendant_elected: bool = False, severed: bool = False) -> dict:
    if sought_civil_or_juvenile_discovery:
        return {"status": "ARTICLE_2_APPLIES_AUTOMATIC", "authority": "§ 17-16-2(a) [A]", "reciprocal": True}
    if codefendant_elected and not severed:
        return {"status": "ARTICLE_2_APPLIES_CODEFENDANT_ELECTION", "authority": "§ 17-16-2 [A]", "reciprocal": True}
    if elected is None:
        return {"status": "STOP", "reason": "whether a written election was filed is required"}
    if not elected:
        return {"status": "NO_STATUTORY_RECIPROCAL_DUTY", "note": "Brady/Giglio duties of the State are independent of election",
                "reciprocal": False}
    if at_or_before_arraignment or court_allowed_late:
        return {"status": "ARTICLE_2_APPLIES", "authority": "§ 17-16-2(a) [A]", "reciprocal": True}
    if at_or_before_arraignment is None:
        return {"status": "STOP", "reason": "timing of the election relative to arraignment required"}
    return {"status": "LATE_ELECTION_NEEDS_LEAVE", "authority": "§ 17-16-2(a) [A]"}


def defense_deadlines(trial: str, state_complied: str | None, state_timely: bool | None) -> dict:
    """Defense documents/exam reports/witness list: 10 days after the State's TIMELY compliance, but no later than
    5 days before trial (§ 17-16-4(b), § 17-16-8 [A]). Untimely State compliance → no automatic defense clock."""
    t = _d(trial)
    if not t:
        return {"status": "STOP", "reason": "trial date required"}
    outer = g.compute("defense_discovery", trial, cal=g.Calendar(None, None))
    out = {"outer_limit_5_days_before_trial": outer.legal_deadline, "authority": "§ 17-16-4(b); § 17-16-8 — " + STATUS,
           "warnings": ["no universal 10-day defense deadline — the 10 days run only from the State's timely compliance"]}
    if state_timely is None or not state_complied:
        out.update(status="PROVISIONAL_OUTER_LIMIT_ONLY", reason="State compliance date/timeliness unknown")
        return out
    if not state_timely:
        out.update(status="STATE_UNTIMELY_COUNSEL_REVIEW",
                   note="Defense clock not assumed; consider objection, continuance, exclusion motion (prejudice + bad faith)")
        return out
    sc = _d(state_complied)
    ten = sc + dt.timedelta(days=10)
    out["ten_days_after_state_compliance_raw"] = ten.isoformat()
    out["status"] = "PROVISIONAL"
    out["controlling"] = min(ten, _d(outer.legal_deadline)).isoformat()
    out["warnings"].append("10-day period: apply § 1-3-1 roll before relying (use ga_deadlines); earlier of the two controls")
    return out


def lost_evidence(apparent_exculpatory: bool | None, comparable_available: bool | None, bad_faith: bool | None,
                  merely_potentially_useful: bool | None = None) -> dict:
    """Trombetta/Youngblood as applied in State v. Mussman, 289 Ga. 586, 590–91 (2011) [V]. Not an automatic Brady violation."""
    if merely_potentially_useful:
        if bad_faith is None:
            return {"status": "FINDINGS_REQUIRED", "need": ["bad faith (Youngblood)"]}
        return {"status": "DUE_PROCESS_CLAIM_ARGUABLE" if bad_faith else "NO_DUE_PROCESS_VIOLATION_WITHOUT_BAD_FAITH",
                "authority": "Youngblood, 488 U.S. at 58; Mussman"}
    if apparent_exculpatory is None or comparable_available is None:
        return {"status": "FINDINGS_REQUIRED", "need": ["apparent exculpatory value before loss", "comparable evidence by other means"]}
    if apparent_exculpatory and not comparable_available:
        return {"status": "DUE_PROCESS_CLAIM_ARGUABLE", "authority": "Trombetta, 467 U.S. at 489; Mussman"}
    return {"status": "TROMBETTA_NOT_MET", "note": "consider Youngblood bad-faith theory, jury argument, investigation"}


def exclusion_remedy(prejudice: bool | None, bad_faith: bool | None, continuance_requested: bool | None) -> dict:
    """Exclusion requires showing of prejudice AND bad faith (more than negligence) — State v. Bryant, 307 Ga. 850 (2020).
    Failure to request a continuance waives — Dickerson, 273 Ga. at 411 [A]."""
    if continuance_requested is False:
        return {"status": "WAIVER_RISK_NO_CONTINUANCE_REQUESTED", "authority": "Dickerson, 273 Ga. 408, 411 [A]"}
    if prejudice is None or bad_faith is None:
        return {"status": "FINDINGS_REQUIRED", "need": ["prejudice", "bad faith (more than negligence)"]}
    if prejudice and bad_faith:
        return {"status": "EXCLUSION_AVAILABLE_DISCRETIONARY", "authority": "State v. Bryant, 307 Ga. 850 (2020)"}
    return {"status": "LESSER_REMEDY_CONTINUANCE_OR_RECESS", "authority": "State v. Bryant, 307 Ga. 850 (2020)"}


def expert_report_duty(opinion_based_on_test_or_exam: bool | None) -> dict:
    """Green v. State, 307 Ga. 171 (2019): § 17-16-4(b)(2) reaches reports of examinations or scientific tests,
    not every expert opinion."""
    if opinion_based_on_test_or_exam is None:
        return {"status": "STOP", "reason": "whether the expert performed/relied on a covered exam or test is required"}
    return {"status": "REPORT_DISCLOSURE_REQUIRED" if opinion_based_on_test_or_exam else "NO_STATUTORY_REPORT_DUTY_FOR_OPINION_ALONE",
            "authority": "Green, 307 Ga. 171 [V]; § 17-16-4(b)(2) [A]"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--elected", choices=["yes", "no"])
    ap.add_argument("--trial", required=True)
    ap.add_argument("--state-complied")
    ap.add_argument("--state-timely", choices=["yes", "no"])
    a = ap.parse_args(argv)
    yn = lambda v: None if v is None else v == "yes"  # noqa: E731
    r = {"election": election(yn(a.elected), True if a.elected == "yes" else None),
         "defense": defense_deadlines(a.trial, a.state_complied, yn(a.state_timely))}
    print(json.dumps(r, indent=2))
    return 2 if "STOP" in json.dumps(r) else 0


if __name__ == "__main__":
    sys.exit(main())
