#!/usr/bin/env python3
"""Vocabulary safety net: list the tokens of the original file that appear nowhere in a tightened text,
section by section, split into (a) tokens that appear in a register row the tightened section tags and
(b) tokens that appear in neither. The anchors prove the anchored terms; this lists everything else that
went, so a reader can see whether any of it carried a condition.
Usage: python3 -I vocab_diff.py <orig.md> <tight.md> <register.csv>
"""
import sys, re, csv
orig, tight, regf = sys.argv[1:4]
STOP = set("""a an the and or of to in on at by for with from as is are was were be been being it its that this these those which who whom whose
not no nor but if then than so such any all each every other another both either neither one two three may must can could would should shall will
has have had do does did his her their our your he she they we you i him them us me my mine own same also only even more most less least very
there here when where what why how into onto upon over under out up down off about above below between among through during before after again
until while because against without within whether what's it's""".split())
def toks(s):
    return [w for w in re.findall(r"[A-Za-z0-9§][A-Za-z0-9\-\.'§()]*", s.lower()) if w.strip(".()'") not in STOP and len(w.strip(".()'")) > 2]
def secs(path):
    out = {'H': []}; cur = 'H'
    for l in open(path, encoding='utf-8').read().split('\n'):
        m = re.match(r'## A10\.(\d)', l)
        if m: cur = m.group(1); out[cur] = []
        out[cur].append(l)
    return {k: '\n'.join(v) for k, v in out.items()}
reg = {}
with open(regf, encoding='utf-8', newline='') as f:
    for r in list(csv.reader(f))[1:]: reg[r[0]] = ' '.join(r).lower()
so, st = secs(orig), secs(tight)
alltight = ' '.join(st.values()).lower()
def norm(w): return w.strip(".()'")
for k in so:
    o = [norm(w) for w in toks(so[k])]; t = set(norm(w) for w in toks(st.get(k, '')))
    tagged = set(re.findall(r'\b([SCR]\d+)\b', ' '.join(re.findall(r'\[RC;[^\]]*\]', st.get(k, '')))))
    rowtext = ' '.join(reg.get(r, '') for r in tagged)
    rowt = set(norm(w) for w in toks(rowtext))
    gone = []
    for w in dict.fromkeys(o):
        if w in t: continue
        # crude stemming: accept a shared 5-letter stem
        stem = w[:5]
        if len(w) >= 6 and any(x.startswith(stem) for x in t): continue
        gone.append(w)
    in_row = [w for w in gone if w in rowt or (len(w) >= 6 and any(x.startswith(w[:5]) for x in rowt))]
    nowhere = [w for w in gone if w not in in_row]
    elsewhere = [w for w in nowhere if w in alltight]
    nowhere = [w for w in nowhere if w not in elsewhere]
    print(f"\n== {'header' if k=='H' else 'A10.'+k}: original distinct tokens {len(set(o))}; gone from the section {len(gone)}; of those in a tagged row {len(in_row)}; elsewhere in the file {len(elsewhere)}; nowhere {len(nowhere)}")
    print("  in tagged row:", ', '.join(in_row))
    print("  elsewhere in file:", ', '.join(elsewhere))
    print("  NOWHERE:", ', '.join(nowhere))
