"""Tests for ga_case_history.py on invented opinions. Run: python3 -I test_ga_case_history.py"""
import gzip
import importlib.util
import json
import os
import sqlite3
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = importlib.util.spec_from_file_location("ga_case_history", os.path.join(HERE, "ga_case_history.py"))
cc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cc)

OPINIONS = [
    ("Later One v. State", "See Alder v. State, 900 Ga. App. 10, 12 (1) (900 SE2d 1) (2001), overruled on other grounds by Birch v. State, 901 Ga. 20 (2005)."),
    ("Later Two v. State", "To the extent Cedar v. Dogwood, 902 Ga. 30 (902 SE2d 3) (1999), holds otherwise, it is hereby overruled."),
    ("Later Three v. State", "Accordingly, we overrule Elm v. State, 903 Ga. App. 40 (903 SE2d 4) (2003), and its progeny."),
    ("Later Four v. State", "The trial court overruled the motion. The defendant appealed. See Fir v. State, 904 Ga. 50 (904 SE2d 5) (2004)."),
    ("Later Five v. State", "Grove v. State, 905 Ga. 60 (905 SE2d 6) (1990), overruled on other grounds by Fir v. State, 904 Ga. 50 (904 SE2d 5) (2004)."),
]


class CheckCases(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        data = os.path.join(self.tmp.name, "data")
        os.mkdir(data)
        with gzip.open(os.path.join(data, "a.jsonl.gz"), "wt", encoding="utf-8") as out:
            for title, text in OPINIONS:
                out.write(json.dumps({"title": title, "court": "ga-ga", "date": "2020-01-01", "text": text}) + "\n")
        path = os.path.join(self.tmp.name, "ga.db")
        self.assertEqual(cc.build(data, path), 5)
        self.db = sqlite3.connect(path)

    def tearDown(self):
        self.db.close()
        self.tmp.cleanup()

    def run_on(self, text):
        path = os.path.join(self.tmp.name, "skill.md")
        with open(path, "w", encoding="utf-8") as out:
            out.write(text)
        return cc.check(self.db, [path])

    def test_overruled_after_citation(self):
        self.assertEqual(self.run_on("Alder v. State, 900 Ga. App. 10 (2001)")["900 Ga. App. 10"]["flags"], ["TREATED"])

    def test_it_is_hereby_overruled(self):
        self.assertIn("TREATED", self.run_on("Cedar v. Dogwood, 902 Ga. 30 (1999)")["902 Ga. 30"]["flags"])

    def test_we_overrule(self):
        self.assertIn("TREATED", self.run_on("Elm v. State, 903 Ga. App. 40 (2003)")["903 Ga. App. 40"]["flags"])

    def test_overruling_case_and_overruled_motion_are_not_flagged(self):
        self.assertEqual(self.run_on("Fir v. State, 904 Ga. 50 (2004)")["904 Ga. 50"]["flags"], [])

    def test_wrong_name_and_year(self):
        self.assertEqual(self.run_on("Hazel v. State, 904 Ga. 50 (1998)")["904 Ga. 50"]["flags"], ["NAME", "YEAR"])

    def test_year_after_a_pin_cite_division_or_parallel_cite(self):
        for cite in ("904 Ga. 50 (904 SE2d 5) (1998)", "904 Ga. 50, 52 (1) (904 S.E.2d 5) (1998)", "904 Ga. 50, 904 S.E.2d 5 (1998)"):
            self.assertEqual(self.run_on(f"Fir v. State, {cite}")["904 Ga. 50"]["flags"], ["YEAR"], cite)
            self.assertEqual(self.run_on(f"Fir v. State, {cite.replace('1998', '2004')}")["904 Ga. 50"]["flags"], [], cite)

    def test_year_of_the_next_case_is_not_used(self):
        self.assertEqual(self.run_on("Fir v. State, 904 Ga. 50, and Elm v. State, 903 Ga. App. 40 (2003)")["904 Ga. 50"]["flags"], [])

    def test_unknown_page(self):
        self.assertEqual(self.run_on("Ivy v. State, 906 Ga. 70 (2004)")["906 Ga. 70"]["flags"], ["UNKNOWN"])


if __name__ == "__main__":
    unittest.main()
