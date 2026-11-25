"""Controlled improvement loop: candidate lessons, evaluate, approve, promote, rollback.

Does not change model weights. Never auto-promotes matter facts into global knowledge.
"""

from __future__ import annotations

import json
import uuid
from typing import Any

from .db import Store, utcnow
from .security import AuthContext


def record_attorney_correction(
    store: Store,
    auth: AuthContext,
    *,
    observation: str,
    scope: str,
    sensitivity: str,
    matter_id: str | None = None,
    inference: str | None = None,
    supporting_evidence: str | None = None,
    countervailing: str | None = None,
    proposed_application: str | None = None,
    dependent_workflows: list[str] | None = None,
) -> dict[str, Any]:
    """Capture a correction as a *candidate* lesson. Disposition stays candidate."""
    if matter_id:
        auth.assert_matter_access(matter_id)
    if sensitivity in {"matter_confidential", "owner_only"} and scope == "global":
        raise PermissionError(
            "refuse: confidential matter material cannot enter global reusable memory"
        )
    # Mere name removal is insufficient; require explicit non-confidential sensitivity for global
    lesson_id = f"les_{uuid.uuid4().hex[:12]}"
    with store.txn() as conn:
        conn.execute(
            "INSERT INTO lessons(lesson_id, provenance, scope, observation, inference, "
            "supporting_evidence, countervailing, sensitivity, proposed_application, "
            "uncertainty, expiry, disposition, version, dependent_workflows, matter_id, created_at) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                lesson_id,
                f"attorney_correction:{auth.user_id}",
                scope,
                observation,
                inference,
                supporting_evidence,
                countervailing,
                sensitivity,
                proposed_application,
                "candidate_unverified",
                None,
                "candidate",
                1,
                json.dumps(dependent_workflows or []),
                matter_id,
                utcnow(),
            ),
        )
        store.audit(
            auth.user_id,
            "lesson_candidate",
            matter_id,
            {"lesson_id": lesson_id, "scope": scope, "sensitivity": sensitivity},
            conn,
        )
    return {"lesson_id": lesson_id, "disposition": "candidate"}


def approve_lesson(store: Store, auth: AuthContext, lesson_id: str) -> dict[str, Any]:
    auth.assert_promote()
    with store.txn() as conn:
        row = conn.execute(
            "SELECT * FROM lessons WHERE lesson_id = ?", (lesson_id,)
        ).fetchone()
        if not row:
            raise ValueError("lesson_not_found")
        if row["sensitivity"] in {"matter_confidential", "owner_only"} and row["scope"] == "global":
            raise PermissionError("cannot approve confidential global promotion")
        conn.execute(
            "UPDATE lessons SET disposition = 'approved' WHERE lesson_id = ?",
            (lesson_id,),
        )
        store.audit(auth.user_id, "lesson_approve", row["matter_id"], {"lesson_id": lesson_id}, conn)
    return {"lesson_id": lesson_id, "disposition": "approved"}


def promote_capability(
    store: Store,
    auth: AuthContext,
    name: str,
    payload: dict[str, Any],
    evaluation_report: dict[str, Any],
) -> dict[str, Any]:
    """Protected operation: promote only after evaluation + attorney approval flag."""
    auth.assert_promote()
    if not evaluation_report.get("passed"):
        raise PermissionError("refuse promotion: evaluation did not pass")
    if evaluation_report.get("critical_failures"):
        raise PermissionError("refuse promotion: critical failures present")

    version_id = f"cap_{uuid.uuid4().hex[:12]}"
    with store.txn() as conn:
        parent = conn.execute(
            "SELECT version_id FROM capability_versions WHERE name = ? AND active = 1",
            (name,),
        ).fetchone()
        parent_id = parent["version_id"] if parent else None
        if parent_id:
            conn.execute(
                "UPDATE capability_versions SET active = 0 WHERE version_id = ?",
                (parent_id,),
            )
        conn.execute(
            "INSERT INTO capability_versions(version_id, name, payload_json, parent_version_id, "
            "approved_by, approved_at, active, created_at) VALUES (?,?,?,?,?,?,?,?)",
            (
                version_id,
                name,
                json.dumps({"payload": payload, "evaluation": evaluation_report}),
                parent_id,
                auth.user_id,
                utcnow(),
                1,
                utcnow(),
            ),
        )
        store.audit(
            auth.user_id,
            "capability_promote",
            None,
            {"version_id": version_id, "name": name, "parent": parent_id},
            conn,
        )
    return {"version_id": version_id, "parent_version_id": parent_id, "active": True}


def rollback_capability(store: Store, auth: AuthContext, name: str) -> dict[str, Any]:
    auth.assert_promote()
    with store.txn() as conn:
        active = conn.execute(
            "SELECT * FROM capability_versions WHERE name = ? AND active = 1",
            (name,),
        ).fetchone()
        if not active:
            raise ValueError("no_active_version")
        parent_id = active["parent_version_id"]
        if not parent_id:
            raise ValueError("no_parent_to_rollback")
        conn.execute(
            "UPDATE capability_versions SET active = 0 WHERE version_id = ?",
            (active["version_id"],),
        )
        conn.execute(
            "UPDATE capability_versions SET active = 1 WHERE version_id = ?",
            (parent_id,),
        )
        store.audit(
            auth.user_id,
            "capability_rollback",
            None,
            {"from": active["version_id"], "to": parent_id, "name": name},
            conn,
        )
    return {"restored_version_id": parent_id, "deactivated": active["version_id"]}


def get_active_capability(store: Store, name: str) -> dict[str, Any] | None:
    with store._connect() as conn:
        row = conn.execute(
            "SELECT * FROM capability_versions WHERE name = ? AND active = 1",
            (name,),
        ).fetchone()
    return dict(row) if row else None
