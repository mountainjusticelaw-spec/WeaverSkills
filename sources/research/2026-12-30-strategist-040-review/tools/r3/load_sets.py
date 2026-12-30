#!/usr/bin/env python3
"""What a session loads: word and token estimates for file sets, both versions.
Usage: PYTHONPATH=tools/vendor TIKTOKEN_CACHE_DIR=tools/tk-cache python3 load_sets.py
"""
import os, sys
try:
    import tiktoken; enc = tiktoken.get_encoding('o200k_base')
except Exception: enc = None
def st(root, rel):
    t = open(os.path.join(root, 'skills/legal/elite-georgia-civil-litigation-strategist', rel), encoding='utf-8').read()
    return len(t.split()), len(t), (len(enc.encode(t)) if enc else None)
R = 'references/'
sets = [
 ('A. SKILL.md only (every activation)', ['SKILL.md']),
 ('B. Side-taking task, minimum SKILL.md names (SKILL.md + position-building.md)', ['SKILL.md', R+'position-building.md']),
 ('C. B + operating-rules.md (A10 points to A6, A7.3-A7.7, A8; COMPLETION block A3.14)', ['SKILL.md', R+'position-building.md', R+'operating-rules.md']),
 ('D. C + B5 and B1, which A10.3 says to run every time', ['SKILL.md', R+'position-building.md', R+'operating-rules.md', R+'substantive-checklists.md', R+'current-law-changes.md']),
 ('E. D + the other topic files the sweeps point to (B2, B3, B4, B6, B8)', ['SKILL.md', R+'position-building.md', R+'operating-rules.md', R+'substantive-checklists.md', R+'current-law-changes.md', R+'courts-and-service.md', R+'pleadings-and-limitations.md', R+'discovery-evidence-trial.md', R+'fees-sanctions-offers.md', R+'appellate-routing.md']),
 ('F. E + the register and its guide, read whole', ['SKILL.md', R+'position-building.md', R+'operating-rules.md', R+'substantive-checklists.md', R+'current-law-changes.md', R+'courts-and-service.md', R+'pleadings-and-limitations.md', R+'discovery-evidence-trial.md', R+'fees-sanctions-offers.md', R+'appellate-routing.md', R+'authority-register.csv', R+'register-guide.md']),
]
print(f"{'set':88} | {'0.4.0 words':>11} {'tok o200k':>9} {'chars/4':>8} | {'0.3.15 words':>12} {'tok o200k':>9} | {'growth':>7}")
for name, files in sets:
    a = [st('copy', f) for f in files]
    b = [st('base', f) for f in files if os.path.exists(os.path.join('base/skills/legal/elite-georgia-civil-litigation-strategist', f))]
    aw, ac, at = sum(x[0] for x in a), sum(x[1] for x in a), sum(x[2] for x in a)
    bw, bt = sum(x[0] for x in b), sum(x[2] for x in b)
    print(f"{name:88} | {aw:>11,} {at:>9,} {ac//4:>8,} | {bw:>12,} {bt:>9,} | {100*(aw/bw-1):>6.1f}%")
# words of the paragraphs holding the four run-8 format rules
t = open('copy/skills/legal/elite-georgia-civil-litigation-strategist/SKILL.md', encoding='utf-8').read().split('\n')
def para(start): 
    l = [x for x in t if x.startswith(start)]
    return len(l[0].split()) if l else 0
parts = {'item 3 (audit row for every authority named)': para('3. **Every authority the answer names gets an audit row**'),
         'item 11 (stamp, citator sentence, connector rule)': para('11. **Stamp and statuses.**'),
         'Fixed wording list': sum(len(x.split()) for x in t[[i for i,x in enumerate(t) if x.startswith('**Fixed wording')][0]:[i for i,x in enumerate(t) if x.startswith('**Deadlines**')][0]]),
         'Deadlines (legend, labels, distances)': para('**Deadlines** are proposals'),
         'Facts (basis labels)': para('**Facts** carry a basis label'),
         'Before you deliver items 12-13': para('12. Each computed date') + para('13. No LEAD upgraded')}
tot = sum(parts.values())
for k, v in parts.items(): print(f"   {v:>5} words  {k}")
print(f"   {tot:>5} words in SKILL.md paragraphs that carry the four rules run 8 failed on")
for label, words in (('0.3.15 SKILL.md', 7930), ('0.4.0 SKILL.md', 8467), ('0.3.15 set D (no A10)', 7930+6583+3693+4438), ('0.4.0 set B', 15542), ('0.4.0 set D', 30511), ('0.4.0 set E', 38473)):
    print(f"      share of {label} ({words:,} words): {100*tot/words:.1f}%")
