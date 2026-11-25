#!/usr/bin/env python3
"""Georgia Paragraph XVI vs Fifth Amendment vs Fourth Amendment router — routing only.

Ledger SC-1..SC-6: Olevik, 302 Ga. 228 (2017); Elliott, 305 Ga. 179 (2019); Turnquest, 305 Ga. 758 (2019);
Ammons, 315 Ga. 149 (2022); Awad, 313 Ga. 99 (2022) (as quoted); La Anyane, 321 Ga. 312; State v. Dias, 321 Ga. ___ (2025)
(Ga. Reports first page in CONFLICT: 260 vs 261 — cite S24A1373).
"""
from __future__ import annotations

import json
import sys

TESTS = {
    "breath": {"affirmative_act": True, "refusal_admissible": False, "authority": "Olevik; Elliott"},
    "urine": {"affirmative_act": True, "refusal_admissible": False, "authority": "Awad (as quoted in Dias) [A]"},
    "pbt": {"affirmative_act": True, "refusal_admissible": False, "authority": "Ammons, 315 Ga. 149"},
    "field_sobriety": {"affirmative_act": True, "refusal_admissible": False, "authority": "Ammons, 315 Ga. 149 (cooperative FSTs)"},
    "blood": {"affirmative_act": False, "refusal_admissible": None, "authority": "La Anyane, 321 Ga. 312 (¶ XVI not implicated); Dias (other grounds open)"},
}


def classify(test: str, *, refused: bool, warrant: bool = False, consent_claimed: bool = False,
             miranda_given: bool | None = None, custodial_interrogation: bool = False) -> dict:
    if test not in TESTS:
        return {"status": "STOP", "reason": f"unknown test '{test}'", "known": sorted(TESTS)}
    t = TESTS[test]
    out = {"test": test, "para_XVI_protects": t["affirmative_act"], "authority": t["authority"], "routes": []}
    if refused:
        if t["refusal_admissible"] is False:
            out["routes"].append("Move to exclude refusal evidence under Ga. Const. ¶ XVI (and § 24-5-506) — Elliott/Ammons")
        else:
            out["routes"].append("Blood refusal: ¶ XVI does not apply; OPEN whether excludable on 4th Amend./¶ XIII/due process/§ 24-4-403 (Dias) — research, file 403 motion first")
    else:
        if t["affirmative_act"]:
            out["routes"].append("Result: voluntariness of consent to the affirmative act (Olevik totality); implied-consent notice not per se coercive")
        if test == "blood" or warrant:
            out["routes"].append("Fourth Amendment/¶ XIII: warrant scope (read with affidavit — Smith A26A1099), particularity, execution, testing scope")
    if consent_claimed:
        out["routes"].append("Consent: State proves voluntariness (totality) — separate from ¶ XVI")
    if miranda_given is False:
        out["routes"].append("Miranda: not required before a breath-test request (Turnquest) — no automatic suppression on that ground"
                             if test in {"breath", "pbt", "field_sobriety", "urine"} else "Miranda relevant only to custodial interrogation statements")
    if custodial_interrogation:
        out["routes"].append("Statements: Miranda (Fifth Amend.) + § 24-8-824 voluntariness — separate analysis (module 19)")
    out["do_not_conflate"] = "¶ XVI (compelled acts) ≠ Fifth Amendment (testimonial) ≠ Fourth Amendment (search)"
    return out


if __name__ == "__main__":
    print(json.dumps(classify(sys.argv[1] if len(sys.argv) > 1 else "breath", refused=True), indent=2))
