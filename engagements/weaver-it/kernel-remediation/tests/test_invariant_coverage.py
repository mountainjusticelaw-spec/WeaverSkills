"""Step 0 gate: all 22 original invariants have explicit replacement coverage."""
import importlib
import json
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = ROOT.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

STEPS = {'5A', '1', '2', '3', '4', '5B', '6'}


class Coverage(unittest.TestCase):
    def setUp(self):
        self.coverage = json.loads((ROOT / 'invariant-coverage.json').read_text())
        self.map = json.loads((REPO / self.coverage['source']).read_text())

    def test_keys_match_the_adjudication_map(self):
        original = [row['original_test'] for row in self.map]
        self.assertEqual(len(original), 22)
        self.assertEqual(sorted(self.coverage['tests']), sorted(original))

    def test_every_replacement_exists(self):
        for original, entry in self.coverage['tests'].items():
            self.assertTrue(entry['replacements'], original)
            for name in entry['replacements']:
                with self.subTest(original=original, replacement=name):
                    module, cls, method = name.split('.')
                    mod = importlib.import_module(module)
                    self.assertTrue(callable(getattr(getattr(mod, cls), method)))

    def test_deferred_parts_name_a_later_step(self):
        for original, entry in self.coverage['tests'].items():
            for part in entry['deferred']:
                with self.subTest(original=original):
                    self.assertIn(part['step'], STEPS)
                    self.assertTrue(part['part'].strip())


if __name__ == '__main__':
    unittest.main()
