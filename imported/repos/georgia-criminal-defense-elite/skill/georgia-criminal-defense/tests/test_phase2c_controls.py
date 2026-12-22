"""Phase 2C controls (2026-10-30): authority provenance gate, deadline-engine adversarial matrix, source labels.
Run from the skill root:  python3 -m unittest discover -s tests -v
"""
import dataclasses
import datetime as dt
import json
import os
import re
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, HERE)
import appeal_routes as ar  # noqa: E402
import ga_deadlines as g  # noqa: E402
import ledger_to_register as l2r  # noqa: E402
from provenance_fixture import inspected, synthetic_inspected  # noqa: E402

OFFICIAL = g.Calendar.official()
CAL = g.Calendar(None, None)
DETS = g.DETERMINATIONS
ALLOWED = {
    "source_located": {"LOCATED", "NOT_LOCATED"},
    "text_previously_reported_read": {"REPORTED", "NOT_REPORTED_AS_PRIMARY"},
    "primary_text_directly_inspected": {"INSPECTED", "NOT_INSPECTED"},
    "operative_version_confirmed": {"CONFIRMED", "NOT_CONFIRMED"},
    "applicability_verified": {"VERIFIED", "NOT_VERIFIED", "QUARANTINED"},
    "subsequent_treatment_checked": {"CITATOR_CHECKED", "NOT_CHECKED"},
    "attorney_approval": {"APPROVED", "NOT_APPROVED"},
}


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def prov():
    return json.loads(read("data/provenance.json"))["records"]


def ledger():
    return {r["proposition_id"]: r for r in l2r.parse(read("references/00-authority-ledger.md"))}


# =============================================================================================
# Provenance register — each determination separate and internally consistent
# =============================================================================================
class ProvenanceRegister(unittest.TestCase):
    def test_every_record_has_seven_separate_determinations(self):
        ids = set()
        for rec in prov():
            self.assertNotIn(rec["id"], ids)
            ids.add(rec["id"])
            for k in DETS:
                self.assertIn(rec[k]["status"], ALLOWED[k], f"{rec['id']}/{k}")

    def test_inspection_claims_require_evidence(self):
        for rec in prov():
            insp = rec["primary_text_directly_inspected"]
            if insp["status"] == "INSPECTED":
                for f in ("date", "inspector", "document_version", "pinpoint", "text_inspected"):
                    self.assertTrue(insp.get(f), f"{rec['id']} INSPECTED without {f}")
            if rec["operative_version_confirmed"]["status"] == "CONFIRMED":
                self.assertEqual(insp["status"], "INSPECTED", rec["id"])
            if rec["subsequent_treatment_checked"]["status"] == "CITATOR_CHECKED":
                self.assertTrue(rec["subsequent_treatment_checked"].get("citator_report"), rec["id"])
            if rec["source_located"]["status"] == "LOCATED":
                self.assertTrue(rec["source_located"]["locations"], rec["id"])

    def test_phase2c_state_is_honest(self):
        # No primary document could be opened in Phase 2C; no citator; no attorney approval.
        for rec in prov():
            # Phase 2E added direct inspections (library documents, excerpts); none confirms the operative version.
            if rec["primary_text_directly_inspected"]["status"] == "INSPECTED":
                self.assertIn("Phase 2E direct inspection", rec["primary_text_directly_inspected"]["note"], rec["id"])
                self.assertEqual(rec["operative_version_confirmed"]["status"], "NOT_CONFIRMED", rec["id"])
            else:
                self.assertEqual(rec["primary_text_directly_inspected"]["status"], "NOT_INSPECTED", rec["id"])
            self.assertEqual(rec["subsequent_treatment_checked"]["status"], "NOT_CHECKED", rec["id"])
            self.assertEqual(rec["attorney_approval"]["status"], "NOT_APPROVED", rec["id"])
            for loc in rec["source_located"]["locations"]:
                if "web search" in loc["how"]:
                    self.assertIn("NOT opened", loc["how"], rec["id"])

    def test_quarantine_ids_consistent(self):
        q = {lid: i["id"] for i in json.loads(read("data/quarantine.json"))["items"] for lid in i["ledger"]}
        for rec in prov():
            expect = sorted({q[l] for l in rec["ledger_ids"] if l in q})
            self.assertEqual(rec["quarantine_ids"], expect, rec["id"])
            if expect:
                self.assertEqual(rec["applicability_verified"]["status"], "QUARANTINED", rec["id"])

    def test_every_engine_ledger_link_has_one_provenance_record(self):
        by = {}
        for rec in prov():
            for lid in rec["ledger_ids"]:
                by.setdefault(lid, []).append(rec["id"])
        for rid, r in g.RULES.items():
            for lid in r.ledger:
                self.assertEqual(len(by.get(lid, [])), 1, f"{rid}/{lid}: {by.get(lid)}")

    def test_reported_read_mirrors_ledger_not_upgraded(self):
        rows = ledger()
        for rec in prov():
            for x in rec["text_previously_reported_read"].get("ledger_rows", []):
                self.assertEqual(x["tag_as_recorded"], rows[x["ledger"]]["tag"], rec["id"])


# =============================================================================================
# Provenance gate in the deadline engine
# =============================================================================================
class ProvenanceGate(unittest.TestCase):
    def _run(self, rid="misd_report_letter", **kw):
        return g.compute(rid, "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True, **kw)

    def test_no_rule_reaches_top_tier_on_real_provenance(self):
        kws = {"habeas_felony": {"death_sentence": "no"}, "habeas_misdemeanor": {"traffic": "no"}}
        for rid, r in g.RULES.items():
            if r.status == "PRIMARY_TEXT_READ":
                res = self._run(rid, **kws.get(rid, {}))
                self.assertEqual(res.deadline_tier, "PROVISIONAL", rid)
                self.assertIn(res.source_verification, ("TEXT_REPORTED_READ_NOT_INSPECTED",
                                                        "TEXT_INSPECTED_OPERATIVE_VERSION_UNCONFIRMED"), rid)
                dets = res.source_basis["determinations"]
                for lid in r.ledger:
                    # Phase 2E: some rows are now INSPECTED (bill as passed / slip / excerpt), but none has a
                    # CONFIRMED operative version, so no rule may reach the top tier.
                    self.assertIn(dets[lid]["primary_text_directly_inspected"], ("NOT_INSPECTED", "INSPECTED"), rid)
                    self.assertNotEqual(dets[lid].get("operative_version_confirmed"), "CONFIRMED", rid)
                    self.assertEqual(dets[lid]["attorney_approval"], "NOT_APPROVED", rid)

    def test_missing_pinpoint_or_version_blocks(self):
        rec = synthetic_inspected("PR-2")
        rec["primary_text_directly_inspected"] = dict(rec["primary_text_directly_inspected"], pinpoint=None)
        with inspected(g, "PR-2", primary_text_directly_inspected=rec["primary_text_directly_inspected"]):
            r = self._run()
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertTrue(any("lacks a pinpoint" in w for w in r.warnings))
        with inspected(g, "PR-2", operative_version_confirmed={"status": "NOT_CONFIRMED"}):
            r = self._run()
        self.assertTrue(any("operative version for PR-2 not confirmed" in w for w in r.warnings))

    def test_conflicting_provenance_records_block(self):
        saved = g._PROVENANCE_CACHE
        g._PROVENANCE_CACHE = {"PR-2": [synthetic_inspected("PR-2"), dict(synthetic_inspected("PR-2"), id="DUP")]}
        try:
            r = self._run()
        finally:
            g._PROVENANCE_CACHE = saved
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertTrue(any("conflicting provenance records" in w for w in r.warnings))

    def test_conflicting_ledger_entries_block(self):
        v = dataclasses.replace(g.RULES["misd_report_letter"], rid="__conf", ledger=("PR-2", "C-11"))
        g.RULES["__conf"] = v
        try:
            with inspected(g, "PR-2", "C-11"):
                r = g.compute("__conf", "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
        finally:
            g.RULES.pop("__conf", None)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertTrue(any("C-11" in w for w in r.warnings))

    def test_missing_provenance_file_fails_closed(self):
        saved_path, saved = g.PROVENANCE_PATH, g._PROVENANCE_CACHE
        g.PROVENANCE_PATH, g._PROVENANCE_CACHE = os.path.join(ROOT, "data", "__missing__.json"), None
        try:
            r = self._run()
        finally:
            g.PROVENANCE_PATH, g._PROVENANCE_CACHE = saved_path, saved
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertTrue(any("no provenance record" in w for w in r.warnings))

    def test_attorney_gate_independent_of_provenance(self):
        with inspected(g, "PR-2"):
            r = self._run()
            self.assertEqual(r.deadline_tier, "PRIMARY_SOURCE_CHECKED")
            self.assertEqual((r.attorney_approval, r.release_certification), ("NOT_APPROVED", "NOT_CERTIFIED"))
            self.assertTrue(self._run(attorney_approved=True).stopped)


# =============================================================================================
# Deadline-engine adversarial matrix (Phase 2C § 5)
# =============================================================================================
class DeadlineAdversarial(unittest.TestCase):
    def pw(self, trig="2026-10-01", **kw):
        return g.compute("plea_withdrawal", trig, cal=CAL, **kw)

    def test_unknown_plea_or_judgment_date(self):
        self.assertIn("Plea entry date unknown", self.pw(county="Pickens").stop_reason)
        self.assertIn("Missing trigger date", self.pw(trig=None, plea_date="2026-09-10", county="Pickens").stop_reason)

    def test_effective_date_boundary(self):
        self.assertIn("Transitional applicability", self.pw("2025-05-14", plea_date="2025-05-13", county="Pickens").stop_reason)
        self.assertFalse(self.pw("2025-05-14", plea_date="2025-05-14", county="Pickens").stopped)   # both on the date
        self.assertTrue(self.pw("2025-05-13", plea_date="2025-05-13", county="Pickens").stopped)    # pre-Act judgment

    def test_unsupported_county(self):
        for county in ("Fulton", "Nowhere", ""):
            r = self.pw(plea_date="2026-09-10", county=county or None)
            self.assertTrue(r.stopped, county)

    def test_incorrect_term_end_entries(self):
        att = dict(term_end_verified=True, term_end_source="test order")
        self.assertTrue(self.pw(plea_date="2026-09-10", term_end=dt.date(2026, 9, 1), **att).stopped)        # before plea
        # Phase 2D: > 1 year is a WARNING (no verified authority sets a maximum term) — never a verified date
        r = self.pw(plea_date="2026-09-10", term_end=dt.date(2027, 12, 1), **att)
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertTrue(any("CHECK ENTRY" in w and "no verified authority sets a maximum" in w for w in r.warnings))
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertIn("CALLER-ATTESTED — NOT LEGALLY VERIFIED", r.term_end_status)
        self.assertEqual(r.attorney_approval, "NOT_APPROVED")
        self.assertTrue(self.pw(plea_date="2026-09-10", term_end=dt.date(2027, 12, 1), term_end_verified=True).stopped)  # no source
        self.assertTrue(self.pw(plea_date="2026-09-10", county="Pickens", term_end=dt.date(2027, 3, 20)).stopped)

    def test_attestation_needs_traceable_source_and_never_verifies(self):
        r = self.pw(plea_date="2026-09-10", term_end=dt.date(2026, 12, 31), term_end_verified=True)
        self.assertTrue(r.stopped)
        self.assertIn("no traceable source", r.stop_reason)
        r = self.pw(plea_date="2026-09-10", term_end=dt.date(2026, 12, 31), term_end_verified=True,
                    term_end_source="Standing Order 2026-4 ¶ 2 (test)")
        self.assertFalse(r.stopped, r.stop_reason)
        self.assertIn("CALLER-ATTESTED — NOT LEGALLY VERIFIED", r.term_end_status)
        self.assertEqual(r.deadline_tier, "PROVISIONAL")
        self.assertEqual(r.attorney_approval, "NOT_APPROVED")
        self.assertEqual(r.inputs_attested_by_caller["plea_term_end_source"], "Standing Order 2026-4 ¶ 2 (test)")

    def test_caller_flags_alone(self):
        for rid in g.RULES:
            kw = {"habeas_felony": {"death_sentence": "no"}, "habeas_misdemeanor": {"traffic": "no"},
                  "habeas_traffic": {"traffic": "yes"}}.get(rid, {})
            r = g.compute(rid, "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True, **kw)
            self.assertNotEqual(r.deadline_tier, "PRIMARY_SOURCE_CHECKED", rid)

    def test_quarantined_authority(self):
        v = dataclasses.replace(g.RULES["noa"], rid="__q", quarantine=("Q-HB535-TRAFFICKING-EFFECTIVE-DATE",))
        g.RULES["__q"] = v
        try:
            r = g.compute("__q", "2026-10-29", cal=OFFICIAL)
        finally:
            g.RULES.pop("__q", None)
        self.assertTrue(r.stopped)
        self.assertIn("QUARANTINED", r.stop_reason)

    def test_holidays_weekends_and_local_closures(self):
        r = g.compute("noa", "2026-10-27", cal=OFFICIAL)            # day 30 = Thu 11/26 (Thanksgiving)
        self.assertEqual(r.legal_deadline, "2026-11-30")
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as fh:
            fh.write("2026-11-30\n")                                  # local emergency closure on the rolled date
        try:
            cal = g.Calendar.official(closures=g.load_dates(fh.name))
            self.assertEqual(g.compute("noa", "2026-10-27", cal=cal).legal_deadline, "2026-12-01")
        finally:
            os.unlink(fh.name)
        self.assertTrue(g.compute("noa", "2027-12-01", cal=OFFICIAL).stopped)   # no official 2027/2028 list → STOP

    def test_different_vehicles_different_deadlines(self):
        judgment = "2026-10-01"
        app = g.compute("plea_appeal_application", judgment, cal=CAL)
        wd = g.compute("plea_withdrawal", judgment, cal=CAL, plea_date=judgment, county="Pickens")
        mnt = g.compute("mnt", judgment, cal=CAL)
        self.assertEqual(app.legal_deadline, "2026-11-02")
        self.assertEqual(wd.legal_deadline, "2027-03-05")
        self.assertNotEqual(app.legal_deadline, wd.legal_deadline)
        self.assertTrue(any("NOT any appellate deadline" in w for w in wd.warnings))
        route = ar.classify("guilty_plea", judgment, "plea_withdrawal")
        self.assertIn("regardless of the pending withdrawal motion", route["protective_action"])
        self.assertTrue(all(x.attorney_approval == "NOT_APPROVED" for x in (app, wd, mnt)))


# =============================================================================================
# Source labels (Phase 2C § 3F)
# =============================================================================================
class SourceLabels(unittest.TestCase):
    def test_no_unqualified_enrolled_claim_in_ledger_rows(self):
        rows = ledger()
        for pid in ("P-1", "H176-1", "EV-39"):
            self.assertNotRegex(rows[pid]["tag"], r"^V \(enrolled text\)", pid)

    def test_hb123_label_withdrawn(self):
        t = read("references/19-statements-identification-arrest-competency.md")
        self.assertNotIn("HB 123 enrolled text, PRIMARY-FULL", t)
        self.assertIn('earlier label "enrolled text" is withdrawn', t)

    def test_grouping_rule_date_still_unverified(self):
        t = read("references/11-sentencing-collateral.md")
        self.assertIn("Phase 2C lead (secondary search summaries only, NOT verification)", t)
        self.assertEqual(ledger()["S-1"]["verification_status"], "annotation_or_other_system_synthesis")   # still A, not V


if __name__ == "__main__":
    unittest.main()
