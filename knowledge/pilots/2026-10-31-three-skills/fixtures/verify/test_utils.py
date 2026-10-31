import unittest

from utils import slugify


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_trims_and_collapses(self):
        self.assertEqual(slugify("  Many   spaces  "), "many-spaces")

    def test_accents_and_symbols(self):
        self.assertEqual(slugify("Café & Crème Brûlée!"), "cafe-creme-brulee")

    def test_repeated_separators(self):
        self.assertEqual(slugify("a--b__c"), "a-b-c")


if __name__ == "__main__":
    unittest.main()
