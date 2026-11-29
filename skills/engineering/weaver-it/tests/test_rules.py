"""Shape checks: playbooks keep their sections, the routing line names one domain per playbook,
the ask-first list keeps its items, and SKILL.md and governance share one high-risk list.

These check structure and wording, not meaning: a playbook whose Boundaries text were rewritten to
permit something unsafe would still pass (shown in independent review of PR 74). Meaning is covered
by the evaluation cases and by independent review."""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
PLAYBOOKS = sorted((ROOT / 'references' / 'playbooks').glob('*.md'))


class Playbooks(unittest.TestCase):
    def test_every_playbook_has_method_and_boundaries(self):
        self.assertTrue(PLAYBOOKS)
        for path in PLAYBOOKS:
            text = path.read_text(encoding='utf-8')
            with self.subTest(playbook=path.name):
                self.assertTrue(text.startswith('# Playbook: '))
                for heading in ('## Method', '## Deliverables', '## Pitfalls', '## Boundaries'):
                    self.assertIn('\n' + heading + '\n', text)
                boundaries = text.split('\n## Boundaries\n', 1)[1].strip()
                self.assertGreater(len(boundaries), 40)

    def test_routing_line_names_one_domain_per_playbook(self):
        line = next(l for l in SKILL.splitlines() if 'also read the one matching [playbook]' in l)
        domains = line.split(':', 1)[0].lstrip('- ')
        names = [d for d in re.split(r', | or ', domains) if d]
        self.assertEqual(len(names), len(PLAYBOOKS), names)


class AskFirst(unittest.TestCase):
    def test_ask_first_list_keeps_every_item(self):
        line = next(l for l in SKILL.splitlines() if l.startswith('- **Always asks first'))
        for item in ('shared, staging or production system', 'containment included',
                     'deploy, merge, release', 'spending', 'access or credential changes',
                     'sending, publishing or outside comments', 'deleting outside a working branch',
                     'using production or personal data in a test',
                     'installing skills, plugins or dependencies'):
            with self.subTest(item=item):
                self.assertIn(item, line)

    def test_one_high_risk_list(self):
        governance = (ROOT / 'references' / 'governance.md').read_text(encoding='utf-8')
        listed = '(identity, authorization, cryptography, billing, migrations, external effects, privacy, supply-chain changes or production release)'
        self.assertIn(listed, SKILL)
        self.assertIn(listed, governance)


if __name__ == '__main__':
    unittest.main()
