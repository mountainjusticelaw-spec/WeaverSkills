#!/usr/bin/env python3
"""Check [RC; ...] tags in reference files against the register; list authorities in position-building.md.
Usage: python3 -I check_tags.py <root>
"""
import sys, os, re, csv, collections
root = sys.argv[1]
pk = os.path.join(root, 'skills/legal/elite-georgia-civil-litigation-strategist')
with open(os.path.join(pk, 'references/authority-register.csv'), encoding='utf-8', newline='') as f:
    rd = list(csv.reader(f))
hdr, rows = rd[0], rd[1:]
reg = {r[0]: r for r in rows}
order = [r[0] for r in rows]
def expand(tag):
    """'C76 to C82, S99, S107' -> ids"""
    out = []
    for part in re.split(r'[,;]', tag):
        part = part.strip()
        m = re.fullmatch(r'([SCR])(\d+)\s+to\s+([SCR])(\d+)', part)
        if m:
            assert m.group(1) == m.group(3), part
            out += [f"{m.group(1)}{n:02d}" if f"{m.group(1)}{n:02d}" in reg else f"{m.group(1)}{n}" for n in range(int(m.group(2)), int(m.group(4)) + 1)]
        elif re.fullmatch(r'[SCR]\d+', part):
            out.append(part)
        elif part:
            out.append(('?', part))
    return out
files = ['SKILL.md'] + ['references/' + f for f in sorted(os.listdir(os.path.join(pk, 'references'))) if f.endswith('.md')]
cited = collections.defaultdict(set)
bad = []
for f in files:
    t = open(os.path.join(pk, f), encoding='utf-8').read()
    for m in re.finditer(r'\[RC;\s*([^\]]+)\]', t):
        for x in expand(m.group(1)):
            if isinstance(x, tuple):
                bad.append((f, m.group(0))); continue
            cited[x].add(f)
            if x not in reg: bad.append((f, x))
    n_rc = len(re.findall(r'\[RC', t))
    n_ids = len(set(re.findall(r'\b[SCR]\d{2,3}\b', t)))
    print(f"{f:45} [RC] tags: {n_rc:3}  distinct row ids mentioned: {n_ids}")
print('tags naming a row not in the register, or unparsed:', bad)
new = [i for i in order if reg[i][hdr.index('checked_on')] == '2026-12-30']
print('rows checked_on 2026-12-30:', len(new))
uncited = [i for i in new if i not in cited]
print('2026-12-30 rows not cited by any [RC] tag in SKILL.md or references/*.md:', uncited)
pb = open(os.path.join(pk, 'references/position-building.md'), encoding='utf-8').read()
pb_rows = sorted({x for m in re.finditer(r'\[RC;\s*([^\]]+)\]', pb) for x in expand(m.group(1)) if not isinstance(x, tuple)}, key=lambda i: order.index(i))
print('distinct register rows cited by [RC] in position-building.md:', len(pb_rows))
print('  ', ' '.join(pb_rows))
print('  [RC] tag occurrences in position-building.md:', len(re.findall(r'\[RC;', pb)), ' [K] tags:', len(re.findall(r'\[K\]', pb)))
a10 = [r[0] for r in rows if 'A10' in r[hdr.index('skill_section')].split('/')]
print('rows whose skill_section has A10 but not [RC]-cited in position-building.md:', [i for i in a10 if i not in pb_rows])
print('rows [RC]-cited in position-building.md whose skill_section lacks A10:', [i for i in pb_rows if i not in a10])
# code sections cited in position-building.md
secs = set()
for m in re.finditer(r'§§?\s*([0-9]+-[0-9]+-[0-9]+(?:\.[0-9]+)?)', pb):
    secs.add(m.group(1))
# second members of "§§ a, b" lists
for m in re.finditer(r'§§\s*([0-9\-\.\(\)a-z]+),\s*([0-9]+-[0-9]+-[0-9]+(?:\.[0-9]+)?)', pb):
    secs.add(m.group(2))
for m in re.finditer(r'§\s*[0-9\-\.]+(?:\([a-z0-9]+\))*\s+and\s+§\s*([0-9]+-[0-9]+-[0-9]+(?:\.[0-9]+)?)', pb):
    secs.add(m.group(1))
print('distinct O.C.G.A. sections named in position-building.md:', len(secs))
print('  ', sorted(secs, key=lambda s: [float(x) if '.' in x else int(x) for x in s.split('-')]))
cases = sorted(set(re.findall(r'\*([A-Z][^*]{2,90}? v\. [^*]{2,90}?)\*', pb)))
print('distinct italic case names (full "X v. Y" form):', len(cases))
for c in cases: print('   ', c)
short = sorted(set(re.findall(r'\*([A-Z][A-Za-z\'\.& ]{2,40})\*', pb)) - set(cases))
print('other italic terms (short case names etc.):', short)
