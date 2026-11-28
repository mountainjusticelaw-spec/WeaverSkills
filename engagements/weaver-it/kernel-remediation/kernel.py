"""Weaver IT reference policy kernel: remediation Step 0.

Offline and synthetic. No credentials, network, tools or execution. The caller
must supply authenticated, authoritative state; this is not a security boundary.

Step 0 (adjudication of 2026-11-25, Amendment 1 and 3) restores the v0.1.0
validation invariants the remediation candidate dropped, hardens every validator
so container type, cardinality and primitive types are checked before any
comparison, membership test or hashing, keeps the candidate's cardinality-first
record check (WIR-009), separates review from worker routing and restores
review_gate with its limited meaning. Durable state, run-wide budgets,
receipts and the effect gateway are later steps (5A, 1, 2, 3, 5B).
"""
import hashlib
import json
import math
import re
from typing import NamedTuple

REVIEWER = 'independent-audit'
ROLES = frozenset(
    'strategy product architecture engineering frontend ai-agents security '
    'infrastructure data integration reliability it-operations research '
    'knowledge evaluation compliance independent-audit'.split())
WORKER_ROLES = ROLES - {REVIEWER}
EFFECTS = frozenset(('read', 'local-write', 'external-write', 'disclosure',
                     'deployment', 'destructive', 'financial'))
# Statuses a worker may report. Wave-level outcomes (failed, invalid-result,
# timeout, stale-discarded, budget-exhausted) are set by run_wave, never by a worker.
RESULT_STATUSES = frozenset(('complete', 'partial', 'blocked'))
HEX = re.compile(r'[0-9a-f]{64}\Z')
MAX_WORKERS = 3
MAX_CAPABILITIES = 64

# (characters, UTF-8 bytes). The character limit is checked first, so encoding
# never touches more than 4x the character limit.
IDENT = (256, 256)
ITEM = (512, 2048)
SUMMARY = (8000, 16000)
LIST_LIMIT = 16


def _string(x, limit=IDENT):
    chars, max_bytes = limit
    if type(x) is not str or not 0 < len(x) <= chars or not x.strip():
        return False
    try:
        encoded = x.encode('utf-8')  # lone surrogates raise here
    except UnicodeEncodeError:
        return False
    return len(encoded) <= max_bytes


def _strings(x, limit=ITEM, count=LIST_LIMIT):
    return type(x) is list and len(x) <= count and all(_string(s, limit) for s in x)


def _record(x, keys):
    # Container type and cardinality before anything else (WIR-009), then
    # primitive key types before any set construction or comparison.
    if type(x) is not dict or len(x) != len(keys):
        return False
    if not all(type(k) is str for k in x):
        return False
    return set(x) == set(keys)


def _ticket(x):
    return (_record(x, ('principal', 'workspace', 'generation'))
            and _string(x['principal']) and _string(x['workspace'])
            and type(x['generation']) is int and 0 <= x['generation'] < 2**63)


CAP_KEYS = ('tool', 'target', 'environment', 'effect')


def _cap(x):
    return (_record(x, CAP_KEYS) and all(_string(x[i]) for i in CAP_KEYS)
            and x['effect'] in EFFECTS)


def action_digest(fields):
    """Digest of the capability fields of an action, as the candidate defined it.

    It binds the digest to tool, target, environment and effect. It does not
    bind any external payload and is not an immutable receipt (WIR-004, Step 3).
    """
    payload = {k: fields[k] for k in CAP_KEYS}
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def _action(x):
    if not _record(x, (*CAP_KEYS, 'payload_sha256')):
        return False
    if not _cap({i: x[i] for i in CAP_KEYS}):
        return False
    digest = x['payload_sha256']
    if type(digest) is not str or HEX.fullmatch(digest) is None:
        return False
    return digest == action_digest(x)


def _number(x):
    return ((type(x) is int and -2**53 < x < 2**53)
            or (type(x) is float and math.isfinite(x) and abs(x) < 2**53))


def _approval(x):
    return (_record(x, ('ticket', 'action', 'expires_at', 'approval_id'))
            and _ticket(x['ticket']) and _action(x['action'])
            and _number(x['expires_at']) and _string(x['approval_id']))


def authorize(ticket, current, action, capabilities, approval, now):
    """Return a decision only. Pure: no state changes, never invokes a tool.

    Single use of an approval is a separate step (ApprovalLedger.consume here,
    a durable receipt store in Step 3).
    """
    if not (_ticket(ticket) and _ticket(current) and _action(action) and _number(now)
            and type(capabilities) is list and len(capabilities) <= MAX_CAPABILITIES
            and all(_cap(c) for c in capabilities)):
        return 'deny-invalid'
    if ticket != current:
        return 'deny-stale'
    if {i: action[i] for i in CAP_KEYS} not in capabilities:
        return 'deny-capability'
    if action['effect'] == 'read':
        return 'allow-read'
    if not _approval(approval):
        return 'approval-required'
    if approval['ticket'] != current or approval['action'] != action or approval['expires_at'] <= now:
        return 'approval-required'
    return 'approved-plan-only'


class ApprovalLedger:
    """In-memory, single-process record of consumed approval IDs.

    Keeps the candidate's sequential single-use behaviour outside the pure
    decision. Not durable, not concurrent-safe: WIR-005 stays open for Step 3.
    IDs are namespaced by principal and workspace.
    """

    def __init__(self):
        self._used = set()

    def consume(self, approval):
        if not _approval(approval):
            return False
        key = (approval['ticket']['principal'], approval['ticket']['workspace'],
               approval['approval_id'])
        if key in self._used:
            return False
        self._used.add(key)
        return True


class RoutePlan(NamedTuple):
    """Workers for one wave, and whether an independent review must follow.

    The reviewer is never a worker. Review runs as a separate, later phase over
    the frozen worker outputs (adjudication, Amendment 3).
    """
    worker_roles: tuple
    review_required: bool


def route(domains, *, complex_task, high_risk):
    """Validate a routing request. Flags are keyword-only and must be bool."""
    if type(complex_task) is not bool or type(high_risk) is not bool:
        raise ValueError('invalid routing request')
    if type(domains) is not list or not 1 <= len(domains) <= MAX_WORKERS:
        raise ValueError('invalid routing request')
    if not all(type(d) is str for d in domains):
        raise ValueError('invalid routing request')
    if any(d == REVIEWER for d in domains):
        raise ValueError('the reviewer cannot be a worker')
    if not all(d in WORKER_ROLES for d in domains) or len(set(domains)) != len(domains):
        raise ValueError('invalid routing request')
    if not complex_task and len(domains) > 1:
        raise ValueError('multiple roles require complex mode')
    return RoutePlan(tuple(domains), high_risk)


def accept_result(ticket, current, result, expected_agent):
    """Admit a worker result as an unverified result, or reject it.

    Workers only: the reviewer's output is not a worker result (Step 5B gives
    review its own path).
    """
    if not (_ticket(ticket) and _ticket(current) and ticket == current):
        return False
    if not (type(expected_agent) is str and expected_agent in WORKER_ROLES):
        return False
    if not _record(result, ('ticket', 'agent', 'status', 'evidence', 'summary', 'unknowns')):
        return False
    if not (_ticket(result['ticket']) and result['ticket'] == current):
        return False
    if not (type(result['agent']) is str and result['agent'] == expected_agent):
        return False
    if not (type(result['status']) is str and result['status'] in RESULT_STATUSES):
        return False
    if not (_strings(result['evidence']) and _string(result['summary'], SUMMARY)
            and _strings(result['unknowns'])):
        return False
    return result['status'] != 'complete' or len(result['evidence']) > 0


def review_gate(builder, reviewer, verdict, open_findings):
    """Policy predicate only: distinct IDs, an approve verdict, no open findings.

    The IDs are self-asserted. Passing this is not proof that an independent
    reviewer was authenticated or reviewed anything (V01R-009).
    """
    if not (_string(builder) and _string(reviewer) and type(verdict) is str
            and type(open_findings) is list):
        return False
    return builder != reviewer and verdict == 'approve' and len(open_findings) == 0


class Budget:
    """Sequential in-memory demonstration, not thread-safe or durable.

    A fresh object starts at zero, so it cannot hold a run-wide limit (WIR-001,
    Step 1 after the durable store of Step 5A).
    """

    LIMIT = 12

    def __init__(self):
        self._used = 0

    def reserve(self):
        if self._used >= self.LIMIT:
            raise ValueError('dispatch budget exhausted')
        self._used += 1
        return self._used

    def used(self):
        return self._used
