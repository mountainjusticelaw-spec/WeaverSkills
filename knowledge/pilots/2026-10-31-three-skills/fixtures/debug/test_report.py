import unittest

from report import summary


class SummaryTests(unittest.TestCase):
    def test_mean_ignores_missing_scores(self):
        self.assertEqual(summary([90, None, 70, 100]), {"mean": 86.67, "count": 3})

    def test_single_score(self):
        self.assertEqual(summary([75]), {"mean": 75.0, "count": 1})


if __name__ == "__main__":
    unittest.main()
