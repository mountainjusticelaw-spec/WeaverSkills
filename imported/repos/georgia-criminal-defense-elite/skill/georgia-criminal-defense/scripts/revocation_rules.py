#!/usr/bin/env python3
"""Probation-revocation gate router — routing only (no deadline math; deadlines stay in ga_deadlines.py).

Pre-commencement revocation — O.C.G.A. § 17-10-1 (2025 Code, Justia; read 2026-10-30, ledger RV-12/RV-16/RV-17):
  (a)(1)(A): the sentencing judge may revoke suspension/probation "for violation of the rules and regulations prescribed
             by the court, even before the probationary period has begun", subject to §§ 17-10-6.1 and 17-10-6.2.
  (a)(4):    where confinement is followed by probation, probation does not begin until confinement is completed, and
             "No revocation of any part of a probated sentence shall be effective while a defendant is in the legal custody
             of the State Board of Pardons and Paroles."
  (a)(3)(A): time revoked for violations other than a new felony, a special condition, or listed violent misdemeanors is
             served in a PDC, boot camp, weekend lockup, local jail/detention facility, or other community alternative.
Procedure still governs: § 42-8-34.1 (admission or hearing — State v. Greathouse, S25G0491 (2025)); expired sentence
cannot be revoked (Irving v. State, 367 Ga. App. 814 (2023)). Lombardo v. State, 244 Ga. App. 885 (2000) (pre-
commencement revocation unavailable after the 1992 amendment) predates the current text — the amending Act is NOT yet
identified, so sentences imposed before it are a VERSION question (STOP).

Run: python3 scripts/revocation_rules.py '{"probation_begun": false, "violated_rule_prescribed_by_court": true, ...}'
"""
from __future__ import annotations

import json
import sys

# Date the "even before the probationary period has begun" clause took effect — NOT identified (ledger RV-13: U).
PRECOMMENCEMENT_CLAUSE_EFFECTIVE = None


def pre_commencement(rec: dict) -> dict:
    """rec keys: probation_begun (bool), violated_rule_prescribed_by_court (bool), in_parole_board_custody (bool),
    sentence_expired_before_petition (bool), hearing_or_admission (bool|None), violation_type
    ('new_felony'|'special_condition'|'listed_violent_misdemeanor'|'technical'|None), sentence_date (ISO|None)."""
    out = {"authority": "O.C.G.A. § 17-10-1(a)(1)(A), (a)(3)(A), (a)(4) (2025 Code) [PRIMARY-EXTRACT]", "conditions": [], "warnings": []}
    if rec.get("probation_begun") is None:
        return {**out, "status": "STOP", "reason": "whether the probationary period has begun is required (sentence structure, release date)"}
    if rec.get("sentence_expired_before_petition"):
        return {**out, "status": "NOT_REVOCABLE_SENTENCE_EXPIRED", "authority": "Irving, 367 Ga. App. 814 (2023) [A]"}
    if rec.get("probation_begun"):
        return {**out, "status": "ORDINARY_REVOCATION_ANALYSIS", "note": "probation has begun — pre-commencement gate not applicable"}
    # --- pre-commencement path ---
    if rec.get("violated_rule_prescribed_by_court") is not True:
        return {**out, "status": "NOT_QUALIFYING_NO_COURT_PRESCRIBED_RULE_VIOLATED",
                "note": "(a)(1)(A) reaches violations of rules and regulations prescribed by the court"}
    if rec.get("in_parole_board_custody") is None:
        return {**out, "status": "STOP", "reason": "parole custody status required — (a)(4) bars effectiveness during Parole Board legal custody"}
    if rec["in_parole_board_custody"]:
        return {**out, "status": "NOT_EFFECTIVE_WHILE_IN_PAROLE_BOARD_CUSTODY", "authority": "§ 17-10-1(a)(4)"}
    if rec.get("sentence_date") and PRECOMMENCEMENT_CLAUSE_EFFECTIVE is None:
        out["warnings"].append("Effective date of the 'even before' clause not identified (Lombardo, 2000, held the opposite under "
                               "the post-1992 text) — confirm the governing version for this sentence date before conceding")
    if rec.get("hearing_or_admission") is not True:
        out["conditions"].append("revocation requires an admission or a hearing (§ 42-8-34.1(b); Greathouse) — none yet")
    vt = rec.get("violation_type")
    if vt in (None, "technical"):
        out["conditions"].append("technical-only violation: revoked time served in PDC/boot camp/weekend lockup/local jail/"
                                 "community alternative — not state prison (§ 17-10-1(a)(3)(A))")
    if vt is None:
        out["conditions"].append("violation type unclassified — classify (new felony / special condition / listed violent misdemeanor / technical)")
    out["conditions"].append("split/sex-offense/serious-violent-felony sentences: §§ 17-10-6.1, 17-10-6.2 constraints apply")
    out["status"] = "QUALIFYING_PRE_COMMENCEMENT_REVOCATION_AUTHORIZED_SUBJECT_TO_CONDITIONS"
    return out


if __name__ == "__main__":
    print(json.dumps(pre_commencement(json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}), indent=2))
