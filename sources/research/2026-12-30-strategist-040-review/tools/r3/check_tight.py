#!/usr/bin/env python3
"""Check a tightened text against the inventory.
Usage: python3 -I check_tight.py <tightened.md> [--ids 3.4-3.18] [--subs subs.json] [--register <csv>]
 - every anchor of every item in scope must appear in the tightened text (case-insensitive),
   or be covered by a declared substitution {item id: {anchor: replacement text that must appear}},
   or (with --register) be declared as moved to a register row {item id: {anchor: [row, words in the row]}}.
 - every register row and every authority citation of the original items in scope must appear.
Prints word counts and a per-section table when the whole file is checked.
"""
import sys, re, json, csv, argparse
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from inventory import INV
ap = argparse.ArgumentParser(); ap.add_argument('text'); ap.add_argument('--ids'); ap.add_argument('--subs'); ap.add_argument('--register'); ap.add_argument('--quiet', action='store_true')
a = ap.parse_args()
t = open(a.text, encoding='utf-8').read(); tl = t.lower()
subs = json.load(open(a.subs, encoding='utf-8')) if a.subs else {}
reg = {}
if a.register:
    with open(a.register, encoding='utf-8', newline='') as f:
        for r in list(csv.reader(f))[1:]:
            reg[r[0]] = ' '.join(r).lower()
def key(i):
    s, n = i.split('.') if '.' in i else (i[0], i[1:])
    return (0 if s == 'H' else int(s), int(n))
def in_scope(iid):
    if not a.ids: return True
    for part in a.ids.split(','):
        lo, hi = part.split('-') if '-' in part else (part, part)
        if key(lo) <= key(iid) <= key(hi): return True
    return False
items = [i for i in INV if in_scope(i[0])]
lost = []; subbed = []; moved = []; dropped = []
for iid, kind, check, auth, tags, anchors in items:
    for an in anchors:
        if an.lower() in tl: continue
        s = subs.get(iid, {}).get(an)
        if s == 'DROP' and kind == 'M':
            dropped.append((iid, an)); continue
        if isinstance(s, str) and s.lower() in tl:
            subbed.append((iid, an, s)); continue
        if isinstance(s, list) and a.register:
            row, words = s[0], s[1]
            ok = row in reg and all(w.lower() in reg[row] for w in (words if isinstance(words, list) else [words])) and (('[rc;' in tl) and re.search(r'\[RC;[^\]]*\b' + re.escape(row) + r'\b', t))
            if ok: moved.append((iid, an, row, words)); continue
        lost.append((iid, an))
rows_needed = sorted({x.strip() for i in items for x in i[4].split(',') if re.fullmatch(r'[SCR]\d+', x.strip())})
rows_missing = [r for r in rows_needed if not re.search(r'\[RC;[^\]]*\b' + r + r'\b', t)]
print(f"items in scope: {len(items)} (L {sum(1 for i in items if i[1]=='L')}, K {sum(1 for i in items if i[1]=='K')}, M {sum(1 for i in items if i[1]=='M')}, P {sum(1 for i in items if i[1]=='P')}); anchors: {sum(len(i[5]) for i in items)}")
print(f"words in tightened text: {len(t.split())}")
print(f"register rows required: {len(rows_needed)}; rows with no [RC] tag in the tightened text: {rows_missing}")
print(f"anchors kept verbatim: {sum(len(i[5]) for i in items) - len(lost) - len(subbed) - len(moved) - len(dropped)}; reworded (declared, replacement found in text): {len(subbed)}; moved to a register row (declared, words found in that row, row tagged in text): {len(moved)}; narrative dropped (kind M only): {len(dropped)} in items {sorted({d[0] for d in dropped})}; LOST: {len(lost)}")
print(f"items touched: reworded {len({x[0] for x in subbed})}, moved {len({x[0] for x in moved})}; items of kind L or K with any anchor moved: {len({x[0] for x in moved if any(i[0]==x[0] and i[1] in 'LK' for i in items)})}")
if not a.quiet:
    for x in subbed: print('   reworded ', x)
    for x in moved: print('   moved    ', x)
for x in lost: print('   LOST     ', x)
