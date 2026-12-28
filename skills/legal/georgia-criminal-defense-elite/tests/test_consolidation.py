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


HB535_MAY = re.compile(r'5/5/2026|May 5, 2026')
HB535_JULY = re.compile(r'7/1/2026|July 1, 2026')
HB535_JULY_TOPIC = re.compile(r'HB 535|HB535|42-8-38|credit|revocation|sentences? imposed', re.I)
DECISION_DATE = re.compile(r'\(S\d{2}[A-Z]\d{4}, May 5, 2026\)')
MISATTRIBUTED = re.compile(r'bill as passed(?: reads)?:?\s*(?:offenses|sentences|May 5|5/5/2026)', re.I)


def unqualified_hb535_dates(text, row_scope=False):
    """Return 'line:segment' for each HB 535 date whose own unit does not carry QUARANTINED.

    The unit is a table cell, so a warning in one cell does not cover a date in another, or the whole row when
    row_scope is set (the authority ledger, where each row is one authority and its status cell governs the
    row), or the whole line for a bullet or paragraph. A May 5, 2026 date is checked whatever the topic,
    because the package's other May 5 dates are decision dates (removed by DECISION_DATE); a July 1, 2026 date
    only with a credit or HB 535 term, because other 2026 Acts also took effect July 1. A date the text
    attributes to the bill as passed is always reported: § 3(a) states no date and § 3(b) states no
    sentencing-date rule. Limit: a warning anywhere in the same unit satisfies the check, so counsel review of
    the wording is still needed.
    """
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        table = line.lstrip().startswith('|')
        units = line.strip().strip('|').split(' | ') if table and not row_scope else [line]
        for k, unit in enumerate(units):
            unit = DECISION_DATE.sub('', unit)
            dated = HB535_MAY.search(unit) or (HB535_JULY.search(unit) and HB535_JULY_TOPIC.search(unit))
            if MISATTRIBUTED.search(unit) or (dated and 'QUARANTINED' not in unit):
                hits.append(f'{n}:{k}')
    return hits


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

    def test_superior_court_bail_list_is_complete(self):
        # Asserts the paragraph numbers in the quoted § 17-6-1(a) list. Detects a dropped offense, such as the
        # (5.1) home invasion paragraph missing before 0.2.4. It does not check the wording or later amendments.
        guide = ROOT / 'references/practice/19-statements-identification-arrest-competency.md'
        line = next(x for x in guide.read_text(encoding='utf-8').splitlines() if '"(1) Treason;' in x)
        quoted = line.split('"(1) Treason;', 1)[1].split('"', 1)[0].replace('paragraphs (1) through (10)', '')
        self.assertEqual(re.findall(r'\((\d+(?:\.\d+)?)\)', quoted),
                         ['2', '3', '4', '5', '5.1', '6', '7', '8', '9', '10', '11', '11.1', '12', '13', '14'])
        self.assertIn('(5.1) Home invasion in the first degree;', quoted)

    def test_overruled_cases_carry_their_history(self):
        # Every line that cites one of these reporter pages must also name the later decision or its ledger row.
        # Thornton (253 Ga. 524) is listed because it is wrongly called overruled; its row says so.
        # Covers only the cases listed; it does not look for other overruled cases (see the 2026-12-22 case check).
        later = {'302 Ga. App. 60': ('Scott', 'AL-1'), '292 Ga. App. 540': ('Sentinel', 'AL-3'),
                 '271 Ga. App. 138': ('Sentinel', 'AL-3'), '226 Ga. App. 387': ('Bliss', 'AL-6'),
                 '259 Ga. 428': ('Wilson', 'AL-7'), '288 Ga. 524': ('315 Ga. 876',), '310 Ga. 869': ('Outlaw', 'AL-5'),
                 '311 Ga. 739': ('Gonzales', 'AL-8'), '253 Ga. 524': ('AP-23',)}
        cited = set()
        for path in sorted((ROOT / 'references').rglob('*.md')):
            for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
                for page in (page for page in later if page in line):
                    cited.add(page)
                    self.assertTrue(any(name in line for name in later[page]), f'{path.name}:{number} {page}')
        self.assertEqual(cited, set(later))

    def test_hb535_dates_stay_quarantined(self):
        # HB 535 effective dates and applicability rest on the bill as passed; the enacted Act has not been
        # examined. Every HB 535 date must carry its quarantine in the same table cell or clause.
        ids = {r['id'] for r in json.loads((ROOT/'references/practice/quarantine.json').read_text())['items']}
        self.assertLessEqual({'Q-HB535-EFFECTIVE-DATE', 'Q-HB535-APPLICABILITY', 'Q-HB535-TRAFFICKING-EFFECTIVE-DATE',
                              'Q-HB535-TRAFFICKING-APPLICABILITY'}, ids)
        bad = []
        for path in [*(ROOT/'references').rglob('*.md'), *(ROOT/'assets/templates').glob('*.md')]:
            row_scope = path.name == '00-authority-ledger.md'
            bad += [f'{path.relative_to(ROOT)}:{hit}' for hit in unqualified_hb535_dates(path.read_text(), row_scope)]
        self.assertEqual(bad, [])
        matrix = (ROOT/'references/attack-matrix.md').read_text()
        self.assertNotIn('day-for-day credit from the date the violation', matrix)
        self.assertNotIn('Effective date — RESOLVED', (ROOT/'references/practice/12-probation-revocation.md').read_text())

    def test_hb535_date_check_controls(self):
        # Negative controls: the two patterns found in review of PR #133 at c98bd22 (a warning in another table
        # cell; a date with no topic word), and dates attributed to bill text that does not contain them.
        self.assertTrue(unqualified_hb535_dates(
            '| **Weight** | HB 535 date is **QUARANTINED** | **recheck.** For offenses on or after 5/5/2026, '
            "HB 535's garbled (b.1) wording supports a mixture-vs-content argument. |"))
        self.assertTrue(unqualified_hb535_dates(
            '- **Interpretive argument [U — unlitigated]**: post-May 5, 2026 text may require 4 g of fentanyl itself.'))
        self.assertTrue(unqualified_hb535_dates(
            '23. Credit (QUARANTINED; the bill as passed reads sentences imposed on/after July 1, 2026)'))
        self.assertTrue(unqualified_hb535_dates('- HB 535 § 3(a) of the bill as passed reads May 5, 2026 (QUARANTINED).'))
        # A ledger row is governed by its status cell; a guidance table is not.
        ledger_row = '| RV-8 | Whether HB 535 credit reaches sentences imposed on/after 7/1/2026 | U — QUARANTINED |'
        self.assertEqual(unqualified_hb535_dates(ledger_row, row_scope=True), [])
        self.assertTrue(unqualified_hb535_dates(ledger_row))
        # Positive controls: a qualified alternative analysis, a quoted § 3(b), and an unrelated decision date.
        self.assertEqual(unqualified_hb535_dates(
            '- HB 535 § 1 (QUARANTINED): § 3(a) makes the Act effective "upon its approval by the Governor"; the '
            'May 5, 2026 approval date comes from the signing record; analyze both the SB 79 and HB 535 versions.'), [])
        self.assertEqual(unqualified_hb535_dates(
            '| HB 535 § 2 (QUARANTINED; § 3(b) of the bill as passed: "Section 2 of this Act shall become effective on '
            'July 1, 2026.") | credit |'), [])
        self.assertEqual(unqualified_hb535_dates('| EV-49 | Peavy v. State, 324 Ga. 295 (2026) (S26A0455, May 5, 2026) |'), [])
