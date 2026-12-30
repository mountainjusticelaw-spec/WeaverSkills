import csv, sys, re, collections
base = sys.argv[1]
reg = base + '/references/authority-register.csv'
files = ['references/position-building.md','references/operating-rules.md','references/substantive-checklists.md']
with open(reg, newline='', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
ids = [r['id'] for r in rows]
dups = [k for k,v in collections.Counter(ids).items() if v>1]
print("register rows:", len(rows), "unique ids:", len(set(ids)), "dups:", dups)
idset = set(ids)
def expand(a,b):
    m1 = re.match(r'^([SCRP])(\d+)$', a); m2 = re.match(r'^([SCRP])?(\d+)$', b)
    p = m1.group(1); w = len(m1.group(2))
    return [f"{p}{str(i).zfill(w)}" for i in range(int(m1.group(2)), int(m2.group(2))+1)]
scope = set()
for p,a,b,w in (('S',97,131,0),('C',76,94,0),('R',16,20,0)):
    for i in range(a,b+1): scope.add(f"{p}{i:02d}" if i<100 else f"{p}{i}")
scope |= {'R01','R02'}
cited = collections.defaultdict(list)
unresolved = []
tagre = re.compile(r'\[RC(?:;([^\]]*))?\]')
for fn in files:
    with open(base+'/'+fn, encoding='utf-8') as f:
        for ln, line in enumerate(f, 1):
            for m in tagre.finditer(line):
                body = (m.group(1) or '').strip()
                if not body:
                    cited['(bare RC)'].append((fn, ln)); continue
                # split on commas / 'and'
                parts = re.split(r'\s*,\s*|\s+and\s+', body)
                for part in parts:
                    part = part.strip()
                    if not part: continue
                    mr = re.match(r'^([SCRP]\d+)\s*(?:to|-|–)\s*([SCRP]?\d+)$', part)
                    if mr:
                        for x in expand(mr.group(1), mr.group(2)):
                            cited[x].append((fn, ln))
                            if x not in idset: unresolved.append((x, fn, ln, m.group(0)))
                        continue
                    if re.match(r'^[SCRP]\d+$', part):
                        cited[part].append((fn, ln))
                        if part not in idset: unresolved.append((part, fn, ln, m.group(0)))
                    else:
                        unresolved.append((part, fn, ln, m.group(0)))
print("\nUNRESOLVED / NON-ID tag parts:")
for u in unresolved: print("  ", u)
print("\nBare [RC] tags:", len(cited.get('(bare RC)', [])))
by_file = collections.Counter()
for k,v in cited.items():
    for fn,ln in v: by_file[fn]+=1
print("tag-id mentions by file:", dict(by_file))
print("\nIn-scope rows and where cited (three files):")
def keyf(x):
    return (x[0], int(x[1:]))
for i in sorted(scope, key=keyf):
    locs = cited.get(i, [])
    s = ', '.join(f"{fn.split('/')[-1].replace('.md','')}:{ln}" for fn,ln in locs)
    print(f"  {i}: {len(locs)}  {s}")
orph = [i for i in sorted(scope, key=keyf) if not cited.get(i)]
print("\nORPHANS among the 61 in-scope rows (no [RC; id] tag in the three files):", orph)
