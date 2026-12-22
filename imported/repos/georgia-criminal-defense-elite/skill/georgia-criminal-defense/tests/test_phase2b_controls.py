"""Phase 2B controls (attorney-authorized, Oct 30, 2026): HB 535 trafficking quarantine (T1), Module 11 merger /
sentencing vehicles (T2), Module 17 confrontation (T3), § 17-7-93(d) STOPs (T4), Phase 2A safeguard reassessment (T5).
Run from the skill root:  python3 -m unittest discover -s tests -v
"""
import dataclasses
import datetime as dt
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import authority_db as adb  # noqa: E402
import ga_deadlines as g  # noqa: E402
import ledger_to_register as l2r  # noqa: E402
sys.path.insert(0, HERE)
from provenance_fixture import inspected  # noqa: E402  (test-only synthetic INSPECTED record)

RECS = adb.load(os.path.join(ROOT, "data", "authorities.jsonl"))
CAL = g.Calendar(None, None)
OFFICIAL = g.Calendar.official()
TRAFFICKING_Q = {"Q-HB535-TRAFFICKING-EFFECTIVE-DATE", "Q-HB535-TRAFFICKING-APPLICABILITY"}


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def lines(*dirs, extra=()):
    for d in dirs:
        for fn in sorted(os.listdir(os.path.join(ROOT, d))):
            if fn.endswith(".md"):
                rel = f"{d}/{fn}"
                for n, ln in enumerate(read(rel).splitlines(), 1):
                    yield rel, n, ln
    for rel in extra:
        for n, ln in enumerate(read(rel).splitlines(), 1):
            yield rel, n, ln


def ledger():
    return {r["proposition_id"]: r for r in l2r.parse(read("references/00-authority-ledger.md"))}


def quarantine():
    with open(os.path.join(ROOT, "data", "quarantine.json"), encoding="utf-8") as fh:
        return {i["id"]: i for i in json.load(fh)["items"]}


# =============================================================================================
# T1 — HB 535 trafficking effective date / applicability
# =============================================================================================
class HB535Trafficking(unittest.TestCase):
    def test_quarantine_entries_map_to_split_ledger_rows(self):
        q = quarantine()
        self.assertTrue(TRAFFICKING_Q <= set(q))
        self.assertEqual(q["Q-HB535-TRAFFICKING-EFFECTIVE-DATE"]["ledger"], ["O-11"])
        self.assertEqual(q["Q-HB535-TRAFFICKING-APPLICABILITY"]["ledger"], ["O-12"])
        self.assertIn("bill as passed", q["Q-HB535-TRAFFICKING-EFFECTIVE-DATE"]["issue"])
        self.assertIn("Lexis Protégé", q["Q-HB535-TRAFFICKING-EFFECTIVE-DATE"]["issue"])

    def test_underlying_statute_not_quarantined(self):
        q = quarantine()
        linked = {lid for i in q.values() for lid in i["ledger"]}
        self.assertNotIn("O-2", linked)                 # underlying § 16-13-31 law stays outside the quarantine
        self.assertFalse(any("SB 79" in i["authority"] for i in q.values()))   # unrelated amendment untouched
        rows = ledger()
        self.assertIn("split out to O-11 / O-12", rows["O-2"]["legal_proposition"])
        for pid in ("O-11", "O-12"):
            self.assertEqual(rows[pid]["verification_status"], "unverified", pid)
            self.assertIn("QUARANTINED", rows[pid]["tag"], pid)

    def test_runtime_lookup_stops(self):
        for d in (dt.date(2026, 5, 4), dt.date(2026, 5, 5), dt.date(2026, 6, 1), dt.date(2027, 1, 1)):
            r = adb.lookup(RECS, "trafficking-hb535-amendment", d)
            self.assertEqual(r["status"], "STOP", d)
            self.assertEqual(set(r["quarantine"]), TRAFFICKING_Q)
        self.assertEqual(adb.select(RECS, "trafficking-hb535-amendment", offense_date=dt.date(2026, 6, 1))["status"], "STOP")
        self.assertEqual(adb.validate(RECS, set(quarantine())), [])

    def test_no_may_5_statement_presented_as_settled(self):
        date_pat = re.compile(r"May 5, 2026|5/5/2026|post-May 5")
        topic = re.compile(r"HB 535|trafficking|fentanyl|16-13-31|\(b\.1\)")
        bad = [f"{rel}:{n}" for rel, n, ln in lines("references", "templates", "agents", "spec", extra=("ARCHIVED_ROUTER.md",))
               if date_pat.search(ln) and topic.search(ln) and "QUARANTIN" not in ln.upper()]
        self.assertEqual(bad, [])

    def test_amendment_content_kept_distinct_from_date(self):
        t = read("references/16-offense-library.md")
        self.assertNotIn("eff. May 5, 2026 for offenses on/after May 5, 2026 (§ 3(a))** —", t)
        self.assertIn("[V — text of the **bill as passed** (§ 1); enacted text not compared]", t)
        self.assertIn("analyze both the SB 79 text and the HB 535 text", t)

    def test_revocation_and_trafficking_quarantines_independent(self):
        q = quarantine()
        self.assertEqual(q["Q-HB535-EFFECTIVE-DATE"]["ledger"], ["PR-6", "RV-7"])
        rec = {r["key"]: r for r in RECS}
        self.assertEqual(set(rec["revocation-credit"]["quarantine"]), {"Q-HB535-EFFECTIVE-DATE", "Q-HB535-APPLICABILITY"})
        self.assertEqual(set(rec["trafficking-hb535-amendment"]["quarantine"]), TRAFFICKING_Q)


# =============================================================================================
# T2 — Module 11 sentencing and merger
# =============================================================================================
class Module11Vehicles(unittest.TestCase):
    def setUp(self):
        self.t = read("references/11-sentencing-collateral.md")

    def test_vehicle_table_separates_categories(self):
        for row in ("| Sentence exceeds statutory authorization", "| Merger error |",
                    "| Sentence lawful but the court wants to correct", "| Other sentencing error"):
            self.assertIn(row, self.t)
        self.assertIn("The merged **conviction**", self.t)
        self.assertIn("Do not cite either for a categorical rule", self.t)   # gap disclosed, not resolved

    def test_tags_not_upgraded(self):
        self.assertIn("[A — reviewer read; D14 M-1", self.t)
        self.assertIn("A — Crickmar and Nazario characterizations via secondary summary (ledger AP-17)", self.t)
        self.assertNotIn("Nazario v. State, 293 Ga. 480 (2013)) [V", self.t)

    def test_modification_window_matches_ledger_rv17(self):
        self.assertNotIn("(§ 17-10-1(f)) [K — confirm]", self.t)
        self.assertIn("whichever is later; the defendant must **file** within that period", self.t)
        self.assertIn("ledger RV-17", self.t)
        rows = ledger()
        self.assertIn("(later of)", rows["RV-17"]["legal_proposition"])

    def test_grouping_rule_date_flagged(self):
        # Phase 2D: the "2025 rule" framing was corrected (user-supplied research + Phase 2C leads); tag stays A
        self.assertIn("Grouping rule — § 17-10-7(d) (long-standing; NOT a 2025 rule)** [A — Lexis memo + user-supplied research", self.t)

    def test_merger_consistent_across_04_11_14(self):
        for rel in ("references/04-charging-instrument.md", "references/11-sentencing-collateral.md",
                    "references/14-post-conviction.md"):
            t = read(rel)
            self.assertRegex(t, r"(?i)merger errors (are|is) not void", rel)
            self.assertIn("Nazario v. State, 293 Ga. 480 (2013)", t, rel)
        bad = [f"{rel}:{n}" for rel, n, ln in lines("references", "templates", "agents", extra=("ARCHIVED_ROUTER.md",))
               if re.search(r"(?i)merg[^|]{0,80}(any time|at any time)", ln) and "not" not in ln.lower()]
        self.assertEqual(bad, [])


# =============================================================================================
# T3 — Module 17 confrontation (adversarial)
# =============================================================================================
class Module17Confrontation(unittest.TestCase):
    def setUp(self):
        self.t = read("references/17-forensics.md")

    def test_two_elements_stated_and_sourced(self):
        self.assertIn("**testimonial**", self.t)
        self.assertIn("**offered for its truth**", self.t)
        self.assertIn("Gines v. State, 324 Ga. 46, 70–72 (2026)", self.t)
        self.assertIn("Smith did **not** decide the testimonial element", self.t)

    def test_old_categorical_row_removed(self):
        self.assertNotIn("Surrogate analyst relaying absent analyst's report for truth violates Confrontation Clause; plain error found", self.t)
        self.assertNotIn("Ga. Reports cite unverified", self.t)
        self.assertIn("Watkins v. State, 320 Ga. 862 (2025)", self.t)

    def test_smith_not_tagged_primary_this_cycle(self):
        row = next(ln for ln in self.t.splitlines() if ln.startswith('| **Element 2 — "for its truth" (Smith).**'))
        self.assertIn("A (as quoted by SCOGA — ledger EV-46", row)
        self.assertIn("not re-read in primary text this cycle", row)

    def test_evidence_law_kept_separate(self):
        row = next(ln for ln in self.t.splitlines() if "Evidence law is a separate test" in ln)
        for needle in ("§ 24-8-802", "§ 24-7-703", "§ 24-7-705", "do not merge with confrontation"):
            self.assertIn(needle, row)
        self.assertIn("each", next(ln for ln in self.t.splitlines() if ln.startswith("| **Preservation:**")))

    def test_independent_opinion_limit_present(self):
        self.assertIn("Johns v. State, 322 Ga. 321 (2025)", self.t)
        self.assertIn("personally analyze the data", self.t)

    def test_no_reference_claims_categorical_violation(self):
        bad = []
        for rel, n, ln in lines("references", "templates", "agents"):
            if re.search(r"(?i)(surrogate|substitute)[^|]{0,120}violat", ln) and not re.search(r"(?i)testimonial", ln):
                bad.append(f"{rel}:{n}")
        self.assertEqual(bad, [])

    def test_ledger_c6_narrowed_with_history(self):
        row = ledger()["C-6"]["legal_proposition"]
        self.assertIn("~~Smith v. Arizona applied", row)
        self.assertIn("EV-40", row)


# =============================================================================================
# T4 — § 17-7-93(d) plea withdrawal STOPs and later-of rule
# =============================================================================================
class PleaWithdrawal93d(unittest.TestCase):
    def test_judgment_entry_unknown_stops(self):
        r = g.compute("plea_withdrawal", None, cal=CAL, plea_date="2026-09-10", county="Pickens")
        self.assertTrue(r.stopped)
        self.assertIn("Missing trigger date", r.stop_reason)

    def test_plea_entry_unknown_stops(self):
        for kw in ({"county": "Pickens"}, {"term_end": dt.date(2027, 3, 5), "term_end_verified": True}):
            r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, **kw)
            self.assertTrue(r.stopped, kw)
            self.assertIn("Plea entry date unknown", r.stop_reason)

    def test_unverified_court_terms_stop(self):
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", county="Fulton")
        self.assertTrue(r.stopped)
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", term_end=dt.date(2026, 12, 31))
        self.assertTrue(r.stopped)
        self.assertIn("not attested", r.stop_reason)
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", term_end=dt.date(2026, 12, 31),
                      term_end_verified=True, term_end_source="test: stipulated plea-term end")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertTrue(r.inputs_attested_by_caller.get("plea_term_end"))
        self.assertEqual(r.deadline_tier, "PROVISIONAL")

    def test_transitional_applicability_stops(self):
        r = g.compute("plea_withdrawal", "2025-06-02", cal=CAL, plea_date="2025-05-01", county="Pickens")
        self.assertTrue(r.stopped)
        self.assertIn("Transitional applicability unresolved", r.stop_reason)
        self.assertTrue(g.compute("plea_withdrawal", "2025-05-13", cal=CAL, plea_date="2025-05-01",
                                  county="Pickens").stopped)    # pre-Act judgment (version STOP)

    def test_controlling_procedural_event_stops(self):
        r = g.compute("plea_withdrawal", "2026-10-01", cal=CAL, plea_date="2026-09-10", county="Pickens",
                      amended_judgment=True)
        self.assertTrue(r.stopped)
        self.assertIn("Amended/corrected judgment", r.stop_reason)

    def test_later_of_rule_both_directions(self):
        a = g.compute("plea_withdrawal", "2026-09-15", cal=CAL, plea_date="2026-09-15", county="Pickens")
        self.assertEqual(a.legal_deadline, "2027-03-05")    # term end later
        b = g.compute("plea_withdrawal", "2026-09-01", cal=CAL, plea_date="2026-09-01", county="Pickens")
        self.assertEqual(b.legal_deadline, "2026-10-01")    # 30 days later
        self.assertTrue(all(r.deadline_tier == "PROVISIONAL" for r in (a, b)))

    def test_tolling_kept_separate(self):
        r = g.compute("plea_withdrawal", "2026-09-01", cal=CAL, plea_date="2026-09-01", county="Pickens")
        self.assertTrue(any("reaches ONLY the statute of limitations and statutory speedy-trial" in w for w in r.warnings))

    def test_cli_requires_plea_date(self):
        import subprocess
        p = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "ga_deadlines.py"), "--rule", "plea_withdrawal",
                            "--trigger", "2026-10-01", "--term-end", "2027-03-05", "--term-end-verified"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(p.returncode, 2)

    def test_source_label_corrected(self):
        rows = ledger()
        for pid in ("P-1", "H176-1"):
            self.assertNotIn("V (enrolled text)", rows[pid]["tag"], pid)
            self.assertIn("bill-as-passed", rows[pid]["tag"], pid)
        self.assertIn("later** of 30 days after entry of judgment", read("references/18-court-intelligence.md"))


# =============================================================================================
# T5 — Phase 2A safeguards reassessed
# =============================================================================================
JUVENILE = re.compile(r"(?i)§ ?15-11-|SB 440|13-juvenile|delinquen|designated felon|\bDJJ\b|\bjuvenile")
MARKER = re.compile(r"(?i)rule 14|module 13 DISABLED|disablement|OPERATIONALLY DISABLED")
# Lines that mention juveniles but are not juvenile-proceeding advice (reason recorded for the attorney).
ALLOWED = {
    ("references/18-court-intelligence.md", '"juvenile": {}'): "county-profile JSON schema field (no advice)",
    ("references/02-research-protocol.md", "Juvenile Court Rules"): "source hierarchy — the research path rule 14 requires",
    ("references/02-research-protocol.md", "juvenile, record restr"): "annual legislative-review checklist (research path)",
    ("references/24-evidence-mastery.md", "§ 609"): "adult-trial impeachment rule (§ 24-6-609)",
    ("templates/evd-impeachment-protocol.md", "Juvenile adjudication"): "adult-trial witness impeachment rule",
}


class JuvenileBypass(unittest.TestCase):
    def test_every_juvenile_line_outside_module_13_is_marked(self):
        bad = []
        for rel, n, ln in lines("references", "templates", "agents", "spec", extra=("ARCHIVED_ROUTER.md",)):
            if rel in ("references/13-juvenile.md", "references/00-authority-ledger.md"):
                continue
            if JUVENILE.search(ln) and not MARKER.search(ln):
                if not any(rel == f and s in ln for (f, s) in ALLOWED):
                    bad.append(f"{rel}:{n}: {ln[:90]}")
        self.assertEqual(bad, [])

    def test_spec_routes_cannot_reenable_module_13(self):
        d13 = read("spec/D13-skill-specification.md")
        self.assertIn("13-juvenile.md                                                       BUILT (K/U-heavy) — OPERATIONALLY DISABLED", d13)
        self.assertIn("13 (disabled)", read("spec/D02-competency-taxonomy.md"))

    def test_no_benchmark_or_agent_expects_module_13(self):
        for rel in ("evals/benchmarks.jsonl",):
            self.assertNotIn("13-juvenile", read(rel))
        for fn in os.listdir(os.path.join(ROOT, "agents")):
            self.assertNotIn("13-juvenile", read(f"agents/{fn}"), fn)


class PrimarySourceGate(unittest.TestCase):
    def test_every_primary_rule_backed_by_primary_ledger_rows(self):
        rows = ledger()
        for rid, r in g.RULES.items():
            if r.status == "PRIMARY_TEXT_READ":
                ok, problems = g.primary_source_support(r)
                # Phase 2C: the only remaining gaps must be direct inspection / operative version (provenance)
                self.assertTrue(all("not directly inspected" in p or "operative version" in p for p in problems),
                                f"{rid}: {problems}")
                for lid in r.ledger:
                    self.assertEqual(rows[lid]["source_status"], "PRIMARY_TEXT_READ", f"{rid}/{lid}")

    def _variant(self, **kw):
        base = g.RULES["misd_report_letter"]
        v = dataclasses.replace(base, rid="__gate", **kw)
        g.RULES["__gate"] = v
        try:
            return g.compute("__gate", "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
        finally:
            g.RULES.pop("__gate", None)

    def test_flags_alone_never_reach_top_tier(self):
        self.assertEqual(self._variant().deadline_tier, "PROVISIONAL")     # Phase 2C: real provenance NOT_INSPECTED
        with inspected(g, "PR-2", "C-11", "PR-6", "ZZ-99"):
            self.assertEqual(self._variant().deadline_tier, "PRIMARY_SOURCE_CHECKED")   # control: complete fixture
            cases = (({"ledger": ()}, "no ledger row"), ({"ledger": ("C-11",)}, "C-11"),
                     ({"ledger": ("PR-6",)}, "QUARANTINED"), ({"ledger": ("ZZ-99",)}, "not found"),
                     ({"status": "ANNOTATION"}, "ANNOTATION"))
            results = [(kw, why, self._variant(**kw)) for kw, why in cases]
        for kw, why, r in results:
            self.assertEqual(r.deadline_tier, "PROVISIONAL", kw)
            self.assertNotEqual(r.source_verification, "PRIMARY_TEXT_INSPECTED", kw)
            self.assertTrue(any(why in w for w in r.warnings), (kw, r.warnings))
            self.assertEqual((r.attorney_approval, r.release_certification), ("NOT_APPROVED", "NOT_CERTIFIED"))

    def test_uscr_rule_downgraded(self):
        r = g.RULES["uscr_31_notices"]
        self.assertEqual(r.status, "ANNOTATION")
        self.assertFalse(g.primary_source_support(r)[0])


if __name__ == "__main__":
    unittest.main()
