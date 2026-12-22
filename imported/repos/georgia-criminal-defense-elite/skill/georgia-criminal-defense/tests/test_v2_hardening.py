"""v2 hardening tests: speedy trial (statutory + Barker), appeal routes & uncertain tolling,
version selection, attenuation, schema validation & malformed input, privilege false positives.
Run: python3 -m unittest discover -s tests -v"""
import datetime as dt
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import affidavit_graph as ag  # noqa: E402
import appeal_routes as ar  # noqa: E402
import authority_db as adb  # noqa: E402
import privilege_guard as pg  # noqa: E402
import schema_validate as sv  # noqa: E402
import speedy_trial as st  # noqa: E402

RECS = adb.load(os.path.join(ROOT, "data", "authorities.jsonl"))


def _schema(name):
    with open(os.path.join(ROOT, "schemas", name), encoding="utf-8") as f:
        return json.load(f)


class Barker(unittest.TestCase):
    BASE = {"accrual_date": "2024-01-10", "trial_or_ruling_date": "2026-01-10",
            "reasons": [{"start": "2024-01-10", "end": "2025-01-10", "attributed_to": "state", "type": "negligent"},
                        {"start": "2025-01-10", "end": "2026-01-10", "attributed_to": "neutral", "type": "court_congestion"}],
            "assertion": {"first_asserted": "2024-03-01", "conduct_inconsistent": False},
            "prejudice": {"incarcerated_days": 730, "anxiety_evidence": "testimony", "impairment": ["witness died"]}}

    def test_threshold_not_met(self):
        r = st.barker({"accrual_date": "2026-01-01", "trial_or_ruling_date": "2026-06-01"})
        self.assertEqual(r["status"], "THRESHOLD_NOT_MET_NO_BALANCING")

    def test_balancing_complete_record(self):
        r = st.barker(self.BASE)
        self.assertEqual(r["status"], "THRESHOLD_MET_BALANCING_REQUIRED")
        self.assertEqual(r["missing_findings"], [])
        self.assertEqual(r["reason_days_by_attribution"]["state"], 366)

    def test_no_numeric_weighting(self):
        out = json.dumps(st.barker(self.BASE)).lower()
        for w in ("score", "weight\":", "points"):
            self.assertNotIn(w, out)

    def test_unattributed_delay_and_missing_prejudice_flagged(self):
        rec = dict(self.BASE, reasons=self.BASE["reasons"][:1], prejudice={})
        r = st.barker(rec)
        self.assertTrue(any("unattributed" in m for m in r["missing_findings"]))
        self.assertTrue(any("impairment" in m for m in r["missing_findings"]))

    def test_missing_dates_stop(self):
        self.assertEqual(st.barker({})["status"], "STOP")

    def test_threshold_basis_is_primary_and_reported(self):
        r = st.barker(self.BASE)
        self.assertIn("Ruffin", r["threshold_basis"])
        self.assertFalse(any("threshold parameter" in w for w in r["warnings"]))


class StatutorySpeedy(unittest.TestCase):
    TERMS = ["2026-01-12", "2026-05-11", "2026-09-14"]

    def test_needs_terms(self):
        self.assertEqual(st.statutory("2026-03-02", [])["status"], "STOP")

    def test_window_and_unknown_predicates(self):
        r = st.statutory("2026-03-02", self.TERMS)
        self.assertEqual(r["trial_must_begin_by_end_of"], "2026-09-13")
        self.assertEqual(r["status"], "PROVISIONAL")
        self.assertEqual(len(r["warnings"]), 4)   # juries, waiver, demand timing, emergency/civil terms

    def test_untimely_demand_and_competency_block(self):
        self.assertEqual(st.statutory("2026-03-02", self.TERMS, demand_timing="later_without_leave")["status"], "UNTIMELY_DEMAND_RISK")
        self.assertEqual(st.statutory("2026-03-02", self.TERMS, competency_or_continuance=True)["status"], "ATTORNEY_REVIEW_REQUIRED")

    def test_capital_stops(self):
        self.assertEqual(st.statutory("2026-03-02", self.TERMS, capital=True)["status"], "STOP")

    def test_waiver(self):
        self.assertEqual(st.statutory("2026-03-02", self.TERMS, juries_impaneled=True, defense_waiver=True)["status"], "WAIVER_RISK")

    def test_statutory_and_constitutional_are_separate(self):
        self.assertNotIn("delay_days", st.statutory("2026-03-02", self.TERMS))
        self.assertNotIn("trial_must_begin_by_end_of", st.barker(Barker.BASE))


class AppealRoutes(unittest.TestCase):
    def test_plea_withdrawal_never_assumes_tolling(self):
        r = ar.classify("guilty_plea", "2026-09-01", "plea_withdrawal")
        self.assertEqual(r["tolling"], "UNRESOLVED (P-8)")
        self.assertIn("regardless", r["protective_action"])

    def test_hb176_effective_date_applied(self):
        self.assertEqual(ar.classify("guilty_plea", "2026-09-01")["version_status"], "HB176_APPLIES")
        self.assertEqual(ar.classify("guilty_plea", "2025-05-14")["version_status"], "HB176_APPLIES")
        pre = ar.classify("guilty_plea", "2025-05-13")
        self.assertEqual(pre["version_status"], "PRE_HB176_JUDGMENT")
        self.assertIn("protective", pre["route"])

    def test_missing_judgment_date_unresolved(self):
        self.assertEqual(ar.classify("guilty_plea")["version_status"], "VERSION_UNRESOLVED")

    def test_withdrawal_denial_dual_filing(self):
        r = ar.classify("plea_withdrawal_denied", "2026-09-01")
        self.assertIn("AND protective", r["route"])

    def test_hb176_resolved_paths(self):
        old = ar.HB176_EFFECTIVE
        try:
            ar.HB176_EFFECTIVE = dt.date(2025, 7, 1)  # test fixture only — not a legal finding
            self.assertEqual(ar.classify("guilty_plea", "2025-01-01")["version_status"], "PRE_HB176_JUDGMENT")
            self.assertEqual(ar.classify("guilty_plea", "2025-08-01")["version_status"], "HB176_APPLIES")
        finally:
            ar.HB176_EFFECTIVE = old

    def test_mnt_shifts_noa(self):
        self.assertIn("§ 5-6-38", ar.classify("conviction_after_trial", pending="mnt")["tolling"])

    def test_unknown_inputs_stop(self):
        self.assertEqual(ar.classify("habeas_whatever")["status"], "STOP")
        self.assertEqual(ar.classify("guilty_plea", pending="prayer")["status"], "STOP")

    def test_immunity_grant_route_resolved(self):
        self.assertIn("§ 5-7-1(a)(1)", ar.classify("state_appeal_immunity_grant")["route"])

    def test_speedy_denial_direct_appeal(self):
        self.assertIn("Callaway", ar.classify("speedy_trial_denial")["route"])

    def test_no_route_claims_verified(self):
        for j in ar.ROUTES:
            self.assertNotEqual(ar.classify(j, "2026-09-01").get("status"), "VERIFIED")


class VersionSelection(unittest.TestCase):
    def test_procedural_by_event_date(self):
        r = adb.select(RECS, "expert-standard-criminal", procedural_date=dt.date(2023, 3, 1),
                       offense_date=dt.date(2021, 1, 1))
        self.assertEqual(r["status"], "OK")
        self.assertEqual(r["selected_by"], "procedural_date")
        self.assertEqual(r["record"]["id"], "GA-STAT-24-7-702-2022")

    def test_missing_required_date_stops(self):
        self.assertEqual(adb.select(RECS, "expert-standard-criminal", offense_date=dt.date(2021, 1, 1))["status"], "STOP")

    def test_act_clause_stops(self):
        self.assertEqual(adb.select(RECS, "revocation-credit", procedural_date=dt.date(2026, 10, 1))["status"], "STOP")

    def test_effective_date_boundary(self):
        rec = [r for r in RECS if r["id"] == "GA-STAT-24-7-702-2022"][0]
        start = dt.date.fromisoformat(rec["effective_from"])
        self.assertEqual(adb.lookup(RECS, "expert-standard-criminal", start)["record"]["id"], "GA-STAT-24-7-702-2022")
        self.assertEqual(adb.lookup(RECS, "expert-standard-criminal", start - dt.timedelta(days=1))["record"]["id"],
                         "GA-STAT-24-7-702-pre2022")


class Attenuation(unittest.TestCase):
    def test_missing_findings(self):
        self.assertEqual(ag.attenuation({})["status"], "FINDINGS_REQUIRED")

    def test_miranda_alone(self):
        r = ag.attenuation({"minutes_between": 20, "intervening": "none", "flagrancy": "purposeful", "miranda_only": True})
        for f in ("CLOSE_TEMPORAL_PROXIMITY", "NO_INTERVENING_CIRCUMSTANCE", "MIRANDA_WARNINGS_ALONE_NOT_DISPOSITIVE_BROWN",
                  "PURPOSEFUL_OR_FLAGRANT_MISCONDUCT"):
            self.assertIn(f, r["flags"])

    def test_strieff_type(self):
        r = ag.attenuation({"minutes_between": 5, "intervening": "preexisting_valid_warrant", "flagrancy": "negligent"})
        self.assertIn("STRIEFF_TYPE_INTERVENING_CIRCUMSTANCE", r["flags"])
        self.assertNotIn("SUPPRESS", json.dumps(r).upper())


class SchemaValidation(unittest.TestCase):
    GOOD = {"nodes": [{"id": "A1", "kind": "assertion"}, {"id": "W1", "kind": "warrant"}],
            "edges": [{"from": "A1", "to": "W1", "type": "supports_pc"}]}

    def test_good_graph(self):
        self.assertEqual(sv.validate(self.GOOD, _schema("affidavit-assertion.schema.json")), [])

    def test_malformed_graphs(self):
        sch = _schema("affidavit-assertion.schema.json")
        self.assertTrue(sv.validate({"nodes": []}, sch))                                   # missing edges
        self.assertTrue(sv.validate({"nodes": [{"id": "A", "kind": "rumor"}], "edges": []}, sch))  # bad enum
        self.assertTrue(sv.validate({"nodes": "A1", "edges": []}, sch))                    # wrong type
        self.assertTrue(sv.validate([], sch))                                              # wrong root

    def test_authority_record_dates(self):
        sch = _schema("authority-record.schema.json")
        bad = dict(RECS[0]); bad["verified_on"] = "10/29/2026"
        self.assertTrue(any("ISO date" in e for e in sv.validate({k: v for k, v in bad.items() if k != "_line"}, sch)))

    def test_seed_authorities_conform(self):
        sch = _schema("authority-record.schema.json")
        for r in RECS:
            self.assertEqual(sv.validate({k: v for k, v in r.items() if k != "_line"}, sch), [], r["id"])

    def test_suppression_issue_requires_attorney_decision(self):
        sch = _schema("suppression-issue.schema.json")
        rec = {"issue_id": "S1", "evidence_ids": ["E1"], "government_act": "phone extraction",
               "authority_claimed": "warrant", "personal_interest": "owner",
               "grounds": [{"ground": "no contents authority", "burden_on": "state", "ruling": "requested"}]}
        self.assertTrue(any("attorney_decision" in e for e in sv.validate(rec, sch)))
        rec["attorney_decision"] = None
        self.assertEqual(sv.validate(rec, sch), [])

    def test_cli_unreadable_input(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            f.write("{not json")
        try:
            rc = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "schema_validate.py"),
                                 os.path.join(ROOT, "schemas", "affidavit-assertion.schema.json"), f.name],
                                capture_output=True).returncode
            self.assertEqual(rc, 2)
        finally:
            os.unlink(f.name)

    def test_graph_loader_rejects_dangling_edge(self):
        with self.assertRaises(ag.GraphError):
            ag.load({"nodes": [{"id": "A1", "kind": "assertion"}], "edges": [{"from": "A1", "to": "X", "type": "supports_pc"}]})


class PrivilegeFalsePositives(unittest.TestCase):
    def _scan(self, text, deny=(), allow=()):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "x.md"), "w") as fh:
                fh.write(text)
            return pg.scan(d, list(deny), list(allow))

    def test_legal_text_is_clean(self):
        text = ("O.C.G.A. § 16-13-31(b.1); 903 S.E.2d 109; 575 U.S. 348; trial 2026-12-07; "
                "No. S26A0374; A25A0160; Ga. L. 2004, p. 917; HB 1075; § 17-7-170")
        self.assertEqual(self._scan(text), [])

    def test_case_name_containing_term_is_not_hit(self):
        self.assertEqual(self._scan("Quuxleyton v. State", deny=["Quuxley"]), [])

    def test_local_allowlist_excuses_only_exact_citation(self):
        cite = "Quuxley v. State, 1 Ga. App. 2"
        self.assertEqual(self._scan(f"see {cite}", deny=["Quuxley"], allow=[cite]), [])
        self.assertTrue(self._scan(f"see {cite}; Quuxley's file", deny=["Quuxley"], allow=[cite]))

    def test_true_positives(self):
        self.assertTrue(self._scan("call " + "706-" + "555-0123"))
        self.assertTrue(self._scan("ssn " + "123-" + "45-6789"))
        self.assertTrue(self._scan("AKIA" + "ABCDEFGHIJKLMNOP"))

    def test_repo_allowlist_has_no_client_derived_entries(self):
        p = os.path.join(ROOT, "docs", "governance", "privilege-allowlist.txt")
        if os.path.exists(p):  # export layout only
            entries = pg.read_list(p)
            self.assertTrue(all(" v. " not in e for e in entries),
                            "case-name exceptions belong in the LOCAL allowlist (may reveal client connection)")


if __name__ == "__main__":
    unittest.main()


class Reconciliation(unittest.TestCase):
    def setUp(self):
        import reconcile as rc
        self.rc = rc
        with open(os.path.join(ROOT, "references", "00-authority-ledger.md"), encoding="utf-8") as f:
            self.md = f.read()
        with open(os.path.join(ROOT, "data", "reconciliation", "positions.json"), encoding="utf-8") as f:
            self.pos = json.load(f)
        self.rows = {r["id"]: r for r in rc.build(self.md, self.pos)}

    def test_adopted_agreement_is_not_corroboration(self):
        self.assertFalse(self.rows["V-1"]["corroborated"])

    def test_reverified_agreement_is_corroboration(self):
        self.assertTrue(self.rows["V-7"]["corroborated"])

    def test_omission_flagged(self):
        self.assertEqual(self.rows["SU-3"]["relation"], "disagree_omission")

    def test_grok_only_from_intake_summaries(self):
        g = self.pos.get("grok_positions", {})
        for rid, r in self.rows.items():
            if rid not in g:
                self.assertEqual(r["grok"], "not addressed in intake summaries")
        self.assertIn("disagree", self.rows["ST-1"]["grok"])

    def test_every_position_maps_to_ledger_row(self):
        self.assertFalse(set(self.pos["positions"]) - set(self.rows))


class DeadlineRuleIntegrity(unittest.TestCase):
    def setUp(self):
        import ga_deadlines as g
        self.g = g

    def test_every_rule_names_authority_trigger_status(self):
        for rid, r in self.g.RULES.items():
            self.assertTrue(r.authority.strip(), rid)
            self.assertTrue(r.trigger.strip(), rid)
            # "VERIFIED" retired as a rule status 2026-10-30 (now PRIMARY_TEXT_READ: text read, no citator, no approval)
            self.assertIn(r.status, {"PRIMARY_TEXT_READ", "ANNOTATION", "KNOWN", "PROVISIONAL", "UNVERIFIED"}, rid)

    def test_pre_hb176_plea_judgment_stops(self):
        cal = self.g.Calendar(None, None)
        r = self.g.compute("plea_appeal_application", "2025-05-13", cal=cal)
        self.assertTrue(r.stopped)
        self.assertIn("Murphy", r.stop_reason)
        self.assertFalse(self.g.compute("plea_appeal_application", "2025-05-14", cal=cal).stopped)

    def test_pre_hb176_plea_withdrawal_stops(self):
        r = self.g.compute("plea_withdrawal", "2025-04-01", cal=self.g.Calendar(None, None),
                           term_end=dt.date(2025, 5, 1))
        self.assertTrue(r.stopped)


class RedTeamFixes(unittest.TestCase):
    """Regression tests for D14 defects fixed in non-calculator files."""

    def test_m10_device_authority(self):
        self.assertEqual(ag.device_authority({"seizure_authority": False, "content_authority": False}),
                         "CONTENT_SEARCH_AUTHORITY_MISSING")
        self.assertEqual(ag.device_authority({"seizure_authority": True}), "UNRESOLVED_PREDICATE")

    def test_m10_independent_source_unknown_pc(self):
        self.assertEqual(ag.independent_source({"prompted_by_illegality": False}), "UNRESOLVED_PREDICATE")

    def test_m4_general_demurrer_never_any_time(self):
        import charging_rules as cr
        r = cr.vehicle("missing_element", "after_10_days_pretrial")
        self.assertNotIn("any time", json.dumps(r).lower())
        self.assertEqual(r["status"], "DEMURRER_UNTIMELY_SEEK_EXTENSION")

    def test_m5_unknown_excise_clean_exit(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump({"nodes": [{"id": "A1", "kind": "assertion"}], "edges": []}, f)
        try:
            rc = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "affidavit_graph.py"), "check", f.name,
                                 "--excise", "ZZ"], capture_output=True).returncode
            self.assertEqual(rc, 2)
        finally:
            os.unlink(f.name)

    def test_b1_no_not_yet_begun_bar(self):
        with open(os.path.join(ROOT, "references", "12-probation-revocation.md"), encoding="utf-8") as fh:
            t = fh.read()
        self.assertNotIn("Nor can it revoke a probated sentence that has not yet begun", t)
        self.assertIn("even before the probationary period has begun", t)

    def test_m1_merger_not_void(self):
        with open(os.path.join(ROOT, "references", "14-post-conviction.md"), encoding="utf-8") as fh:
            t = fh.read()
        self.assertNotIn("unauthorized split, failure to merge) may be corrected at any time", t)
        self.assertIn("Nazario", t)

    def test_m2_set_aside_does_not_toll(self):
        for f in ("03-procedure-deadlines.md", "12-probation-revocation.md"):
            with open(os.path.join(ROOT, "references", f), encoding="utf-8") as fh:
                t = fh.read()
            self.assertNotIn("a motion to set aside/MNT may be filed first, and the application then runs", t)


class GuardFailClosed(unittest.TestCase):
    """D14 M-5 / M-7 regression."""

    def _run(self, files: dict, *args):
        with tempfile.TemporaryDirectory() as d:
            for name, content in files.items():
                mode = "wb" if isinstance(content, bytes) else "w"
                with open(os.path.join(d, name), mode) as fh:
                    fh.write(content)
            return subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "privilege_guard.py"), d, *args],
                                  capture_output=True, text=True)

    def test_no_denylist_fails_closed(self):
        self.assertEqual(self._run({"a.md": "clean"}).returncode, 3)

    def test_pattern_only_mode_reported(self):
        r = self._run({"a.md": "clean"}, "--allow-no-denylist")
        self.assertEqual(r.returncode, 0)
        self.assertIn("NOT CLIENT-SCREENED", r.stdout)

    def test_dotfiles_and_binaries_blocked(self):
        r = self._run({".env": "TOKEN=" + "ghp_" + "b" * 30, "brief.docx": b"PK\x03\x04"}, "--allow-no-denylist")
        self.assertEqual(r.returncode, 1)
        self.assertIn("binary_unscreened", r.stdout)
        self.assertIn("[secret]", r.stdout)

    def test_new_docket_and_secret_shapes(self):
        for text in ("case " + "2099" + "R001", "id " + "99XXX" + "00001", "k " + "sk_live_" + "x" * 20,
                     "s " + "xoxb-" + "1" * 12, "ssn " + "123 " + "45 6789"):
            self.assertEqual(self._run({"a.md": text}, "--allow-no-denylist").returncode, 1, text)

    def test_doctrinal_prose_not_a_banner(self):
        self.assertEqual(self._run({"a.md": "the attorney work product doctrine"}, "--allow-no-denylist").returncode, 0)

    def test_guard_source_has_no_real_identifiers_and_no_self_skip(self):
        with open(os.path.join(ROOT, "scripts", "privilege_guard.py"), encoding="utf-8") as fh:
            src = fh.read()
        self.assertNotIn("test_privilege_guard.py\"}", src)
        self.assertNotIn("privilege_guard.py\", \"tests", src)


class TagIntegrity(unittest.TestCase):
    """D14 M-6 / M-3 regression."""

    def test_mixed_tag_takes_weakest(self):
        import ledger_to_register as lr
        self.assertEqual(lr.verification("V (text) / U (eff. date)"), "unverified")
        self.assertEqual(lr.source_status_weakest("V (text) / A (status)"), "NOT_VERIFIED")

    def test_provenance_never_defaults_independent(self):
        import ledger_to_register as lr
        self.assertEqual(lr.provenance("some memo"), "unknown")
        self.assertEqual(lr.provenance("Lexis Protégé"), "lexis_protege_attorney_supplied")

    def test_filing_lint(self):
        import filing_lint as fl
        self.assertTrue(fl.lint_text("Under Bunn [A — verify] the burden ..."))
        self.assertTrue(fl.lint_text("<!-- note -->"))
        self.assertTrue(fl.lint_text("See ledger P-8."))
        self.assertFalse(fl.lint_text("Defendant moves to suppress under O.C.G.A. § 17-5-30."))


class AuthorityDbMinor(unittest.TestCase):
    def test_rejected_record_stops_and_today_param(self):
        recs = [dict(r) for r in RECS if r["key"] == "expert-standard-criminal"]
        r = adb.lookup(recs, "expert-standard-criminal", dt.date(2023, 3, 1), today=dt.date(2099, 1, 1))
        self.assertTrue(any("stale" in w for w in r["warnings"]))
        for x in recs:
            x["trust_tier"] = "rejected"
            x.pop("effective_to", None) if x["id"] == "GA-STAT-24-7-702-2022" else None
        self.assertEqual(adb.lookup(recs, "expert-standard-criminal", dt.date(2023, 3, 1))["status"], "STOP")

    def test_rejected_historical_window_answerable(self):
        r = adb.lookup(RECS, "hearsay-waiver", dt.date(2010, 5, 1))
        self.assertEqual(r["record"]["id"], "GA-CASE-BARNETT-1990")
        self.assertTrue(any("HISTORICAL" in w for w in r["warnings"]))


class PreCommencementRevocation(unittest.TestCase):
    """§ 17-10-1(a)(1)(A), (a)(3)(A), (a)(4) (2025 Code) — qualifying and nonqualifying circumstances."""

    def setUp(self):
        import revocation_rules as rr
        self.rr = rr
        self.base = {"probation_begun": False, "violated_rule_prescribed_by_court": True,
                     "in_parole_board_custody": False, "hearing_or_admission": True, "violation_type": "new_felony"}

    def test_qualifying(self):
        r = self.rr.pre_commencement(self.base)
        self.assertEqual(r["status"], "QUALIFYING_PRE_COMMENCEMENT_REVOCATION_AUTHORIZED_SUBJECT_TO_CONDITIONS")

    def test_technical_violation_placement_condition(self):
        r = self.rr.pre_commencement(dict(self.base, violation_type="technical"))
        self.assertTrue(any("not state prison" in c for c in r["conditions"]))

    def test_nonqualifying_parole_custody(self):
        r = self.rr.pre_commencement(dict(self.base, in_parole_board_custody=True))
        self.assertEqual(r["status"], "NOT_EFFECTIVE_WHILE_IN_PAROLE_BOARD_CUSTODY")

    def test_nonqualifying_no_court_rule(self):
        r = self.rr.pre_commencement(dict(self.base, violated_rule_prescribed_by_court=False))
        self.assertEqual(r["status"], "NOT_QUALIFYING_NO_COURT_PRESCRIBED_RULE_VIOLATED")

    def test_nonqualifying_expired(self):
        r = self.rr.pre_commencement(dict(self.base, sentence_expired_before_petition=True))
        self.assertEqual(r["status"], "NOT_REVOCABLE_SENTENCE_EXPIRED")

    def test_unknown_inputs_stop(self):
        self.assertEqual(self.rr.pre_commencement({})["status"], "STOP")
        self.assertEqual(self.rr.pre_commencement(dict(self.base, in_parole_board_custody=None))["status"], "STOP")

    def test_hearing_still_required(self):
        r = self.rr.pre_commencement(dict(self.base, hearing_or_admission=None))
        self.assertTrue(any("§ 42-8-34.1(b)" in c for c in r["conditions"]))

    def test_version_warning_when_sentence_dated(self):
        r = self.rr.pre_commencement(dict(self.base, sentence_date="1999-01-01"))
        self.assertTrue(any("Lombardo" in w for w in r["warnings"]))
