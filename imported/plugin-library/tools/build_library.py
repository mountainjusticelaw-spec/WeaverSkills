"""Build George's cold skill library from the synced plugin cache.

Usage: python3 -I build_library.py <inventory.json> <out_dir>
Copies permissively licensed skill folders, writes INDEX.md, catalog.json, LICENSES.md.
"""
import difflib
import hashlib
import json
import os
import re
import shutil
import sys

INV, OUT = sys.argv[1], sys.argv[2]
SAFE_NAME = re.compile(r'^[A-Za-z0-9][A-Za-z0-9._-]*$')  # one plain path component; no '..' or '/'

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
# A plugin synced more than once (for example from two marketplaces) appears as several
# inventory entries with one name. Merge them so their skills are grouped and deduplicated together.
_merged = {}
for _p in inv:
    if _p['plugin'] in _merged:
        _merged[_p['plugin']]['skills'] += _p['skills']
    else:
        _merged[_p['plugin']] = _p
inv = list(_merged.values())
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
LIB_REAL = os.path.realpath(lib)


def inside_lib(target):
    """True when target resolves to a path strictly beneath library/."""
    real = os.path.realpath(target)
    return real != LIB_REAL and os.path.commonpath([real, LIB_REAL]) == LIB_REAL


def safe_rel(rel):
    """A relative path made only of ordinary components (no '..', no absolute parts)."""
    parts = rel.replace('\\', '/').split('/')
    return not os.path.isabs(rel) and all(part and part not in ('.', '..') for part in parts)


def symlinks_in(directory):
    found = []
    for root, dirs, files in os.walk(directory):
        found += [os.path.join(root, n) for n in dirs + files if os.path.islink(os.path.join(root, n))]
    return found


# Plugin names come from third-party plugin.json files. Refuse any that is not a plain
# single path component before anything is deleted or written.
for p in inv:
    if not SAFE_NAME.match(p['plugin']) or not inside_lib(os.path.join(lib, p['plugin'])):
        sys.exit(f"refusing unsafe plugin name {p['plugin']!r} from {p['dir']}")

for name in current:
    target = os.path.join(lib, name)
    if os.path.lexists(target):
        shutil.rmtree(target)

catalog = [c for c in old_catalog if c['plugin'] not in current]
licenses = {k: v for k, v in old_licenses.items() if k not in current}

# One entry per plugin:skill. When a plugin carries the same skill name more than once
# (synced twice, or a second stripped-down copy), keep the copy with the most files and
# drop the rest; the kept entry records how many copies were dropped.
for p in inv:
    groups = {}
    for s in p['skills']:
        h = tree_hash(s['dir'])
        s['hash'] = h
        nfiles = sum(len(fs) for _, _, fs in os.walk(s['dir']))
        groups.setdefault(s['name'], {}).setdefault(h, (s, nfiles))
    chosen = []
    for skill_name, variants in groups.items():
        ordered = sorted(variants.values(), key=lambda v: -v[1])
        s = ordered[0][0]
        s['id'] = f"{p['plugin']}:{skill_name}"
        s['suffix'] = ''
        s['copies_dropped'] = len(ordered) - 1
        chosen.append(s)
    p['skills'] = chosen


def firm_skills():
    """Skills already in the WeaverSkills catalog (repository root two levels above OUT)."""
    repo = os.path.dirname(os.path.dirname(os.path.abspath(OUT)))
    path = os.path.join(repo, 'catalog.json')
    if not os.path.exists(path):
        return {}
    out = {}
    for e in json.load(open(path)).get('skills', []):
        md = os.path.join(repo, e['path'], 'SKILL.md')
        if os.path.exists(md):
            out.setdefault(e['name'], []).append((e['path'], open(md, errors='ignore').read()))
    return out


FIRM = firm_skills()
FIRM_DUPLICATE_RATIO = 0.8  # same name and at least this similar: the firm's governed copy wins

for p in sorted(inv, key=lambda x: x['plugin']):
    name = p['plugin']
    if name in INDEX_ONLY:
        lic, copy = INDEX_ONLY[name], False
    elif p['license'] in ('MIT', 'Apache-2.0', 'BSD', 'ISC', 'CC', 'AGPL-3.0', 'GPL-3.0', 'GPL-2.0', 'LGPL', 'GPL'):
        # Keep the exact license; an unversioned GPL match stays visibly unresolved.
        lic, copy = {'CC': 'CC-BY-4.0', 'GPL': 'GPL (version unresolved)'}.get(p['license'], p['license']), True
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
        rel = (s['rel'] if s['rel'] != '.' else s['name']) + s['suffix']
        skill_copy, not_copied, duplicate_of = copy, None, None
        src_md = os.path.join(s['dir'], 'SKILL.md')
        src_text = open(src_md, errors='ignore').read() if os.path.exists(src_md) else ''
        for firm_path, firm_text in FIRM.get(s['name'], []):
            if difflib.SequenceMatcher(None, firm_text, src_text).ratio() >= FIRM_DUPLICATE_RATIO:
                duplicate_of = firm_path
                skill_copy, not_copied = False, f'duplicate of firm skill {firm_path}'
                break
        if skill_copy and not safe_rel(rel):
            skill_copy, not_copied = False, f'unsafe skill path {rel!r}'
        links = symlinks_in(s['dir']) if skill_copy else []
        if links:  # never follow a link: its target may be outside the plugin
            skill_copy, not_copied = False, f'contains {len(links)} symbolic link(s)'
        path = f'library/{name}/{rel}' if skill_copy else None
        if skill_copy:
            dest = os.path.join(OUT, path)
            if not inside_lib(dest):
                sys.exit(f'refusing to write outside library/: {dest}')
            shutil.copytree(s['dir'], dest, symlinks=True,
                            ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__', '.DS_Store', '.in_use'), dirs_exist_ok=True)
        omitted = []
        if skill_copy:
            skill_root = os.path.join(OUT, path)
            for rel_omit, why in OMIT_FILES.items():
                target = os.path.join(lib, rel_omit)
                if target.startswith(skill_root + os.sep) and os.path.exists(target):
                    os.remove(target)
                    omitted.append({'file': os.path.relpath(target, skill_root), 'reason': why})
        # Count what was actually copied (after ignores and omissions); for listed-only skills, the source.
        counted = os.path.join(OUT, path) if skill_copy else s['dir']
        files = sorted(os.path.relpath(os.path.join(r, f), counted) for r, _, fs in os.walk(counted) for f in fs)
        catalog.append({
            'id': s['id'], 'plugin': name, 'skill': s['name'],
            'category': PLUGIN_CAT.get(name, 'Other'), 'description': s['desc'].replace('\\"', '"'), 'path': path,
            'copied': skill_copy, 'tier1_active': name in TIER1, 'license': lic,
            'has_scripts': any(f.endswith(('.py', '.sh', '.js', '.ts', '.mjs')) for f in files),
            'files': len(files),
            'omitted_files': omitted,
            'copies_dropped': s['copies_dropped'],
            'duplicate_of': duplicate_of,
            'not_copied_reason': not_copied,
        })

for c in catalog:  # refresh derived fields for kept entries too
    c['category'] = PLUGIN_CAT.get(c['plugin'], c.get('category', 'Other'))
    c['tier1_active'] = c['plugin'] in TIER1
catalog.sort(key=lambda c: c['id'])
dupes = sorted({c['id'] for c in catalog if sum(1 for d in catalog if d['id'] == c['id']) > 1})
if dupes:
    sys.exit(f'catalog ids must be unique; duplicates: {dupes[:10]}')
json.dump(catalog, open(os.path.join(OUT, 'catalog.json'), 'w'), indent=1)
json.dump(licenses, open(os.path.join(OUT, 'licenses.json'), 'w'), indent=1)

# INDEX.md — one line per skill, grouped by category, grep-friendly.
lines = ['# Skill Library Index', '',
         f'{len(catalog)} skills from {len(licenses)} plugins. One line per skill: `id` — when to use — path.',
         'Markers: [ACTIVE] = plugin is switched on in the account (use it directly, not from here); '
         '[FIRM] = duplicate of a skill already in the WeaverSkills catalog (use that skill; path shown); '
         '[INDEX-ONLY] = content not copied for license or safety reasons (enable the plugin to use it); '
         '[SCRIPTS] = folder contains executable scripts — read before running; '
         '[PARTIAL] = a file was left out (see OMITTED.md).', '']
for cat in list(CATEGORY) + ['Other']:
    rows = [c for c in catalog if c['category'] == cat]
    if not rows:
        continue
    lines += [f'## {cat} ({len(rows)})', '']
    for c in sorted(rows, key=lambda x: x['id']):
        tags = ''.join(t for t, on in (('[ACTIVE]', c['tier1_active']), ('[FIRM]', c.get('duplicate_of')),
                                       ('[INDEX-ONLY]', not c['copied'] and not c.get('duplicate_of')),
                                       ('[SCRIPTS]', c['has_scripts']), ('[PARTIAL]', c.get('omitted_files'))) if on)
        lines.append(f"- `{c['id']}` {tags} — {short(c['description']) or '(no description)'} — "
                     f"{c['path'] or c.get('duplicate_of') or '—'}")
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
