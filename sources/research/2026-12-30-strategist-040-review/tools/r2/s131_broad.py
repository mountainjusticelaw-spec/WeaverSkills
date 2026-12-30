import importlib.util, sys, json, pathlib, re, collections
src = sys.argv[1]; data = pathlib.Path(sys.argv[2]); pkg = pathlib.Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("check_acts", src)
ca = importlib.util.module_from_spec(spec); spec.loader.exec_module(ca)
cited = ca.skill_cites(pkg)
pb = set()
for cite, skills in cited.items():
    for skill, where in skills.items():
        if any(w.startswith('references/position-building.md:') for w in where): pb.add(cite)
acts = json.loads((data/'acts.json').read_text(encoding='utf-8'))
texts = {a['bill']: ca.clean((data/'text'/a['text']).read_text(errors='replace')) for a in acts}
print("A. Any appearance of a position-building section number anywhere in any act text (broader than the script's named/headed/range test):")
anyhit = False
for c in sorted(pb, key=ca.order):
    pat = re.compile(r"(?<![\d.\w-])" + re.escape(c) + r"(?![\d-]|\.\d)")
    for bill, t in texts.items():
        for m in pat.finditer(t):
            anyhit = True
            print(f"  {c} in {bill}: ...{t[max(0,m.start()-160):m.end()+120]}...")
if not anyhit: print("  none")
chap = sorted({tuple(c.split('-')[:2]) for c in pb}, key=lambda x:(int(re.match(r'\d+',x[0]).group()), int(re.match(r'\d+',x[1]).group())))
print("\nB. Acts whose text names a chapter that holds a position-building section ('Chapter C of Title T'):")
for t_, c_ in chap:
    pat = re.compile(rf"Chapter {re.escape(c_)} of Title {re.escape(t_)}\b")
    for bill, t in texts.items():
        ms = list(pat.finditer(t))
        if ms:
            m = ms[0]
            print(f"  Title {t_} ch. {c_} in {bill} ({len(ms)}x): ...{t[max(0,m.start()-60):m.end()+260]}...")
print("\nC. Acts that amend a whole title by name for the titles involved ('Title T of the Official Code'):")
for t_ in sorted({c[0] for c in chap}, key=lambda x:int(re.match(r'\d+',x).group())):
    pat = re.compile(rf"(?<!of )Title {re.escape(t_)} of the Official Code of Georgia Annotated")
    for bill, t in texts.items():
        ms = list(pat.finditer(t))
        if ms:
            m = ms[0]
            print(f"  Title {t_} in {bill} ({len(ms)}x): ...{t[max(0,m.start()-80):m.end()+200]}...")
