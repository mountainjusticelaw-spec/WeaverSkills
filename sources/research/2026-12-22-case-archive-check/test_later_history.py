"""Tests for later_history.py. Run: python3 -m unittest test_later_history (from this folder)."""
import unittest

import later_history as h

KEYS = {(237, "Ga. App.", 415): "x", (346, "Ga. App.", 152): "x", (304, "Ga.", 553): "x"}


def doc(text, date="2020-01-01"):
    return {"text": text, "date": date, "title": "A v. B"}


class LaterHistory(unittest.TestCase):
    def test_words_after_the_cite_describe_that_case(self):
        t = ("See Atlanta J’s Inc. v. Houston Food Inc., 237 Ga. App. 415 (514 SE2d 216) (1999) implicitly overruled "
             "on other grounds, as recognized in Smith v. Bell, 346 Ga. App. 152 (816 SE2d 698) (2018).")
        n, _, names, notes = h.scan(KEYS, [doc(t)])
        self.assertEqual(n[(237, "Ga. App.", 415)], 1)
        self.assertEqual(len(notes[(237, "Ga. App.", 415)]), 1)
        self.assertEqual(notes[(346, "Ga. App.", 152)], [], "the overruling case is not itself treated")
        self.assertIn("Atlanta J’s", names[(237, "Ga. App.", 415)].most_common(1)[0][0])

    def test_word_about_the_next_authority_is_not_reported(self):
        t = "State v. Almanza, 304 Ga. 553 (820 SE2d 1) (2018); Doe v. Roe, 1 Ga. 2 (1846), overruled by Poe v. Low, 3 Ga. 4."
        self.assertEqual(h.scan(KEYS, [doc(t)])[3][(304, "Ga.", 553)], [])

    def test_the_courts_own_words_are_reported(self):
        after = ("To the extent that State v. Almanza, 304 Ga. 553, 820 S.E.2d 1 (2018) can be read to say that silence "
                 "waives every argument, the case is hereby disapproved and should no longer be followed.")
        before = "Accordingly, we now overrule State v. Almanza, 304 Ga. 553 (820 SE2d 1) (2018). We affirm."
        for t in (after, before):
            self.assertEqual(len(h.scan(KEYS, [doc(t)])[3][(304, "Ga.", 553)]), 1, t)

    def test_own_words_in_another_sentence_are_not_reported(self):
        t = "We overrule Doe v. Roe, 1 Ga. 2 (1846). The test is in State v. Almanza, 304 Ga. 553 (820 SE2d 1) (2018)."
        self.assertEqual(h.scan(KEYS, [doc(t)])[3][(304, "Ga.", 553)], [])

    def test_first_date_limits_passages_not_counts(self):
        t = "State v. Almanza, 304 Ga. 553 (820 SE2d 1) (2018), overruled in part by Smith v. State, 309 Ga. 240."
        n, latest, _, notes = h.scan(KEYS, [doc(t, "2019-05-01")], "2020-01-01")
        self.assertEqual((n[(304, "Ga.", 553)], latest[(304, "Ga.", 553)][0]), (1, "2019-05-01"))
        self.assertEqual(notes[(304, "Ga.", 553)], [])

    def test_page_ranges_and_longer_numbers_do_not_match(self):
        self.assertEqual(h.scan(KEYS, [doc("304 Ga. 5531 and 1304 Ga. 553")])[0], {})


if __name__ == "__main__":
    unittest.main()
