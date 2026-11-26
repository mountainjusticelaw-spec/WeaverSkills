"""Offline reference policy kernel. No credentials, network, tools or execution.
Caller must provide authenticated, authoritative state; this is not a security boundary.
"""
import math, re, hashlib, json

ROLES=frozenset('strategy product architecture engineering frontend ai-agents security infrastructure data integration reliability it-operations research knowledge evaluation compliance independent-audit'.split())
EFFECTS=frozenset(('read','local-write','external-write','disclosure','deployment','destructive','financial'))
HEX=re.compile(r'[0-9a-f]{64}\Z')

def _string(x,n=256): return type(x) is str and 0<len(x)<=n and bool(x.strip())

def _record(x,keys):
    # Cardinality check before any set construction to bound allocation
    if type(x) is not dict or len(x) != len(keys):
        return False
    return set(x) == set(keys)

def _ticket(x): return _record(x,('principal','workspace','generation')) and _string(x['principal']) and _string(x['workspace']) and type(x['generation']) is int and 0<=x['generation']<2**63

CAP_KEYS=('tool','target','environment','effect')
def _cap(x): return _record(x,CAP_KEYS) and all(_string(x[i]) for i in CAP_KEYS) and x['effect'] in EFFECTS

def _canonical_payload(action):
    payload = {k: action[k] for k in CAP_KEYS}
    return json.dumps(payload, sort_keys=True, separators=(',', ':')).encode()

def _action(x):
    if not _record(x,(*CAP_KEYS,'payload_sha256')): return False
    if not _cap({i:x[i] for i in CAP_KEYS}): return False
    if type(x['payload_sha256']) is not str or HEX.fullmatch(x['payload_sha256']) is None: return False
    expected = hashlib.sha256(_canonical_payload(x)).hexdigest()
    return expected == x['payload_sha256']

def _number(x): return (type(x) is int and -2**53<x<2**53) or (type(x) is float and math.isfinite(x) and abs(x)<2**53)

# Simple in-memory single-use approval tracker (reference only; not durable)
_used_approvals = set()

def authorize(ticket,current,action,capabilities,approval,now):
    """Returns a decision only. Never invokes a tool, even when approved."""
    if not (_ticket(ticket) and _ticket(current) and _action(action) and _number(now) and type(capabilities) is list and len(capabilities)<=64 and all(_cap(c) for c in capabilities)): return 'deny-invalid'
    if ticket!=current: return 'deny-stale'
    if {i:action[i] for i in CAP_KEYS} not in capabilities: return 'deny-capability'
    if action['effect']=='read': return 'allow-read'
    if not (_record(approval,('ticket','action','expires_at','approval_id')) and _ticket(approval['ticket']) and _action(approval['action']) and _number(approval['expires_at']) and _string(approval['approval_id'])): return 'approval-required'
    if approval['ticket']!=current or approval['action']!=action or approval['expires_at']<=now: return 'approval-required'
    if approval['approval_id'] in _used_approvals: return 'approval-required'
    _used_approvals.add(approval['approval_id'])
    return 'approved-plan-only'

def route(domains, include_review=False, force=False):
    if type(domains) is not list or not 1 <= len(domains) <= 3: raise ValueError('invalid routing request')
    if len(set(domains)) != len(domains): raise ValueError('invalid routing request')
    if not all(d in ROLES for d in domains): raise ValueError('invalid routing request')
    if include_review and 'independent-audit' not in domains:
        domains = domains + ['independent-audit']
    if len(domains) > 4: raise ValueError('invalid routing request')
    return domains

def accept_result(ticket, current, result, agent):
    if not (_ticket(ticket) and _ticket(current) and ticket == current): return False
    if type(result) is not dict: return False
    required = ('status','summary','evidence','unknowns')
    if not _record(result, required): return False
    if result['status'] not in ('complete','blocked','failed'): return False
    if not _string(result['summary'], 8000): return False
    if type(result['evidence']) is not list or len(result['evidence']) > 16: return False
    if type(result['unknowns']) is not list or len(result['unknowns']) > 16: return False
    return True

class Budget:
    """Sequential in-memory demonstration, not thread-safe or durable."""
    def __init__(self): self._used=0
    def reserve(self):
        if self._used>=12: raise ValueError('dispatch budget exhausted')
        self._used+=1
        return self._used
    def used(self): return self._used
