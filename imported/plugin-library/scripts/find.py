#!/usr/bin/env python3
"""Search George's skill library catalog.

Usage:
  python3 -I scripts/find.py <keywords...> [--top N] [--category TEXT]
  python3 -I scripts/find.py --show <plugin:skill> [--files]
  python3 -I scripts/find.py --categories

Run from the repository root (or pass --root PATH). Standard library only.
"""
import argparse
import json
import os
import re
import sys


def load(root):
    with open(os.path.join(root, 'catalog.json'), encoding='utf-8') as fh:
        return json.load(fh)


def tokens(text):
    return re.findall(r'[a-z0-9]+', text.lower())


def tags(entry):
    return ' '.join(t for t, on in (('[ACTIVE]', entry['tier1_active']), ('[FIRM]', entry.get('duplicate_of')),
                                     ('[INDEX-ONLY]', not entry['copied'] and not entry.get('duplicate_of')),
                                     ('[SCRIPTS]', entry['has_scripts']), ('[PARTIAL]', entry.get('omitted_files'))) if on)


def score(entry, terms):
    ident = set(tokens(entry['id']))
    desc = tokens(entry['description'])
    desc_set = set(desc)
    total, hits = 0.0, 0
    for t in terms:
        matched = False
        if t in ident:
            total += 3; matched = True
        elif any(w.startswith(t) for w in ident):
            total += 2; matched = True
        if t in desc_set:
            total += 1 + min(desc.count(t), 3) * 0.2; matched = True
        elif any(w.startswith(t) for w in desc_set):
            total += 0.5; matched = True
        hits += matched
    if hits == 0:
        return 0.0
    return total * (hits / len(terms)) ** 2  # favor entries matching more of the terms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('terms', nargs='*')
    ap.add_argument('--top', type=int, default=8)
    ap.add_argument('--category')
    ap.add_argument('--show')
    ap.add_argument('--categories', action='store_true')
    ap.add_argument('--files', action='store_true', help='with --show, list every file in the skill folder')
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    a = ap.parse_args()
    cat = load(a.root)

    if a.categories:
        counts = {}
        for e in cat:
            counts[e['category']] = counts.get(e['category'], 0) + 1
        for k, v in sorted(counts.items(), key=lambda x: -x[1]):
            print(f'{v:5d}  {k}')
        return

    if a.show:
        exact = [e for e in cat if e['id'] == a.show]
        matches = exact or [e for e in cat if e['id'].endswith(':' + a.show)]
        if not matches:
            sys.exit(f'No skill with id {a.show!r}. Search first.')
        if len(matches) > 1:
            print(f'{len(matches)} skills match {a.show!r}; pass the full id:')
            for e in matches:
                print('  ', e['id'], tags(e))
            return
        e = matches[0]
        print(json.dumps({k: e.get(k) for k in ('id', 'category', 'license', 'copied', 'tier1_active',
                                                 'has_scripts', 'path', 'duplicate_of', 'not_copied_reason')}, indent=1))
        print('TAGS:', tags(e) or '(none)')
        print('DESCRIPTION:', e['description'])
        for o in e.get('omitted_files') or []:
            print(f"OMITTED: {o['file']} ({o['reason']}). The skill may refer to it; see OMITTED.md.")
        if e.get('duplicate_of'):
            print(f"USE THE FIRM SKILL: {e['duplicate_of']}/SKILL.md in the WeaverSkills repository "
                  "(this library copy was removed as a duplicate).")
        if e['path']:
            d = os.path.join(a.root, e['path'])
            files = sorted(os.path.relpath(os.path.join(r, f), a.root) for r, _, fs in os.walk(d) for f in fs)
            print('SKILL FILE:', os.path.join(e['path'], 'SKILL.md'))
            print(f'FILES: {len(files)} in {e["path"]}' + ('' if a.files else ' (add --files to list them)'))
            if a.files:
                for f in files:
                    print('  ', f)
        return

    terms = [t for t in tokens(' '.join(a.terms)) if len(t) > 1]
    if not terms:
        sys.exit('Give keywords, --show <id>, or --categories.')
    pool = [e for e in cat if not a.category or a.category.lower() in e['category'].lower()]
    ranked = sorted(((score(e, terms), e) for e in pool), key=lambda x: -x[0])
    ranked = [(s, e) for s, e in ranked if s > 0][: a.top]
    if not ranked:
        print('No matches. Try broader or different keywords.')
    for s, e in ranked:
        print(f"{s:5.1f}  {e['id']} {tags(e)}\n       {e['description'][:200]}\n       -> {e['path'] or (('firm skill ' + e['duplicate_of']) if e.get('duplicate_of') else 'not copied')}")


if __name__ == '__main__':
    main()
