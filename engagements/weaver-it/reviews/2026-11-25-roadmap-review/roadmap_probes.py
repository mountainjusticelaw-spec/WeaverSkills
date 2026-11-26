"""Synthetic recipe probes for the supplied roadmap, not a Weaver IT candidate audit."""
import hashlib
import json
import math
import pathlib
import platform
import sqlite3
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent
results = {
    'scope': 'Isolated synthetic probes of roadmap recipes and library behavior; not execution of a new Weaver IT or gateway release.',
    'python': sys.version,
    'platform': platform.platform(),
    'sqlite': sqlite3.sqlite_version,
    'evidence_classification': 'Independently Measured',
    'probes': {}
}

# The supplied serializer sorts Python strings, not UTF-16 code unit arrays.
keys = ['\ue000', '\U00010000']
obj = {k: 0 for k in keys}
python_order = sorted(obj)
utf16_order = sorted(obj, key=lambda k: k.encode('utf-16-be'))
wire = json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
results['probes']['R01_canonicalization'] = {
    'input_key_codepoints': [f'U+{ord(k):04X}' for k in keys],
    'python_sorted_codepoints': [f'U+{ord(k):04X}' for k in python_order],
    'rfc8785_utf16_sorted_codepoints': [f'U+{ord(k):04X}' for k in utf16_order],
    'orders_equal': python_order == utf16_order,
    'python_serialized_utf8_hex': wire.encode('utf-8').hex(),
    'large_int_json': json.dumps({'n': 9007199254740993}),
    'large_int_equal_after_binary64_roundtrip': 9007199254740993 == int(float(9007199254740993)),
}

# A bytes boundary does not supply a strict JSON grammar/duplicate-key policy.
malformed = {
    'duplicate_keys_last_value': json.loads(b'{"principal":"alice","principal":"bob"}'),
    'NaN_accepted_by_default': math.isnan(json.loads(b'{"x":NaN}')['x']),
    'lone_surrogate_codepoint': ord(json.loads(b'"\\ud800"')),
}
deep = ('[' * 2000 + '0' + ']' * 2000).encode()
try:
    json.loads(deep)
    malformed['deep_input_outcome'] = 'parsed'
except Exception as exc:
    malformed['deep_input_outcome'] = type(exc).__name__
malformed['deep_input_bytes'] = len(deep)
results['probes']['R02_default_json'] = malformed

try:
    import pydantic
    from pydantic import BaseModel, ConfigDict
    class FrozenResult(BaseModel):
        model_config = ConfigDict(strict=True, frozen=True, extra='forbid')
        evidence: list[str]
    model = FrozenResult(evidence=['original'])
    before = model.model_dump()
    model.evidence.append('mutated-after-validation')
    results['probes']['R03_frozen_nested_list'] = {
        'pydantic_version': pydantic.__version__,
        'before': before,
        'after': model.model_dump(),
        'nested_mutation_succeeded': model.evidence != before['evidence'],
    }
except ImportError:
    results['probes']['R03_frozen_nested_list'] = {'status':'Unverified: pydantic unavailable'}

# Bounded external watchdog prevents an intentionally noncooperative fixture hanging the auditor.
child_source = '''import asyncio
async def worker():
    print("worker_started", flush=True)
    while True:
        try:
            await asyncio.sleep(60)
        except asyncio.CancelledError:
            print("cancellation_suppressed", flush=True)
async def main():
    try:
        async with asyncio.timeout(0.02):
            async with asyncio.TaskGroup() as group:
                group.create_task(worker())
    except TimeoutError:
        print("timeout_returned", flush=True)
    print("manager_returned", flush=True)
asyncio.run(main())
'''
(ROOT / 'noncooperative_taskgroup.py').write_text(child_source)
start = time.perf_counter()
try:
    completed = subprocess.run([sys.executable, '-u', str(ROOT/'noncooperative_taskgroup.py')], capture_output=True, text=True, timeout=1.0)
    task_result = {'outcome':'exited','exit_code':completed.returncode,'stdout':completed.stdout,'stderr':completed.stderr}
except subprocess.TimeoutExpired as exc:
    out = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or '')
    err = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or '')
    task_result = {'outcome':'external_watchdog_terminated_child','stdout':out,'stderr':err}
task_result.update({'asyncio_timeout_seconds':0.02,'external_watchdog_seconds':1.0,'elapsed_seconds':time.perf_counter()-start,
                    'limitation':'Tests the specified TaskGroup/timeout composition; no complete builder cleanup implementation exists.'})
results['probes']['R04_taskgroup_timeout'] = task_result

# Restore from a pre-consumption backup can resurrect authority unless a separate restore policy invalidates it.
with tempfile.TemporaryDirectory(prefix='weaver-roadmap-') as td:
    source = sqlite3.connect(str(pathlib.Path(td)/'live.sqlite'), autocommit=True)
    source.execute('CREATE TABLE receipts (op_id TEXT PRIMARY KEY, state TEXT, expires_at INTEGER)')
    source.execute("INSERT INTO receipts VALUES ('synthetic-operation', 'ISSUED', 1000)")
    backup = sqlite3.connect(str(pathlib.Path(td)/'backup.sqlite'), autocommit=True)
    source.backup(backup)
    source.execute('BEGIN IMMEDIATE')
    source.execute("UPDATE receipts SET state='CONSUMED' WHERE op_id='synthetic-operation' AND state='ISSUED'")
    source.execute('COMMIT')
    results['probes']['R05_old_backup'] = {
        'live_state':source.execute('SELECT state FROM receipts').fetchone()[0],
        'restored_snapshot_state':backup.execute('SELECT state FROM receipts').fetchone()[0],
        'restored_row_would_pass_issued_unexpired_check_at_time_100': bool(backup.execute("SELECT 1 FROM receipts WHERE state='ISSUED' AND expires_at>100").fetchone()),
        'limitation':'A minimal illustrative store, not the proposed full reference or gateway; no restore invalidation implemented in this fixture.'
    }
    source.close(); backup.close()

n = 1000
upper = 1 - 0.05**(1/n)
n2, successes = 300, 294
p = successes/n2
z = 1.959963984540054
center=(p+z*z/(2*n2))/(1+z*z/n2)
half=z*math.sqrt(p*(1-p)/n2+z*z/(4*n2*n2))/(1+z*z/n2)
results['probes']['R06_statistics'] = {
    'zero_failures_n':n,'one_sided_95_percent_binomial_upper':upper,
    'routing_successes':successes,'routing_trials':n2,'two_sided_95_percent_wilson_interval':[center-half,center+half],
    'assumptions':'Common-probability independent Bernoulli trials; curated adversarial tests need not satisfy these assumptions.'
}
results['probe_source_sha256'] = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
(ROOT/'probe-results.json').write_text(json.dumps(results, indent=2, ensure_ascii=True)+'\n')
print(json.dumps(results, indent=2, ensure_ascii=True))
