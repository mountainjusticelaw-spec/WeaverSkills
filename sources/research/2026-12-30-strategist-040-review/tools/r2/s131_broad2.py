import importlib.util, sys, json, pathlib, re, collections, csv
src = sys.argv[1]; data = pathlib.Path(sys.argv[2]); pkg = pathlib.Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("check_acts", src)
ca = importlib.util.module_from_spec(spec); spec.loader.exec_module(ca)
cited = ca.skill_cites(pkg)
acts = json.loads((data/'acts.json').read_text(encoding='utf-8'))
texts = {a['bill']: ca.clean((data/'text'/a['text']).read_text(errors='replace')) for a in acts}
parsed = {a['bill']: ca.act_sections((data/'text'/a['text']).read_text(errors='replace')) for a in acts}
def hit(cite):
    out=[]
    for bill,(named,heads,ranges) in parsed.items():
        if cite in named or cite in heads: out.append(bill); continue
        for a,b in ranges:
            if a.split('-')[:2]==cite.split('-')[:2] and ca.order(a)<=ca.order(cite)<=ca.order(b): out.append(bill); break
    return out
hits = {c for c in cited if hit(c)}
print("package md sections:", len(cited), "script hits:", len(hits))
print("\nA. Sections among the 285 that the script does NOT list but whose number appears somewhere in a 2026 act's text:")
n=0
for c in sorted(set(cited)-hits, key=ca.order):
    pat = re.compile(r"(?<![\d.\w-])" + re.escape(c) + r"(?![\d-]|\.\d)")
    for bill,t in texts.items():
        ms=list(pat.finditer(t))
        if ms:
            n+=1; m=ms[0]
            files = sorted({w.rsplit(':',1)[0].replace('references/','') for sk in cited[c].values() for w in sk})
            print(f"  § {c} in {bill} ({len(ms)}x) [cited in {files}]: ...{t[max(0,m.start()-110):m.end()+70]}...")
print("  count:", n)
# B. sections cited outside the script's scope: register CSV and evals
def cites_in_text(text):
    s=set()
    for line in text.splitlines(): s |= ca.line_cites(line)
    return s
csvs = cites_in_text((pkg/'references'/'authority-register.csv').read_text(encoding='utf-8'))
print("\nB. authority-register.csv: sections found by the same line reader:", len(csvs), "| not among the 285:", len(csvs-set(cited)))
extra = sorted(csvs-set(cited), key=ca.order)
print("   ", ", ".join(extra))
print("   of those, listed by the script's test against the 2026 acts:", [(c,hit(c)) for c in extra if hit(c)])
ev=set()
for p in sorted((pkg/'evals').rglob('*.md')):
    if 'runs' in p.parts: continue
    ev |= cites_in_text(p.read_text(encoding='utf-8', errors='replace'))
print("\nC. evals/*.md (outside evals/runs): sections:", len(ev), "| not among the 285:", len(ev-set(cited)))
extra2 = sorted(ev-set(cited), key=ca.order)
print("   ", ", ".join(extra2))
print("   of those, listed by the script's test:", [(c,hit(c)) for c in extra2 if hit(c)])
other = [str(p.relative_to(pkg)) for p in pkg.rglob('*') if p.is_file() and p.suffix not in ('.md',) and 'runs' not in p.parts]
print("\nD. non-Markdown files in the package (not read by the script):", other)
