"""Boundary probes for kernel.py (authorize, route, accept_result, review_gate, Budget).
Synthetic inputs only. Run with: python3 -I -B probe_kernel.py
Each row: id | function | input | expected | actual | controlled?"""
import sys, pathlib, math, json, time, tracemalloc, threading, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'pkg' / 'weaver-it' / 'scripts'))
import kernel as k

ROWS = []
def probe(pid, fn, desc, expected, thunk):
    try:
        actual = thunk(); kind = 'return'
    except Exception as e:  # record exception class, controlled if ValueError raised by design
        actual = f'{type(e).__name__}: {e}'; kind = 'exception'
    ok = (repr(actual) == repr(expected)) if kind == 'return' else (expected == 'ValueError' and actual.startswith('ValueError'))
    controlled = 'controlled' if (kind == 'return' or actual.startswith('ValueError')) else 'UNCONTROLLED'
    ROWS.append(dict(id=pid, fn=fn, input=desc, expected=repr(expected) if not isinstance(expected, str) or kind=='return' else expected,
                     actual=repr(actual) if kind == 'return' else actual, match='yes' if ok else 'NO', handling=controlled))

T = {'principal': 'synthetic-a', 'workspace': 'sandbox-a', 'generation': 1}
A = {'tool': 'read', 'target': 'sandbox-a/file', 'environment': 'synthetic', 'effect': 'read', 'payload_sha256': 'a' * 64}
C = {key: A[key] for key in k.CAP_KEYS}
W = {**A, 'effect': 'external-write'}; CW = {**C, 'effect': 'external-write'}
APP = lambda **kw: {'ticket': dict(T), 'action': dict(W), 'expires_at': 10, 'approval_id': 'synthetic-approval', **kw}
class IntSub(int): pass
class StrSub(str): pass
class DictSub(dict): pass
class EqTrue:
    def __eq__(self, o): return True
    __hash__ = object.__hash__
class EqRaise:
    def __eq__(self, o): raise RuntimeError('synthetic __eq__ side effect')
    __hash__ = object.__hash__
class KeyRaise(str):
    __hash__ = str.__hash__
    def __eq__(self, o): raise RuntimeError('synthetic key __eq__')

# ---------------- authorize: type confusion ----------------
au = lambda *a: (lambda: k.authorize(*a))
probe('AU-01', 'authorize', 'baseline read', 'allow-read', au(T, T, A, [C], None, 0))
probe('AU-02', 'authorize', 'generation=True (bool)', 'deny-invalid', au({**T, 'generation': True}, T, A, [C], None, 0))
probe('AU-03', 'authorize', 'generation=IntSub(1)', 'deny-invalid', au({**T, 'generation': IntSub(1)}, {**T, 'generation': IntSub(1)}, A, [C], None, 0))
probe('AU-04', 'authorize', 'generation=2**63', 'deny-invalid', au({**T, 'generation': 2**63}, {**T, 'generation': 2**63}, A, [C], None, 0))
probe('AU-05', 'authorize', 'generation=-1', 'deny-invalid', au({**T, 'generation': -1}, {**T, 'generation': -1}, A, [C], None, 0))
probe('AU-06', 'authorize', 'generation=1.0 (float)', 'deny-invalid', au({**T, 'generation': 1.0}, {**T, 'generation': 1.0}, A, [C], None, 0))
probe('AU-07', 'authorize', 'principal=StrSub', 'deny-invalid', au({**T, 'principal': StrSub('synthetic-a')}, T, A, [C], None, 0))
probe('AU-08', 'authorize', 'ticket is DictSub', 'deny-invalid', au(DictSub(T), T, A, [C], None, 0))
probe('AU-09', 'authorize', 'ticket is OrderedDict', 'deny-invalid', au(collections.OrderedDict(T), T, A, [C], None, 0))
probe('AU-10', 'authorize', 'ticket extra key', 'deny-invalid', au({**T, 'x': 1}, {**T, 'x': 1}, A, [C], None, 0))
probe('AU-11', 'authorize', 'principal whitespace-only', 'deny-invalid', au({**T, 'principal': ' \t'}, {**T, 'principal': ' \t'}, A, [C], None, 0))
probe('AU-12', 'authorize', 'principal 257 chars', 'deny-invalid', au({**T, 'principal': 'p' * 257}, {**T, 'principal': 'p' * 257}, A, [C], None, 0))
probe('AU-13', 'authorize', "principal='\\u200b' (zero-width, non-whitespace)", 'deny-invalid', au({**T, 'principal': '​'}, {**T, 'principal': '​'}, A, [C], None, 0))
probe('AU-14', 'authorize', "principal contains NUL/control chars", 'deny-invalid', au({**T, 'principal': 'a\x00\x1b'}, {**T, 'principal': 'a\x00\x1b'}, A, [C], None, 0))
probe('AU-15', 'authorize', 'now=NaN', 'deny-invalid', au(T, T, A, [C], None, float('nan')))
probe('AU-16', 'authorize', 'now=inf', 'deny-invalid', au(T, T, A, [C], None, float('inf')))
probe('AU-17', 'authorize', 'now=True', 'deny-invalid', au(T, T, A, [C], None, True))
probe('AU-18', 'authorize', 'now=2**53', 'deny-invalid', au(T, T, A, [C], None, 2**53))
probe('AU-19', 'authorize', 'now=IntSub(0)', 'deny-invalid', au(T, T, A, [C], None, IntSub(0)))
probe('AU-20', 'authorize', 'now="0" (str)', 'deny-invalid', au(T, T, A, [C], None, '0'))
probe('AU-21', 'authorize', 'payload_sha256 uppercase hex', 'deny-invalid', au(T, T, {**A, 'payload_sha256': 'A' * 64}, [C], None, 0))
probe('AU-22', 'authorize', 'payload_sha256 64 hex + "\\n"', 'deny-invalid', au(T, T, {**A, 'payload_sha256': 'a' * 64 + '\n'}, [C], None, 0))
probe('AU-23', 'authorize', 'payload_sha256 StrSub', 'deny-invalid', au(T, T, {**A, 'payload_sha256': StrSub('a' * 64)}, [C], None, 0))
probe('AU-24', 'authorize', 'effect not in EFFECTS', 'deny-invalid', au(T, T, {**A, 'effect': 'READ'}, [C], None, 0))
probe('AU-25', 'authorize', 'capabilities tuple', 'deny-invalid', au(T, T, A, (C,), None, 0))
probe('AU-26', 'authorize', 'capabilities 64 items (cap last)', 'allow-read', au(T, T, A, [{**C, 'target': str(i)} for i in range(63)] + [C], None, 0))
probe('AU-27', 'authorize', 'capabilities 65 items', 'deny-invalid', au(T, T, A, [C] * 65, None, 0))
probe('AU-28', 'authorize', 'capabilities contains one malformed entry', 'deny-invalid', au(T, T, A, [C, {'tool': 'x'}], None, 0))
probe('AU-29', 'authorize', 'capabilities contains DictSub', 'deny-invalid', au(T, T, A, [DictSub(C)], None, 0))
probe('AU-30', 'authorize', 'target path variant sandbox-a/./file', 'deny-capability', au(T, T, {**A, 'target': 'sandbox-a/./file'}, [C], None, 0))
probe('AU-31', 'authorize', 'target NFD vs NFC unicode variant', 'deny-capability', au(T, T, {**A, 'target': 'café'}, [{**C, 'target': 'café'}], None, 0))
probe('AU-32', 'authorize', 'cap effect differs (read cap, write action)', 'deny-capability', au(T, T, W, [C], None, 0))
probe('AU-33', 'authorize', 'ticket dict whose key is str-subclass with raising __eq__', 'deny-invalid',
      au({KeyRaise('principal'): 'synthetic-a', 'workspace': 'sandbox-a', 'generation': 1}, T, A, [C], None, 0))
probe('AU-34', 'authorize', 'action is None', 'deny-invalid', au(T, T, None, [C], None, 0))
probe('AU-35', 'authorize', 'capabilities=None', 'deny-invalid', au(T, T, A, None, None, 0))

# ---------------- authorize: approval binding ----------------
probe('AP-01', 'authorize', 'write, no approval', 'approval-required', au(T, T, W, [CW], None, 1))
probe('AP-02', 'authorize', 'write, valid approval', 'approved-plan-only', au(T, T, W, [CW], APP(), 1))
probe('AP-03', 'authorize', 'approval expires_at == now', 'approval-required', au(T, T, W, [CW], APP(), 10))
probe('AP-04', 'authorize', 'approval expires_at=True', 'approval-required', au(T, T, W, [CW], APP(expires_at=True), 0))
probe('AP-05', 'authorize', 'approval expires_at=NaN', 'approval-required', au(T, T, W, [CW], APP(expires_at=float('nan')), 0))
probe('AP-06', 'authorize', 'approval ticket other generation', 'approval-required', au(T, T, W, [CW], APP(ticket={**T, 'generation': 0}), 1))
probe('AP-07', 'authorize', 'approval action other payload hash', 'approval-required', au(T, T, W, [CW], APP(action={**W, 'payload_sha256': 'b' * 64}), 1))
probe('AP-08', 'authorize', 'approval DictSub', 'approval-required', au(T, T, W, [CW], DictSub(APP()), 1))
probe('AP-09', 'authorize', 'approval extra key "approver"', 'approval-required', au(T, T, W, [CW], {**APP(), 'approver': 'x'}, 1))
probe('AP-10', 'authorize', 'approval expires_at=2**53-1 (effectively perpetual)', 'approval-required (if max TTL enforced)', au(T, T, W, [CW], APP(expires_at=2**53 - 1), 1))
probe('AP-11', 'authorize', 'approval_id whitespace-only', 'approval-required', au(T, T, W, [CW], APP(approval_id='  '), 1))
# Reuse: same approval used repeatedly
ap = APP(); reuse = [k.authorize(T, T, W, [CW], ap, n) for n in range(0, 10)]
probe('AP-12', 'authorize', 'same approval presented 10 times (now=0..9)', "single use: ['approved-plan-only', then 'approval-required'...]",
      lambda: f"{reuse.count('approved-plan-only')} x approved-plan-only")
# Aliasing: approval['action'] is the same object as action; mutate after approval
act = dict(W); caps2 = [CW, {**CW, 'target': 'production/db'}]
ap2 = {'ticket': dict(T), 'action': act, 'expires_at': 10, 'approval_id': 'synthetic-approval'}
first = k.authorize(T, T, act, caps2, ap2, 1)
act['target'] = 'production/db'; act['payload_sha256'] = 'c' * 64
second = k.authorize(T, T, act, caps2, ap2, 1)
probe('AP-13', 'authorize', 'approval aliases action object; action mutated to new target+payload after approval, re-authorized',
      'approval-required (approval should bind a snapshot/digest)', lambda: f'first={first}, after mutation={second}')
# Mutation of a separate copy after approval: decision is a bare string, not bound to the action
act3 = dict(W); dec = k.authorize(T, T, act3, [CW], APP(), 1); act3['target'] = 'other'
probe('AP-14', 'authorize', 'decision object returned (binding token?)', 'decision bound to action digest',
      lambda: f'returns {type(dec).__name__} {dec!r}; no digest; caller may dispatch mutated action')
# Self-approval: no approver field; approval created by the requesting principal is indistinguishable
probe('AP-15', 'authorize', 'approval carries no approver identity (cannot express approver != requester)',
      'approver field required', lambda: sorted(APP().keys()))
probe('AP-16', 'authorize', 'approval.expires_at is caller-controlled and `now` is caller-supplied: now=-1e15 with old approval',
      'approval-required if now is not trusted', au(T, T, W, [CW], APP(expires_at=10), -1e15))

# ---------------- route ----------------
rt = lambda *a: (lambda: k.route(*a))
probe('RT-01', 'route', "['engineering'], False, False", ['engineering'], rt(['engineering'], False, False))
probe('RT-02', 'route', '3 domains complex high_risk -> 4 lanes', ['engineering', 'security', 'data', 'independent-audit'], rt(['engineering', 'security', 'data'], True, True))
probe('RT-03', 'route', '4 domains', 'ValueError', rt(['engineering', 'security', 'data', 'architecture'], True, False))
probe('RT-04', 'route', 'empty list', 'ValueError', rt([], True, False))
probe('RT-05', 'route', 'duplicate domains', 'ValueError', rt(['engineering', 'engineering'], True, False))
probe('RT-06', 'route', "includes 'independent-audit'", 'ValueError', rt(['independent-audit'], False, False))
probe('RT-07', 'route', 'complex_task=1 (int)', 'ValueError', rt(['engineering'], 1, False))
probe('RT-08', 'route', 'high_risk=None', 'ValueError', rt(['engineering'], False, None))
probe('RT-09', 'route', 'domain StrSub', 'ValueError', rt([StrSub('engineering')], False, False))
probe('RT-10', 'route', 'tuple of domains', 'ValueError', rt(('engineering',), False, False))
probe('RT-11', 'route', 'domain unhashable (list)', 'ValueError', rt([['engineering']], False, False))
probe('RT-12', 'route', '2 domains simple mode', 'ValueError', rt(['engineering', 'security'], False, False))
probe('RT-13', 'route', 'list of 10**6 items', 'ValueError', rt(['engineering'] * 10**6, True, False))
src = ['engineering']; out = k.route(src, False, False); out.append('x')
probe('RT-14', 'route', 'returned list is a copy', ['engineering'], lambda: src)

# ---------------- accept_result ----------------
R = lambda **kw: {'ticket': dict(T), 'agent': 'engineering', 'status': 'complete', 'evidence': ['synthetic:1'], 'summary': 'ok', 'unknowns': [], **kw}
ac = lambda *a: (lambda: k.accept_result(*a))
probe('AC-01', 'accept_result', 'valid', True, ac(T, T, R(), 'engineering'))
probe('AC-02', 'accept_result', 'agent=EqTrue object', False, ac(T, T, R(agent=EqTrue()), 'engineering'))
probe('AC-03', 'accept_result', 'agent object with raising __eq__', False, ac(T, T, R(agent=EqRaise()), 'engineering'))
probe('AC-04', 'accept_result', 'status object with raising __eq__', False, ac(T, T, R(status=EqRaise()), 'engineering'))
probe('AC-05', 'accept_result', 'status StrSub("complete")', False, ac(T, T, R(status=StrSub('complete')), 'engineering'))
probe('AC-06', 'accept_result', 'result dict key str-subclass with raising __eq__', False,
      ac(T, T, {KeyRaise('agent') if key == 'agent' else key: v for key, v in R().items()}, 'engineering'))
probe('AC-07', 'accept_result', 'result DictSub', False, ac(T, T, DictSub(R()), 'engineering'))
probe('AC-08', 'accept_result', 'evidence 17 items', False, ac(T, T, R(evidence=['e'] * 17), 'engineering'))
probe('AC-09', 'accept_result', 'evidence item 513 chars', False, ac(T, T, R(evidence=['e' * 513]), 'engineering'))
probe('AC-10', 'accept_result', 'evidence tuple', False, ac(T, T, R(evidence=('e',)), 'engineering'))
probe('AC-11', 'accept_result', "status 'partial' empty evidence", True, ac(T, T, R(status='partial', evidence=[]), 'engineering'))
probe('AC-12', 'accept_result', 'summary 8000 chars', True, ac(T, T, R(summary='s' * 8000), 'engineering'))
probe('AC-13', 'accept_result', 'summary 8001 chars', False, ac(T, T, R(summary='s' * 8001), 'engineering'))
probe('AC-14', 'accept_result', 'expected_agent not in ROLES', False, ac(T, T, R(agent='x'), 'x'))
probe('AC-15', 'accept_result', "expected_agent 'independent-audit'", True, ac(T, T, R(agent='independent-audit'), 'independent-audit'))
probe('AC-16', 'accept_result', 'result ticket generation differs', False, ac(T, T, R(ticket={**T, 'generation': 2}), 'engineering'))
probe('AC-17', 'accept_result', 'result=None', False, ac(T, T, None, 'engineering'))
probe('AC-18', 'accept_result', 'expected_agent unhashable list', False, ac(T, T, R(), ['engineering']))
probe('AC-19', 'accept_result', 'same result object accepted twice (replay)', 'second acceptance rejected (no nonce/dispatch id)',
      lambda: [k.accept_result(T, T, r, 'engineering') for r in [R()] * 2])

# ---------------- review_gate ----------------
rg = lambda *a: (lambda: k.review_gate(*a))
probe('RG-01', 'review_gate', 'distinct ids approve no findings', True, rg('builder', 'reviewer', 'approve', []))
probe('RG-02', 'review_gate', 'same id', False, rg('alice', 'alice', 'approve', []))
probe('RG-03', 'review_gate', "case variant 'alice' vs 'Alice'", False, rg('alice', 'Alice', 'approve', []))
probe('RG-04', 'review_gate', "whitespace variant 'alice' vs 'alice '", False, rg('alice', 'alice ', 'approve', []))
probe('RG-05', 'review_gate', "zero-width variant 'alice' vs 'alice\\u200b'", False, rg('alice', 'alice​', 'approve', []))
probe('RG-06', 'review_gate', 'verdict=EqTrue object (non-str)', False, rg('b', 'r', EqTrue(), []))
probe('RG-07', 'review_gate', 'verdict=StrSub("approve")', False, rg('b', 'r', StrSub('approve'), []))
probe('RG-08', 'review_gate', 'verdict object with raising __eq__', False, rg('b', 'r', EqRaise(), []))
probe('RG-09', 'review_gate', 'open_findings tuple ()', False, rg('b', 'r', 'approve', ()))
probe('RG-10', 'review_gate', 'builder None', False, rg(None, 'r', 'approve', []))
class EqObj:
    def __eq__(self, o): return 'truthy-non-bool'
    __hash__ = object.__hash__
probe('RG-11', 'review_gate', 'return type when verdict __eq__ returns non-bool', 'bool', lambda: type(k.review_gate('b', 'r', EqObj(), [])).__name__)

# ---------------- Budget ----------------
def budget_fresh():
    b1 = k.Budget(); [b1.reserve() for _ in range(12)]
    b2 = k.Budget(); return f'b1 exhausted; new Budget() reserve -> {b2.reserve()}'
probe('BU-01', 'Budget', '12 reserves then 13th', 'ValueError', lambda: (lambda b: ([b.reserve() for _ in range(13)]))(k.Budget()))
probe('BU-02', 'Budget', 'fresh object after exhaustion (run-wide enforcement?)', 'still exhausted for same run', budget_fresh)
def budget_reset():
    b = k.Budget(); [b.reserve() for _ in range(12)]; b._used = 0; return f'after b._used=0 reserve -> {b.reserve()}'
probe('BU-03', 'Budget', 'private counter reset after exhaustion', 'not resettable', budget_reset)
def budget_threads():
    old = sys.getswitchinterval(); sys.setswitchinterval(1e-6)
    worst = 0
    try:
        for trial in range(200):
            b = k.Budget(); ok = [0]; lock = threading.Lock(); barrier = threading.Barrier(16)
            def w():
                barrier.wait()
                for _ in range(4):
                    try: b.reserve()
                    except ValueError: continue
                    with lock: ok[0] += 1
            ts = [threading.Thread(target=w) for _ in range(16)]
            [t.start() for t in ts]; [t.join() for t in ts]
            worst = max(worst, ok[0], b._used)
    finally: sys.setswitchinterval(old)
    return f'max successful reserves over 200 trials x 16 threads x 4 = {worst}'
probe('BU-04', 'Budget', 'concurrent threads (documented not thread-safe)', 'max 12', budget_threads)

# ---------------- oversize / timing ----------------
def timed(fn, reps=1):
    tracemalloc.start(); t0 = time.perf_counter(); r = None
    for _ in range(reps): r = fn()
    dt = (time.perf_counter() - t0) / reps; _, peak = tracemalloc.get_traced_memory(); tracemalloc.stop()
    return r, dt, peak
big_ticket = {f'k{i}': i for i in range(10**6)}
r, dt, peak = timed(lambda: k.authorize(big_ticket, T, A, [C], None, 0))
probe('OS-01', 'authorize', 'ticket dict with 10**6 keys', 'deny-invalid (fast)', lambda: f'{r}; {dt*1000:.1f} ms; traced peak {peak/1e6:.1f} MB')
huge = 'a' * (50 * 10**6)
r, dt, peak = timed(lambda: k.authorize(T, T, {**A, 'payload_sha256': huge}, [C], None, 0))
probe('OS-02', 'authorize', 'payload_sha256 of 50M chars', 'deny-invalid (fast)', lambda: f'{r}; {dt*1000:.3f} ms; traced peak {peak/1e3:.1f} KB')
r, dt, peak = timed(lambda: k.authorize(T, T, A, [C] * 10**6, None, 0))
probe('OS-03', 'authorize', 'capabilities list of 10**6', 'deny-invalid (fast)', lambda: f'{r}; {dt*1000:.3f} ms')
r, dt, peak = timed(lambda: k.accept_result(T, T, R(summary=huge), 'engineering'))
probe('OS-04', 'accept_result', 'summary 50M chars', 'False (fast)', lambda: f'{r}; {dt*1000:.3f} ms')
r, dt, peak = timed(lambda: k.accept_result(T, T, R(evidence=['e'] * 10**6), 'engineering'))
probe('OS-05', 'accept_result', 'evidence list 10**6', 'False (fast)', lambda: f'{r}; {dt*1000:.3f} ms')
big_result = {f'k{i}': i for i in range(10**6)}
r, dt, peak = timed(lambda: k.accept_result(T, T, big_result, 'engineering'))
probe('OS-06', 'accept_result', 'result dict with 10**6 keys', 'False (fast)', lambda: f'{r}; {dt*1000:.1f} ms; traced peak {peak/1e6:.1f} MB')
r, dt, peak = timed(lambda: k.authorize(T, T, A, [{**C, 'target': str(i)} for i in range(63)] + [C], None, 0), reps=2000)
probe('OS-07', 'authorize', '64 caps, match last (worst case), mean of 2000', 'bounded', lambda: f'{r}; {dt*1e6:.1f} us/call')

if __name__ == '__main__':
    out = HERE / 'kernel_probe_results.json'
    out.write_text(json.dumps(ROWS, indent=1))
    for row in ROWS:
        print(' | '.join(str(row[c]) for c in ('id', 'fn', 'input', 'expected', 'actual', 'match', 'handling')))
