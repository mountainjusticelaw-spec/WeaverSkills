#!/usr/bin/env python3
"""Generate the demonstration blocks, Appendix A (inventory) and Appendix B (moves to register rows)
for report.md from the inventory, the declared substitutions and the passage files.
Usage: python3 -I gen_report_parts.py <subs.json> <register.csv> <passages dir> <out dir>
"""
import sys, re, json, csv, os
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from inventory import INV
subsf, regf, pdir, outdir = sys.argv[1:5]
subs = json.load(open(subsf, encoding='utf-8'))
reg = {}
with open(regf, encoding='utf-8', newline='') as f:
    for r in list(csv.reader(f))[1:]: reg[r[0]] = r
regtext = {k: ' '.join(v).lower() for k, v in reg.items()}
def key(i):
    if i.startswith('H'): return (0, int(i[1:]))
    s, n = i.split('.'); return (int(s), int(n))
def esc(s): return s.replace('|', '\\|')
W = lambda s: len(s.split())

def check(text, ids, use_subs=True, use_reg=True):
    lo, hi = ids.split('-'); tl = text.lower()
    items = [i for i in INV if key(lo) <= key(i[0]) <= key(hi)]
    kept = []; rew = []; mov = []; lost = []
    for iid, kind, chk, auth, tags, anchors in items:
        for an in anchors:
            if an.lower() in tl: kept.append((iid, an)); continue
            s = subs.get(iid, {}).get(an) if use_subs else None
            if isinstance(s, str) and s != 'DROP' and s.lower() in tl: rew.append((iid, an, s)); continue
            if isinstance(s, list) and use_reg:
                row, words = s
                if row in regtext and all(w.lower() in regtext[row] for w in words) and re.search(r'\[RC;[^\]]*\b' + row + r'\b', text):
                    mov.append((iid, an, row, words)); continue
            lost.append((iid, an))
    rows = sorted({x.strip() for i in items for x in i[4].split(',') if re.fullmatch(r'[SCR]\d+', x.strip())})
    rows_missing = [r for r in rows if not re.search(r'\[RC;[^\]]*\b' + r + r'\b', text)]
    return items, kept, rew, mov, lost, rows, rows_missing

DEMOS = [
 ("D1", "A10.3 sweep 5, Remedies", "Sweep_5_Remedies", "3.42-3.58", "L59", True),
 ("D2", "A10.2 table, the summary-judgment row", "SJ_row_A10_2", "2.16-2.24", "L39", True),
 ("D3", "A10.3 sweep 1, Bars and thresholds", "Sweep_1_Bars", "3.4-3.18", "L55", True),
 ("D4", "A10.3 sweep 7, Proof", "Sweep_7_Proof", "3.64-3.73", "L61", False),
 ("D5", "A10.3 sweep 3, Defenses", "Sweep_3_Defenses", "3.23-3.31", "L57", False),
 ("D6", "A10.3 sweep 4, Counter-moves and parties", "Sweep_4_Counter_moves", "3.32-3.41", "L58", False),
]
out = []
summ = ["| Demo | Passage | Items (law) | Rows | Words now | Tier 1 | Tier 3 | Anchors | Tier 1: kept word for word | Tier 3: kept / reworded / in the row | Lost |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for did, title, stem, ids, line, show_v1 in DEMOS:
    t = {v: open(os.path.join(pdir, f"{stem}.{v}.md"), encoding='utf-8').read().strip() for v in ('orig', 'v1', 'v3')}
    items, k0, r0, m0, l0, rows, rm0 = check(t['orig'], ids, False, False)
    _, k1, r1, m1, l1, _, rm1 = check(t['v1'], ids, False, False)
    _, k3, r3, m3, l3, _, rm3 = check(t['v3'], ids, True, True)
    na = sum(len(i[5]) for i in items); nl = sum(1 for i in items if i[1] in 'LK')
    assert not l0 and not rm0, (did, l0, rm0)
    summ.append(f"| {did} | {title} | {len(items)} ({nl}) | {len(rows)} | {W(t['orig'])} | {W(t['v1'])} ({100*(W(t['v1'])-W(t['orig']))/W(t['orig']):+.0f}%) | {W(t['v3'])} ({100*(W(t['v3'])-W(t['orig']))/W(t['orig']):+.0f}%) | {na} | {len(k1)} of {na} | {len(k3)} / {len(r3)} / {len(m3)} | {len(l1)} and {len(l3)} |")
    out.append(f"#### {did}. {title} (`position-building.md` {line}; inventory items {ids.replace('-', ' to ')})\n")
    out.append(f"Now: {W(t['orig'])} words, {len(items)} inventory items ({nl} of them statements of law), {na} anchors, {len(rows)} register rows tagged ({', '.join(rows)}).\n")
    if show_v1:
        out.append(f"**Tier 1 (wording only): {W(t['v1'])} words ({100*(W(t['v1'])-W(t['orig']))/W(t['orig']):+.0f}%).** Check of this text alone: {len(k1)} of {na} anchors present word for word; rows with no tag: {('none' if not rm1 else ', '.join(rm1))}; lost: {len(l1)}.\n")
        out.append("```text\n" + t['v1'] + "\n```\n")
    out.append(f"**Tier 3 (the register row is the long form): {W(t['v3'])} words ({100*(W(t['v3'])-W(t['orig']))/W(t['orig']):+.0f}%).** Check of this text alone: {len(k3)} anchors word for word, {len(r3)} reworded, {len(m3)} held only by the tagged row; rows with no tag: {('none' if not rm3 else ', '.join(rm3))}; lost: {len(l3)}.\n")
    out.append("```text\n" + t['v3'] + "\n```\n")
    if r3:
        out.append("Reworded (the original's words, then the words that carry the point in the tier 3 text):\n")
        for iid, an, s in r3: out.append(f"- {iid}: \"{an}\" became \"{s}\"")
        out.append("")
    if m3:
        out.append("Held only by the register row under tier 3 (the tier 3 text keeps the trigger, the citation and the tag; the words below are in that row's `proposition_checked`):\n")
        by = {}
        for iid, an, row, words in m3: by.setdefault((iid, row), []).append((an, words))
        for (iid, row), lst in by.items():
            chk = next(i[2] for i in INV if i[0] == iid)
            out.append(f"- {iid} (row {row}): " + "; ".join(f"\"{an}\" (row: \"{' … '.join(w)}\")" for an, w in lst))
        out.append("")
open(os.path.join(outdir, '43_demos.md'), 'w', encoding='utf-8').write("\n".join(summ) + "\n\n" + "\n".join(out) + "\n")

# Appendix A
KN = {'L': 'law', 'K': 'knowledge [K]', 'M': 'method', 'P': 'pointer'}
SEC = [('H', 'Header'), ('1', 'A10.1 When to run it'), ('2', 'A10.2 Step 1: fix the decision'), ('3', 'A10.3 Step 2: sweep'), ('4', 'A10.4 Step 3: test each candidate'),
       ('5', 'A10.5 Step 4: argue the other side'), ('6', 'A10.6 Step 5: choose'), ('7', 'A10.7 Step 6: defensibility check'), ('8', 'A10.8 Step 7: preservation map'), ('9', 'A10.9 What to print')]
a = []
for sk, sname in SEC:
    its = [i for i in INV if (i[0].startswith('H') if sk == 'H' else i[0].split('.')[0] == sk and not i[0].startswith('H'))]
    a.append(f"\n**{sname}** ({len(its)} items: {sum(1 for i in its if i[1]=='L')} law, {sum(1 for i in its if i[1]=='K')} [K], {sum(1 for i in its if i[1]=='M')} method, {sum(1 for i in its if i[1]=='P')} pointer)\n")
    a.append("| ID | Kind | Check, as the file states it | Authority the file gives | Tag |")
    a.append("|---|---|---|---|---|")
    for iid, kind, chk, auth, tags, anchors in its:
        tag = '[K]' if tags == 'K' else (f"[RC; {tags}]" if tags else '')
        a.append(f"| {iid} | {KN[kind]} | {esc(chk)} | {esc(auth)} | {tag} |")
open(os.path.join(outdir, '90_appendix_a.md'), 'w', encoding='utf-8').write("\n".join(a) + "\n")

# Appendix B: every L/K item with an anchor moved to a row (whole-file v3 logic uses declared moves)
b = ["| ID | Check | Row | Words of the check that tier 3 leaves to the row |", "|---|---|---|---|"]
n = 0
for iid, kind, chk, auth, tags, anchors in INV:
    mv = [(an, s) for an, s in subs.get(iid, {}).items() if isinstance(s, list)]
    if not mv or kind not in 'LK': continue
    n += 1
    rows = sorted({s[0] for an, s in mv})
    b.append(f"| {iid} | {esc(chk[:150])}{'…' if len(chk) > 150 else ''} | {', '.join(rows)} | {esc('; '.join(an for an, s in mv))} |")
open(os.path.join(outdir, '91_appendix_b.md'), 'w', encoding='utf-8').write("\n".join(b) + "\n")
print('demos written; appendix A items', len(INV), '; appendix B items', n)
print("\n".join(summ))
