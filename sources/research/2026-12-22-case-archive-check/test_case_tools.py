"""Offline tests. Run: python3 -m unittest discover -s sources/research/2026-12-22-case-archive-check"""
import unittest

from check_cases import extract, match, negative_near
from struck_text import strike


def line(text, x=0.0, width=5.0):
    return [{"text": ch, "x0": x + i * width, "x1": x + (i + 1) * width, "top": 100.0, "bottom": 110.0}
            for i, ch in enumerate(text)]


class Cites(unittest.TestCase):
    def test_reporters(self):
        got = list(extract("A v. B, 264 Ga. 817, 450 S.E.2d 814 (1994); C v. D, 214 Ga. App. 740 (1994)"))
        self.assertEqual(got, [(264, "Ga.", 817), (450, "S.E.2d", 814), (214, "Ga.App.", 740)])

    def test_code_section_is_not_a_cite(self):
        self.assertEqual(len(extract("O.C.G.A. § 9-11-12 and Ga. L. 2025, p. 19")), 0)

    def test_first_page_only(self):
        cases = [{"first_page": "817"}, {"first_page": "820"}]
        self.assertEqual(match(cases, 817), [{"first_page": "817"}])
        self.assertEqual(match(cases, 818), [])

    def test_negative_word_near_cite(self):
        text = "Smith v. Jones, 100 Ga. 5 (1990), overruled by Doe v. Roe. " + "x " * 200 + "See 100 Ga. 5."
        self.assertEqual(len(negative_near(text, 100, "Ga.", 5)), 1)

    def test_other_page_is_ignored(self):
        self.assertEqual(negative_near("overruled, 100 Ga. 55", 100, "Ga.", 5), [])


class Struck(unittest.TestCase):
    def test_deleted_word_is_marked(self):
        self.assertEqual(strike(line("180 60"), [(0, 15, 105)]), "[-180-] 60")

    def test_underline_is_not_a_deletion(self):
        self.assertIsNone(strike(line("60"), [(0, 10, 109.5)]))

    def test_plain_line(self):
        self.assertIsNone(strike(line("60 days"), []))


if __name__ == "__main__":
    unittest.main()
