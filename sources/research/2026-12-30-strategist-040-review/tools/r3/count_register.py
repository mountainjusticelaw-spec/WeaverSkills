#!/usr/bin/env python3
"""Recount the authority register: rows by kind, status, read level, route, date; compare two versions.
Usage: python3 -I count_register.py <new-root> [<base-root>]
"""
import sys, csv, os, collections, re
def load(root):
    p = os.path.join(root, 'skills/legal/elite-georgia-civil-litigation-strategist/references/authority-register.csv')
    with open(p, encoding='utf-8', newline='') as f:
        rd = list(csv.reader(f))
    return rd[0], rd[1:]
hdr, rows = load(sys.argv[1])
print('header:', hdr)
print('data rows:', len(rows), ' columns per row:', collections.Counter(len(r) for r in rows))
idx = {h: i for i, h in enumerate(hdr)}
ids = [r[0] for r in rows]
print('duplicate ids:', [i for i, c in collections.Counter(ids).items() if c > 1])
kindcol = hdr[1]
print('by', kindcol, ':', dict(collections.Counter(r[1] for r in rows)))
print('by id prefix:', dict(collections.Counter(re.match(r'[A-Z]+', i).group(0) for i in ids)))
for col in ('status', 'read_level', 'route', 'checked_on'):
    print('by', col, ':', dict(collections.Counter(r[idx[col]] for r in rows)))
cases = [r for r in rows if r[0].startswith('C')]
print('case rows (C-prefix):', len(cases), dict(collections.Counter(r[idx['read_level']] for r in cases)))
print('case rows by type col:', len([r for r in rows if r[1] == 'case']))
for st in ('DISCREPANCY', 'LEAD', 'CORRECTED', 'VERIFIED'):
    print(st, ':', [r[0] for r in rows if r[idx['status']] == st])
print('read_level full/whole:', [(r[0], r[idx['read_level']]) for r in rows if 'full' in r[idx['read_level']] or 'whole' in r[idx['read_level']]])
# rows by skill_section containing A10
a10 = [r for r in rows if 'A10' in r[idx['skill_section']].split('/')]
print('rows with A10 in skill_section:', len(a10), 'statuses:', dict(collections.Counter(r[idx['status']] for r in a10)))
print('  ids:', ' '.join(r[0] for r in a10))
aop = [r for r in rows if any(re.fullmatch(r'A[1-9]', s.strip()) for s in r[idx['skill_section']].split('/'))]
print('rows with A1..A9 in skill_section:', len(aop), 'statuses:', dict(collections.Counter(r[idx['status']] for r in aop)))
print('  non-CONFIRMED among them:', [(r[0], r[idx['status']], r[idx['skill_section']]) for r in aop if r[idx['status']] != 'CONFIRMED-CHECK'])
print('skill_section values (distinct tokens):', sorted(set(s.strip() for r in rows for s in r[idx['skill_section']].split('/'))))
if len(sys.argv) > 2:
    bh, brows = load(sys.argv[2])
    bd = {r[0]: r for r in brows}; nd = {r[0]: r for r in rows}
    added = [i for i in nd if i not in bd]; removed = [i for i in bd if i not in nd]
    print()
    print('base rows:', len(brows), ' added:', len(added), ' removed:', removed)
    print('added by prefix:', dict(collections.Counter(re.match(r'[A-Z]+', i).group(0) for i in added)))
    print('added ids:', added[0], '..', added[-1])
    print('added by type/read_level/route/status:')
    for col in (1, idx['read_level'], idx['route'], idx['status'], idx['checked_on']):
        print('   ', hdr[col], dict(collections.Counter(nd[i][col] for i in added)))
    changed = [i for i in nd if i in bd and nd[i] != bd[i]]
    print('changed earlier rows:', changed)
    for i in changed:
        cols = [hdr[k] for k in range(len(hdr)) if nd[i][k] != bd[i][k]]
        print('   ', i, 'columns changed:', cols)
    print('row order preserved for base rows:', [r[0] for r in rows if r[0] in bd] == [r[0] for r in brows])
    nb = sum(len(','.join(nd[i]).encode()) for i in added); nw = sum(len(' '.join(nd[i]).split()) for i in added)
    print('added rows: bytes ~', nb, ' words ~', nw)
    lim = idx['limits']
    print('words in limits col of added rows:', sum(len(nd[i][lim].split()) for i in added), ' in proposition col:', sum(len(nd[i][3].split()) for i in added))
