import importlib.util, sys, json, pathlib, re, collections
src = sys.argv[1]; data = pathlib.Path(sys.argv[2]); pkg = pathlib.Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("check_acts", src)
ca = importlib.util.module_from_spec(spec); spec.loader.exec_module(ca)
cited = ca.skill_cites(pkg)
print("sections cited in package (script's skill_cites, evals/tests skipped):", len(cited))
# per-file counts
perfile = collections.defaultdict(set)
for cite, skills in cited.items():
    for skill, where in skills.items():
        for w in where:
            perfile[w.rsplit(':',1)[0]].add(cite)
for f in sorted(perfile):
    print(f"  {f}: {len(perfile[f])}")
pb = sorted(perfile['references/position-building.md'], key=ca.order)
print("\nposition-building.md sections (%d):" % len(pb)); print("  " + ", ".join(pb))
acts = json.loads((data/'acts.json').read_text(encoding='utf-8'))
hits = collections.defaultdict(list)
allnamed=set(); allheads=set(); allranges=[]
for act in acts:
    named, heads, ranges = ca.act_sections((data/'text'/act['text']).read_text(errors='replace'))
    allnamed |= named; allheads |= heads; allranges += [(a,b,act['bill']) for a,b in ranges]
    for cite in cited:
        how=None
        if cite in named: how='named'
        elif cite in heads: how='text heading'
        else:
            for a,b in ranges:
                if a.split('-')[:2]==cite.split('-')[:2] and ca.order(a)<=ca.order(cite)<=ca.order(b):
                    how=f'range {a} through {b}'; break
        if how: hits[cite].append((act['bill'], act['act'], how))
print("\nacts:", len(acts), "| sections with a hit:", len(hits))
pbhits = [c for c in pb if c in hits]
print("position-building.md sections with a hit:", pbhits)
# which files cite the hit sections
for c in sorted(hits, key=ca.order):
    files = sorted({w.rsplit(':',1)[0] for sk in cited[c].values() for w in sk})
    print(f"  {c}: {hits[c]} :: {files}")
# what SKILL.md cites
print("\nSKILL.md sections:", sorted(perfile.get('SKILL.md', set()), key=ca.order))
print("SKILL.md hit sections:", [c for c in perfile.get('SKILL.md', set()) if c in hits])
# chapter/article level sanity: for each pb section, is its title-chapter mentioned in any act's 'named' set (same title-chapter)?
tc = collections.defaultdict(set)
for n in allnamed|allheads:
    tc['-'.join(n.split('-')[:2])].add(n)
print("\nFor each position-building section: other sections of the same title-chapter that some 2026 act names/heads (context only):")
for c in pb:
    k='-'.join(c.split('-')[:2])
    print(f"  {c}: chapter {k}: {len(tc.get(k,()))} named/headed sections in 2026 acts" + (": "+", ".join(sorted(tc[k], key=ca.order)[:25]) if tc.get(k) else ""))
