#!/usr/bin/env python3
"""Criminal appeal-route classifier with explicit uncertainty (routing only; attorney decides).

Every route carries the ledger IDs it depends on and their status. Where Georgia law is
unresolved (P-8 plea-withdrawal tolling; HB 176 effective date; AP-24 murder-appeal routing
after July 1, 2027), the classifier never assumes tolling, a version, or a court — it returns
the protective action and a VERSION/TOLLING/COURT flag.

Run:
  python3 scripts/appeal_routes.py --judgment guilty_plea --date 2026-09-01 --pending plea_withdrawal
  python3 scripts/appeal_routes.py --judgment conviction_after_trial --offense murder --death-notice no \
      --constitutional-question no --docket-date 2027-08-02
  python3 scripts/appeal_routes.py --judgment state_appeal_other_exclusion
Exit: 0 ok · 2 STOP
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

# HB 176 (2025) effective date — ledger H176-1: May 14, 2025 (effective on approval, § 4-1; Ga. L. 2025, p. 621;
# corroborated by Clark v. State, 378 Ga. App. 111, 111 n.1). Murphy rule (H176-2): procedure at time of judgment governs.
HB176_EFFECTIVE: dt.date | None = dt.date(2025, 5, 14)

# Non-death murder appeals (ledger AP-23, AP-24): Hart v. State, 322 Ga. 1 (2025) — no direct SCOGA jurisdiction;
# SCOGA hears them via certiorari under the Thornton (1984) transfer order. Coleman v. State, S26A0859 (Ga. Aug. 13,
# 2026) (Peterson, C.J., concurring, joined by 7 Justices) announces SCOGA will stop "effective starting with cases
# docketed July 1, 2027" (n.8: "docketed after July 1, 2027") and "expect[s] to issue an order at that time".
# Set THORNTON_ORDER_ISSUED = True (and record the order in the ledger) only after reading that order.
THORNTON_END_DOCKETING = dt.date(2027, 7, 1)
THORNTON_ORDER_ISSUED = False

ROUTES = {
    "conviction_after_trial": {
        "route": ("Motion for new trial (30 days) and/or notice of appeal (30 days); timely MNT/arrest/JNOV shifts NOA clock "
                  "to disposition (§ 5-6-38(a)). If trial counsel no longer represents the defendant, EVERY IAC theory must be "
                  "raised in the (amended) MNT or it is waived (Henderson, 322 Ga. 304). Extra-record matters and general "
                  "grounds require an MNT (§ 5-6-36(a); Norwood, 323 Ga. 182)"),
        "calculator": ["mnt", "noa", "noa_after_mnt"], "ledger": ["P-3", "P-4", "AP-08", "AP-19", "AP-20", "AP-21"],
        "status": "ANNOTATION"},
    "guilty_plea": {
        "route": "Application for discretionary appeal within 30 days of judgment (§ 5-6-35(a)(5.3)); NOA within 10 days of grant; plain NOA → dismissal; no out-of-time application",
        "calculator": ["plea_appeal_application", "noa_after_application_granted"], "ledger": ["P-7", "V-7"], "status": "ANNOTATION",
        "hb176_dependent": True},
    "plea_withdrawal_denied": {
        "route": "Order denying § 17-7-93(d) withdrawal: NOA within 30 days of the order (Peoples, 378 Ga. App. 740, 741 n.1 — Court of Appeals; SCOGA reserved in Godfrey n.1) AND protective discretionary application within 30 days",
        "calculator": ["noa", "discretionary_app"], "ledger": ["P-8"], "status": "ANNOTATION"},
    "probation_revocation": {
        "route": "Application for discretionary appeal within 30 days (§ 5-6-35(a)(5)); no out-of-time application",
        "calculator": ["discretionary_app"], "ledger": ["PR-8"], "status": "ANNOTATION"},
    "pretrial_order_defense": {
        "route": "Interlocutory: certificate of immediate review from trial court (§ 5-6-34(b)) then application — verify timing",
        "calculator": [], "ledger": [], "status": "KNOWN"},
    "immunity_denial": {
        "route": "No direct appeal from denial; interlocutory certificate route or review after conviction. Timely (§ 17-7-110) motion must be ruled on pretrial (Mitchell, S26A0419)",
        "calculator": ["pretrial_motions"], "ledger": ["I-2", "I-3"], "status": "ANNOTATION"},
    "speedy_trial_denial": {
        "route": "Pretrial denial of statutory or constitutional speedy-trial claim: direct appeal — NOA within 30 days (Callaway, 275 Ga. 332)",
        "calculator": ["noa"], "ledger": ["ST-3"], "status": "PRIMARY"},
    "state_appeal_suppression_grant": {
        "route": ("State may appeal under § 5-7-1(a)(4) only if the order suppresses evidence ILLEGALLY SEIZED or excludes "
                  "ALCOHOL/DRUG TEST results AND the motion was made and ruled on before the jury was impaneled or jeopardy "
                  "attached. NOA within 30 days (§ 5-6-38 via § 5-7-4; Wheeler, 310 Ga. 72) — NOT the (a)(5) 2-day rule. "
                  "No certificate of immediate review (§ 5-7-2(b)). Defense: bail pending appeal (§ 5-7-5); cross-appeal "
                  "within 15 days of service (§ 5-7-1(b) → § 5-6-38(a)); review limited to disputed facts expressly found "
                  "(Hughes; Franklin, 318 Ga. 39) — request written findings"),
        "calculator": ["noa"], "ledger": ["AP-25", "AP-28", "AP-30", "AP-31", "AP-32", "AP-33"], "status": "PRIMARY"},
    "state_appeal_other_exclusion": {
        "route": ("§ 5-7-1(a)(5): order excluding OTHER State evidence on a motion filed ≥ 30 days before trial and ruled on "
                  "before impaneling/jeopardy. NOA within TWO DAYS of the order AND prosecutor's certification (not for delay; "
                  "substantial proof of a material fact) filed BEFORE OR WITH the NOA — both jurisdictional (Wheeler, 310 Ga. 72). "
                  "No certificate of immediate review (§ 5-7-2(b)). Any defect → motion to dismiss State's appeal"),
        "calculator": [], "ledger": ["AP-25", "AP-29", "AP-30"], "status": "PRIMARY",
        "note": "2-day period not in ga_deadlines.py — compute by hand from the clerk-stamped order and verify § 1-3-1 counting"},
    "state_appeal_new_trial_grant": {
        "route": ("§ 5-7-1(a)(8): State may appeal an order granting an MNT or extraordinary MNT; NOA within 30 days "
                  "(§ 5-6-38 via § 5-7-4); grant deemed final (§ 5-7-2(c)) [A]. General-grounds grants: trial court's "
                  "discretion presumed properly exercised (Norwood) — verify standard on State appeals"),
        "calculator": ["noa"], "ledger": ["AP-25", "AP-28", "AP-30", "AP-20"], "status": "ANNOTATION"},
    "state_appeal_acquittal": {
        "route": ("NO STATE APPEAL: jury acquittal, directed verdict of acquittal, or midtrial acquittal is not listed in "
                  "§ 5-7-1(a) (no jurisdiction — Wheeler/Outen) and retrial is barred (Ga. Const. art. I, § I, ¶ XVIII; "
                  "§ 16-1-8(a); Evans v. Michigan, 568 U.S. 313 — even if legally erroneous; Smith v. Massachusetts, "
                  "543 U.S. 462 — final once defense presents evidence absent a pre-existing reconsideration rule). "
                  "Defense: move to dismiss any State appeal"),
        "calculator": [], "ledger": ["AP-22", "AP-27", "AP-34", "AP-35", "AP-36"], "status": "PRIMARY"},
    "state_appeal_immunity_grant": {
        "route": ("State appeals under § 5-7-1(a)(1) — grant operates as dismissal of the counts (Yapo, 296 Ga. App. 158, 159); "
                  "NOA within 30 days (§ 5-6-38 via § 5-7-4; Wheeler); no certificate needed for (a)(1) (§ 5-7-2(b)). "
                  "CONFLICT: module 09 suggests (a)(3) [U] — if the State proceeds under (a)(3) on a non-final order, check "
                  "for a § 5-7-2(a) certificate"),
        "calculator": ["noa"], "ledger": ["I-4", "AP-28", "AP-30"], "status": "ANNOTATION"},
    "defense_cross_appeal": {
        "route": ("Defendant may cross-appeal whenever the State appeals (§ 5-7-1(b)), under civil cross-appeal rules of "
                  "§ 5-6-38(a): notice within 15 days from service of the State's NOA. Survival if the State's appeal is "
                  "dismissed, and scope, are UNVERIFIED (AP-39) — if the ruling is independently appealable, consider a "
                  "separate protective appeal"),
        "calculator": [], "ledger": ["AP-21", "AP-25", "AP-39"], "status": "PRIMARY",
        "note": "15-day cross-appeal period runs from SERVICE of the State's NOA — not in ga_deadlines.py; compute by hand"},
    "missed_deadline": {
        "route": "§ 5-6-39.1 leave within 100 days after original period expired (NOT for discretionary applications); then 30 days",
        "calculator": ["oot_leave", "oot_postgrant"], "ledger": ["P-2", "V-6", "V-7"], "status": "ANNOTATION"},
}
PENDING = {"none", "mnt", "arrest_of_judgment", "plea_withdrawal"}
YN = {"yes", "no"}


def appellate_court(offense: str | None, death_notice: str | None = None, constitutional_question: str | None = None,
                    docket_date: str | None = None) -> dict:
    """Which appellate court hears a direct appeal (routing aid only — the NOA designation is the attorney's call)."""
    out = {"ledger": ["AP-22", "AP-23", "AP-24"], "warnings": []}
    if offense is None:
        return {**out, "status": "STOP", "reason": "offense of conviction required (--offense murder|other)"}
    if death_notice not in YN:
        return {**out, "status": "STOP", "reason": "death notice / death sentence status required (--death-notice yes|no)"}
    if death_notice == "yes":
        return {**out, "court": "Supreme Court of Georgia", "basis": "Ga. Const. art. VI, § VI, ¶ III(8) (death imposed or could be imposed)",
                "status": "PRIMARY"}
    if constitutional_question == "yes":
        out["warnings"].append("¶ II(1) exclusive jurisdiction assumes the constitutional question was raised and ruled on below [K] — confirm")
        return {**out, "court": "Supreme Court of Georgia", "basis": "Ga. Const. art. VI, § VI, ¶ II(1)", "status": "PROVISIONAL"}
    if constitutional_question not in YN:
        out["warnings"].append("constitutional-question status not supplied — SCOGA exclusive jurisdiction not evaluated")
    if offense != "murder":
        return {**out, "court": "Court of Appeals", "basis": "Ga. Const. art. VI, § V, ¶ III; § 15-3-3.1 [A]", "status": "PROVISIONAL"}
    if not docket_date:
        return {**out, "status": "STOP", "court_status": "COURT_UNRESOLVED",
                "reason": "non-death murder: expected docketing date required (--docket-date) — routing changes for cases docketed from July 1, 2027 (Coleman conc.)"}
    d = dt.date.fromisoformat(docket_date)
    if d < THORNTON_END_DOCKETING:
        out["warnings"].append("SCOGA hears non-death murder appeals by certiorari under the Thornton transfer order, not direct jurisdiction (Hart, 322 Ga. 1)")
        return {**out, "court": "Supreme Court of Georgia", "basis": "Thornton transfer order / certiorari (Hart 2025)", "status": "PROVISIONAL"}
    if d == THORNTON_END_DOCKETING:
        out["warnings"].append("Coleman conc. text says 'starting with cases docketed July 1, 2027' but n.8 says 'docketed after July 1, 2027' — exact boundary unresolved")
    if not THORNTON_ORDER_ISSUED:
        return {**out, "status": "STOP", "court_status": "COURT_UNRESOLVED", "expected": "Court of Appeals",
                "reason": "SCOGA implementing order rescinding the Thornton transfer order not yet recorded in the ledger — read it before designating the court"}
    return {**out, "court": "Court of Appeals", "basis": "SCOGA order rescinding Thornton transfer order (record in ledger)", "status": "PROVISIONAL"}


def classify(judgment: str, date: str | None = None, pending: str = "none") -> dict:
    if judgment not in ROUTES:
        return {"status": "STOP", "reason": f"unknown judgment type '{judgment}'", "known": sorted(ROUTES)}
    if pending not in PENDING:
        return {"status": "STOP", "reason": f"unknown pending motion '{pending}'"}
    r = dict(ROUTES[judgment])
    r["judgment"] = judgment
    r["warnings"] = []
    if r["status"] != "VERIFIED":
        r["warnings"].append(f"route authority status {r['status']} — attorney verification required")
    if r.pop("hb176_dependent", False):
        d = dt.date.fromisoformat(date) if date else None
        if HB176_EFFECTIVE is None or d is None:
            r["version_status"] = "VERSION_UNRESOLVED"
            r["warnings"].append("HB 176 effective date / judgment date not resolved — pre-amendment route may differ; counsel decides protective filings")
        elif d < HB176_EFFECTIVE:
            r["version_status"] = "PRE_HB176_JUDGMENT"
            r["route"] = ("Plea judgment entered before May 14, 2025 → direct appeal under the Murphy rule (Clark, 378 Ga. App. 111 n.1). "
                          "If pursued OUT OF TIME, Charles (S26A1046) applied (a)(5.3) without Murphy analysis — unsettled: file a protective "
                          "discretionary application within 30 days as well.")
            r["calculator"] = ["noa", "plea_appeal_application"]
            r["warnings"].append("H176-2 conflict (Charles vs Godfrey/Clark) — attorney decision")
        else:
            r["version_status"] = "HB176_APPLIES"
    if judgment == "guilty_plea" and pending == "plea_withdrawal":
        r["tolling"] = "UNRESOLVED (P-8)"
        r["protective_action"] = ("File the discretionary application within 30 days of the judgment regardless of the pending withdrawal motion; "
                                  "do not assume tolling (§ 5-6-35(d) lists only MNT/arrest/JNOV; § 17-7-93(d) tolls only limitations and speedy-trial demand). "
                                  "Trial-court jurisdiction to grant withdrawal after filing is UNRESOLVED — seek a ruling inside the 30 days if possible.")
    elif pending in {"mnt", "arrest_of_judgment"} and judgment == "conviction_after_trial":
        r["tolling"] = "NOA runs from disposition of timely motion (§ 5-6-38) [V — AP-21]"
    elif pending != "none":
        r["tolling"] = "NOT ESTABLISHED — treat original deadline as controlling"
    r["status"] = "PROVISIONAL" if r["status"] != "UNVERIFIED" else "STOP_RESEARCH"
    return r


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--judgment", required=True, help="|".join(sorted(ROUTES)))
    ap.add_argument("--date")
    ap.add_argument("--pending", default="none", help="|".join(sorted(PENDING)))
    ap.add_argument("--offense", help="murder|other — enables appellate-court routing")
    ap.add_argument("--death-notice", choices=sorted(YN), help="death sentence imposed or timely death notice given")
    ap.add_argument("--constitutional-question", choices=sorted(YN), help="constitutionality of a law drawn in question and ruled on below")
    ap.add_argument("--docket-date", help="expected appellate docketing date (YYYY-MM-DD), required for non-death murder")
    a = ap.parse_args(argv)
    r = classify(a.judgment, a.date, a.pending)
    if a.offense:
        r["court"] = appellate_court(a.offense, a.death_notice, a.constitutional_question, a.docket_date)
    print(json.dumps(r, indent=2, ensure_ascii=False))
    stop = r.get("status") in {"STOP", "STOP_RESEARCH"} or r.get("court", {}).get("status") == "STOP"
    return 2 if stop else 0


if __name__ == "__main__":
    sys.exit(main())
