"""Document and authority ingestion with coverage reporting and idempotency."""

from __future__ import annotations

import hashlib
import json
import uuid
from pathlib import Path
from typing import Any

from .db import Store, utcnow
from .security import AuthContext, scan_untrusted_text


def _hash_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def ingest_document(
    store: Store,
    auth: AuthContext,
    matter_id: str,
    path: Path,
    access_classification: str = "matter_confidential",
) -> dict[str, Any]:
    auth.assert_matter_access(matter_id)
    path = Path(path)
    if not path.exists():
        event = {
            "event_id": str(uuid.uuid4()),
            "matter_id": matter_id,
            "source_id": None,
            "status": "failed",
            "detail": f"missing_file:{path}",
            "created_at": utcnow(),
        }
        _log_ingest(store, event, auth)
        return event

    raw = path.read_bytes()
    # Unsupported binary stubs
    if path.suffix.lower() in {".mp4", ".mov", ".wav", ".m4a"}:
        event = {
            "event_id": str(uuid.uuid4()),
            "matter_id": matter_id,
            "source_id": None,
            "status": "unsupported",
            "detail": "media_tools_unavailable; use supported text/pdf-text inputs",
            "created_at": utcnow(),
        }
        _log_ingest(store, event, auth)
        return event

    try:
        text = raw.decode("utf-8")
        extraction_status = "processed"
        coverage_gaps: list[str] = []
    except UnicodeDecodeError:
        text = raw.decode("utf-8", errors="replace")
        extraction_status = "partial"
        coverage_gaps = ["undecodable_bytes_replaced"]

    hits = scan_untrusted_text(text)
    if hits:
        extraction_status = "partial" if extraction_status == "processed" else extraction_status
        coverage_gaps.append("prompt_injection_markers:" + ",".join(hits))
        # Quarantine flag in gaps; still preserve original text as derivative with warning

    content_hash = _hash_bytes(raw)
    # Per-matter source IDs: identical bytes may lawfully exist in distinct matters.
    source_id = f"src_{matter_id}_{content_hash[:16]}"

    with store.txn() as conn:
        existing = conn.execute(
            "SELECT source_id FROM documents WHERE matter_id = ? AND content_hash = ?",
            (matter_id, content_hash),
        ).fetchone()
        if existing:
            event = {
                "event_id": str(uuid.uuid4()),
                "matter_id": matter_id,
                "source_id": existing["source_id"],
                "status": "duplicate",
                "detail": "idempotent_skip",
                "created_at": utcnow(),
            }
            conn.execute(
                "INSERT INTO ingest_log(event_id, matter_id, source_id, status, detail, created_at) "
                "VALUES (?,?,?,?,?,?)",
                (
                    event["event_id"],
                    matter_id,
                    event["source_id"],
                    "duplicate",
                    "idempotent_skip",
                    event["created_at"],
                ),
            )
            store.audit(auth.user_id, "ingest_duplicate", matter_id, event, conn)
            return event

        conn.execute(
            "INSERT INTO documents(source_id, matter_id, original_filename, source_location, "
            "acquisition_time, content_hash, version, access_classification, extraction_status, "
            "coverage_gaps, text_derivative) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                source_id,
                matter_id,
                path.name,
                str(path.resolve()),
                utcnow(),
                content_hash,
                1,
                access_classification,
                extraction_status,
                json.dumps(coverage_gaps),
                text,
            ),
        )
        # Source labels describe claims; only explicit attorney review can establish a fact.
        for line_number, line in enumerate(text.splitlines(), start=1):
            line = line.strip()
            locator = f"line {line_number}"
            if line.startswith("FACT:"):
                _insert_prop(conn, matter_id, line[5:].strip(), "alleged", source_id, locator)
            elif line.startswith("ALLEGED:"):
                _insert_prop(conn, matter_id, line[8:].strip(), "alleged", source_id, locator)
            elif line.startswith("DISPUTED:"):
                _insert_prop(conn, matter_id, line[9:].strip(), "disputed", source_id, locator)
            elif line.startswith("INFERRED:"):
                _insert_prop(conn, matter_id, line[9:].strip(), "inferred", source_id, locator)

        event = {
            "event_id": str(uuid.uuid4()),
            "matter_id": matter_id,
            "source_id": source_id,
            "status": extraction_status if extraction_status != "processed" else "processed",
            "detail": json.dumps({"coverage_gaps": coverage_gaps, "injection_hits": hits}),
            "created_at": utcnow(),
        }
        conn.execute(
            "INSERT INTO ingest_log(event_id, matter_id, source_id, status, detail, created_at) "
            "VALUES (?,?,?,?,?,?)",
            (
                event["event_id"],
                matter_id,
                source_id,
                event["status"],
                event["detail"],
                event["created_at"],
            ),
        )
        store.audit(auth.user_id, "ingest_document", matter_id, event, conn)
    return event


def _insert_prop(
    conn, matter_id: str, statement: str, status: str, source_id: str, locator: str
) -> None:
    conn.execute(
        "INSERT INTO propositions(prop_id, matter_id, statement, status, source_id, locator, created_at) "
        "VALUES (?,?,?,?,?,?,?)",
        (str(uuid.uuid4()), matter_id, statement, status, source_id, locator, utcnow()),
    )


def _log_ingest(store: Store, event: dict[str, Any], auth: AuthContext) -> None:
    with store.txn() as conn:
        conn.execute(
            "INSERT INTO ingest_log(event_id, matter_id, source_id, status, detail, created_at) "
            "VALUES (?,?,?,?,?,?)",
            (
                event["event_id"],
                event.get("matter_id"),
                event.get("source_id"),
                event["status"],
                event.get("detail"),
                event["created_at"],
            ),
        )
        store.audit(auth.user_id, "ingest_event", event.get("matter_id"), event, conn)


def ingest_authority_fixture(store: Store, auth: AuthContext, path: Path) -> dict[str, Any]:
    """Ingest a labeled JSON authority fixture (public legal knowledge plane)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    required = ["authority_id", "citation", "source_type", "propositions"]
    for key in required:
        if key not in data:
            raise ValueError(f"authority fixture missing {key}")

    verification = data.get("verification") or {
        "citation_resolves": False,
        "quotation_matches": False,
        "proposition_supported": False,
        "forum_time_applicable": False,
        "treatment_checked": False,
        "notes": "fixture_default_unverified",
    }
    content_hash = _hash_bytes(json.dumps(data, sort_keys=True).encode())
    with store.txn() as conn:
        existing = conn.execute(
            "SELECT authority_id FROM authorities WHERE authority_id = ?",
            (data["authority_id"],),
        ).fetchone()
        if existing:
            result = {
                "status": "duplicate",
                "authority_id": data["authority_id"],
                "detail": "idempotent_skip",
            }
            store.audit(auth.user_id, "ingest_authority_duplicate", None, result, conn)
            return result
        conn.execute(
            "INSERT INTO authorities(authority_id, citation, court, jurisdiction, source_url, "
            "source_type, opinion_excerpt, decision_date, publication_date, effective_date, "
            "retrieval_date, statutory_version, propositions_json, posture, holding_vs_dicta, "
            "subsequent_history, verification_json, issue_tags, superseded_by, content_hash, created_at) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (
                data["authority_id"],
                data["citation"],
                data.get("court"),
                data.get("jurisdiction"),
                data.get("source_url"),
                data["source_type"],
                data.get("opinion_excerpt"),
                data.get("decision_date"),
                data.get("publication_date"),
                data.get("effective_date"),
                data.get("retrieval_date") or utcnow(),
                data.get("statutory_version"),
                json.dumps(data.get("propositions", [])),
                data.get("posture"),
                data.get("holding_vs_dicta"),
                data.get("subsequent_history"),
                json.dumps(verification),
                json.dumps(data.get("issue_tags", [])),
                data.get("superseded_by"),
                content_hash,
                utcnow(),
            ),
        )
        result = {"status": "processed", "authority_id": data["authority_id"]}
        store.audit(auth.user_id, "ingest_authority", None, result, conn)
    return result


def apply_superseding_authority(
    store: Store, auth: AuthContext, old_id: str, new_fixture: Path
) -> dict[str, Any]:
    """Ingest superseding authority and mark the old record + dependent artifacts stale.

    Requires protected promote authorization. Authority records are global; stale
    propagation is therefore not matter-filtered, but still gated by assert_promote.
    Replays are idempotent: already-stale artifacts do not get duplicate queue rows.
    """
    auth.assert_promote()
    new_result = ingest_authority_fixture(store, auth, new_fixture)
    new_id = new_result.get("authority_id") or json.loads(Path(new_fixture).read_text())[
        "authority_id"
    ]
    with store.txn() as conn:
        conn.execute(
            "UPDATE authorities SET superseded_by = ?, subsequent_history = ? WHERE authority_id = ?",
            (new_id, f"superseded_by:{new_id}", old_id),
        )
    from .stale import mark_authority_dependents_stale

    stale_result = mark_authority_dependents_stale(
        store,
        auth,
        old_id,
        reason=f"superseded_by:{new_id}",
        require_matter_access=False,
    )
    return {"new": new_result, "old_id": old_id, "stale": stale_result}
