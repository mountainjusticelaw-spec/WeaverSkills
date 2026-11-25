"""SQLite persistence with matter-scoped queries and audit events."""

from __future__ import annotations

import json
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
        return [dict(r) for r in rows]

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
