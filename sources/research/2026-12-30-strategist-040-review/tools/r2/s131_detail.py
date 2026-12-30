import re, sys, pathlib, collections, json
d = pathlib.Path(sys.argv[1])
codes = collections.Counter(); types = collections.Counter()
law_like = collections.defaultdict(list)
signed_types = collections.Counter()
nosig = []
for p in sorted((d/'detail').glob('*.xml')):
    xml = p.read_text(encoding='utf-8', errors='replace')
    def tag(name):
        m = re.search(rf"<a:{name}>([^<]*)</a:{name}>", xml); return m.group(1).strip() if m else ""
    bill = f'{tag("DocumentType")} {tag("Number")}{tag("Suffix")}'
    typ = tag("LegislationType"); types[typ]+=1
    hist = re.findall(r"<a:StatusListing><a:Code>([^<]*)</a:Code><a:Date>([^<]*)</a:Date><a:Description>([^<]*)</a:Description>", xml)
    for c,dt,desc in hist:
        codes[c]+=1
    signed = [h for h in hist if h[0]=='Signed Gov']
    if signed:
        signed_types[(typ, signed[0][1][:4], 'veto' if signed[0][2].lower().startswith('veto') else 'act')]+=1
    # anything that looks like becoming law / effective without a Signed Gov entry
    eff = [h for h in hist if h[0]=='EFF']
    other = [h for h in hist if re.search(r'without|w/o|became law|override|Act \d', h[2], re.I) and h[0]!='Signed Gov']
    if (eff and not signed) or other:
        nosig.append((bill, typ, [(h[0],h[1][:10],h[2]) for h in hist if h[0] in ('EFF','Signed Gov') or h in other]))
print("legislation types:", dict(types))
print("signed-by-governor entries by (type, year, kind):"); 
for k,v in sorted(signed_types.items()): print("  ",k,v)
print("\nstatus codes (top 60):")
for c,n in codes.most_common(60): print(f"  {n:6d}  {c}")
print("\nbills with an EFF entry but no 'Signed Gov' entry, or a description suggesting law without signature/override:", len(nosig))
for x in nosig[:40]: print("  ", x)
# text sanity
txts = sorted((d/'text').glob('*.txt'))
small = [(t.name, t.stat().st_size) for t in txts if t.stat().st_size < 1500]
noen = [t.name for t in txts if "BE IT ENACTED BY THE GENERAL ASSEMBLY OF GEORGIA" not in " ".join(l.strip() for l in t.read_text(errors='replace').splitlines())]
print("\ntxt files:", len(txts), "| under 1500 bytes:", small, "| without enacting clause after line-join:", noen)
