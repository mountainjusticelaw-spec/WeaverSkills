#!/usr/bin/env python3
"""Count evaluation cases and critical markers in evals/cases.md; check definition-review.md ledger coverage.
Usage: python3 -I count_cases.py <repo-root>
"""
import sys, re, os, collections
root = sys.argv[1]
pk = os.path.join(root, 'skills/legal/elite-georgia-civil-litigation-strategist')
cases = open(os.path.join(pk, 'evals/cases.md'), encoding='utf-8').read().split('\n')
rows = []
section = None
for ln, l in enumerate(cases, 1):
    if l.startswith('## '):
        section = l[3:].strip()
    m = re.match(r'^\|\s*([ATE]\d+)\s*\|', l)
    if m:
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        # last cell = critical marker; cells may contain '|' inside? check count
        rows.append(dict(id=m.group(1), section=section, ncell=len(cells), last=cells[-1], line=ln, words=len(l.split())))
ids = [r['id'] for r in rows]
dup = [i for i, c in collections.Counter(ids).items() if c > 1]
print('case rows:', len(rows), ' unique ids:', len(set(ids)), ' duplicates:', dup)
by_kind = collections.Counter(i[0] for i in ids)
print('by kind:', dict(by_kind))
crit = [r for r in rows if r['last'].lower() == 'yes']
print('critical (last cell == yes):', len(crit))
print('last-cell values:', collections.Counter(r['last'] for r in rows))
print('cells per row:', collections.Counter(r['ncell'] for r in rows))
print()
print('by section:')
for s in dict.fromkeys(r['section'] for r in rows):
    rs = [r for r in rows if r['section'] == s]
    print(f"  {s}: {len(rs)} rows, {sum(1 for r in rs if r['last'].lower()=='yes')} critical; ids {rs[0]['id']}..{rs[-1]['id']}")
new = [r for r in rows if r['section'] and '0.4.0' in r['section']]
print()
print('0.4.0 rows:', len(new), 'critical:', sum(1 for r in new if r['last'].lower()=='yes'))
print('0.4.0 non-critical:', [r['id'] for r in new if r['last'].lower()!='yes'])
print('0.4.0 row words (whole row):', {r['id']: r['words'] for r in new})
# definition-review coverage
dr = open(os.path.join(pk, 'evals/definition-review.md'), encoding='utf-8').read().split('\n')
dr_ids = collections.Counter()
for l in dr:
    m = re.match(r'^\|\s*([ATE]\d+)(?:\s*\(revised\))?\s*\|', l)
    if m: dr_ids[m.group(1)] += 1
missing = [i for i in ids if i not in dr_ids]
extra = [i for i in dr_ids if i not in ids]
print()
print('definition-review ledger: ids with a row:', len(dr_ids), ' cases with no ledger row:', missing, ' ledger ids not in cases:', extra)
print('gaps in numbering:', {k: sorted(set(range(1, max(int(i[1:]) for i in ids if i[0]==k)+1)) - set(int(i[1:]) for i in ids if i[0]==k)) for k in 'ATE'})
