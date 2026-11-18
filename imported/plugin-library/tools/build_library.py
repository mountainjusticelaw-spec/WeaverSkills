"""Build George's cold skill library from the synced plugin cache.

Usage: python3 -I build_library.py <inventory.json> <out_dir>
Copies permissively licensed skill folders, writes INDEX.md, catalog.json, LICENSES.md.
"""
import hashlib
import json
import os
import shutil
import sys

INV, OUT = sys.argv[1], sys.argv[2]

# Plugins whose content we do NOT copy (proprietary, customer-only, or no license found).
INDEX_ONLY = {
    'greenhouse': 'Greenhouse customer-use-only license',
    'superme': 'All rights reserved (SuperMe)',
    'legalzoom': 'Proprietary (LegalZoom)',
    'bigdata-com': 'Licensed under RavenPack master agreement',
    'cocounsel-legal': 'No license file (Thomson Reuters)',
    'sp-global': 'No license file (Kensho / S&P Global)',
    'prisma': 'No license file (Prisma)',
    'zapier': 'No license file (Zapier)',
    'terraform': 'No license file (HashiCorp)',
    'figma': 'No license file (Figma)',
    'github': 'No license file (GitHub)',
    'browser-use': 'No license file (Browser Use)',
    'learn-with-coursera': 'No license file (Coursera)',
}
# Anthropic-authored plugins without a bundled LICENSE file come from
# anthropics/knowledge-work-plugins or anthropics/claude-for-legal (Apache-2.0).
ANTHROPIC_APACHE = 'Apache-2.0 (Anthropic public repo; no LICENSE file in synced copy)'

CATEGORY = {
    'Georgia practice — legal (relevant)': ['litigation-legal', 'legal', 'verification-foundation', 'lawdiver', 'cite2fn',
                                            'clause-builder', 'legalcode', 'gc-ai', 'cocounsel-legal', 'legalzoom'],
    'Legal — in-house / other practice areas': ['commercial-legal', 'corporate-legal', 'employment-legal', 'ip-legal',
                                                'privacy-legal', 'product-legal', 'regulatory-legal', 'ai-governance-legal',
                                                'legal-builder-hub', 'legal-clinic', 'law-student', 'gdprgard-compliance'],
    'Dev method & code quality': ['superpowers', 'turbocharge', 'agent-protocols', 'one-shot-prompting', 'mattpocock-skills',
                                  'claude-code-toolkit', 'agent-engineering', 'factory', 'agent-handoff', 'code-review',
                                  'coderook', 'codex-dispatch', 'engineering', 'claude-war-room', 'setup-audit', 'skillers',
                                  'skill-creator', 'cowork-plugin-management', 'adaptive-agent', 'agentic-prompt', 'iceberg'],
    'Multi-agent / AI systems': ['agentic-council', 'agent-army', 'agent-discussion', 'ai-integration-architect', 'ai-mentor',
                                 'deepeval', 'datarobot-agent-skills', 'agentforce-adlc', 'agentui-tools', 'brainbase-mcp'],
    'Platforms, infra & databases': ['supabase', 'prisma', 'cloudflare', 'docker-skills', 'platform-skills', 'terraform',
                                     'fastly-agent-toolkit', 'buildkite', 'betterstack', 'inngest', 'valtown', 'base44',
                                     'qdrant', 'opensearch-agent-skills', 'index-advisor', 'github', 'desktop-commander',
                                     'unreal-engine-skills-for-claude-code', 'microsoft-docs', 'modern-web-guidance'],
    'Firm systems & documents': ['dropbox', 'box', 'airtable', 'monday-com', 'zapier', 'pdf-viewer', 'carbone-skill',
                                 'formbuilder', 'foundation', 'admin-desk', 'productivity', 'enterprise-search', 'operations', 'miro'],
    'Web research & data': ['tavily', 'exa', 'brightdata-plugin', 'nimble', 'tinyfish', 'browser-use', 'image-deep-research',
                            'data', 'auto-research', 'autoresearch', 'autoresearch-ai-plugin', 'research-superpowers',
                            'research-integrity', 'bio-research'],
    'Design & media': ['design', 'design-skills', 'design-superpowers', 'frontend-design', 'figma', 'adobe-for-creativity',
                       'cloudinary', 'wix', 'sanity'],
    'Marketing, sales & growth': ['searchfit-seo', 'brand-voice', 'postiz', 'competition-checker', 'product-tracking-skills',
                                  'product-management', 'customer-support', 'mattey-writing-studio', 'greenhouse',
                                  'twilio-developer-kit', 'small-business', 'founderos', 'superme'],
    'Finance & investing': ['daloopa', 'bigdata-com', 'sp-global', 'market-researcher', 'venture-capital-intelligence'],
    'Learning': ['learn-with-coursera'],
}
PLUGIN_CAT = {p: c for c, ps in CATEGORY.items() for p in ps}

# Files left out of the copy because they contain placeholder strings shaped like
# access tokens (AWS's published example key, all-x GitHub tokens, a private-key header
# in generator code). WeaverSkills' scan rejects them. Path is relative to library/.
OMIT_FILES = {
    'platform-skills/platform-skills/commands/kingfisher.md': 'AWS example access-key placeholders',
    'platform-skills/platform-skills/references/kingfisher.md': 'AWS example key and all-x GitHub token placeholders',
    'one-shot-prompting/skills/one-shot-generator/scripts/phase4_infrastructure/core/security_generator.py':
        'private-key header in generated-template code',
}

# Plugins that stay switched on in the account (Tier 1). Router must not duplicate them.
TIER1 = {'superpowers', 'supabase', 'github', 'dropbox', 'box', 'litigation-legal', 'legal', 'verification-foundation',
         'lawdiver', 'cite2fn', 'code-review', 'frontend-design', 'tavily'}


def tree_hash(d):
    h = hashlib.sha256()
    for r, ds, fs in sorted(os.walk(d)):
        ds.sort()
        for f in sorted(fs):
            p = os.path.join(r, f)
            h.update(os.path.relpath(p, d).encode())
            with open(p, 'rb') as fh:
                h.update(fh.read())
    return h.hexdigest()


def short(desc, n=170):
    desc = desc.replace('|', '/').replace('\n', ' ')
    return desc if len(desc) <= n else desc[: n - 1].rsplit(' ', 1)[0] + '…'


inv = json.load(open(INV))
lib = os.path.join(OUT, 'library')
os.makedirs(lib, exist_ok=True)

# Merge mode: plugins already in the library but no longer synced (because they were
# switched off in the account) are KEPT. Only plugins present in this inventory are rebuilt.
current = {p['plugin'] for p in inv}
old_catalog, old_licenses = [], {}
if os.path.exists(os.path.join(OUT, 'catalog.json')):
    old_catalog = json.load(open(os.path.join(OUT, 'catalog.json')))
if os.path.exists(os.path.join(OUT, 'licenses.json')):
    old_licenses = json.load(open(os.path.join(OUT, 'licenses.json')))
for name in current:
    shutil.rmtree(os.path.join(lib, name), ignore_errors=True)

catalog = [c for c in old_catalog if c['plugin'] not in current]
licenses = {k: v for k, v in old_licenses.items() if k not in current}
seen = {}
for p in sorted(inv, key=lambda x: x['plugin']):
    name = p['plugin']
    if name in INDEX_ONLY:
        lic, copy = INDEX_ONLY[name], False
    elif p['license'] in ('MIT', 'Apache-2.0', 'BSD', 'ISC', 'CC', 'GPL'):
        lic, copy = {'CC': 'CC-BY-4.0', 'GPL': 'AGPL-3.0'}.get(p['license'], p['license']), True
    elif p['author'] in ('Anthropic', 'Anthropic FSI'):
        lic, copy = ANTHROPIC_APACHE, True
    else:
        lic, copy = f"Unclear ({p['license_field'] or 'no license file'})", False
    licenses.setdefault(name, {'license': lic, 'copied': copy, 'author': p['author'], 'homepage': p['homepage'],
                               'version': p['version']})
    if copy and p['license_file']:
        os.makedirs(os.path.join(lib, name), exist_ok=True)
        shutil.copy2(os.path.join(p['dir'], p['license_file']), os.path.join(lib, name, 'LICENSE'))
    for s in p['skills']:
        h = tree_hash(s['dir'])
        key = (name, s['name'])
        if key in seen and seen[key] == h:
            continue  # exact duplicate (e.g., same plugin synced twice)
        rel = s['rel'] if s['rel'] != '.' else s['name']
        if key in seen:  # same name, different content: keep both
            rel = rel + '__' + h[:6]
        seen[key] = h
        path = f'library/{name}/{rel}' if copy else None
        if copy:
            shutil.copytree(s['dir'], os.path.join(OUT, path), symlinks=False,
                            ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__', '.DS_Store'), dirs_exist_ok=True)
        omitted = []
        if copy:
            skill_root = os.path.join(OUT, path)
            for rel_omit, why in OMIT_FILES.items():
                target = os.path.join(lib, rel_omit)
                if target.startswith(skill_root + os.sep) and os.path.exists(target):
                    os.remove(target)
                    omitted.append({'file': os.path.relpath(target, skill_root), 'reason': why})
        files = sorted(os.path.relpath(os.path.join(r, f), s['dir']) for r, _, fs in os.walk(s['dir']) for f in fs)
        catalog.append({
            'id': f'{name}:{s["name"]}', 'plugin': name, 'skill': s['name'],
            'category': PLUGIN_CAT.get(name, 'Other'), 'description': s['desc'].replace('\\"', '"'), 'path': path,
            'copied': copy, 'tier1_active': name in TIER1, 'license': lic,
            'has_scripts': any(f.endswith(('.py', '.sh', '.js', '.ts', '.mjs')) for f in files),
            'files': len(files),
            'omitted_files': omitted,
        })

for c in catalog:  # refresh derived fields for kept entries too
    c['category'] = PLUGIN_CAT.get(c['plugin'], c.get('category', 'Other'))
    c['tier1_active'] = c['plugin'] in TIER1
catalog.sort(key=lambda c: c['id'])
json.dump(catalog, open(os.path.join(OUT, 'catalog.json'), 'w'), indent=1)
json.dump(licenses, open(os.path.join(OUT, 'licenses.json'), 'w'), indent=1)

# INDEX.md — one line per skill, grouped by category, grep-friendly.
lines = ['# Skill Library Index', '',
         f'{len(catalog)} skills from {len(licenses)} plugins. One line per skill: `id` — when to use — path.',
         'Markers: [ACTIVE] = plugin is switched on in the account (use it directly, not from here); '
         '[INDEX-ONLY] = content not copied for license reasons (enable the plugin to use it); '
         '[SCRIPTS] = folder contains executable scripts — read before running; '
         '[PARTIAL] = a file was left out (see OMITTED.md).', '']
for cat in list(CATEGORY) + ['Other']:
    rows = [c for c in catalog if c['category'] == cat]
    if not rows:
        continue
    lines += [f'## {cat} ({len(rows)})', '']
    for c in sorted(rows, key=lambda x: x['id']):
        tags = ''.join(t for t, on in (('[ACTIVE]', c['tier1_active']), ('[INDEX-ONLY]', not c['copied']),
                                       ('[SCRIPTS]', c['has_scripts']), ('[PARTIAL]', c.get('omitted_files'))) if on)
        lines.append(f"- `{c['id']}` {tags} — {short(c['description']) or '(no description)'} — "
                     f"{c['path'] or '—'}")
    lines.append('')
open(os.path.join(OUT, 'INDEX.md'), 'w').write('\n'.join(lines))

lic_lines = ['# Licenses and sources', '',
             'Each copied plugin folder keeps its own LICENSE file where the plugin shipped one. '
             'This repository is private and for internal use by the Law Office of George W. Weaver, Jr.', '',
             '| Plugin | Author | License | Copied | Source |', '|---|---|---|---|---|']
for n, v in sorted(licenses.items()):
    lic_lines.append(f"| {n} | {v['author'] or ''} | {v['license']} | {'yes' if v['copied'] else 'no'} | "
                     f"{v['homepage'] or ''} |")
open(os.path.join(OUT, 'LICENSES.md'), 'w').write('\n'.join(lic_lines) + '\n')

om = ['# Files left out of the library', '',
      'These files contain placeholder strings shaped like access tokens, which the repository scan rejects. '
      'They are documentation examples or template code, not live values. Get them from the plugin source if needed.',
      '', '| Skill | File | Reason |', '|---|---|---|']
for c in catalog:
    for o in c.get('omitted_files') or []:
        om.append(f"| `{c['id']}` | `{c['path']}/{o['file']}` | {o['reason']} |")
open(os.path.join(OUT, 'OMITTED.md'), 'w').write('\n'.join(om) + '\n')
copied = sum(c['copied'] for c in catalog)
print(f'catalog={len(catalog)} copied={copied} index_only={len(catalog) - copied} plugins={len(licenses)}')
print('uncategorized:', sorted({c['plugin'] for c in catalog if c['category'] == 'Other'}))
