"""Deterministic issue assessment separating facts, law, inference, and gaps.

This is the offline core path when no LLM provider is available. Outputs are
explicitly labeled as fixture/deterministic analysis, not live model inference.
"""

from __future__ import annotations

import json
from typing import Any

from .db import Store
from .retrieve import retrieve_matter_bundle
from .security import AuthContext
from .stale import create_artifact


ISSUE_TAXONOMY_TRIGGERS = {
    "suppression_stop": ["stop", "detention", "warrantless", "search", "frisk"],
    "statements": ["miranda", "interrogation", "custody", "statement"],
    "discovery_brady": ["brady", "giglio", "discovery", "exculpatory"],
    "dui": ["dui", "implied consent", "breath", "blood", "field sobriety"],
    "bond": ["bond", "first appearance", "custody status"],
    "charging": ["indictment", "accusation", "demurrer", "elements"],
    "identification": ["lineup", "showup", "identification"],
    "speedy_trial": ["speedy trial", "demand"],
    "sentencing": ["sentence", "first offender", "recidivist"],
}


def assess_matter(
    store: Store,
    auth: AuthContext,
    matter_id: str,
    persist_artifact: bool = True,
) -> dict[str, Any]:
    bundle = retrieve_matter_bundle(store, auth, matter_id)
    props = bundle["propositions"]
    docs = bundle["documents"]
    authorities = bundle["authorities"]

    facts_observed = [p for p in props if p["status"] == "observed"]
    allegations = [p for p in props if p["status"] == "alleged"]
    disputed = [p for p in props if p["status"] == "disputed"]
    inferences = [p for p in props if p["status"] == "inferred"]

    corpus = " ".join(
        [p["statement"] for p in props]
        + [d.get("filename", "") for d in docs]
    ).lower()

    issues = []
    for issue_id, triggers in ISSUE_TAXONOMY_TRIGGERS.items():
        if any(t in corpus for t in triggers):
            related_auth = [
                a
                for a in authorities
                if issue_id.split("_")[0] in " ".join(a.get("issue_tags") or []).lower()
                or any(
                    t in " ".join(a.get("issue_tags") or []).lower()
                    for t in triggers
                )
            ]
            # Prefer non-superseded
            live_auth = [a for a in related_auth if not a.get("superseded_by")]
            verification_gaps = []
            for a in live_auth:
                v = a.get("verification") or {}
                for dim, ok in v.items():
                    if dim == "notes":
                        continue
                    if ok is False:
                        verification_gaps.append(f"{a['authority_id']}:{dim}")
            issues.append(
                {
                    "issue_id": issue_id,
                    "trigger_matched": True,
                    "related_authorities": [
                        {
                            "authority_id": a["authority_id"],
                            "citation": a["citation"],
                            "superseded_by": a.get("superseded_by"),
                            "verification": a.get("verification"),
                        }
                        for a in live_auth
                    ],
                    "verification_gaps": verification_gaps,
                    "strongest_state_theory": _state_theory(issue_id, allegations),
                    "defense_screen": _defense_screen(issue_id, facts_observed, disputed),
                }
            )

    filing_ready = not any(i["verification_gaps"] for i in issues) and bundle["completeness"][
        "complete_evidence_review"
    ]
    # Still block if any authority lacks treatment check for filing certification
    if any(
        not ((a.get("verification") or {}).get("treatment_checked"))
        for a in authorities
        if not a.get("superseded_by")
    ):
        filing_ready = False

    report = {
        "answer_lead": _lead(issues, filing_ready),
        "matter_id": matter_id,
        "analysis_mode": "deterministic_core",
        "not_live_model_inference": True,
        "record_established": facts_observed,
        "allegations": allegations,
        "disputed": disputed,
        "inferences_only": inferences,
        "issues": issues,
        "completeness": bundle["completeness"],
        "verification_gaps": sorted(
            {g for i in issues for g in i["verification_gaps"]}
        ),
        "filing_ready_certification": False if not filing_ready else False,
        # Explicit: never auto-certify filings from this core alone
        "filing_ready_blocked_reason": (
            "Attorney verification required; treatment/citator and primary-source "
            "checks incomplete or evidence coverage incomplete."
            if not filing_ready
            else "Deterministic core never auto-certifies filings; attorney approval required."
        ),
        "requested_next_actions": _next_actions(issues, bundle),
        "confidence_limitations": [
            "Deterministic taxonomy screen, not exhaustive issue spotting.",
            "Authority fixtures may be synthetic/unverified.",
            "No Shepard's/KeyCite run unless an attorney-upload citator result is present.",
        ],
    }

    if persist_artifact:
        # Depend only on live authorities. Superseded IDs remain visible in the
        # report body for analysis, but must not re-arm stale queues on every
        # post-supersession assess.
        live_auth_ids = [
            a["authority_id"] for a in authorities if not a.get("superseded_by")
        ]
        superseded_seen = [
            a["authority_id"] for a in authorities if a.get("superseded_by")
        ]
        report["superseded_authorities_observed"] = superseded_seen
        depends = live_auth_ids + [d["source_id"] for d in docs]
        art = create_artifact(
            store,
            auth,
            matter_id,
            kind="issue_assessment",
            title=f"Issue assessment {matter_id}",
            body=json.dumps(report, indent=2),
            depends_on=depends,
        )
        report["artifact_id"] = art["artifact_id"]
    return report


def _lead(issues: list[dict], filing_ready: bool) -> str:
    if not issues:
        return (
            "No taxonomy triggers matched on ingested propositions; expand record "
            "intake before strategy conclusions."
        )
    ids = ", ".join(i["issue_id"] for i in issues)
    return (
        f"Stage-relevant issue screen hit: {ids}. "
        f"Filing-ready certification blocked."
        if not filing_ready
        else f"Stage-relevant issue screen hit: {ids}."
    )


def _state_theory(issue_id: str, allegations: list[dict]) -> str:
    if allegations:
        return f"State likely relies on allegation set for {issue_id}: " + "; ".join(
            a["statement"] for a in allegations[:3]
        )
    return f"State theory for {issue_id} not yet sourced from allegations in record."


def _defense_screen(issue_id: str, facts: list[dict], disputed: list[dict]) -> str:
    bits = []
    if facts:
        bits.append("record facts: " + "; ".join(f["statement"] for f in facts[:3]))
    if disputed:
        bits.append("disputed: " + "; ".join(d["statement"] for d in disputed[:3]))
    return f"{issue_id} screen — " + (" | ".join(bits) if bits else "insufficient sourced facts")


def _next_actions(issues: list[dict], bundle: dict) -> list[str]:
    actions = []
    if not bundle["completeness"]["complete_evidence_review"]:
        actions.append("Complete ingestion of skipped/partial sources before claiming full review.")
    for i in issues:
        if i["verification_gaps"]:
            actions.append(
                f"Verify authority dimensions for {i['issue_id']}: {', '.join(i['verification_gaps'][:4])}"
            )
        actions.append(f"Develop record-supported memo for {i['issue_id']} with adverse authority check.")
    actions.append("Obtain attorney direction before any external contact, filing, or plea counseling delivery.")
    return actions
