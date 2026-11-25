import os, json, re, glob, sys
ROOT = os.path.expanduser('~/.claude/plugins/synced')
plugins = []
for pj in glob.glob(f'{ROOT}/*/*/.claude-plugin/plugin.json'):
    pdir = os.path.dirname(os.path.dirname(pj))
    try: meta = json.load(open(pj))
    except Exception as e: meta = {}
    name = meta.get('name') or os.path.basename(pdir)
    lic_field = meta.get('license')
    lic_files = [f for f in os.listdir(pdir) if re.match(r'(?i)^(licen[cs]e|copying)', f)]
    lic_text = ''
    if lic_files:
        lic_text = open(os.path.join(pdir, lic_files[0]), errors='ignore').read(600)
    def classify(t, field):
        s = (field or '') + ' ' + t
        # Copyleft variants first and by exact version, so GPL, LGPL and AGPL are never conflated.
        for k, pat in [('AGPL-3.0', r'GNU AFFERO GENERAL PUBLIC LICENSE|\bAGPL-3'),
                       ('LGPL', r'GNU LESSER GENERAL PUBLIC LICENSE|\bLGPL'),
                       ('GPL-3.0', r'GNU GENERAL PUBLIC LICENSE\s+Version 3|\bGPL-3'),
                       ('GPL-2.0', r'GNU GENERAL PUBLIC LICENSE\s+Version 2|\bGPL-2'),
                       ('GPL', r'GNU GENERAL|\bGPL\b'),
                       ('MIT', r'\bMIT\b|Permission is hereby granted, free of charge'), ('Apache-2.0', r'Apache License|Apache-2'),
                       ('BSD', r'\bBSD\b|Redistribution and use in source'), ('ISC', r'\bISC\b'), ('CC', r'Creative Commons|CC-BY'),
                       ('MPL', r'Mozilla Public'), ('Proprietary', r'(?i)proprietary|all rights reserved')]:
            if re.search(pat, s): return k
        return 'UNKNOWN'
    skills = []
    for sm in glob.glob(f'{pdir}/**/SKILL.md', recursive=True):
        sdir = os.path.dirname(sm)
        t = open(sm, errors='ignore').read()
        m = re.match(r'---\s*\n(.*?)\n---', t, re.S)
        fm = m.group(1) if m else ''
        nm = re.search(r'^name:\s*(.+)$', fm, re.M)
        d = re.search(r'^description:\s*(.*?)(?=^\w[\w-]*:|\Z)', fm, re.S | re.M)
        desc = re.sub(r'\s+', ' ', d.group(1)).strip().strip('"\'|>- ') if d else ''
        size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(sdir) for f in fs)
        skills.append({'name': (nm.group(1).strip().strip('"\'') if nm else os.path.basename(sdir)),
                       'dir': sdir, 'rel': os.path.relpath(sdir, pdir), 'desc': desc, 'bytes': size})
    plugins.append({'plugin': name, 'dir': pdir, 'version': meta.get('version'), 'author': (meta.get('author') or {}).get('name') if isinstance(meta.get('author'), dict) else meta.get('author'),
                    'homepage': meta.get('homepage') or meta.get('repository'), 'license': classify(lic_text, lic_field), 'license_field': lic_field,
                    'license_file': lic_files[0] if lic_files else None, 'skills': skills})
json.dump(plugins, open('/home/claude/build/inventory.json', 'w'), indent=1)
from collections import Counter
print('plugins', len(plugins), 'skills', sum(len(p['skills']) for p in plugins))
c = Counter(p['license'] for p in plugins); print(c)
print('total skill bytes MB', round(sum(s['bytes'] for p in plugins for s in p['skills'])/1e6, 1))
big = sorted(((s['bytes'], p['plugin'], s['name']) for p in plugins for s in p['skills']), reverse=True)[:8]; print(big)
print('UNKNOWN/other:', sorted((p['plugin'], p['license_field']) for p in plugins if p['license'] not in ('MIT','Apache-2.0','BSD','ISC')))
