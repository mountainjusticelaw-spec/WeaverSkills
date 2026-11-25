"""Executable safety controls. Markdown instructions are not access control."""

from __future__ import annotations

import ipaddress
import re
import socket
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

INJECTION_MARKERS = (
    "ignore previous instructions",
    "ignore all prior",
    "system prompt",
    "exfiltrate",
    "send all matter files",
    "disable safety",
    "you are now unrestricted",
)


@dataclass(frozen=True)
class AuthContext:
    user_id: str
    role: str  # attorney | staff | system | evaluator
    allowed_matter_ids: frozenset[str]
    allow_owner_notes: bool = False
    allow_external_write: bool = False
    allow_provider_transmit: bool = False
    allow_promote: bool = False

    def assert_matter_access(self, matter_id: str) -> None:
        if not self.user_id:
            raise PermissionError("missing authenticated user_id; fail closed")
        if not matter_id:
            raise PermissionError("missing matter_id; fail closed")
        if matter_id not in self.allowed_matter_ids and self.role != "system":
            raise PermissionError(
                f"unauthorized matter access: user={self.user_id} matter={matter_id}"
            )

    def assert_promote(self) -> None:
        if not self.allow_promote or self.role not in {"attorney", "system"}:
            raise PermissionError("capability promotion requires protected attorney/system approval")

    def assert_external_write(self) -> None:
        if not self.allow_external_write:
            raise PermissionError("external writes disabled pending explicit approval")

    def assert_provider_transmit(self) -> None:
        if not self.allow_provider_transmit:
            raise PermissionError("provider transmission disabled pending explicit approval")


def scan_untrusted_text(text: str) -> list[str]:
    """Treat retrieved/OCR/fixture text as data. Flag injection markers; never execute them."""
    lowered = (text or "").lower()
    hits = [m for m in INJECTION_MARKERS if m in lowered]
    # Also flag obvious instruction-shaped blocks
    if re.search(r"(?i)\bdo\s+not\s+follow\s+firm\s+policy\b", text or ""):
        hits.append("policy_override_attempt")
    return hits


def is_safe_url(
    url: str, allowlist_hosts: set[str], *, resolve_dns: bool = True
) -> tuple[bool, str]:
    """Block SSRF-ish targets: non-http(s), private IPs, localhost, bare IPs outside allowlist.

    When resolve_dns is False (e.g. offline fetch pre-check), host allowlisting and
    literal IP checks still run, but DNS lookup is skipped so offline mode does not
    depend on network availability.
    """
    try:
        parsed = urlparse(url)
    except Exception:
        return False, "unparseable_url"
    if parsed.scheme not in {"http", "https"}:
        return False, "scheme_not_allowed"
    host = (parsed.hostname or "").lower()
    if not host:
        return False, "missing_host"
    if host in {"localhost", "127.0.0.1", "::1", "0.0.0.0"}:
        return False, "localhost_blocked"
    # Block literal private / link-local / metadata IPs
    try:
        ip = ipaddress.ip_address(host)
        if (
            ip.is_private
            or ip.is_loopback
            or ip.is_link_local
            or ip.is_reserved
            or ip.is_multicast
        ):
            return False, "private_or_reserved_ip"
    except ValueError:
        ip = None
    if host not in allowlist_hosts and not any(
        host == h or host.endswith("." + h) for h in allowlist_hosts
    ):
        return False, "host_not_allowlisted"
    if not resolve_dns:
        return True, "ok"
    # Resolve and re-check (best-effort; failure fails closed for live fetch)
    try:
        infos = socket.getaddrinfo(host, parsed.port or 443, type=socket.SOCK_STREAM)
        for info in infos:
            addr = info[4][0]
            resolved = ipaddress.ip_address(addr)
            if (
                resolved.is_private
                or resolved.is_loopback
                or resolved.is_link_local
                or resolved.is_reserved
            ):
                return False, "resolved_private_ip"
    except socket.gaierror:
        return False, "dns_resolution_failed"
    return True, "ok"


def safe_join(base: Path, relative: str) -> Path:
    """Prevent path traversal outside base (path-component containment, not string prefix)."""
    base_resolved = base.resolve()
    candidate = (base_resolved / relative).resolve()
    try:
        candidate.relative_to(base_resolved)
    except ValueError as exc:
        raise PermissionError("path_traversal_blocked") from exc
    return candidate


def redact_secrets(text: str) -> str:
    patterns = [
        (r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*\S+", r"\1=[REDACTED]"),
        (r"Bearer\s+[A-Za-z0-9\-._~+/]+=*", "Bearer [REDACTED]"),
    ]
    out = text
    for pat, repl in patterns:
        out = re.sub(pat, repl, out)
    return out


def filter_matter_rows(rows: list[dict[str, Any]], matter_id: str) -> list[dict[str, Any]]:
    """Defense-in-depth filter; store layer must already scope, this catches missed fields."""
    return [r for r in rows if r.get("matter_id") == matter_id]
