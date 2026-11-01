import unittest

from textutil import slugify


class SlugifyTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_punctuation(self):
        self.assertEqual(slugify("Fish & Chips!"), "fish-chips")


if __name__ == "__main__":
    unittest.main()
