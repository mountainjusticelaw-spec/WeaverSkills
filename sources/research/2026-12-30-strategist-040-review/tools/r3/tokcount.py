#!/usr/bin/env python3
"""Third token estimate with tiktoken (a GPT-family BPE, not Claude's tokenizer): an approximation only.
Usage: PYTHONPATH=tools/vendor TIKTOKEN_CACHE_DIR=tools/tk-cache python3 tokcount.py <root> ...
"""
import sys, os
import tiktoken
enc = tiktoken.get_encoding('o200k_base')
for root in sys.argv[1:]:
    pk = os.path.join(root, 'skills/legal/elite-georgia-civil-litigation-strategist')
    files = [os.path.join(pk, 'SKILL.md')] + sorted(
        os.path.join(pk, 'references', f) for f in os.listdir(os.path.join(pk, 'references')))
    print('ROOT', root)
    tot = 0
    for f in files:
        t = open(f, encoding='utf-8').read()
        n = len(enc.encode(t))
        tot += n
        print(f"{os.path.relpath(f, pk):42} {n:>8} tokens(o200k)  chars/token={len(t)/n:.2f}  tokens/word={n/len(t.split()):.2f}")
    print(f"{'TOTAL':42} {tot:>8}")
    print()
