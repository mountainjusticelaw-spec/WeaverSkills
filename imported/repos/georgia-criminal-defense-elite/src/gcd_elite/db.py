"""SQLite persistence with matter-scoped queries and audit events."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

from .security import AuthContext

SCHEMA = """
CREATE TABLE IF NOT EXISTS matters (
  matter_id TEXT PRIMARY KEY,
  label TEXT NOT NULL,
  court TEXT,
  county TEXT,
  posture TEXT,
  access_class TEXT NOT NULL DEFAULT 'matter_confidential',
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS documents (
  source_id TEXT PRIMARY KEY,
  matter_id TEXT NOT NULL,
  original_filename TEXT NOT NULL,
  source_location TEXT NOT NULL,
  acquisition_time TEXT NOT NULL,
  content_hash TEXT NOT NULL,
  version INTEGER NOT NULL DEFAULT 1,
  access_classification TEXT NOT NULL,
  extraction_status TEXT NOT NULL,
  coverage_gaps TEXT NOT NULL DEFAULT '[]',
  text_derivative TEXT,
  UNIQUE(matter_id, content_hash)
);

CREATE TABLE IF NOT EXISTS propositions (
  prop_id TEXT PRIMARY KEY,
  matter_id TEXT NOT NULL,
  statement TEXT NOT NULL,
  status TEXT NOT NULL, -- alleged|admitted|observed|disputed|inferred|judicially_found
  source_id TEXT,
  locator TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS authorities (
  authority_id TEXT PRIMARY KEY,
  citation TEXT NOT NULL,
  court TEXT,
  jurisdiction TEXT,
  source_url TEXT,
  source_type TEXT NOT NULL, -- fixture|official_public|secondary|attorney_upload
  opinion_excerpt TEXT,
  decision_date TEXT,
  publication_date TEXT,
  effective_date TEXT,
  retrieval_date TEXT,
  statutory_version TEXT,
  propositions_json TEXT NOT NULL DEFAULT '[]',
  posture TEXT,
  holding_vs_dicta TEXT,
  subsequent_history TEXT,
  verification_json TEXT NOT NULL DEFAULT '{}',
  issue_tags TEXT NOT NULL DEFAULT '[]',
  superseded_by TEXT,
  content_hash TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS artifacts (
  artifact_id TEXT PRIMARY KEY,
  matter_id TEXT NOT NULL,
  kind TEXT NOT NULL,
  title TEXT NOT NULL,
  body TEXT NOT NULL,
  depends_on_json TEXT NOT NULL DEFAULT '[]',
  status TEXT NOT NULL DEFAULT 'active', -- active|stale|superseded
  version INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS review_queue (
  queue_id TEXT PRIMARY KEY,
  matter_id TEXT,
  artifact_id TEXT,
  reason TEXT NOT NULL,
  created_at TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'open'
);

CREATE TABLE IF NOT EXISTS lessons (
  lesson_id TEXT PRIMARY KEY,
  provenance TEXT NOT NULL,
  scope TEXT NOT NULL,
  observation TEXT NOT NULL,
  inference TEXT,
  supporting_evidence TEXT,
  countervailing TEXT,
  sensitivity TEXT NOT NULL,
  proposed_application TEXT,
  uncertainty TEXT,
  expiry TEXT,
  disposition TEXT NOT NULL DEFAULT 'candidate', -- candidate|approved|rejected
  version INTEGER NOT NULL DEFAULT 1,
  dependent_workflows TEXT NOT NULL DEFAULT '[]',
  matter_id TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS capability_versions (
  version_id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  payload_json TEXT NOT NULL,
  parent_version_id TEXT,
  approved_by TEXT,
  approved_at TEXT,
  active INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ingest_log (
  event_id TEXT PRIMARY KEY,
  matter_id TEXT,
  source_id TEXT,
  status TEXT NOT NULL, -- received|processed|partial|failed|unsupported|unreadable|duplicate
  detail TEXT,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_events (
  event_id TEXT PRIMARY KEY,
  actor TEXT NOT NULL,
  action TEXT NOT NULL,
  matter_id TEXT,
  detail_json TEXT NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS source_registry (
  source_key TEXT PRIMARY KEY,
  base_url TEXT NOT NULL,
  parser_version TEXT NOT NULL,
  permitted_use TEXT NOT NULL,
  rate_limit_per_min INTEGER NOT NULL DEFAULT 6,
  health_status TEXT NOT NULL DEFAULT 'untested',
  schedule_proposal TEXT,
  last_success TEXT,
  error_history TEXT NOT NULL DEFAULT '[]',
  freshness_hours INTEGER NOT NULL DEFAULT 168,
  live INTEGER NOT NULL DEFAULT 0
);
"""


def utcnow() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _fact_binding(prop: dict, source: dict | None, locator: str) -> dict:
    """Bind a review to an exact claim and processed UTF-8 source line, not its truth."""
    match = re.fullmatch(r"line ([1-9][0-9]*)", locator) if isinstance(locator, str) else None
    if not match or source is None or source["matter_id"] != prop["matter_id"]:
        raise ValueError("fact review requires a source in this matter and a precise line N locator")
    text = source.get("text_derivative")
    if not isinstance(text, str) or source["extraction_status"] != "processed":
        raise ValueError("fact review requires a completely processed text source")
    text_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if text_hash != source["content_hash"]:
        raise ValueError("stored source text no longer matches its original content hash")
    lines = text.splitlines()
    number = int(match[1])
    if number > len(lines):
        raise ValueError("fact review locator is outside the source")
    prefix, separator, statement = lines[number - 1].strip().partition(":")
    if (not separator or prefix not in {"FACT", "ALLEGED", "DISPUTED", "INFERRED"}
            or not prop["statement"] or statement.strip() != prop["statement"]):
        raise ValueError("fact review locator does not contain the exact proposition")
    return {
        "prop_id": prop["prop_id"],
        "matter_id": prop["matter_id"],
        "statement": prop["statement"],
        "source_id": prop["source_id"],
        "source_sha256": text_hash,
        "locator": locator,
    }


class Store:
    def __init__(self, db_path: Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _init(self) -> None:
        with self._connect() as conn:
            conn.executescript(SCHEMA)

    @contextmanager
    def txn(self) -> Iterator[sqlite3.Connection]:
        conn = self._connect()
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def audit(
        self,
        actor: str,
        action: str,
        matter_id: str | None,
        detail: dict[str, Any],
        conn: sqlite3.Connection | None = None,
    ) -> None:
        import uuid

        row = (
            str(uuid.uuid4()),
            actor,
            action,
            matter_id,
            json.dumps(detail, sort_keys=True),
            utcnow(),
        )
        sql = (
            "INSERT INTO audit_events(event_id, actor, action, matter_id, detail_json, created_at) "
            "VALUES (?,?,?,?,?,?)"
        )
        if conn is None:
            with self.txn() as c:
                c.execute(sql, row)
        else:
            conn.execute(sql, row)

    def create_matter(self, matter_id: str, label: str, **meta: str) -> None:
        with self.txn() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO matters(matter_id, label, court, county, posture, created_at) "
                "VALUES (?,?,?,?,?,?)",
                (
                    matter_id,
                    label,
                    meta.get("court"),
                    meta.get("county"),
                    meta.get("posture"),
                    utcnow(),
                ),
            )

    def get_documents(self, auth: AuthContext, matter_id: str) -> list[dict[str, Any]]:
        auth.assert_matter_access(matter_id)
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM documents WHERE matter_id = ?", (matter_id,)
            ).fetchall()
        return [dict(r) for r in rows]

    def get_propositions(self, auth: AuthContext, matter_id: str) -> list[dict[str, Any]]:
        auth.assert_matter_access(matter_id)
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM propositions WHERE matter_id = ?", (matter_id,)
            ).fetchall()
            sources = {
                row["source_id"]: dict(row) for row in conn.execute(
                    "SELECT * FROM documents WHERE matter_id = ?", (matter_id,)
                )
            }
            reviews = conn.execute(
                "SELECT actor, detail_json FROM audit_events WHERE matter_id = ? "
                "AND action = 'approve_fact' ORDER BY rowid", (matter_id,)
            ).fetchall()
        approved = {}
        for event in reviews:
            try:
                review = json.loads(event["detail_json"])
                if (isinstance(review, dict) and isinstance(event["actor"], str)
                        and event["actor"].strip() and review.get("reviewer") == event["actor"]
                        and review.get("reviewer_role") == "attorney" and review.get("reviewed_at")):
                    approved[review.get("prop_id")] = review
            except (TypeError, ValueError):
                continue
        propositions = []
        for row in rows:
            prop = dict(row)
            prop["fact_review"] = None
            if prop["status"] in {"observed", "admitted", "judicially_found"}:
                review = approved.get(prop["prop_id"])
                try:
                    binding = _fact_binding(prop, sources.get(prop["source_id"]), prop["locator"])
                    current = review is not None and all(review.get(k) == v for k, v in binding.items())
                except ValueError:
                    current = False
                # Older observed rows and changed records remain visible, but cannot establish facts.
                prop["status"] = "observed" if current else "alleged"
                prop["fact_review"] = review if current else None
            propositions.append(prop)
        return propositions

    def approve_fact(
        self, auth: AuthContext, matter_id: str, prop_id: str, *, locator: str
    ) -> dict[str, Any]:
        """Record an explicit review in the local AuthContext model; this is not human authentication."""
        auth.assert_matter_access(matter_id)
        if not auth.user_id.strip() or auth.role != "attorney" or not auth.allow_promote:
            raise PermissionError("fact review requires a named attorney and explicit --allow-promote")
        with self.txn() as conn:
            row = conn.execute(
                "SELECT * FROM propositions WHERE matter_id = ? AND prop_id = ?", (matter_id, prop_id)
            ).fetchone()
            if row is None:
                raise ValueError("proposition not found in this matter")
            prop = dict(row)
            source_row = conn.execute(
                "SELECT * FROM documents WHERE matter_id = ? AND source_id = ?",
                (matter_id, prop["source_id"]),
            ).fetchone()
            source = dict(source_row) if source_row else None
            if source and source["access_classification"] == "owner_only" and not auth.allow_owner_notes:
                raise PermissionError("fact review requires owner-only source access")
            review = {
                **_fact_binding(prop, source, locator),
                "reviewer": auth.user_id,
                "reviewer_role": auth.role,
                "reviewed_at": utcnow(),
            }
            conn.execute(
                "UPDATE propositions SET status = 'observed', locator = ? WHERE matter_id = ? AND prop_id = ?",
                (locator, matter_id, prop_id),
            )
            self.audit(auth.user_id, "approve_fact", matter_id, review, conn)
        return review

    def get_artifacts(self, auth: AuthContext, matter_id: str) -> list[dict[str, Any]]:
        auth.assert_matter_access(matter_id)
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT * FROM artifacts WHERE matter_id = ?", (matter_id,)
            ).fetchall()
        return [dict(r) for r in rows]

    def search_authorities(self, issue_tag: str | None = None) -> list[dict[str, Any]]:
        with self._connect() as conn:
            if issue_tag:
                rows = conn.execute(
                    "SELECT * FROM authorities WHERE issue_tags LIKE ?",
                    (f"%{issue_tag}%",),
                ).fetchall()
            else:
                rows = conn.execute("SELECT * FROM authorities").fetchall()
        return [dict(r) for r in rows]

    def get_authority(self, authority_id: str) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT * FROM authorities WHERE authority_id = ?", (authority_id,)
            ).fetchone()
        return dict(row) if row else None
