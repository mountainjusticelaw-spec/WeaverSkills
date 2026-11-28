"""Plant one defect at a time in a scratch copy and confirm the suite fails."""
import shutil, subprocess, sys, tempfile, pathlib
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
M = [
 ('kernel.py', "return result['status'] != 'complete' or len(result['evidence']) > 0", "return True", 'empty complete evidence'),
 ('kernel.py', "    if any(d == REVIEWER for d in domains):\n        raise ValueError('the reviewer cannot be a worker')\n", "", 'reviewer as primary (check)'),
 ('kernel.py', "not all(d in WORKER_ROLES for d in domains)", "not all(d in ROLES for d in domains)", 'reviewer as primary (set); expected miss: the explicit reviewer check still rejects'),
 ('kernel.py', "    if type(complex_task) is not bool or type(high_risk) is not bool:\n        raise ValueError('invalid routing request')\n", "", 'non-bool flags'),
 ('kernel.py', "type(result['status']) is str and result['status'] in RESULT_STATUSES", "result['status'] in RESULT_STATUSES", 'status type order'),
 ('kernel.py', "if type(x) is not dict or len(x) != len(keys):", "if type(x) is not dict:", 'cardinality first (WIR-009)'),
 ('kernel.py', "    if not all(type(k) is str for k in x):\n        return False\n", "", 'primitive key types'),
 ('kernel.py', "        encoded = x.encode('utf-8')  # lone surrogates raise here", "        encoded = x.encode('utf-8', 'surrogatepass')", 'lone surrogates'),
 ('kernel.py', "    return len(encoded) <= max_bytes", "    return True", 'byte limit'),
 ('kernel.py', "type(expected_agent) is str and expected_agent in WORKER_ROLES", "type(expected_agent) is str", 'unknown expected agent'),
 ('kernel.py', "type(result['agent']) is str and result['agent'] == expected_agent", "type(result['agent']) is str", 'mismatched agent'),
 ('kernel.py', "_ticket(result['ticket']) and result['ticket'] == current", "_ticket(result['ticket'])", 'result ticket binding'),
 ('kernel.py', "RESULT_STATUSES = frozenset(('complete', 'partial', 'blocked'))", "RESULT_STATUSES = frozenset(('complete', 'partial', 'blocked', 'failed'))", 'worker-reported failed'),
 ('kernel.py', "if not (_string(builder) and _string(reviewer) and type(verdict) is str", "if not (_string(builder) and _string(reviewer) and verdict == 'approve'", 'verdict type order'),
 ('kernel.py', "def route(domains, *, complex_task, high_risk):", "def route(domains, complex_task=False, high_risk=False):", 'positional flags'),
 ('kernel.py', "    return 'approved-plan-only'\n\n\nclass ApprovalLedger", "    globals().setdefault('_used_approvals', set())\n    return 'approved-plan-only'\n\n\nclass ApprovalLedger", 'stateful decision'),
 ('kernel.py', "    if {i: action[i] for i in CAP_KEYS} not in capabilities:\n        return 'deny-capability'\n", "", 'capability check'),
 ('kernel.py', "    return digest == action_digest(x)", "    return True", 'digest recompute'),
 ('kernel.py', "and len(capabilities) <= MAX_CAPABILITIES", "", 'capability list bound'),
 ('weaver_wave.py', "        if time.monotonic() > deadline:  # WIR-003: a late result is discarded\n            return {'agent': agent, 'status': 'timeout'} if eligible() else stale(agent)\n", "", 'late result (WIR-003)'),
 ('weaver_wave.py', "    if not eligible():\n        return [stale(a) for a in agents]\n\n    deadline", "    deadline", 'stale start initial check; expected miss: each worker re-checks before reserving'),
 ('weaver_wave.py', "    async def invoke(agent):\n        if not eligible():\n            return stale(agent)\n", "    async def invoke(agent):\n        budget.reserve()\n        if not eligible():\n            return stale(agent)\n", 'reserve before eligibility'),
 ('weaver_wave.py', "    plan = route(worker_roles, complex_task=True, high_risk=False)\n    agents = plan.worker_roles", "    agents = tuple(worker_roles) + (('independent-audit',) if len(worker_roles) > 1 else ())", 'phantom reviewer / no routing'),
 ('weaver_wave.py', "            return {'agent': agent, 'status': 'failed'} if eligible() else stale(agent)", "            raise", 'adapter exception escapes'),
 ('kernel.py', "type(expected_agent) is str and expected_agent in WORKER_ROLES", "type(expected_agent) is str and expected_agent in ROLES", 'reviewer admitted as worker result (PR 72 review)'),
 ('weaver_wave.py', "    if type(worker_roles) is tuple:  # RoutePlan.worker_roles\n        worker_roles = list(worker_roles)\n", "", 'RoutePlan tuple refused (PR 72 review)'),
 ('weaver_wave.py', "status = 'timeout' if time.monotonic() >= deadline - DEADLINE_SLACK else 'failed'", "status = 'timeout'", 'adapter TimeoutError reported as timeout (PR 72 review)'),
]
def run(root):
    # discover puts the start directory on sys.path, so -I is safe here.
    return subprocess.run([sys.executable, '-I', '-B', '-m', 'unittest', 'discover', '-s', str(root / 'tests'),
                           '-t', str(root / 'tests'), '-p', 'test_[ksw]*.py'],
                          capture_output=True, text=True, timeout=120)
d0 = pathlib.Path(tempfile.mkdtemp()); shutil.copytree(SRC, d0 / 'k', ignore=shutil.ignore_patterns('__pycache__'))
c = run(d0 / 'k'); shutil.rmtree(d0)
assert c.returncode == 0 and 'Ran 0 tests' not in c.stderr, c.stderr[-2000:]
print('control: ' + c.stderr.strip().splitlines()[-3] + ' ' + c.stderr.strip().splitlines()[-1])
caught = missed = 0
for f, old, new, label in M:
    d = pathlib.Path(tempfile.mkdtemp())
    shutil.copytree(SRC, d / 'k', ignore=shutil.ignore_patterns('__pycache__'))
    p = d / 'k' / f
    t = p.read_text()
    assert t.count(old) == 1, label
    p.write_text(t.replace(old, new))
    # Coverage test needs the repo path; run the suite without it.
    r = run(d / 'k')
    ok = r.returncode != 0
    caught += ok; missed += not ok
    why = [l for l in r.stderr.splitlines() if l.startswith(('FAIL:', 'ERROR:'))][:2]
    print(('CAUGHT ' if ok else 'MISSED ') + label + ('  ' + '; '.join(why) if ok else ''))
    shutil.rmtree(d)
print(f'{caught} caught, {missed} missed of {len(M)}')
