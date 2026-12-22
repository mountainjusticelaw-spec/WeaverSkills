"""Synthetic regression checks for the single entry point, routing and local review aids."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import affidavit_graph as graph
import filing_lint


class Consolidation(unittest.TestCase):
    def test_only_one_entry_point(self):
        self.assertEqual(list(ROOT.rglob('SKILL.md')), [ROOT / 'SKILL.md'])

    def test_practice_index_covers_each_resource(self):
        index = (ROOT / 'references/practice-index.md').read_text()
        for subdir in ['references/practice', 'references/roles', 'assets/templates', 'references/modules']:
            for path in (ROOT / subdir).glob('*.md'):
                self.assertIn('/' + path.name + ')', index, path)
        self.assertEqual(len(list((ROOT / 'references/practice').glob('[0-9][0-9]-*.md'))), 25)
        self.assertEqual(len(list((ROOT / 'references/roles').glob('*.md'))), 7)

    def test_every_topic_routes_to_a_guide(self):
        for p in (ROOT / 'references/modules').glob('*.md'):
            self.assertIn('(../practice/', p.read_text(), p)

    def test_review_aids_do_not_launch_legacy_calculators(self):
        for folder in ['references/practice','references/roles','assets/templates']:
            for p in (ROOT / folder).glob('*.md'):
                self.assertIn('quality-review.md)', p.read_text(), p)
                for script in re.findall(r'scripts/[a-z_]+\.py', p.read_text()):
                    self.assertTrue((ROOT / script).is_file(), (p, script))
                self.assertNotIn('ga_deadlines.py', p.read_text(), p)

    def test_plea_and_finality_are_screened_before_calendar(self):
        post = (ROOT / 'references/modules/post-trial.md').read_text()
        for phrase in ['guilty plea or trial', 'AR-POST-08', 'AR-POST-09', 'dead-docket', 'denying withdrawal']:
            self.assertIn(phrase, post)
        self.assertNotIn('guilty plea or revocation; AR-POST-08', (ROOT / 'references/workflows/worksheets.md').read_text())

    def test_work_product_separation(self):
        self.assertFalse(filing_lint.lint_text('Defendant requests a hearing.'))
        for marker in ['AR-POST-08','[VERIFY DATE]','[PLACEHOLDER: name]','<!-- notes -->','PENDING-PROFILE','[V]']:
            self.assertTrue(filing_lint.lint_text(marker), marker)

    def test_text_export_unavailable(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'draft.txt'
            for data in [b'', b'\xff\xfe']:
                p.write_bytes(data)
                result = subprocess.run([sys.executable, '-B',str(ROOT/'scripts/filing_lint.py'),str(p)],capture_output=True)
                self.assertEqual(result.returncode,2)
                self.assertNotIn(b'Traceback',result.stderr)

    def test_copies_do_not_corroborate_each_other(self):
        g=graph.load({'nodes':[{'id':'A','kind':'assertion'}, {'id':'B','kind':'assertion','copy_of':'A'},
                               {'id':'W','kind':'warrant'}, {'id':'E','kind':'evidence'}],
                      'edges':[{'from':'B','to':'W','type':'supports_pc'}, {'from':'W','to':'E','type':'produced'}]})
        self.assertEqual(graph.expand_excised(g,{'A'}),{'A','B'})
        self.assertEqual(graph.invalidated(g,{'A'}),['E','W'])
        self.assertEqual(graph.warrant_support(g,'W',{'A'})['remaining_support'],[])

    def test_derivative_copies_do_not_rescue_a_second_warrant(self):
        nodes = [{"id": name, "kind": kind} for name,kind in
                 [("A1","assertion"), ("W1","warrant"), ("E","evidence"), ("A2","assertion"),
                  ("T","tip"), ("W2","warrant")]]
        nodes.append({"id":"B", "kind":"assertion", "copy_of":"A2"})
        edges = [{"from":a,"to":b,"type":kind} for a,b,kind in
                 [("A1","W1","supports_pc"), ("W1","E","produced"), ("E","A2","used_in"),
                  ("B","T","corroborates"), ("T","W2","supports_pc")]]
        g = graph.load({"nodes":nodes,"edges":edges})
        self.assertEqual(graph.tip_status(g,"T",{"A1"})["independent_origins"], [])
        self.assertEqual(graph.warrant_support(g,"W2",{"A1"})["status"],"PC_REASSESSMENT_REQUIRED")
        self.assertEqual(graph.warrant_support(g,"W2",{"A1"})["remaining_support"],[])

    def test_invalid_graph_stops(self):
        for data in [{}, {'nodes':[],'edges':[]}, {'nodes':[{'kind':'tip','id':4}],'edges':[]},
                     {'nodes':[{'id':'A','kind':'assertion','copy_of':'A'}],'edges':[]},
                     {'nodes':[{'id':'A','kind':'assertion'}],'edges':[{'to':'B','from':'A','type':'used_in'}]}]:
            with self.assertRaises(graph.GraphError):
                graph.load(data)

    def test_quarantine_record_has_known_disputes(self):
        rows=json.loads((ROOT/'references/practice/quarantine.json').read_text())['items']
        self.assertIn('Q-DIAS-PAGE', {r['id'] for r in rows})

    def test_hb535_dates_stay_quarantined(self):
        # HB 535 effective dates and applicability rest on the bill as passed; the enacted Act has not been
        # examined. Any line that pairs HB 535 or the § 42-8-38(c) credit with a date must say QUARANTINED.
        ids = {r['id'] for r in json.loads((ROOT/'references/practice/quarantine.json').read_text())['items']}
        self.assertLessEqual({'Q-HB535-EFFECTIVE-DATE', 'Q-HB535-APPLICABILITY', 'Q-HB535-TRAFFICKING-EFFECTIVE-DATE',
                              'Q-HB535-TRAFFICKING-APPLICABILITY'}, ids)
        date = re.compile(r'5/5/2026|7/1/2026|May 5, 2026|July 1, 2026')
        topic = re.compile(r'HB 535|HB535|42-8-38\(c\)|sentences? imposed on/after')
        bad = []
        for path in [*(ROOT/'references').rglob('*.md'), *(ROOT/'assets/templates').glob('*.md')]:
            for n, line in enumerate(path.read_text().splitlines(), 1):
                if topic.search(line) and date.search(line) and 'QUARANTINED' not in line:
                    bad.append(f'{path.relative_to(ROOT)}:{n}')
        self.assertEqual(bad, [])
        matrix = (ROOT/'references/attack-matrix.md').read_text()
        self.assertNotIn('day-for-day credit from the date the violation', matrix)
        self.assertNotIn('Effective date — RESOLVED', (ROOT/'references/practice/12-probation-revocation.md').read_text())
