"""Checks on the personal weaver-it plugin (plugins/weaver-it; decision 0024)."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins' / 'weaver-it'
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_weaver_it_plugin as build  # noqa: E402

AGENTS = ('weaver-it', 'weaver-it-reviewer')
EDIT_TOOLS = {'Edit', 'Write', 'NotebookEdit'}
NEVER = {'Agent', 'Task', 'SendMessage'}
IGNORED_IN_PLUGIN_AGENTS = {'permissionMode', 'hooks', 'mcpServers', 'initialPrompt'}
ROOT_REF = re.compile(r'\$\{CLAUDE_PLUGIN_ROOT\}/([^\s`)]+)')
MD_LINK = re.compile(r'\]\(([^)#\s]+)(?:#[^)]*)?\)')


def frontmatter(path):
    text = path.read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    assert m, f'{path}: no frontmatter'
    fields = dict(line.split(': ', 1) for line in m.group(1).splitlines())
    return fields, m.group(2)


def tools(fields):
    return [t.strip() for t in fields['tools'].split(',')]


class Bundle(unittest.TestCase):
    def test_bundle_matches_skills(self):
        self.assertEqual(build.differences(), [], 'run python3 scripts/build_weaver_it_plugin.py')

    def test_bundled_versions_are_the_catalog_versions(self):
        bundled = json.loads((PLUGIN / 'BUNDLED.json').read_text())['skills']
        catalog = {s['name']: s['version'] for s in json.loads((ROOT / 'catalog.json').read_text())['skills']}
        self.assertEqual(set(bundled), set(build.BUNDLE))
        for name, version in bundled.items():
            self.assertEqual(version, catalog[name], name)

    def test_content_change_needs_a_new_version(self):
        # Claude Code keeps an installed copy until the version changes.
        releases = json.loads((PLUGIN / build.RELEASES).read_text())['versions']
        version = json.loads((PLUGIN / '.claude-plugin' / 'plugin.json').read_text())['version']
        self.assertIn(version, releases, 'add the new version and its digest to RELEASES.json')
        self.assertEqual(releases[version], build.content_digest(),
                         'content changed: raise the version and record build_weaver_it_plugin.py --digest')
        self.assertEqual(len(set(releases.values())), len(releases), 'two versions share one digest')

    def test_markdown_links_stay_inside_the_plugin(self):
        for md in sorted(PLUGIN.rglob('*.md')):
            for target in MD_LINK.findall(md.read_text(encoding='utf-8')):
                if re.match(r'[a-z]+:', target):
                    continue
                with self.subTest(file=str(md.relative_to(PLUGIN)), link=target):
                    resolved = (md.parent / target).resolve()
                    self.assertTrue(resolved.is_relative_to(PLUGIN.resolve()), 'link leaves the plugin')
                    self.assertTrue(resolved.exists(), 'link target missing')


class Manifests(unittest.TestCase):
    def setUp(self):
        self.plugin = json.loads((PLUGIN / '.claude-plugin' / 'plugin.json').read_text())
        self.market = json.loads((ROOT / '.claude-plugin' / 'marketplace.json').read_text())

    def test_plugin_manifest(self):
        self.assertEqual(self.plugin['name'], 'weaver-it')
        self.assertRegex(self.plugin['version'], r'^\d+\.\d+\.\d+$')
        self.assertEqual(self.plugin['license'], 'UNLICENSED')
        self.assertIn('not for reproduction', self.plugin['description'].lower())

    def test_marketplace_lists_it_at_the_same_version(self):
        entries = {p['name']: p for p in self.market['plugins']}
        self.assertEqual(entries['weaver-it']['source'], './plugins/weaver-it')
        self.assertEqual(entries['weaver-it']['version'], self.plugin['version'])
        self.assertIn('not for reproduction', self.market['description'].lower())
        self.assertIn('not for reproduction', entries['weaver-it']['description'].lower())

    def test_personal_plugin_adds_no_skills_hooks_connectors_or_commands(self):
        # A plugin's skills, hooks and connectors reach every session where the
        # plugin is enabled; a skill whose description matches loads on its own.
        # The rulebook therefore sits under rules/, read by the agents only.
        for name in ('skills', 'hooks', '.mcp.json', 'commands', 'monitors', 'bin', '.lsp.json', 'output-styles'):
            self.assertFalse((PLUGIN / name).exists(), name)
        self.assertEqual(build.BUNDLE_DIR, 'rules')
        for key in ('skills', 'hooks', 'mcpServers', 'commands', 'lspServers', 'monitors', 'outputStyles'):
            self.assertNotIn(key, self.plugin)
        self.assertEqual(sorted(p.name for p in (PLUGIN / 'agents').iterdir()),
                         sorted(f'{a}.md' for a in AGENTS))


class Agents(unittest.TestCase):
    def test_names_and_fields(self):
        for agent in AGENTS:
            with self.subTest(agent=agent):
                fields, _ = frontmatter(PLUGIN / 'agents' / f'{agent}.md')
                self.assertEqual(fields['name'], agent)
                self.assertFalse(IGNORED_IN_PLUGIN_AGENTS & set(fields))

    def test_tools_match_the_in_repository_agents(self):
        for agent in AGENTS:
            with self.subTest(agent=agent):
                plugin_fields, _ = frontmatter(PLUGIN / 'agents' / f'{agent}.md')
                repo_fields, _ = frontmatter(ROOT / '.claude' / 'agents' / f'{agent}.md')
                self.assertEqual(tools(plugin_fields), tools(repo_fields))
                self.assertFalse(NEVER & set(tools(plugin_fields)))
                self.assertFalse(any(t.startswith('mcp__') for t in tools(plugin_fields)))

    def test_reviewer_cannot_edit(self):
        fields, _ = frontmatter(PLUGIN / 'agents' / 'weaver-it-reviewer.md')
        self.assertFalse(EDIT_TOOLS & set(tools(fields)))
        self.assertNotIn('Skill', tools(fields))

    def test_lead_uses_installed_skills_under_the_rulebook(self):
        fields, body = frontmatter(PLUGIN / 'agents' / 'weaver-it.md')
        self.assertIn('Skill', tools(fields))
        self.assertIn("never override the rulebook's Boundaries or approvals", body)
        # A skill that runs in its own agent counts as a worker dispatch (Codex, PR 74).
        self.assertIn("counted toward the run's dispatch limit", body)
        self.assertIn("read a skill's `SKILL.md` before invoking it", body)
        self.assertIn("do not invoke one that declares `context: fork`", body)
        # Skill hooks register on invocation and stay active for the session (Claude Code docs; PR 74 review).
        self.assertIn("declares `context: fork`, `agent`, `hooks`, `allowed-tools` or `disallowed-tools`", body)
        self.assertIn("contains `` !` `` command lines", body)
        # Parity with the rulebook's screen (PR 74 audits: the agent files listed a narrower screen).
        self.assertIn("one you cannot read counts as acting on its own", body)
        self.assertIn("the one that will actually run", body)
        self.assertIn("command lines or ```` ```! ```` blocks, ships its own agents, MCP servers or plugin manifest", body)

    def test_rulebook_paths_resolve_inside_the_plugin(self):
        for agent in AGENTS:
            _, body = frontmatter(PLUGIN / 'agents' / f'{agent}.md')
            refs = ROOT_REF.findall(body)
            self.assertIn('rules/weaver-it/SKILL.md', refs, agent)
            for rel in refs:
                with self.subTest(agent=agent, path=rel):
                    self.assertTrue((PLUGIN / rel.rstrip('.,')).exists())

    def test_no_repository_paths_at_run_time(self):
        # The installed copy cannot see skills/ or knowledge/ unless the session
        # runs in a WeaverSkills checkout, which the agents check for themselves.
        for agent in AGENTS:
            _, body = frontmatter(PLUGIN / 'agents' / f'{agent}.md')
            with self.subTest(agent=agent):
                for repo_path in ('skills/engineering/weaver-it/', 'skills/engineering/independent-technical-auditor',
                                  'git rev-parse'):
                    self.assertNotIn(repo_path, body)
                self.assertIn('Lesson to file', body)
                # A knowledge/ folder alone does not make a project this repository.
                self.assertIn('git remote get-url origin', body)
                self.assertIn('mountainjusticelaw-spec/WeaverSkills', body)
                self.assertIn('if you are unsure', body)

    def test_reviewer_named_with_plugin_namespace(self):
        _, body = frontmatter(PLUGIN / 'agents' / 'weaver-it.md')
        self.assertIn('`weaver-it:weaver-it-reviewer`', body)


if __name__ == '__main__':
    unittest.main()
