import csv, sys, json, re
path = sys.argv[1]
want = sys.argv[2:]
def expand(specs):
    out = []
    for s in specs:
        m = re.match(r'^([SCR])(\d+)-(?:[SCR])?(\d+)$', s)
        if m:
            p, a, b = m.group(1), int(m.group(2)), int(m.group(3))
            w = len(m.group(2))
            out += [f"{p}{str(i).zfill(w)}" for i in range(a, b+1)]
        else:
            out.append(s)
    return out
ids = expand(want)
with open(path, newline='', encoding='utf-8') as f:
    r = csv.DictReader(f)
    rows = list(r)
    print("COLUMNS:", r.fieldnames, file=sys.stderr)
    print("TOTAL ROWS:", len(rows), file=sys.stderr)
by = {}
for row in rows:
    by.setdefault(row['id'], []).append(row)
for i in ids:
    if i not in by:
        print(f"### {i}: NOT FOUND")
        continue
    for row in by[i]:
        print(f"### {row['id']} | kind={row['kind']} | status={row['status']} | read_level={row['read_level']} | checked_on={row['checked_on']} | route={row['route']} | skill_section={row['skill_section']}")
        print(f"AUTHORITY: {row['authority']}")
        print(f"PROPOSITION: {row['proposition_checked']}")
        print(f"SOURCE: {row['source']}")
        print(f"LIMITS: {row['limits']}")
        print()
