"""Offline reference policy kernel. No credentials, network, tools or execution.
Caller must provide authenticated, authoritative state; this is not a security boundary.
"""
import math, re
ROLES=frozenset('strategy product architecture engineering frontend ai-agents security infrastructure data integration reliability it-operations research knowledge evaluation compliance independent-audit'.split())
EFFECTS=frozenset(('read','local-write','external-write','disclosure','deployment','destructive','financial'))
HEX=re.compile(r'[0-9a-f]{64}\Z')
def _string(x,n=256): return type(x) is str and 0<len(x)<=n and bool(x.strip())
def _record(x,keys): return type(x) is dict and set(x)==set(keys)
def _ticket(x): return _record(x,('principal','workspace','generation')) and _string(x['principal']) and _string(x['workspace']) and type(x['generation']) is int and 0<=x['generation']<2**63
CAP_KEYS=('tool','target','environment','effect')
def _cap(x): return _record(x,CAP_KEYS) and all(_string(x[i]) for i in CAP_KEYS) and x['effect'] in EFFECTS
def _action(x): return _record(x,(*CAP_KEYS,'payload_sha256')) and _cap({i:x[i] for i in CAP_KEYS}) and type(x['payload_sha256']) is str and HEX.fullmatch(x['payload_sha256']) is not None
def _number(x): return (type(x) is int and -2**53<x<2**53) or (type(x) is float and math.isfinite(x) and abs(x)<2**53)
def authorize(ticket,current,action,capabilities,approval,now):
    """Returns a decision only. Never invokes a tool, even when approved."""
    if not (_ticket(ticket) and _ticket(current) and _action(action) and _number(now) and type(capabilities) is list and len(capabilities)<=64 and all(_cap(c) for c in capabilities)): return 'deny-invalid'
    if ticket!=current: return 'deny-stale'
    if {i:action[i] for i in CAP_KEYS} not in capabilities: return 'deny-capability'
    if action['effect']=='read': return 'allow-read'
    if not (_record(approval,('ticket','action','expires_at','approval_id')) and _ticket(approval['ticket']) and _action(approval['action']) and _number(approval['expires_at']) and _string(approval['approval_id'])): return 'approval-required'
    if approval['ticket']!=current or approval['action']!=action or approval['expires_at']<=now: return 'approval-required'
    return 'approved-plan-only'
def route(domains,complex_task,high_risk):
    if type(domains) is not list or not 1<=len(domains)<=3 or any(type(d) is not str or d not in ROLES or d=='independent-audit' for d in domains) or len(set(domains))!=len(domains) or type(complex_task) is not bool or type(high_risk) is not bool: raise ValueError('invalid routing request')
    if not complex_task and len(domains)>1: raise ValueError('multiple roles require complex mode')
    return domains.copy()+(['independent-audit'] if high_risk else [])
def _strings(x,limit,chars): return type(x) is list and len(x)<=limit and all(_string(s,chars) for s in x)
def accept_result(ticket,current,result,expected_agent):
    if not (_ticket(ticket) and _ticket(current) and ticket==current and _record(result,('ticket','agent','status','evidence','summary','unknowns'))): return False
    return (_ticket(result['ticket']) and result['ticket']==current and type(expected_agent) is str and expected_agent in ROLES and result['agent']==expected_agent and type(result['agent']) is str and result['status'] in ('complete','partial','blocked') and type(result['status']) is str and _strings(result['evidence'],16,512) and _string(result['summary'],8000) and _strings(result['unknowns'],16,512) and (result['status']!='complete' or bool(result['evidence'])))
def review_gate(builder,reviewer,verdict,open_findings):
    """Separation check only. IDs are not proof of independent adjudication."""
    return _string(builder) and _string(reviewer) and builder!=reviewer and verdict=='approve' and type(open_findings) is list and not open_findings
class Budget:
    """Sequential in-memory demonstration, not thread-safe or durable."""
    def __init__(self): self._used=0
    def reserve(self):
        if self._used>=12: raise ValueError('dispatch budget exhausted')
        self._used+=1
        return self._used
