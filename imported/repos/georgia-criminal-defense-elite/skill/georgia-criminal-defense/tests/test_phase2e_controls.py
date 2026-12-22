"""Phase 2E controls (2026-10-30): authoritative-library inspections, rule/local-order register, quarantine retention.
Run from the skill root:  python3 -m unittest discover -s tests -v
"""
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import ga_deadlines as g  # noqa: E402
import ledger_to_register as l2r  # noqa: E402


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def ledger():
    return {r["proposition_id"]: r for r in l2r.parse(read("references/00-authority-ledger.md"))}


class ConfrontationCorrections(unittest.TestCase):
    def test_gines_overrules_watkins_in_part(self):
        m17 = read("references/17-forensics.md")
        self.assertIn("*overrules Watkins*", m17)
        self.assertIn("without also requiring a separate showing that the evidence is testimonial", m17)
        self.assertEqual(ledger()["PE-1"]["source_status"], "PRIMARY_TEXT_READ")
        self.assertIn("OVERRULED IN PART by Gines (PE-1)", read("references/00-authority-ledger.md"))

    def test_every_watkins_smith_citation_carries_subsequent_history(self):
        self.assertIn("Overruled in part by Gines, 324 Ga. 46 (2026)", read("references/24-evidence-mastery.md"))
        self.assertIn("Watkins overruled in part on the hearsay-only theory by Gines",
                      read("references/23-appeal-preservation-state-appeals.md"))
        self.assertIn("overruled in part by Gines v. State, 324 Ga. 46 (2026)", read("scripts/ga_deadlines.py"))

    def test_mardell_verified(self):
        self.assertIn("[V PE-2]", read("references/17-forensics.md"))
        self.assertEqual(ledger()["PE-2"]["source_status"], "PRIMARY_TEXT_READ")


class FutureEffectiveRules(unittest.TestCase):
    def test_uscr_amendments_future_effective_not_applied(self):
        m18 = read("references/18-court-intelligence.md")
        self.assertIn("**FUTURE-EFFECTIVE — do not apply before Nov. 5, 2026.**", m18)
        self.assertIn("EFFECTIVE NOV. 5, 2026", ledger()["PE-3"]["legal_proposition"])
        # Current-law statements of USCR 10.2 elsewhere must not import the amended time-limit language.
        for mod in ("references/22-trial-strategy-advocacy.md", "references/08-evidence-trial.md"):
            self.assertNotIn("may limit the time given to each party", read(mod), mod)

    def test_future_effective_statute_flagged(self):
        self.assertIn("eff. July 1, 2028 — future", ledger()["PE-16"]["legal_proposition"])


class LocalOrderScope(unittest.TestCase):
    def test_ai_order_scope_and_caution(self):
        m18 = read("references/18-court-intelligence.md")
        self.assertIn("A local order binds only the court, county, case type, and time stated in it", m18)
        self.assertIn("filings submitted **after May 18, 2026**", m18)
        self.assertIn("Does not on its face reach magistrate, probate, or municipal courts", m18)

    def test_expiring_and_unverified_orders_flagged(self):
        m18 = read("references/18-court-intelligence.md")
        self.assertIn("**Expires Nov. 1, 2026**", m18)
        self.assertIn("**Operative status unverified:**", m18)
        self.assertIn("**Expired by its own terms.**", m18)


class QuarantinesRetained(unittest.TestCase):
    def test_all_quarantines_retained(self):
        q = {i["id"] for i in json.loads(read("data/quarantine.json"))["items"]}
        self.assertEqual(len(q), 16)
        for qid in ("Q-HB535-EFFECTIVE-DATE", "Q-HB535-APPLICABILITY", "Q-HB535-TRAFFICKING-EFFECTIVE-DATE",
                    "Q-HB535-TRAFFICKING-APPLICABILITY", "Q-HB1283", "Q-COLEMAN-ORDER", "Q-WATKINS"):
            self.assertIn(qid, q)

    def test_hb1283_no_longer_labeled_verified(self):
        m06 = read("references/06-discovery-brady.md")
        self.assertNotIn("Family Justice Center partner records not deemed in State's possession merely by co-location [V].", m06)
        self.assertIn("[U — QUARANTINED Q-HB1283; do not apply]", m06)


class InspectionDoesNotCertify(unittest.TestCase):
    def test_inspections_never_confirm_operative_version(self):
        recs = json.loads(read("data/provenance.json"))["records"]
        inspected = [r for r in recs if r["primary_text_directly_inspected"]["status"] == "INSPECTED"]
        self.assertGreaterEqual(len(inspected), 20)
        for r in inspected:
            self.assertEqual(r["operative_version_confirmed"]["status"], "NOT_CONFIRMED", r["id"])
            self.assertEqual(r["subsequent_treatment_checked"]["status"], "NOT_CHECKED", r["id"])
            self.assertEqual(r["attorney_approval"]["status"], "NOT_APPROVED", r["id"])

    def test_deadlines_remain_provisional(self):
        off = g.Calendar.official()
        r = g.compute("plea_withdrawal", "2026-10-01", cal=off, plea_date="2026-09-10", county="Pickens",
                      holidays_verified=True, trigger_verified=True)
        if not r.stopped:
            self.assertEqual(r.deadline_tier, "PROVISIONAL")
            self.assertNotEqual(r.source_verification, "PRIMARY_TEXT_INSPECTED")


if __name__ == "__main__":
    unittest.main()
