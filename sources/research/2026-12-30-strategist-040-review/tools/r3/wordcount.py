#!/usr/bin/env python3
"""Count words (split on white space), characters and a token estimate for package files.
Usage: python3 -I wordcount.py <root> [<root> ...]
Token estimate: two heuristics, chars/4 and words*1.33; neither is a tokenizer.
"""
import sys, os, re

def stats(path):
    raw = open(path, 'rb').read()
    text = raw.decode('utf-8')
    w_py = len(text.split())            # Python str.split(): Unicode white space
    w_ascii = len(re.split(r'[ \t\n\r\f\v]+', text.strip())) if text.strip() else 0  # ASCII white space only (wc -w style)
    return dict(bytes=len(raw), chars=len(text), words=w_py, words_ascii=w_ascii,
                tok_c4=round(len(text)/4), tok_w=round(w_py*1.33))

if __name__ == '__main__':
    for root in sys.argv[1:]:
        print('ROOT', root)
        pk = os.path.join(root, 'skills/legal/elite-georgia-civil-litigation-strategist')
        files = [os.path.join(pk, 'SKILL.md')] + sorted(
            os.path.join(pk, 'references', f) for f in os.listdir(os.path.join(pk, 'references')))
        tot = dict(bytes=0, chars=0, words=0, words_ascii=0, tok_c4=0, tok_w=0)
        print(f"{'file':42} {'bytes':>8} {'chars':>8} {'words':>7} {'wc-w':>7} {'tok~c/4':>8} {'tok~w*1.33':>10}")
        for f in files:
            s = stats(f)
            for k in tot: tot[k] += s[k]
            print(f"{os.path.relpath(f, pk):42} {s['bytes']:>8} {s['chars']:>8} {s['words']:>7} {s['words_ascii']:>7} {s['tok_c4']:>8} {s['tok_w']:>10}")
        print(f"{'TOTAL':42} {tot['bytes']:>8} {tot['chars']:>8} {tot['words']:>7} {tot['words_ascii']:>7} {tot['tok_c4']:>8} {tot['tok_w']:>10}")
        print()
