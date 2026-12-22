"""Phase 2D controls (2026-10-30): module 23 § A.0 per-issue triage (AP-B01 remediation) and calculator reliability.
Run from the skill root:  python3 -m unittest discover -s tests -v
"""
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


class AppellateTriage(unittest.TestCase):
    def setUp(self):
        self.t = read("references/23-appeal-preservation-state-appeals.md")
        self.a0 = self.t.split("### A.0 Per-issue triage", 1)[1].split("### A.1", 1)[0]

    def test_triage_precedes_gates_and_is_routed(self):
        self.assertLess(self.t.index("### A.0 Per-issue triage"), self.t.index("### A.1 The five preservation gates"))
        self.assertIn("start with § A.0 per-issue triage", read("ARCHIVED_ROUTER.md"))

    def test_plain_error_limit_must_be_stated(self):
        for needle in ("**limited to**", "death-penalty", "§ 17-8-57", "§ 17-8-58(b)", "§ 24-1-103(d)",
                       "**State this limit in the answer**", "closing argument [V AP-04]"):
            self.assertIn(needle, self.a0)
        for cat in ("evidentiary ruling", "jury charge", "closing argument", "juror qualification", "jury list",
                    "mistrial", "sentencing"):
            self.assertIn(cat, self.a0)

    def test_ordinary_preservation_kept_distinct(self):
        self.assertIn("Ordinary preservation", self.a0)
        self.assertIn("If not preserved", self.a0)
        self.assertIn("If outside plain error", self.a0)
        self.assertIn("ineffective assistance", self.a0)

    def test_cited_v_rows_are_recorded_primary(self):
        rows = {r["proposition_id"]: r for r in l2r.parse(read("references/00-authority-ledger.md"))}
        cited = set(re.findall(r"\[V(?:/A)?[^\]]*?((?:AP|EV)-\d+)", self.a0)) | set(re.findall(r"\b(?:AP|EV)-\d+\b", self.a0))
        self.assertTrue(cited)
        for pid in cited:
            self.assertIn(pid, rows, pid)
        for m in re.finditer(r"\[V ((?:AP|EV)-\d+)", self.a0):
            pid = m.group(1)
            self.assertEqual(rows[pid]["source_status"], "PRIMARY_TEXT_READ", pid)

    def test_no_tag_upgrade_claimed(self):
        self.assertIn("No new legal proposition, and no tag upgraded", self.a0)
        self.assertIn("NOT_INSPECTED", self.a0)


class CalculatorReliability(unittest.TestCase):
    def test_provisional_arithmetic_never_presented_as_verified(self):
        off = g.Calendar.official()
        kw = {"habeas_felony": {"death_sentence": "no"}, "habeas_misdemeanor": {"traffic": "no"},
              "habeas_traffic": {"traffic": "yes"}}
        for rid in g.RULES:
            r = g.compute(rid, "2026-10-29", cal=off, holidays_verified=True, trigger_verified=True, **kw.get(rid, {}))
            if r.stopped:
                self.assertIsNone(r.legal_deadline, rid)
                continue
            self.assertEqual(r.deadline_tier, "PROVISIONAL", rid)
            self.assertNotEqual(r.source_verification, "PRIMARY_TEXT_INSPECTED", rid)
            self.assertEqual((r.attorney_approval, r.release_certification), ("NOT_APPROVED", "NOT_CERTIFIED"), rid)
            self.assertTrue(any("NOT attorney-approved" in w for w in r.warnings), rid)

    def test_long_term_end_warns_not_stops(self):
        r = g.compute("plea_withdrawal", "2026-10-01", cal=g.Calendar(None, None), plea_date="2026-09-10",
                      term_end="2027-12-01", term_end_verified=True, term_end_source="test order")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertTrue(any(w.startswith("CHECK ENTRY") for w in r.warnings))
        self.assertEqual(r.deadline_tier, "PROVISIONAL")


class ResearchCorrections(unittest.TestCase):
    """User-supplied research (2026-10-30) applied only as A-tagged corrections; nothing upgraded; quarantines retained."""
    UR = "[A — user-supplied research 2026-10-30; not independently inspected by this audit]"

    def test_grouping_rule_no_longer_called_2025(self):
        t = read("references/11-sentencing-collateral.md")
        self.assertNotIn("**Grouping rule (2025 text, effective July 1, 2025)**", t)
        self.assertIn("NOT a 2025 rule", t)
        row = {r["proposition_id"]: r for r in l2r.parse(read("references/00-authority-ledger.md"))}["S-1"]
        self.assertIn("~~(2025 text, eff. 7/1/2025)~~", row["legal_proposition"])
        self.assertEqual(row["source_status"], "NOT_VERIFIED")

    def test_merger_and_confrontation_notes_tagged_A(self):
        m11, m17 = read("references/11-sentencing-collateral.md"), read("references/17-forensics.md")
        self.assertIn("A guilty plea does not by itself waive a merger claim, but the record must establish the merger (Nazario) " + self.UR, m11)
        self.assertIn("habeas filing requirements and other jurisdictional limits still apply " + self.UR, m11)
        self.assertIn("does not invoke the court's void-sentence jurisdiction (von Thomas) " + self.UR, m11)
        self.assertIn("**Gines expressly identifies Watkins's description of Smith as overbroad**", m17)
        self.assertIn("Mardell v. State (Ga. Oct. 2026)", m17)
        self.assertIn("[U — docket and holding per user-supplied research", m17)

    def test_quarantines_retained_after_research(self):
        import json
        q = {i["id"]: i for i in json.loads(read("data/quarantine.json"))["items"]}
        for qid in ("Q-HB535-EFFECTIVE-DATE", "Q-HB535-APPLICABILITY", "Q-HB535-TRAFFICKING-EFFECTIVE-DATE",
                    "Q-HB535-TRAFFICKING-APPLICABILITY"):
            self.assertIn(qid, q)
        self.assertIn("corroborating only; enacted Act not examined; retained", q["Q-HB535-EFFECTIVE-DATE"]["issue"])
        self.assertEqual(len(q), 16)   # 15 active quarantines + resolved note Q-DS3-RESOLVED-BY-BRYANT

    def test_user_research_kept_separate_from_inspection(self):
        import json
        recs = json.loads(read("data/provenance.json"))["records"]
        with_user = [r for r in recs if r["user_supplied_research"]["status"] == "REPORTED_BY_USER_RESEARCH"]
        self.assertGreaterEqual(len(with_user), 10)
        for r in recs:
            # Phase 2E: direct inspections are recorded separately and never confirm the operative version.
            pt = r["primary_text_directly_inspected"]
            self.assertIn(pt["status"], ("NOT_INSPECTED", "INSPECTED"), r["id"])
            if pt["status"] == "INSPECTED":
                self.assertTrue(pt["document_version"] and pt["pinpoint"], r["id"])
                self.assertEqual(r["operative_version_confirmed"]["status"], "NOT_CONFIRMED", r["id"])
            if r in with_user:
                self.assertIn("NOT a direct inspection by this audit", r["user_supplied_research"]["basis"])

    def test_uscr_rows_linked_but_rule_not_upgraded(self):
        r = g.RULES["uscr_31_notices"]
        self.assertEqual(r.ledger, ("C-9", "C-11", "C-14", "C-15"))
        self.assertEqual(r.status, "ANNOTATION")
        rows = {x["proposition_id"]: x for x in l2r.parse(read("references/00-authority-ledger.md"))}
        self.assertIn("USCR 31.5", rows["C-14"]["legal_proposition"])
        self.assertIn("USCR 31.6", rows["C-15"]["legal_proposition"])

    def test_sb63_label_withdrawn(self):
        t = read("references/19-statements-identification-arrest-competency.md")
        self.assertNotIn("| PRIMARY-FULL (enrolled bill) |", t)
        self.assertIn("Act 507, effective July 1, 2024 [A — user-supplied research", t)

    def test_skill_rule_15_burden_distinction(self):
        s = read("ARCHIVED_ROUTER.md")
        self.assertIn("15. **Appellate / post-verdict answers: triage every issue**", s)
        self.assertIn("for **unpreserved** claims the defendant carries the plain-error burden", s)
        a0 = read("references/23-appeal-preservation-state-appeals.md").split("### A.0", 1)[1].split("### A.1", 1)[0]
        self.assertIn("Do **not** apply the State's beyond-a-reasonable-doubt burden to an unpreserved claim", a0)


if __name__ == "__main__":
    unittest.main()
