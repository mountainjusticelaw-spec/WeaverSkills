#!/usr/bin/env python3
"""Search SKILL.md and references/*.md of a skill folder for regexes; print file, line and context.
Usage: python3 -I pkgrep.py <skill dir> <regex> [<regex> ...]"""
import sys, re, glob, os
d = sys.argv[1]
files = [os.path.join(d, 'SKILL.md')] + sorted(glob.glob(os.path.join(d, 'references', '*.md')))
for pat in sys.argv[2:]:
    print('###', pat); n = 0
    for f in files:
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(pat, t, flags=re.I):
            n += 1
            s = max(0, m.start() - 90); e = min(len(t), m.end() + 130)
            print(f"  {os.path.basename(f)}:L{t.count(chr(10), 0, m.start()) + 1}: …{t[s:e].replace(chr(10), ' ⏎ ')}…")
    if not n: print('  (no match in SKILL.md or references/*.md)')
