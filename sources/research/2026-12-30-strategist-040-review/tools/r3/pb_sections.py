#!/usr/bin/env python3
"""Word counts for position-building.md by section, table row and list item.
Usage: python3 -I pb_sections.py <file>
"""
import sys, re
t = open(sys.argv[1], encoding='utf-8').read()
lines = t.split('\n')
W = lambda s: len(s.split())
print('total words:', W(t), ' lines:', len(lines), ' chars:', len(t))
# sections
sec = []; cur = ['(header)', []]
for l in lines:
    if l.startswith('## '):
        sec.append(cur); cur = [l[3:], []]
    else:
        cur[1].append(l)
sec.append(cur)
print()
print(f"{'section':62} {'words':>6} {'%':>5} {'[RC]':>5} {'[K]':>4}")
tot = 0
for name, body in sec:
    b = '\n'.join(body); w = W(b) + (W('## ' + name) if name != '(header)' else 0); tot += w
    print(f"{name[:62]:62} {w:>6} {100*w/W(t):>5.1f} {len(re.findall(r'\[RC;', b)):>5} {len(re.findall(r'\[K\]', b)):>4}")
print(f"{'sum':62} {tot:>6}")
print()
print('longest single lines (table rows, list items, paragraphs):')
rows = []
cursec = '(header)'
for i, l in enumerate(lines, 1):
    if l.startswith('## '): cursec = l[3:].split(':')[0].split(' ')[0]
    if W(l) >= 60:
        label = l[:70].replace('|', '¦')
        rows.append((W(l), i, cursec, label, len(re.findall(r'\[RC;', l))))
for w, i, s, label, rc in sorted(rows, reverse=True):
    print(f"  {w:>4} words  L{i:<4} {s:7} [RC]x{rc:<2} {label}")
