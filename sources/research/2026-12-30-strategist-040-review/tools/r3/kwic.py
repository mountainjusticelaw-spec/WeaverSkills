#!/usr/bin/env python3
"""Keyword in context. Usage: python3 -I kwic.py <file> <regex> [max] [before] [after]"""
import sys, re
f, pat = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 3
b = int(sys.argv[4]) if len(sys.argv) > 4 else 110
a = int(sys.argv[5]) if len(sys.argv) > 5 else 190
t = open(f, encoding='utf-8').read()
n = 0
for m in re.finditer(pat, t, flags=re.I):
    n += 1
    if n > mx: continue
    s = max(0, m.start() - b); e = min(len(t), m.end() + a)
    line = t.count('\n', 0, m.start()) + 1
    print(f"  L{line}: …{t[s:e].replace(chr(10), ' ⏎ ')}…")
print(f"  [{n} match(es) for /{pat}/ in {f.split('/')[-1]}]")
