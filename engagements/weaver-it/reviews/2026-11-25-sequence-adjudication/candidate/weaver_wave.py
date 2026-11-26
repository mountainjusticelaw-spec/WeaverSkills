"""Offline bounded dispatch demonstration with injected async adapter.
No live agent, tool, provider or credentials. Cooperative asyncio cancellation
is not process containment. The caller supplies trusted identity and adapter.
"""
import asyncio, math, time
from kernel import route, accept_result, _ticket, Budget

async def run_wave(ticket, current, domains, adapter, budget: Budget, *, timeout=30):
    if not isinstance(budget, Budget):
        raise ValueError('shared budget required')
    agents=route(domains,True,False)
    if not _ticket(ticket) or type(timeout) not in (int,float) or not 0<timeout<=1800 or not callable(current) or not callable(adapter):
        raise ValueError('invalid wave')
    ticket=ticket.copy()
    def eligible():
        try:
            state=current()
            return _ticket(state) and state==ticket
        except Exception:
            return False
    def stale(agent): return {'agent':agent,'status':'stale-discarded'}
    if not eligible(): return [stale(a) for a in agents]
    
    deadline = time.monotonic() + timeout
    async def invoke(agent):
        try:
            budget.reserve()
        except ValueError:
            return {'agent':agent,'status':'budget-exhausted'}
        if not eligible(): return stale(agent)
        try:
            result=await asyncio.wait_for(adapter(agent),timeout=timeout)
        except TimeoutError:
            return {'agent':agent,'status':'timeout'} if eligible() else stale(agent)
        except Exception:
            return {'agent':agent,'status':'failed'} if eligible() else stale(agent)
        if time.monotonic() > deadline:
            return {'agent':agent,'status':'timeout'} if eligible() else stale(agent)
        if not eligible(): return stale(agent)
        if not accept_result(ticket,ticket,result,agent): return {'agent':agent,'status':'invalid-result'}
        return {'agent':agent,'status':'unverified-result','result':{
            'ticket':ticket.copy(),'agent':agent,'status':result['status'],
            'summary':result['summary'],'evidence':result['evidence'].copy(),
            'unknowns':result['unknowns'].copy()}}
    results=await asyncio.gather(*(invoke(a) for a in agents))
    return results if eligible() else [stale(a) for a in agents]
