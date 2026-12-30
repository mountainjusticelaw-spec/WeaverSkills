#!/usr/bin/env python3
"""Approximate analysis length of each run-8 answer: words before the first line that names the
Citation Audit Table (the cap excludes the table, draft text, the COMPLETION block and the action list;
this count does not remove draft text or an action list that comes before the table, so it over-counts).
Usage: python3 -I run8_lengths.py <run dir>"""
import sys, re, glob, os, statistics as st
d = sys.argv[1]
res = []
for f in sorted(glob.glob(os.path.join(d, 'batch*-answers.md'))):
    t = open(f, encoding='utf-8').read()
    parts = re.split(r'(?m)^## ([ATE]\d+)\s*$', t)
    for i in range(1, len(parts), 2):
        cid, body = parts[i], parts[i + 1]
        m = re.search(r'\*\*Mode:?\*\*:?\s*([A-Za-z\-]+)', body) or re.search(r'Mode:\s*\**([A-Za-z\-]+)', body)
        mode = m.group(1) if m else '?'
        cut = re.search(r'(?im)^.*citation audit table.*$', body)
        pre = body[:cut.start()] if cut else body
        cases = len(set(re.findall(r'\*[A-Z][^*\n]{2,60}? v\. [^*\n]{2,60}?\*', body)))
        rows = len(re.findall(r'(?m)^\|\s*\d+\s*\|', body))
        res.append((cid, mode, len(pre.split()), len(body.split()), bool(cut), rows, cases))
print(f"answers: {len(res)}")
by = {}
for r in res: by.setdefault(r[1], []).append(r)
for mode, rs in sorted(by.items(), key=lambda x: -len(x[1])):
    pre = sorted(r[2] for r in rs); tot = sorted(r[3] for r in rs); rows = sorted(r[5] for r in rs)
    q = lambda a, p: a[min(len(a) - 1, int(p * len(a)))]
    print(f"mode {mode:12s} n={len(rs):3d} | words before the audit table: median {q(pre, .5)}, 75th pct {q(pre, .75)}, max {pre[-1]} | whole answer: median {q(tot, .5)}, max {tot[-1]} | numbered audit rows: median {q(rows, .5)}, max {rows[-1]}")
std = [r for r in res if r[1].lower().startswith('standard')]
for lim in (600, 700, 800, 900, 1000):
    print(f"  Standard answers with more than {lim} words before the audit table: {sum(1 for r in std if r[2] > lim)} of {len(std)}")
print('  Standard answers, longest ten (id, words before table, audit rows):', sorted([(r[0], r[2], r[5]) for r in std], key=lambda x: -x[1])[:10])
