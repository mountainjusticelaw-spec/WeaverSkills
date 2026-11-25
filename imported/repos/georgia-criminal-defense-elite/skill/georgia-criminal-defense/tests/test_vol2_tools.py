"""Tests for affidavit_graph, privilege_guard, ledger_to_register, charging_rules.
Run: python3 -m unittest discover -s tests -v"""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import affidavit_graph as ag  # noqa: E402
import charging_rules as cr  # noqa: E402
import ledger_to_register as lr  # noqa: E402
import privilege_guard as pg  # noqa: E402

LEDGER = next(p for p in (os.path.join(ROOT, "references", "00-authority-ledger.md"),
                          os.path.join(ROOT, "skill", "references", "00-authority-ledger.md")) if os.path.exists(p))


def _ledger_rows():
    with open(LEDGER, encoding="utf-8") as f:
        return lr.parse(f.read())

# Miller-shaped synthetic chain: A1 (Det. X) copied into later affidavit as A2; both corroborate tip T1;
# A3 independent; W1 rests on A1; W1 produced E1; E1 used in A4 for W2; W2 also rests on T1.
CASE = {
    "nodes": [
        {"id": "A1", "kind": "assertion", "origin": "Det. X"},
        {"id": "A2", "kind": "assertion", "copy_of": "A1"},
        {"id": "A3", "kind": "assertion", "origin": "Officer Y video"},
        {"id": "A4", "kind": "assertion"},
        {"id": "T1", "kind": "tip"},
        {"id": "W1", "kind": "warrant"},
        {"id": "W2", "kind": "warrant"},
        {"id": "E1", "kind": "evidence"},
    ],
    "edges": [
        {"from": "A1", "to": "T1", "type": "corroborates"},
        {"from": "A2", "to": "T1", "type": "corroborates"},
        {"from": "A1", "to": "W1", "type": "supports_pc"},
        {"from": "W1", "to": "E1", "type": "produced"},
        {"from": "E1", "to": "A4", "type": "used_in"},
        {"from": "A4", "to": "W2", "type": "supports_pc"},
        {"from": "T1", "to": "W2", "type": "supports_pc"},
        {"from": "A3", "to": "W2", "type": "supports_pc"},
    ],
}


class AffidavitGraph(unittest.TestCase):
    def setUp(self):
        self.g = ag.load(CASE)

    def test_copy_excised_with_origin(self):  # Miller: copying does not insulate
        self.assertEqual(ag.expand_excised(self.g, {"A1"}), {"A1", "A2"})

    def test_two_copies_are_one_source(self):
        st = ag.tip_status(self.g, "T1", set())
        self.assertEqual(st["independent_origins"], ["A1"])

    def test_tip_uncorroborated_after_excision(self):
        st = ag.tip_status(self.g, "T1", {"A1"})
        self.assertTrue(st["status"].startswith("UNCORROBORATED"))

    def test_invalidation_reaches_later_warrant(self):
        rr = ag.invalidated(self.g, {"A1"})
        for n in ["T1", "W1", "E1", "A4", "W2"]:
            self.assertIn(n, rr)

    def test_later_warrant_keeps_independent_support(self):
        w2 = ag.warrant_support(self.g, "W2", {"A1"})
        self.assertEqual(w2["status"], "PC_REASSESSMENT_REQUIRED")
        self.assertIn("A3", w2["remaining_support"])
        self.assertIn("T1", w2["removed"])
        self.assertIn("A4", w2["derivative_review"])

    def test_cycle_terminates(self):
        c = json.loads(json.dumps(CASE))
        c["edges"].append({"from": "W2", "to": "A1", "type": "supports_pc"})
        c["nodes"][0]["copy_of"] = "A2"  # copy cycle A1<->A2
        g = ag.load(c)
        ag.invalidated(g, {"A1"})
        ag.root_origin(g, "A1")

    def test_bad_input_rejected(self):
        with self.assertRaises(ag.GraphError):
            ag.load({"nodes": [{"id": "X", "kind": "rumor"}], "edges": []})

    def test_no_suppression_vocabulary(self):
        out = json.dumps([ag.tip_status(self.g, "T1", {"A1"}), ag.warrant_support(self.g, "W1", {"A1"})])
        self.assertNotIn("SUPPRESS", out.upper())


class Classifiers(unittest.TestCase):
    def test_franks_missing_culpability(self):
        self.assertEqual(ag.franks_threshold({"falsity_evidence": True, "culpability_evidence": False,
                                              "offer_of_proof": True, "material_after_correction": True}),
                         "INVESTIGATE_THRESHOLD_NOT_MET")

    def test_franks_unknown_predicate(self):
        self.assertEqual(ag.franks_threshold({"falsity_evidence": True}), "UNRESOLVED_PREDICATE")

    def test_franks_supported_is_not_merits(self):
        r = ag.franks_threshold({k: True for k in ["falsity_evidence", "culpability_evidence", "offer_of_proof", "material_after_correction"]})
        self.assertIn("MERITS_UNDETERMINED", r)

    def test_seizure_not_content(self):
        self.assertEqual(ag.device_authority({"seizure_authority": True, "content_authority": False}),
                         "CONTENT_SEARCH_AUTHORITY_MISSING")

    def test_tatum_excision_not_sufficient(self):
        self.assertEqual(ag.independent_source({"pc_after_excision": True}), "FINDING_REQUIRED_PROMPTED")
        self.assertEqual(ag.independent_source({"pc_after_excision": True, "prompted_by_illegality": True}), "NOT_INDEPENDENT")

    def test_mobley_next_day_warrant(self):
        self.assertEqual(ag.inevitable_discovery({"later_warrant": True}), "NOT_ESTABLISHED")

    def test_training_is_not_precedent(self):
        self.assertEqual(ag.good_faith_class("training"), "NOT_BINDING_PRECEDENT_MOBLEY")
        self.assertEqual(ag.good_faith_class(""), "UNCLASSIFIED_STATE_MUST_IDENTIFY")

    def test_concurrent_sniff_still_flags_unreviewed_diversion(self):  # Dean
        f = ag.traffic_prolongation({"diversions": [{"start": 300, "end": 420, "concurrent_with_mission_task": True, "reviewed": False}]})
        self.assertIn("DIVERSION_UNREVIEWED_300-420", f)
        self.assertNotIn("DIVERSION_ADDS_TIME_300-420", f)

    def test_consent_after_mission(self):
        f = ag.traffic_prolongation({"diversions": [], "mission_complete_at": 600, "consent_at": 700})
        self.assertIn("CONSENT_AFTER_MISSION_COMPLETE_TAINT_REVIEW", f)


class Charging(unittest.TestCase):
    def test_classification(self):
        self.assertEqual(cr.classify("missing_definitional_element"), "GENERAL_DEMURRER")
        self.assertEqual(cr.classify("manner_means_particulars"), "SPECIAL_DEMURRER")

    def test_special_waived_late(self):
        self.assertEqual(cr.vehicle("date_imprecise", "after_10_days_pretrial")["status"], "LIKELY_WAIVED")

    def test_general_post_verdict_needs_term(self):
        self.assertEqual(cr.vehicle("missing_element", "post_verdict")["status"], "STOP")
        self.assertEqual(cr.vehicle("missing_element", "post_verdict", True)["status"], "AVAILABLE")
        self.assertEqual(cr.vehicle("missing_element", "post_verdict", False)["status"], "ARREST_UNAVAILABLE_TERM_EXPIRED")


class Guard(unittest.TestCase):
    def _scan(self, text, deny=(), allow=()):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "x.md"), "w") as fh:
                fh.write(text)
            return pg.scan(d, list(deny), list(allow))

    def test_denylist_name_blocked(self):
        self.assertTrue(self._scan("Client Zebediah Quux said...", deny=["Zebediah Quux"]))

    def test_docket_blocked_unless_allowed(self):
        self.assertTrue(self._scan("see " + "2026SU" + "CR0999"))
        self.assertFalse(self._scan("lower court " + "99" + "CR1234", allow=["99" + "CR1234"]))

    def test_secret_and_banner(self):
        self.assertTrue(self._scan("token ghp_" + "a" * 30))
        self.assertTrue(self._scan("ATTORNEY-CLIENT " + "PRIVILEGED"))

    def test_whole_word_denylist(self):
        self.assertFalse(self._scan("Zorbaston v. State, 999 Ga. 1", deny=["Zorba"]))
        self.assertTrue(self._scan("client Zorba said", deny=["Zorba"]))

    def test_public_citation_allowlisted(self):
        self.assertFalse(self._scan("see Zorba v. State, 1 Ga. 2", deny=["Zorba"], allow=["Zorba v. State, 1 Ga. 2"]))
        self.assertTrue(self._scan("Zorba v. State, 1 Ga. 2; client Zorba", deny=["Zorba"], allow=["Zorba v. State, 1 Ga. 2"]))

    def test_clean(self):
        self.assertFalse(self._scan("§ 17-5-30 requires a written motion."))


class Register(unittest.TestCase):
    def test_ledger_parses_with_required_fields(self):
        rows = _ledger_rows()
        self.assertGreater(len(rows), 80)
        ids = [r["proposition_id"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        for r in rows:
            self.assertTrue(r["attorney_approval_required"])
            self.assertNotIn(r["negative_treatment_status"], {"treatment_checked", "user_supplied_citator_report"})
            self.assertNotIn(r["source_status"], {"ATTORNEY_APPROVED", "TREATMENT_CHECKED", "USER_SUPPLIED_CITATOR_REPORT"})

    def test_vincent_rows_marked_not_independent(self):
        rows = {r["proposition_id"]: r for r in _ledger_rows()}
        self.assertFalse(rows["V-1"]["independent_of_vincent"])
        self.assertTrue(rows["SU-1"]["independent_of_vincent"])
        self.assertTrue(rows["V-7"]["independent_of_vincent"])          # re-verified from primary text
        self.assertIn("H176-1", rows)                                    # digit-bearing IDs parse
        self.assertEqual(rows["SU-3"]["verification_status"], "primary_text_reviewed")


if __name__ == "__main__":
    unittest.main()


class SchemaConformance(unittest.TestCase):
    """Manual enum/required check (no jsonschema dependency)."""

    def test_register_rows_conform_to_proposition_schema(self):
        with open(os.path.join(ROOT, "schemas", "proposition.schema.json"), encoding="utf-8") as f:
            sch = json.load(f)
        for r in _ledger_rows():
            for k in sch["required"]:
                self.assertIn(k, r, k)
            for k, spec in sch["properties"].items():
                if "enum" in spec and k in r:
                    self.assertIn(r[k], spec["enum"], f"{r['proposition_id']}.{k}={r[k]}")
