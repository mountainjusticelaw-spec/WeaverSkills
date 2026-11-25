"""Allowlisted public-source fetch with SSRF protections.

Successful URL retrieval is NOT proof of good law.
"""

from __future__ import annotations

import hashlib
import json
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from .db import Store, utcnow
from .security import AuthContext, is_safe_url


def load_allowlist(config_path: Path) -> set[str]:
    data = json.loads(Path(config_path).read_text(encoding="utf-8"))
    return set(data.get("allowlist_hosts") or [])


class _AllowlistRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Validate each redirect target against the allowlist before following it."""

    def __init__(self, allowlist_hosts: set[str]):
        super().__init__()
        self.allowlist_hosts = allowlist_hosts

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        ok, reason = is_safe_url(newurl, self.allowlist_hosts)
        if not ok:
            raise urllib.error.HTTPError(
                newurl,
                code,
                f"redirect_blocked:{reason}",
                headers,
                fp,
            )
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_url(
    url: str,
    allowlist_hosts: set[str],
    *,
    timeout: float = 20.0,
    max_bytes: int = 2_000_000,
    offline: bool = False,
) -> dict[str, Any]:
    # Offline mode still enforces scheme/host allowlisting, but skips DNS so a
    # network outage cannot mask the offline_mode result.
    ok, reason = is_safe_url(url, allowlist_hosts, resolve_dns=not offline)
    if not ok:
        return {"ok": False, "error": reason, "url": url}
    if offline:
        return {"ok": False, "error": "offline_mode", "url": url}
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "gcd-elite-local/0.1 (+attorney-supervised; research)"},
        method="GET",
    )
    opener = urllib.request.build_opener(_AllowlistRedirectHandler(allowlist_hosts))
    try:
        with opener.open(req, timeout=timeout) as resp:  # noqa: S310 — allowlisted + redirect-checked
            final = resp.geturl()
            ok2, reason2 = is_safe_url(final, allowlist_hosts)
            if not ok2:
                return {
                    "ok": False,
                    "error": f"redirect_blocked:{reason2}",
                    "url": url,
                    "final": final,
                }
            chunks = []
            total = 0
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    return {"ok": False, "error": "response_too_large", "url": url}
                chunks.append(chunk)
            body = b"".join(chunks)
            return {
                "ok": True,
                "url": url,
                "final": final,
                "status": getattr(resp, "status", 200),
                "content_type": resp.headers.get("Content-Type"),
                "bytes": len(body),
                "sha256_prefix": hashlib.sha256(body).hexdigest()[:16],
                "retrieved_at": utcnow(),
                "note": "Retrieval evidence only; not legal verification or good-law certification.",
            }
    except urllib.error.HTTPError as e:
        detail = str(e.reason) if e.reason else f"http_{e.code}"
        if "redirect_blocked" in detail:
            return {"ok": False, "error": detail, "url": url, "final": e.url}
        return {"ok": False, "error": f"http_{e.code}", "url": url}
    except Exception as e:  # network variability
        return {"ok": False, "error": type(e).__name__, "url": url}


def register_source(store: Store, auth: AuthContext, record: dict[str, Any]) -> None:
    with store.txn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO source_registry(source_key, base_url, parser_version, "
            "permitted_use, rate_limit_per_min, health_status, schedule_proposal, "
            "last_success, error_history, freshness_hours, live) "
            "VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                record["source_key"],
                record["base_url"],
                record.get("parser_version", "1"),
                record.get("permitted_use", "public_research"),
                record.get("rate_limit_per_min", 6),
                record.get("health_status", "untested"),
                record.get("schedule_proposal"),
                record.get("last_success"),
                json.dumps(record.get("error_history", [])),
                record.get("freshness_hours", 168),
                1 if record.get("live") else 0,
            ),
        )
        store.audit(auth.user_id, "register_source", None, record, conn)
