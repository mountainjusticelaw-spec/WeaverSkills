#!/usr/bin/env python3
"""Extract named passages from the original and the tightened samples, count words, and run the
inventory check on each passage in isolation (anchors must be inside the passage itself, or be a
declared rewording found in the passage, or a declared move to a register row tagged in the passage).
Usage: python3 -I passages.py <orig.md> <v1.md> <v2.md> <v3.md> <subs.json> <register.csv> <outdir>
"""
import sys, re, json, csv, subprocess, os
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from inventory import INV
orig, v1, v2, v3, subsf, regf, outdir = sys.argv[1:8]
P = [  # (label, line-start regex, inventory id range)
 ("SJ row (A10.2)",          r"^\| Summary judgment \(§ 9-11-56\)", "2.16-2.24"),
 ("MTD row (A10.2)",         r"^\| Motion to dismiss for failure",   "2.8-2.14"),
 ("Sweep 1 Bars",            r"^\| 1 \| \*\*Bars",                   "3.4-3.18"),
 ("Sweep 3 Defenses",        r"^\| 3 \| \*\*Defenses",               "3.23-3.31"),
 ("Sweep 4 Counter-moves",   r"^\| 4 \| \*\*Counter-moves",          "3.32-3.41"),
 ("Sweep 5 Remedies",        r"^\| 5 \| \*\*Remedies",               "3.42-3.58"),
 ("Sweep 6 Vehicles",        r"^\| 6 \| \*\*Vehicles",               "3.59-3.63"),
 ("Sweep 7 Proof",           r"^\| 7 \| \*\*Proof",                  "3.64-3.73"),
 ("A10.7 line 7 Exposure",   r"^7\. \*\*Exposure stated",            "7.16-7.21"),
]
def grab(path, rx):
    for l in open(path, encoding='utf-8').read().split('\n'):
        if re.match(rx, l): return l
    return None
def key(i):
    if i.startswith('H'): return (0, int(i[1:]))
    s, n = i.split('.'); return (int(s), int(n))
print(f"{'passage':26s} {'ids':10s} {'items':>5s} {'L/K':>4s} {'rows':>4s} | {'orig':>5s} {'v1':>5s} {'v2':>5s} {'v3':>5s} | v1% v3%")
for label, rx, ids in P:
    lo, hi = ids.split('-')
    items = [i for i in INV if key(lo) <= key(i[0]) <= key(hi)]
    rows = sorted({x.strip() for i in items for x in i[4].split(',') if re.fullmatch(r'[SCR]\d+', x.strip())})
    texts = {}
    for name, path in (('orig', orig), ('v1', v1), ('v2', v2), ('v3', v3)):
        l = grab(path, rx); texts[name] = l
        fn = os.path.join(outdir, re.sub(r'[^A-Za-z0-9]+', '_', label).strip('_') + '.' + name + '.md')
        open(fn, 'w', encoding='utf-8').write((l or '') + '\n')
    w = {k: len((v or '').split()) for k, v in texts.items()}
    print(f"{label:26s} {ids:10s} {len(items):5d} {sum(1 for i in items if i[1] in 'LK'):4d} {len(rows):4d} | {w['orig']:5d} {w['v1']:5d} {w['v2']:5d} {w['v3']:5d} | {100*(w['v1']-w['orig'])/w['orig']:+.0f}% {100*(w['v3']-w['orig'])/w['orig']:+.0f}%")
