#!/usr/bin/env python3
"""Charging-defect router: general vs special demurrer and available vehicle (routing only).

Ledger basis: V-1 (Walker, S25G1183), V-3 (Palmer, 282 Ga. 466), V-4 (Wyatt, 295 Ga. 257),
P-5 (§ 17-9-61), P-6 (§ 17-7-110), V-10 (§ 17-9-63). All [A] — attorney verification required.

Run: python3 scripts/charging_rules.py --defect missing_element --stage post_verdict --within-term yes
"""
from __future__ import annotations

import argparse
import json
import sys

GENERAL = {"missing_element", "missing_definitional_element", "no_crime_alleged", "void_citation"}
SPECIAL = {"date_imprecise", "manner_means_particulars", "insufficient_specificity", "duplicity_form"}
STAGES = {"pre_arraignment", "within_10_days_after_arraignment", "after_10_days_pretrial", "trial", "post_verdict"}


def classify(defect: str) -> str:
    if defect in GENERAL:
        return "GENERAL_DEMURRER"
    if defect in SPECIAL:
        return "SPECIAL_DEMURRER"
    return "UNCLASSIFIED_COUNSEL_REVIEW"


def vehicle(defect: str, stage: str, within_term: bool | None = None, extension_order: bool = False) -> dict:
    if stage not in STAGES:
        return {"status": "STOP", "reason": f"unknown stage {stage}"}
    kind = classify(defect)
    out = {"classification": kind, "stage": stage}
    if kind == "SPECIAL_DEMURRER":
        if stage in {"pre_arraignment", "within_10_days_after_arraignment"} or extension_order:
            out.update(vehicle="special demurrer (§ 17-7-110 window)", status="AVAILABLE")
        else:
            out.update(vehicle=None, status="LIKELY_WAIVED",
                       note="Special demurrer due within 10 days after arraignment unless extended (Palmer); verify waiver-of-arraignment trigger (C-3).")
        return out
    if kind == "GENERAL_DEMURRER":
        if stage == "post_verdict":
            if within_term is None:
                out.update(status="STOP", reason="term of court for the judgment unknown — needed for motion in arrest (P-5)")
            elif within_term:
                out.update(vehicle="motion in arrest of judgment (§ 17-9-61; Walker)", status="AVAILABLE",
                           note="Arrest motion shifts NOA trigger (P-4); § 17-9-63 'real merits' limit (V-10).")
            else:
                out.update(vehicle="habeas / other collateral — research", status="ARREST_UNAVAILABLE_TERM_EXPIRED")
        elif stage in {"pre_arraignment", "within_10_days_after_arraignment"} or extension_order:
            out.update(vehicle="general demurrer (§ 17-7-110 window or extension)", status="AVAILABLE")
        else:  # D14 M-4: never "any time"
            out.update(vehicle=None, status="DEMURRER_UNTIMELY_SEEK_EXTENSION",
                       note=("Demurrers are due within 10 days after arraignment unless extended (§ 17-7-110; ledger P-6). "
                             "Ask for leave/extension now; a defect that fails to charge a crime remains available post-verdict "
                             "by motion in arrest (within the term), MNT, or appeal (Walker) — verify posture."))
        return out
    out.update(status="COUNSEL_REVIEW")
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--defect", required=True)
    ap.add_argument("--stage", required=True)
    ap.add_argument("--within-term", choices=["yes", "no"])
    ap.add_argument("--extension-order", action="store_true")
    a = ap.parse_args(argv)
    wt = None if a.within_term is None else a.within_term == "yes"
    r = vehicle(a.defect, a.stage, wt, a.extension_order)
    print(json.dumps(r, indent=2))
    return 2 if r.get("status") == "STOP" else 0


if __name__ == "__main__":
    sys.exit(main())
