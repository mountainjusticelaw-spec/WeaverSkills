"""Weaver IT bounded worker wave: remediation Step 0.

Offline demonstration with an injected async adapter. No live agent, tool,
provider or credentials. Cooperative asyncio cancellation is not process
containment. The caller supplies trusted identity, adapter and budget.

Step 0 changes from the candidate: the wave is worker-only (no reviewer is
dispatched beside the workers); routing is validated before any reservation;
eligibility is checked before each reservation, so a stale start reserves and
launches nothing; one absolute monotonic deadline covers the wave and late
results are rejected after the await (WIR-003, kept).
"""
import asyncio
import time

from kernel import Budget, _ticket, accept_result, route

MAX_TIMEOUT = 1800
# asyncio may fire wait_for's timer up to its clock resolution early.
DEADLINE_SLACK = max(0.001, time.get_clock_info('monotonic').resolution)


async def run_wave(ticket, current, worker_roles, adapter, budget, *, timeout=30):
    """Dispatch up to three workers once each and return their wave outcomes.

    Each outcome is one of: unverified-result (with a bounded copy of the
    result), failed (the adapter raised), invalid-result, timeout,
    stale-discarded or budget-exhausted. None of these is an approval. If the
    caller's route() said review_required, the review is a separate later
    phase; run_wave never starts it.
    """
    if not isinstance(budget, Budget):
        raise ValueError('shared budget required')
    if type(worker_roles) is tuple:  # RoutePlan.worker_roles
        worker_roles = list(worker_roles)
    plan = route(worker_roles, complex_task=True, high_risk=False)
    agents = plan.worker_roles
    if (not _ticket(ticket) or type(timeout) not in (int, float)
            or not 0 < timeout <= MAX_TIMEOUT or not callable(current) or not callable(adapter)):
        raise ValueError('invalid wave')
    ticket = dict(ticket)

    def eligible():
        try:
            state = current()
            return _ticket(state) and state == ticket
        except Exception:
            return False

    def stale(agent):
        return {'agent': agent, 'status': 'stale-discarded'}

    if not eligible():
        return [stale(a) for a in agents]

    deadline = time.monotonic() + timeout

    async def invoke(agent):
        if not eligible():
            return stale(agent)
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return {'agent': agent, 'status': 'timeout'}
        try:
            budget.reserve()
        except ValueError:
            return {'agent': agent, 'status': 'budget-exhausted'}
        try:
            result = await asyncio.wait_for(adapter(agent), timeout=remaining)
        except TimeoutError:
            # wait_for raises TimeoutError at the deadline; an adapter that
            # raises its own TimeoutError earlier has failed, not timed out.
            status = 'timeout' if time.monotonic() >= deadline - DEADLINE_SLACK else 'failed'
            return {'agent': agent, 'status': status} if eligible() else stale(agent)
        except Exception:
            # Never return the adapter's exception text.
            return {'agent': agent, 'status': 'failed'} if eligible() else stale(agent)
        if time.monotonic() > deadline:  # WIR-003: a late result is discarded
            return {'agent': agent, 'status': 'timeout'} if eligible() else stale(agent)
        if not eligible():
            return stale(agent)
        try:
            ok = accept_result(ticket, ticket, result, agent)
        except Exception:
            ok = False
        if not ok:
            return {'agent': agent, 'status': 'invalid-result'}
        # Validated values are strings, so list copies cannot alias caller objects.
        return {'agent': agent, 'status': 'unverified-result', 'result': {
            'ticket': dict(ticket), 'agent': agent, 'status': result['status'],
            'summary': result['summary'], 'evidence': list(result['evidence']),
            'unknowns': list(result['unknowns'])}}

    results = await asyncio.gather(*(invoke(a) for a in agents))
    # Last in-process fence; consumers must revalidate at their own boundary.
    return list(results) if eligible() else [stale(a) for a in agents]
