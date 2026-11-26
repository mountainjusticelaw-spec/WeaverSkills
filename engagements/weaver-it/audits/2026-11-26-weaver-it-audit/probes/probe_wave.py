"""Boundary, cancellation, timeout, stale-identity, budget and replay probes for weaver_wave.run_wave.
Synthetic inputs only. Run with: python3 -I -B -W always probe_wave.py"""
import sys, pathlib, asyncio, time, json, warnings
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'pkg' / 'weaver-it' / 'scripts'))
import weaver_wave as ww
from weaver_wave import run_wave

ROWS = []
def rec(pid, desc, expected, actual, handling='controlled'):
    ROWS.append(dict(id=pid, fn='run_wave', input=desc, expected=expected, actual=actual, handling=handling))

T = {'principal': 'synthetic-a', 'workspace': 'test', 'generation': 1}
def mkstate(): return {'s': dict(T)}
def res(agent, t=None, **kw): return {'ticket': dict(t or T), 'agent': agent, 'status': 'complete', 'summary': 'synthetic', 'evidence': ['fixture:1'], 'unknowns': [], **kw}
class IntSub(int): pass
class EqRaise:
    def __eq__(self, o): raise RuntimeError('synthetic __eq__')
    __hash__ = object.__hash__
class CustomBase(BaseException): pass

async def call(desc, **kw):
    st = kw.pop('state', mkstate())
    cur = kw.pop('current', lambda: dict(st['s']))
    t0 = time.perf_counter()
    try:
        r = await run_wave(kw.pop('ticket', T), cur, kw.pop('domains', ['engineering']), kw.pop('adapter'), **kw)
        return ('return', r, time.perf_counter() - t0)
    except BaseException as e:
        return ('exception', f'{type(e).__name__}: {e}', time.perf_counter() - t0)

def short(r):
    kind, val, dt = r
    if kind == 'return':
        val = [{kk: vv for kk, vv in x.items() if kk != 'result'} for x in val]
    return f'{kind}: {val} ({dt*1000:.0f} ms)'

async def ok_adapter(agent): return res(agent)

async def main():
    # ---- argument type confusion ----
    rec('WV-01', 'baseline 2 agents', 'unverified-result x2', short(await call('', domains=['engineering', 'security'], adapter=ok_adapter, timeout=1)))
    for i, to in enumerate([True, 0, -1, float('nan'), float('inf'), 1801, IntSub(5), '1', None, 1800.0000001]):
        r = await call('', adapter=ok_adapter, timeout=to)
        rec(f'WV-02.{i}', f'timeout={to!r}', 'ValueError', short(r), 'controlled' if 'ValueError' in r[1] else ('UNCONTROLLED' if r[0] == 'exception' else 'controlled'))
    rec('WV-03', 'timeout=1e-300 (tiny positive)', 'timeout', short(await call('', adapter=lambda a: asyncio.sleep(1), timeout=1e-300)))
    rec('WV-04', 'current not callable', 'ValueError', short(await call('', current=dict(T), adapter=ok_adapter)))
    rec('WV-05', 'adapter not callable', 'ValueError', short(await call('', adapter=None)))
    rec('WV-06', 'ticket generation=True', 'ValueError', short(await call('', ticket={**T, 'generation': True}, adapter=ok_adapter)))
    rec('WV-07', 'domains invalid (4)', 'ValueError', short(await call('', domains=['engineering', 'security', 'data', 'architecture'], adapter=ok_adapter)))
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        async def acur(): return dict(T)
        r = await call('', current=acur, adapter=ok_adapter); import gc; gc.collect()
        rec('WV-08', 'current is an async function (returns coroutine)', 'ValueError (reject non-sync current)', short(r) + f'; warnings={[str(x.category.__name__) for x in w]}')
    def raising(): raise RuntimeError('identity backend down')
    rec('WV-09', 'current() raises', 'stale-discarded (fail closed)', short(await call('', current=raising, adapter=ok_adapter)))
    class D(dict): pass
    rec('WV-10', 'current() returns dict subclass equal to ticket', 'stale-discarded', short(await call('', current=lambda: D(T), adapter=ok_adapter)))
    rec('WV-11', 'adapter is sync and returns dict (not awaitable)', 'failed', short(await call('', adapter=lambda a: res(a))))
    async def own_timeout(a): raise TimeoutError('adapter-internal')
    rec('WV-12', 'adapter raises its own TimeoutError (not wave timeout)', 'failed (distinct from wave timeout)', short(await call('', adapter=own_timeout, timeout=5)))

    # ---- timeout / cancellation ----
    async def blocking(a):
        time.sleep(0.3); return res(a)
    rec('WV-13', 'adapter blocks event loop (time.sleep 0.3s), timeout=0.05', 'timeout at ~50 ms', short(await call('', adapter=blocking, timeout=0.05)))
    async def suppress_then_return(a):
        try: await asyncio.sleep(10)
        except asyncio.CancelledError: await asyncio.sleep(0.4)
        return res(a)
    rec('WV-14', 'worker suppresses CancelledError, returns valid result 0.4 s later; timeout=0.05', 'timeout at ~50 ms, result discarded', short(await call('', adapter=suppress_then_return, timeout=0.05)))
    async def suppress_forever(a):
        n = 0
        while n < 5:
            try: await asyncio.sleep(0.1); n += 1
            except asyncio.CancelledError: n += 1
        return res(a)
    rec('WV-15', 'worker suppresses every cancel, loops 5 x 0.1 s; timeout=0.05', 'timeout at ~50 ms', short(await call('', adapter=suppress_forever, timeout=0.05)))
    async def suppress_return_none(a):
        try: await asyncio.sleep(10)
        except asyncio.CancelledError: return None
    rec('WV-16', 'worker suppresses CancelledError and returns None', 'timeout', short(await call('', adapter=suppress_return_none, timeout=0.05)))

    # orphaned siblings on BaseException / adversarial payload
    for pid, desc, first in [
        ('WV-17', 'agent 1 adapter raises asyncio.CancelledError', 'cancel'),
        ('WV-18', 'agent 1 adapter raises custom BaseException subclass', 'base'),
        ('WV-19', 'agent 1 returns result whose status has raising __eq__', 'eq'),
    ]:
        flag = {'sibling_done_after_wave': False, 'wave_end': None, 'sibling_end': None}
        async def adapter(a, first=first, flag=flag):
            if a == 'engineering':
                if first == 'cancel': raise asyncio.CancelledError()
                if first == 'base': raise CustomBase('synthetic')
                return res(a, status=EqRaise())
            await asyncio.sleep(0.2)
            flag['sibling_end'] = time.perf_counter()
            return res(a)
        r = await call('', domains=['engineering', 'security'], adapter=adapter, timeout=5)
        flag['wave_end'] = time.perf_counter()
        pending = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
        await asyncio.sleep(0.35)
        orphan = flag['sibling_end'] is not None and flag['sibling_end'] > flag['wave_end']
        rec(pid, desc + '; sibling sleeps 0.2 s', 'per-agent status returned; no worker left running',
            short(r) + f'; pending tasks right after return/raise={len(pending)}; sibling adapter completed AFTER run_wave exited={orphan}',
            'UNCONTROLLED' if r[0] == 'exception' else 'controlled')

    # outer cancellation by caller
    started, cancelled = [], []
    async def slow(a):
        started.append(a)
        try: await asyncio.sleep(5)
        except asyncio.CancelledError: cancelled.append(a); raise
    t0 = time.perf_counter()
    try: await asyncio.wait_for(run_wave(T, lambda: dict(T), ['engineering', 'security'], slow, timeout=10), 0.05); out = 'returned'
    except TimeoutError: out = 'TimeoutError'
    rec('WV-20', 'caller cancels wave (outer wait_for 0.05 s), cooperative workers', 'workers cancelled promptly',
        f'{out} after {(time.perf_counter()-t0)*1000:.0f} ms; started={started}; cancelled={cancelled}')
    t0 = time.perf_counter()
    try: await asyncio.wait_for(run_wave(T, lambda: dict(T), ['engineering'], suppress_then_return, timeout=10), 0.05); out = 'returned'
    except TimeoutError: out = 'TimeoutError'
    rec('WV-21', 'caller cancels wave (outer wait_for 0.05 s), worker suppresses cancel and runs 0.4 s', 'caller regains control ~50 ms',
        f'{out} after {(time.perf_counter()-t0)*1000:.0f} ms')

    # ---- stale identity ----
    st = mkstate()
    async def flip(a):
        st['s']['generation'] = 2; await asyncio.sleep(0.01); st['s']['generation'] = 1; return res(a)
    rec('WV-22', 'identity changes during await and reverts (ABA: gen 1->2->1)', 'stale-discarded (generation advanced mid-flight)', short(await call('', state=st, adapter=flip)))
    st = mkstate()
    async def late(a):
        if a == 'security': await asyncio.sleep(0.05); st['s']['principal'] = 'synthetic-b'; await asyncio.sleep(0.01)
        return res(a)
    rec('WV-23', 'principal switches while 2nd agent still running (1st already done)', 'all stale-discarded', short(await call('', state=st, domains=['engineering', 'security'], adapter=late)))
    st = mkstate(); tk = dict(T)
    async def mut(a):
        tk['generation'] = 99; return res(a)
    rec('WV-24', "caller mutates its own ticket dict mid-flight", 'unaffected (ticket copied)', short(await call('', state=st, ticket=tk, adapter=mut)))
    holder = {}
    async def keepref(a):
        r = res(a); holder['r'] = r
        async def later(): await asyncio.sleep(0.01); r['evidence'].append('injected'); r['summary'] = 'changed'
        asyncio.ensure_future(later()); return r
    r = await run_wave(T, lambda: dict(T), ['engineering'], keepref, timeout=1); await asyncio.sleep(0.05)
    rec('WV-25', 'adapter mutates returned result lists after return', 'returned copy unaffected', f"returned evidence={r[0]['result']['evidence']}, summary={r[0]['result']['summary']!r}")

    # ---- replay / duplicates ----
    captured = {}
    async def cap(a): captured[a] = res(a); return captured[a]
    await run_wave(T, lambda: dict(T), ['engineering'], cap, timeout=1)
    async def replay(a): return captured['engineering']
    rec('WV-26', 'result captured from wave 1 replayed verbatim in wave 2 (same generation)', 'rejected (no wave/dispatch nonce)', short(await call('', adapter=replay)))
    async def cross(a): return res('engineering')
    rec('WV-27', "adapter for 'security' returns result labelled 'engineering'", 'invalid-result', short(await call('', domains=['security'], adapter=cross)))

    # ---- budget / nesting / concurrency ----
    calls = []
    async def count(a): calls.append(a); return res(a)
    for _ in range(5): await run_wave(T, lambda: dict(T), ['engineering', 'security', 'data'], count, timeout=1)
    rec('WV-28', '5 sequential waves x 3 agents in one run', 'ValueError at dispatch 13 (12/run)', f'{len(calls)} adapter dispatches, no error; run_wave has no Budget parameter: {"budget" in run_wave.__code__.co_varnames}')
    nested = []
    async def nest(a):
        nested.append(a)
        if len(nested) < 40: await run_wave(T, lambda: dict(T), ['engineering', 'security', 'data'], nest, timeout=5)
        return res(a)
    r = await call('', domains=['engineering', 'security', 'data'], adapter=nest, timeout=5)
    rec('WV-29', 'adapter recursively calls run_wave (nested delegation)', 'rejected (no nested delegation)', f'{len(nested)} total dispatches from one top-level wave; top-level outcome: {short(r)[:80]}')
    live = {'now': 0, 'max': 0}
    async def conc(a):
        live['now'] += 1; live['max'] = max(live['max'], live['now'])
        await asyncio.sleep(0.05); live['now'] -= 1; return res(a)
    await asyncio.gather(*(run_wave(T, lambda: dict(T), ['engineering', 'security', 'data'], conc, timeout=1) for _ in range(4)))
    rec('WV-30', '4 concurrent run_wave calls x 3 agents', 'max 3 concurrent workers (per-run bound)', f"peak concurrent adapters = {live['max']}")
    route_lanes = ww.route(['engineering', 'security', 'data'], True, False)
    rec('WV-31', 'review lane: run_wave always calls route(..., high_risk=False)', 'review lane available for high-risk wave', f"lanes={route_lanes}; run_wave exposes no high_risk/review parameter")

    # ---- oversize ----
    async def big(a): return res(a, summary='s' * (50 * 10**6))
    rec('WV-32', 'adapter returns 50M-char summary', 'invalid-result, fast', short(await call('', adapter=big)))
    sig = run_wave.__code__.co_varnames[:run_wave.__code__.co_argcount + run_wave.__code__.co_kwonlyargcount]
    rec('WV-33', 'what the adapter receives', 'ticket / dispatch id passed to bind work', f'adapter(agent) only; run_wave params={sig}')

asyncio.run(main())
if __name__ == '__main__':
    (HERE / 'wave_probe_results.json').write_text(json.dumps(ROWS, indent=1))
    for r in ROWS: print(' | '.join(str(r[c]) for c in ('id', 'input', 'expected', 'actual', 'handling')))
