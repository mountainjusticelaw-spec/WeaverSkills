#!/usr/bin/env python3
"""Section-scoped check: each inventory item's anchors are looked for inside the tightened text of the item's own
section (header, A10.1 ... A10.9). Anchors found only in another section are listed as cross-section dependencies.
Usage: python3 -I check_sections.py <tightened.md> <subs.json> <register.csv>
"""
import sys, re, json, csv
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from inventory import INV
t = open(sys.argv[1], encoding='utf-8').read()
subs = json.load(open(sys.argv[2], encoding='utf-8'))
reg = {}
with open(sys.argv[3], encoding='utf-8', newline='') as f:
    for r in list(csv.reader(f))[1:]: reg[r[0]] = ' '.join(r).lower()
sec = {'H': []}; cur = 'H'
for l in t.split('\n'):
    m = re.match(r'## A10\.(\d)', l)
    if m: cur = m.group(1); sec[cur] = []
    sec[cur].append(l)
sec = {k: '\n'.join(v) for k, v in sec.items()}
tl = t.lower()
cross = []; lost = []; kept = rew = mov = drop = 0
for iid, kind, check, auth, tags, anchors in INV:
    s = sec['H' if iid.startswith('H') else iid.split('.')[0]]; sl = s.lower()
    for an in anchors:
        if an.lower() in sl: kept += 1; continue
        sub = subs.get(iid, {}).get(an)
        if sub == 'DROP' and kind == 'M': drop += 1; continue
        if isinstance(sub, str) and sub.lower() in sl: rew += 1; continue
        if isinstance(sub, list) and sub[0] in reg and all(w.lower() in reg[sub[0]] for w in sub[1]) and re.search(r'\[RC;[^\]]*\b' + sub[0] + r'\b', s): mov += 1; continue
        # found elsewhere in the file?
        where = [k for k, v in sec.items() if an.lower() in v.lower() or (isinstance(sub, str) and sub.lower() in v.lower())]
        if isinstance(sub, list) and sub[0] in reg and all(w.lower() in reg[sub[0]] for w in sub[1]) and re.search(r'\[RC;[^\]]*\b' + sub[0] + r'\b', t):
            where = where or ['row ' + sub[0] + ' (tagged in another section)']
        (cross if where else lost).append((iid, an, where))
print(f"anchors: kept in own section {kept}; reworded in own section {rew}; moved to a row tagged in own section {mov}; narrative dropped {drop}; found only in another section {len(cross)}; LOST {len(lost)}")
import collections
by = collections.OrderedDict()
for iid, an, where in cross: by.setdefault(iid, []).append(f"{an!r} -> {'/'.join('A10.'+w if w.isdigit() else w for w in where)}")
for k, v in by.items(): print('  cross', k, '|', ' ; '.join(v))
for x in lost: print('  LOST', x)
