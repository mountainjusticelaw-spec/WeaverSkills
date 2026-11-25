"""Dependency graph: corrections mark dependent outputs stale and enqueue review."""

from __future__ import annotations

import json
import uuid
from typing import Any

from .db import Store, utcnow
from .security import AuthContext


def create_artifact(
    store: Store,
    auth: AuthContext,
    matter_id: str,
    kind: str,
    title: str,
    body: str,
    depends_on: list[str],
) -> dict[str, Any]:
    auth.assert_matter_access(matter_id)
    artifact_id = f"art_{uuid.uuid4().hex[:12]}"
    now = utcnow()
    with store.txn() as conn:
        conn.execute(
            "INSERT INTO artifacts(artifact_id, matter_id, kind, title, body, depends_on_json, "
            "status, version, created_at, updated_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                artifact_id,
                matter_id,
                kind,
                title,
                body,
                json.dumps(depends_on),
                "active",
                1,
                now,
                now,
            ),
        )
        store.audit(
            auth.user_id,
            "create_artifact",
            matter_id,
            {"artifact_id": artifact_id, "depends_on": depends_on},
            conn,
        )
    return {"artifact_id": artifact_id, "status": "active"}


def mark_authority_dependents_stale(
    store: Store,
    auth: AuthContext,
    authority_id: str,
    reason: str,
    *,
    require_matter_access: bool = True,
) -> dict[str, Any]:
    """Any artifact depending on authority_id becomes stale and enters review queue.

    Idempotent: artifacts already stale with an open queue row for the same reason
    are not re-queued.
    """
    if not require_matter_access:
        auth.assert_promote()
    stale_ids: list[str] = []
    skipped_already_queued: list[str] = []
    with store.txn() as conn:
        rows = conn.execute("SELECT * FROM artifacts").fetchall()
        for row in rows:
            deps = json.loads(row["depends_on_json"] or "[]")
            if authority_id not in deps:
                continue
            if require_matter_access:
                try:
                    auth.assert_matter_access(row["matter_id"])
                except PermissionError:
                    continue
            existing_q = conn.execute(
                "SELECT queue_id FROM review_queue "
                "WHERE artifact_id = ? AND reason = ? AND status = 'open'",
                (row["artifact_id"], reason),
            ).fetchone()
            if row["status"] == "stale" and existing_q:
                skipped_already_queued.append(row["artifact_id"])
                continue
            conn.execute(
                "UPDATE artifacts SET status = 'stale', updated_at = ? WHERE artifact_id = ?",
                (utcnow(), row["artifact_id"]),
            )
            if existing_q:
                skipped_already_queued.append(row["artifact_id"])
                continue
            qid = f"q_{uuid.uuid4().hex[:12]}"
            conn.execute(
                "INSERT INTO review_queue(queue_id, matter_id, artifact_id, reason, created_at, status) "
                "VALUES (?,?,?,?,?,?)",
                (qid, row["matter_id"], row["artifact_id"], reason, utcnow(), "open"),
            )
            stale_ids.append(row["artifact_id"])
        store.audit(
            auth.user_id,
            "mark_stale",
            None,
            {
                "authority_id": authority_id,
                "stale_artifacts": stale_ids,
                "skipped_already_queued": skipped_already_queued,
                "reason": reason,
            },
            conn,
        )
    return {
        "stale_artifacts": stale_ids,
        "skipped_already_queued": skipped_already_queued,
        "reason": reason,
    }


def list_review_queue(store: Store, auth: AuthContext, matter_id: str | None = None) -> list[dict]:
    with store._connect() as conn:
        if matter_id:
            auth.assert_matter_access(matter_id)
            rows = conn.execute(
                "SELECT * FROM review_queue WHERE matter_id = ? AND status = 'open'",
                (matter_id,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM review_queue WHERE status = 'open'"
            ).fetchall()
    out = []
    for r in rows:
        d = dict(r)
        if d.get("matter_id"):
            try:
                auth.assert_matter_access(d["matter_id"])
            except PermissionError:
                continue
        out.append(d)
    return out
