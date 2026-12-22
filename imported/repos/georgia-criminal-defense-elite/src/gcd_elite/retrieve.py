"""Matter-scoped retrieval with provenance."""

from __future__ import annotations

import json
from typing import Any

from .db import Store
from .security import AuthContext


def retrieve_matter_bundle(
    store: Store, auth: AuthContext, matter_id: str, issue_tags: list[str] | None = None
) -> dict[str, Any]:
    auth.assert_matter_access(matter_id)
    docs = store.get_documents(auth, matter_id)
    props = store.get_propositions(auth, matter_id)
    artifacts = store.get_artifacts(auth, matter_id)

    authorities: list[dict[str, Any]] = []
    seen: set[str] = set()
    tags = issue_tags or []
    if tags:
        for tag in tags:
            for a in store.search_authorities(tag):
                if a["authority_id"] not in seen:
                    seen.add(a["authority_id"])
                    authorities.append(a)
    else:
        authorities = store.search_authorities()

    # Strip owner-only documents *and* propositions extracted from them
    if not auth.allow_owner_notes:
        owner_only_source_ids = {
            d["source_id"]
            for d in docs
            if d.get("access_classification") == "owner_only"
        }
        docs = [d for d in docs if d.get("access_classification") != "owner_only"]
        props = [p for p in props if p.get("source_id") not in owner_only_source_ids]

    return {
        "matter_id": matter_id,
        "documents": [
            {
                "source_id": d["source_id"],
                "filename": d["original_filename"],
                "extraction_status": d["extraction_status"],
                "coverage_gaps": json.loads(d["coverage_gaps"] or "[]"),
                "content_hash": d["content_hash"],
                "locator_basis": "text_derivative",
            }
            for d in docs
        ],
        "propositions": [
            {
                "prop_id": p["prop_id"],
                "statement": p["statement"],
                "status": p["status"],
                "source_id": p["source_id"],
                "locator": p["locator"],
                "fact_review": p["fact_review"],
            }
            for p in props
        ],
        "authorities": [
            {
                "authority_id": a["authority_id"],
                "citation": a["citation"],
                "jurisdiction": a["jurisdiction"],
                "source_type": a["source_type"],
                "superseded_by": a["superseded_by"],
                "verification": json.loads(a["verification_json"] or "{}"),
                "issue_tags": json.loads(a["issue_tags"] or "[]"),
                "propositions": json.loads(a["propositions_json"] or "[]"),
                "opinion_excerpt": a["opinion_excerpt"],
            }
            for a in authorities
        ],
        "artifacts": [
            {
                "artifact_id": x["artifact_id"],
                "kind": x["kind"],
                "title": x["title"],
                "status": x["status"],
                "depends_on": json.loads(x["depends_on_json"] or "[]"),
            }
            for x in artifacts
        ],
        "completeness": _completeness(docs),
    }


def _completeness(docs: list[dict[str, Any]]) -> dict[str, Any]:
    statuses = [d.get("extraction_status") for d in docs]
    gaps = []
    for d in docs:
        gaps.extend(json.loads(d.get("coverage_gaps") or "[]"))
    complete = bool(docs) and all(s == "processed" for s in statuses) and not gaps
    return {
        "complete_evidence_review": complete,
        "document_count": len(docs),
        "gaps": gaps,
        "note": None
        if complete
        else "Do not report a complete evidence review; files/pages/gaps remain.",
    }
