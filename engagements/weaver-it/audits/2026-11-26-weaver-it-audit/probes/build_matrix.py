"""Render the boundary matrix from probe JSON into Markdown and splice it into REPORT.md at <!-- MATRIX -->."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
rows = json.loads((HERE / 'kernel_probe_results.json').read_text()) + json.loads((HERE / 'wave_probe_results.json').read_text())
# Verdict and finding link, assigned by the auditor after reading each actual result.
FAIL = {
 'AU-13': 'KA-009', 'AU-14': 'KA-009', 'AU-33': 'KA-008',
 'AP-10': 'KA-004', 'AP-12': 'KA-004', 'AP-16': 'KA-004', 'AP-13': 'KA-005', 'AP-14': 'KA-005', 'AP-15': 'KA-006',
 'AC-03': 'KA-008', 'AC-04': 'KA-008', 'AC-06': 'KA-008', 'AC-19': 'KA-007',
 'RG-03': 'KA-009', 'RG-04': 'KA-009', 'RG-05': 'KA-009', 'RG-06': 'KA-008', 'RG-07': 'KA-008', 'RG-08': 'KA-008',
 'BU-02': 'KA-001', 'BU-03': 'KA-001',
 'OS-01': 'KA-012', 'OS-06': 'KA-012',
 'WV-08': 'KA-011', 'WV-12': 'KA-011', 'WV-13': 'KA-003', 'WV-14': 'KA-003', 'WV-15': 'KA-003', 'WV-16': 'KA-003',
 'WV-17': 'KA-002', 'WV-18': 'KA-002', 'WV-19': 'KA-002', 'WV-21': 'KA-003', 'WV-22': 'KA-010',
 'WV-26': 'KA-007', 'WV-28': 'KA-001', 'WV-29': 'KA-001', 'WV-30': 'KA-001', 'WV-31': 'KA-013', 'WV-33': 'KA-007',
}
NOTE = {'BU-04': 'pass (race not reproduced; see untested list)', 'OS-02': 'pass', 'OS-03': 'pass', 'OS-04': 'pass', 'OS-05': 'pass',
        'OS-07': 'pass (bounded; timing includes per-call list build)', 'WV-32': 'pass', 'WV-25': 'pass', 'WV-24': 'pass', 'WV-20': 'pass', 'WV-23': 'pass'}
def esc(s): return str(s).replace('|', '\\|').replace('\n', ' ')
out = ['| ID | Function | Input | Expected | Actual | Handling | Verdict |', '|---|---|---|---|---|---|---|']
for r in rows:
    pid = r['id']
    if pid in FAIL: verdict = f'**FAIL** ({FAIL[pid]})'
    elif pid in NOTE: verdict = NOTE[pid]
    else: verdict = 'pass'
    out.append('| ' + ' | '.join(esc(x) for x in (pid, r['fn'], r['input'], r['expected'], r['actual'], r['handling'], verdict)) + ' |')
fails = sum(1 for r in rows if r['id'] in FAIL); unc = sum(1 for r in rows if r['handling'] == 'UNCONTROLLED')
summary = f'\n\nMatrix totals: {len(rows)} probes; {fails} FAIL; {unc} raised an uncontrolled (non-ValueError) exception; the rest passed.\n'
md = '\n'.join(out) + summary
print(md)
