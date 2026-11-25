"""Tests for scripts/authority_db.py. Run: python3 -m unittest discover -s tests -v"""
import datetime as dt
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import authority_db as a  # noqa: E402

RECS = a.load(os.path.join(ROOT, "data", "authorities.jsonl"))


class Seed(unittest.TestCase):
    def test_seed_valid(self):
        self.assertEqual(a.validate(RECS), [])

    def test_superseded_barnett_returns_statute(self):
        # Barnett window ends 2013-01-01; on 2014 date the statute governs
        r = a.lookup(RECS, "hearsay-waiver", dt.date(2014, 5, 1))
        self.assertEqual(r["status"], "OK")
        self.assertEqual(r["record"]["id"], "GA-STAT-24-8-802")

    def test_pre_2013_barnett_window(self):
        r = a.lookup(RECS, "hearsay-waiver", dt.date(2010, 5, 1))
        self.assertEqual(r["record"]["id"], "GA-CASE-BARNETT-1990")  # historical version, tag A

    def test_expert_version_by_trial_date(self):
        self.assertEqual(a.lookup(RECS, "expert-standard-criminal", dt.date(2021, 3, 1))["record"]["id"],
                         "GA-STAT-24-7-702-pre2022")
        self.assertEqual(a.lookup(RECS, "expert-standard-criminal", dt.date(2023, 3, 1))["record"]["id"],
                         "GA-STAT-24-7-702-2022")

    def test_per_act_clause_stops(self):
        self.assertEqual(a.lookup(RECS, "revocation-credit", dt.date(2026, 10, 1))["status"], "STOP")

    def test_unknown_key_stops(self):
        self.assertEqual(a.lookup(RECS, "no-such-key", dt.date(2026, 1, 1))["status"], "STOP")


class Rules(unittest.TestCase):
    base = dict(id="X", key="k", kind="statute", citation="c", jurisdiction="GA", proposition="p",
                tag="V", source_url="u", verified_on="2026-01-01", revalidate_by="2027-01-01",
                trust_tier="reviewed", modules=["m"], applies_by="offense_date", _line=1)

    def test_trusted_requires_quote_and_approval(self):
        r = dict(self.base, trust_tier="trusted")
        self.assertTrue(any("trusted requires" in e for e in a.validate([r])))

    def test_unverified_cannot_be_reviewed(self):
        r = dict(self.base, tag="U")
        self.assertTrue(any("tag U" in e for e in a.validate([r])))

    def test_case_needs_treatment(self):
        r = dict(self.base, kind="case", precedential="binding")
        self.assertTrue(any("treatment" in e for e in a.validate([r])))

    def test_stale(self):
        self.assertIn("GA-ACT-HB1075-2026", a.stale(RECS, dt.date(2027, 2, 1)))
        self.assertNotIn("GA-ACT-HB1075-2026", a.stale(RECS, dt.date(2026, 12, 1)))


if __name__ == "__main__":
    unittest.main()
