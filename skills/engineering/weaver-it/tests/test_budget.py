"""Context-budget checks for the weaver-it instruction package (workflow.md "Context budget")."""
import pathlib
import re
import unittest

PKG = pathlib.Path(__file__).resolve().parents[1]
KIB = 1024


def size(path: pathlib.Path) -> int:
    return len(path.read_bytes())


class BudgetTests(unittest.TestCase):
    def test_base_instruction_at_most_12_kib(self):
        self.assertLessEqual(size(PKG / 'SKILL.md'), 12 * KIB)

    def test_each_reference_at_most_16_kib(self):
        for ref in sorted((PKG / 'references').glob('*.md')):
            with self.subTest(ref=ref.name):
                self.assertLessEqual(size(ref), 16 * KIB)

    def test_each_role_entry_at_most_4_kib(self):
        lines = (PKG / 'references' / 'specialists.md').read_text(encoding='utf-8').splitlines()
        rows = [line for line in lines if line.startswith('| ') and not line.startswith('| ID')]
        self.assertTrue(rows)
        for row in rows:
            with self.subTest(role=row.split('|')[1].strip()):
                self.assertLessEqual(len(row.encode('utf-8')), 4 * KIB)

    def test_each_playbook_at_most_8_kib(self):
        playbooks = sorted((PKG / 'references' / 'playbooks').glob('*.md'))
        self.assertTrue(playbooks)
        for book in playbooks:
            with self.subTest(playbook=book.name):
                self.assertLessEqual(size(book), 8 * KIB)

    def test_whole_package_load_at_most_64_kib(self):
        # Worst case for one agent: SKILL.md, every reference file and the largest single playbook
        # (a task loads at most one playbook).
        core = size(PKG / 'SKILL.md') + sum(size(ref) for ref in (PKG / 'references').glob('*.md'))
        largest = max(size(book) for book in (PKG / 'references' / 'playbooks').glob('*.md'))
        self.assertLessEqual(core + largest, 64 * KIB)

    def test_skill_md_routes_to_one_playbook(self):
        text = (PKG / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('read the one matching [playbook](references/playbooks/)', text)
        # The audit lane's budget and read set (T7) exclude playbooks (Cursor Bugbot, PR 74).
        self.assertIn('except in an audit, also read the one matching [playbook]', text)

    def test_audit_lane_load_at_most_64_kib(self):
        # workflow.md: an audit loads SKILL.md, evidence.md, governance.md and the auditor skill only.
        auditor = PKG.parent / 'independent-technical-auditor' / 'SKILL.md'
        if not auditor.is_file():
            self.skipTest('independent-technical-auditor is not beside this package')
        refs = PKG / 'references'
        total = size(PKG / 'SKILL.md') + size(refs / 'evidence.md') + size(refs / 'governance.md') + size(auditor)
        self.assertLessEqual(total, 64 * KIB)

    def test_skill_md_routes_audits_to_the_budgeted_set(self):
        # The audit-lane budget only holds if SKILL.md itself sends audits to that set.
        text = (PKG / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('Except for audits, read [specialists]', text)
        self.assertIn('An audit loads only that, governance and, if installed, the independent-technical-auditor skill', text)

    def test_instructions_name_no_outside_skill_but_the_budgeted_auditor(self):
        # A skill the instructions send an agent to is one more file in its context, and the sums
        # above see only this package. The auditor skill is counted in the audit-lane test; any
        # other skill, named as "<name> skill" or by a path to its SKILL.md, would be an uncounted
        # load against the 64 KiB cap. A hyphenated adjective before "skill" matches too: reword it.
        named = set()
        for path in [PKG / 'SKILL.md', *sorted((PKG / 'references').rglob('*.md'))]:
            text = path.read_text(encoding='utf-8')
            named |= set(re.findall(r'\b([a-z0-9]+(?:-[a-z0-9]+)+) skill\b', text))
            named |= set(re.findall(r'([A-Za-z0-9_.-]+)/SKILL\.md', text))
        self.assertEqual(sorted(named - {'independent-technical-auditor'}), [],
                         'the instructions name a skill that no budget test counts')


if __name__ == '__main__':
    unittest.main()
