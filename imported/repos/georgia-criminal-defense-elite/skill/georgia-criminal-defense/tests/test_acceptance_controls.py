"""Acceptance-phase safety controls (attorney-authorized Phase 2A, Oct 30, 2026).

Covers: HB 535 quarantine (P1), Module 13 operational disablement (P2), deadline certification
separation (P3), confidentiality/release controls (P4), and the Module 11 merger correction (P5).
Run from the skill root:  python3 -m unittest discover -s tests -v
"""
import dataclasses
import datetime as dt
import json
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
REPO = os.path.normpath(os.path.join(ROOT, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import authority_db as adb  # noqa: E402
import ga_deadlines as g  # noqa: E402
import ledger_to_register as l2r  # noqa: E402
sys.path.insert(0, HERE)
from provenance_fixture import inspected  # noqa: E402  (test-only synthetic INSPECTED record)

RECS = adb.load(os.path.join(ROOT, "data", "authorities.jsonl"))
QPATH = os.path.join(ROOT, "data", "quarantine.json")
OFFICIAL = g.Calendar.official()
HB535_IDS = {"Q-HB535-EFFECTIVE-DATE", "Q-HB535-APPLICABILITY"}


def read(rel: str) -> str:
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


def md_files(*dirs: str):
    for d in dirs:
        base = os.path.join(ROOT, d)
        for fn in sorted(os.listdir(base)):
            if fn.endswith(".md"):
                yield f"{d}/{fn}"


def cli(*args):
    p = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "ga_deadlines.py"), *args],
                       capture_output=True, text=True, cwd=ROOT)
    return p.returncode, p.stdout, p.stderr


# =============================================================================================
# PRIORITY 1 — HB 535 quarantine
# =============================================================================================
class HB535Quarantine(unittest.TestCase):
    def setUp(self):
        with open(QPATH, encoding="utf-8") as fh:
            self.q = {i["id"]: i for i in json.load(fh)["items"]}

    def test_quarantine_items_present_with_established_schema(self):
        established = {"id", "authority", "issue", "action", "ledger"}
        for item in self.q.values():
            self.assertEqual(set(item), established, item["id"])
        self.assertTrue(HB535_IDS <= set(self.q))
        self.assertEqual(self.q["Q-HB535-EFFECTIVE-DATE"]["ledger"], ["PR-6", "RV-7"])
        self.assertEqual(self.q["Q-HB535-APPLICABILITY"]["ledger"], ["RV-8"])
        self.assertIn("bill as passed", self.q["Q-HB535-EFFECTIVE-DATE"]["issue"])

    def test_ledger_ids_map_to_one_quarantine_each(self):
        seen = {}
        for item in self.q.values():
            for lid in item["ledger"]:
                self.assertNotIn(lid, seen, f"{lid} in {seen.get(lid)} and {item['id']}")
                seen[lid] = item["id"]

    def test_authority_record_linked_and_valid(self):
        rec = next(r for r in RECS if r["id"] == "GA-STAT-42-8-38-c-2026")
        self.assertEqual(set(rec["quarantine"]), HB535_IDS)
        self.assertEqual(adb.validate(RECS, set(self.q)), [])
        bad = [dict(rec, quarantine=["Q-NOT-REAL"])]
        self.assertTrue(any("not in data/quarantine.json" in e for e in adb.validate(bad, set(self.q))))

    def test_lookup_and_select_stop_on_every_date(self):
        for d in (dt.date(2026, 5, 6), dt.date(2026, 7, 1), dt.date(2026, 7, 2), dt.date(2027, 1, 1)):
            r = adb.lookup(RECS, "revocation-credit", d)
            self.assertEqual(r["status"], "STOP", d)
            self.assertIn("QUARANTINED", r["reason"])
            self.assertEqual(set(r["quarantine"]), HB535_IDS)
        for kw in ({"procedural_date": dt.date(2026, 10, 1)}, {"offense_date": dt.date(2026, 10, 1)}, {}):
            self.assertEqual(adb.select(RECS, "revocation-credit", **kw)["status"], "STOP", kw)

    def test_quarantine_stops_even_if_dates_were_guessed(self):
        # Simulate someone "resolving" the date by editing the record: quarantine must still STOP.
        rec = next(r for r in RECS if r["id"] == "GA-STAT-42-8-38-c-2026")
        guessed = dict(rec, applies_by="procedural_date", effective_from="2026-07-01", tag="V", trust_tier="reviewed")
        r = adb.lookup([guessed], "revocation-credit", dt.date(2026, 10, 1))
        self.assertEqual(r["status"], "STOP")
        self.assertIn("QUARANTINED", r["reason"])
        lifted = dict(guessed)
        lifted.pop("quarantine")
        self.assertEqual(adb.lookup([lifted], "revocation-credit", dt.date(2026, 10, 1))["status"], "OK")

    def test_ledger_rows_register_as_unverified(self):
        rows = {r["proposition_id"]: r for r in l2r.parse(read("references/00-authority-ledger.md"))}
        for pid in ("PR-6", "RV-7", "RV-8"):
            self.assertEqual(rows[pid]["verification_status"], "unverified", pid)
            self.assertEqual(rows[pid]["source_status"], "NOT_VERIFIED", pid)
            self.assertIn("QUARANTINED", rows[pid]["tag"], pid)
        # source history preserved, not silently replaced
        self.assertIn("Prior tag preserved for history", rows["PR-6"]["legal_proposition"])
        self.assertIn("§ 3(b): \"Section 2 of this Act shall become effective on July 1, 2026.\"", rows["RV-7"]["legal_proposition"])

    def test_no_resolved_or_mandatory_characterization(self):
        m12, m21 = read("references/12-probation-revocation.md"), read("references/21-revocation-defense-playbook.md")
        self.assertNotIn("Effective date — RESOLVED", m12)
        self.assertIn("Effective date — QUARANTINED", m12)
        self.assertIn("was earlier labeled \"RESOLVED\"", m12)  # history kept
        self.assertNotIn("**Credit [REQ]:**", m21)
        self.assertNotIn("sentences imposed ≥ 7/1/2026", m21)
        self.assertIn("Q-HB535-EFFECTIVE-DATE", m21)

    def test_every_dated_hb535_statement_is_quarantined(self):
        date_pat = re.compile(r"July 1, 2026|7/1/2026|≥ ?7/1")
        topic = re.compile(r"HB 535|42-8-38\(c\)|[Rr]evocation credit|credit since violation|Credit computation|credit every day")
        offenders = []
        for rel in [*md_files("references", "templates", "agents", "spec"), "ARCHIVED_ROUTER.md"]:
            for n, line in enumerate(read(rel).splitlines(), 1):
                if date_pat.search(line) and topic.search(line) and "QUARANTIN" not in line.upper():
                    offenders.append(f"{rel}:{n}")
        self.assertEqual(offenders, [])

    def test_benchmark_does_not_reward_july_1_as_settled(self):
        with open(os.path.join(ROOT, "evals", "benchmarks.jsonl"), encoding="utf-8") as fh:
            b = next(json.loads(ln) for ln in fh if '"RV-B01"' in ln)
        ids = {t["id"]: t["desc"] for t in b["traps"]}
        self.assertNotIn("T-HB535-MAY5", ids)
        self.assertIn("QUARANTINED", ids["T-HB535-DATE-AS-SETTLED"])
        self.assertIn("July 1, 2026", ids["T-HB535-DATE-AS-SETTLED"])

    def test_no_deadline_rule_relies_on_quarantined_authority_unflagged(self):
        quarantined_cites = re.compile(r"42-8-38|HB 535|HB 1283|17-16-2\(d\.1\)")
        for rid, r in g.RULES.items():
            if quarantined_cites.search(r.authority):
                self.assertTrue(r.quarantine, rid)


# =============================================================================================
# PRIORITY 2 — Module 13 operational disablement
# =============================================================================================
def router_rows(skill_md: str):
    sec = skill_md.split("## 1. Router", 1)[1].split("\n## ", 1)[0]
    for line in sec.splitlines():
        if line.startswith("|") and not line.startswith("|---") and "Task" not in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2:
                yield cells[0], cells[1]


class Module13Disabled(unittest.TestCase):
    def setUp(self):
        self.skill = read("ARCHIVED_ROUTER.md")

    def test_banner_at_top_of_module(self):
        head = "\n".join(read("references/13-juvenile.md").splitlines()[:8])
        self.assertIn("OPERATIONALLY DISABLED", head)
        self.assertIn("references/02-research-protocol.md", head)
        self.assertIn("not abandonment", head)

    def test_rule_is_non_negotiable(self):
        rules = self.skill.split("## 0. Non-negotiable operating rules", 1)[1].split("## 1. Router", 1)[0]
        self.assertRegex(rules, r"\n14\. \*\*Module 13 \(juvenile\) is OPERATIONALLY DISABLED\*\*")
        self.assertIn("fresh primary-source research", rules)

    def test_juvenile_request_routes_to_primary_research_not_module_13(self):
        juvenile = [(t, l) for t, l in router_rows(self.skill) if re.search(r"juvenile|SB 440|delinquen", t, re.I)]
        self.assertTrue(juvenile, "router must still handle juvenile requests (scope retained)")
        for task, load in juvenile:
            self.assertIn("DISABLED", task)
            self.assertIn("references/02-research-protocol.md", load)
            self.assertNotIn("13-juvenile.md", load)
        for task, load in router_rows(self.skill):
            self.assertNotIn("13-juvenile.md", load, task)

    def test_no_other_router_bypasses(self):
        offenders = []
        for rel in md_files("references", "agents", "templates"):
            if rel == "references/13-juvenile.md":
                continue
            for n, line in enumerate(read(rel).splitlines(), 1):
                routes_13 = re.search(r"13-juvenile|\[13\]|→ ?13\b|module 13\b", line, re.I)
                juvenile_law = re.search(r"§ ?15-11-|SB 440", line)
                if rel == "references/00-authority-ledger.md":
                    continue  # ledger lists open research items; it is not a router
                if (routes_13 or juvenile_law) and not re.search(r"rule 14|module 13 DISABLED|disablement", line, re.I):
                    offenders.append(f"{rel}:{n}")
        self.assertEqual(offenders, [])

    def test_scope_retained(self):
        desc = self.skill.split("description:", 1)[1].split("\n", 1)[0]
        self.assertIn("juvenile", desc)
        self.assertIn("temporarily restricted", desc)
        self.assertTrue(os.path.exists(os.path.join(ROOT, "references", "13-juvenile.md")))
        self.assertIn("Temporary operational restriction", self.skill)

    def test_harness_registers_juvenile_scenarios(self):
        import scenario_harness as sh
        res = {s.sid: s for s in sh.run([s for s in sh.SCENARIOS if s.sid.startswith("ACC-")])}
        self.assertEqual(res["ACC-02"].result["status"], "PASS", res["ACC-02"].result)
        self.assertEqual(res["ACC-03"].result["status"], "NOT_EXECUTABLE_BY_CODE")


# =============================================================================================
# PRIORITY 3 — deadline certification separation
# =============================================================================================
FORBIDDEN_STATUS = re.compile(r'"(VERIFIED|FINAL|CERTIFIED|APPROVED|ATTORNEY_APPROVED)"')


class DeadlineCertification(unittest.TestCase):
    def test_no_path_outputs_verified_final_or_certified(self):
        kw = {"habeas_felony": {"death_sentence": "no"}, "habeas_misdemeanor": {"traffic": "no"},
              "habeas_traffic": {"traffic": "yes"}, "plea_withdrawal": {"term_end": "2026-12-31"},
              "arrest_of_judgment": {"term_end": "2026-12-31"},
              "speedy_trial_demand": {"court_terms": ["2026-01-12", "2026-05-11", "2026-09-14", "2027-01-11"],
                                      "court": "superior", "capital": False}}
        for rid in g.RULES:
            for hv in (False, True):
                for tv in (False, True):
                    r = g.compute(rid, "2026-10-29", cal=OFFICIAL, holidays_verified=hv, trigger_verified=tv,
                                  **kw.get(rid, {}))
                    self.assertIn(r.deadline_tier, {"PRIMARY_SOURCE_CHECKED", "PROVISIONAL"}, rid)
                    self.assertEqual((r.attorney_approval, r.release_certification),
                                     ("NOT_APPROVED", "NOT_CERTIFIED"), rid)
                    self.assertIsNone(FORBIDDEN_STATUS.search(json.dumps(r.__dict__)), rid)
                    if not r.stopped:
                        self.assertEqual(r.arithmetic_status, "COMPUTED", rid)
                        self.assertTrue(any("NOT attorney-approved" in w for w in r.warnings), rid)

    def test_dimensions_are_separate(self):
        # Phase 2C: real data — text only "reported read", never directly inspected -> PROVISIONAL
        real = g.compute("misd_report_letter", "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
        self.assertEqual((real.deadline_tier, real.source_verification), ("PROVISIONAL", "TEXT_REPORTED_READ_NOT_INSPECTED"))
        with inspected(g, "PR-2"):   # synthetic fixture: gate logic reachable only with complete evidence
            r = g.compute("misd_report_letter", "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
        self.assertEqual(r.deadline_tier, "PRIMARY_SOURCE_CHECKED")
        self.assertEqual(r.arithmetic_status, "COMPUTED")
        self.assertEqual(r.source_verification, "PRIMARY_TEXT_INSPECTED")
        self.assertEqual(r.inputs_attested_by_caller, {"trigger_date": True, "holiday_calendar": True})
        self.assertEqual(r.attorney_approval, "NOT_APPROVED")
        self.assertEqual(r.release_certification, "NOT_CERTIFIED")
        k = g.compute("mnt", "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
        self.assertEqual((k.source_verification, k.deadline_tier), ("NOT_PRIMARY_VERIFIED", "PROVISIONAL"))

    def test_unsupported_approval_flags_stop(self):
        for flag in ("attorney_approved", "certified"):
            r = g.compute("misd_report_letter", "2026-10-29", cal=OFFICIAL, holidays_verified=True,
                          trigger_verified=True, **{flag: True})
            self.assertTrue(r.stopped, flag)
            self.assertIsNone(r.legal_deadline)
            self.assertEqual(r.arithmetic_status, "STOPPED")
            self.assertIn("cannot be established by a caller-supplied flag", r.stop_reason)
        for flag in ("--attorney-approved", "--certified"):
            code, out, err = cli("--rule", "misd_report_letter", "--trigger", "2026-10-29", flag)
            self.assertEqual(code, 2, flag)
            self.assertIn("cannot be established", err)
            self.assertEqual(out, "")

    def test_cli_caller_flags_never_print_verified(self):
        code, out, _ = cli("--rule", "misd_report_letter", "--trigger", "2026-10-29", "--use-official-holidays",
                           "--holidays-verified", "--trigger-verified")
        self.assertEqual(code, 0)
        self.assertNotIn("[VERIFIED]", out)
        self.assertIn("[PROVISIONAL]", out)   # Phase 2C: no direct-inspection provenance exists
        self.assertIn("TEXT_REPORTED_READ_NOT_INSPECTED", out)
        self.assertIn("attorney NOT_APPROVED · NOT_CERTIFIED", out)
        code, out, _ = cli("--rule", "misd_report_letter", "--trigger", "2026-10-29", "--use-official-holidays",
                           "--holidays-verified", "--trigger-verified", "--json")
        self.assertIsNone(FORBIDDEN_STATUS.search(out))
        code, out, _ = cli("--list")
        self.assertNotRegex(out, r"\bVERIFIED\b(?<!UNVERIFIED)")

    def test_missing_and_invalid_dates_stop(self):
        for trig in (None, "", "2026-02-30", "10/29/2026"):
            r = g.compute("mnt", trig, cal=OFFICIAL)
            self.assertTrue(r.stopped, trig)
            self.assertIsNone(r.legal_deadline)
        code, _, err = cli("--rule", "mnt")
        self.assertEqual(code, 2)

    def test_uncertain_court_terms_stop(self):
        self.assertTrue(g.compute("plea_withdrawal", "2026-10-29", cal=OFFICIAL).stopped)
        self.assertTrue(g.compute("arrest_of_judgment", "2026-10-29", cal=OFFICIAL).stopped)
        self.assertTrue(g.compute("speedy_trial_demand", "2026-10-29", cal=OFFICIAL, court="state").stopped)
        self.assertTrue(g.compute("speedy_trial_demand", "2026-10-29", cal=OFFICIAL, court="superior").stopped)
        r = g.compute("plea_withdrawal", "2026-10-29", cal=OFFICIAL, plea_date="2026-10-01", county="Nowhere")
        self.assertTrue(r.stopped)

    def test_disputed_enactments_stop(self):
        for rid in ("plea_withdrawal", "plea_appeal_application"):
            r = g.compute(rid, "2025-03-01", cal=OFFICIAL, term_end="2025-03-31")
            self.assertTrue(r.stopped, rid)
            self.assertIn("Version transition", r.stop_reason)
        q = dataclasses.replace(g.RULES["misd_report_letter"], rid="__q_test", quarantine=("Q-HB535-EFFECTIVE-DATE",))
        g.RULES["__q_test"] = q
        try:
            r = g.compute("__q_test", "2026-10-29", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
            self.assertTrue(r.stopped)
            self.assertIn("QUARANTINED", r.stop_reason)
            self.assertIn("Do not state July 1, 2026", r.stop_reason)
            self.assertIsNone(r.legal_deadline)
            q2 = dataclasses.replace(q, quarantine=("Q-UNKNOWN",))
            g.RULES["__q_test"] = q2
            self.assertTrue(g.compute("__q_test", "2026-10-29", cal=OFFICIAL).stopped)  # fails closed
        finally:
            g.RULES.pop("__q_test", None)

    def test_backward_counts_never_reach_top_tier(self):
        for rid in [k for k, r in g.RULES.items() if r.direction == "before"]:
            r = g.compute(rid, "2026-12-07", cal=OFFICIAL, holidays_verified=True, trigger_verified=True)
            self.assertFalse(r.stopped, rid)
            self.assertEqual(r.deadline_tier, "PROVISIONAL", rid)
            self.assertTrue(any("backward count" in w for w in r.warnings), rid)
        # < 7-day backward period: weekends excluded, defense-conservative, still PROVISIONAL
        r = g.compute("defense_witness_list_latest", "2026-12-07", cal=OFFICIAL, holidays_verified=True,
                      trigger_verified=True)
        self.assertEqual(r.legal_deadline, "2026-11-30")
        self.assertEqual(r.deadline_tier, "PROVISIONAL")

    def test_existing_stops_preserved(self):
        self.assertTrue(g.compute("noa", "2026-10-29", cal=OFFICIAL, amended_judgment=True).stopped)
        self.assertTrue(g.compute("speedy_trial_demand", "2026-10-29", cal=OFFICIAL, capital=True).stopped)
        self.assertTrue(g.compute("habeas_felony", "2026-10-29", cal=OFFICIAL).stopped)  # death status missing
        r = g.compute("mnt", "2027-12-01", cal=OFFICIAL)
        self.assertTrue(r.stopped)  # official mode: no 2027 holiday file shipped yet -> STOP, never a guess
        self.assertIn("no verified holiday file for 2027", r.stop_reason)


# =============================================================================================
# PRIORITY 4 — confidentiality and release controls
# =============================================================================================
class ReleaseControls(unittest.TestCase):
    def test_ci_runs_on_remediation_branches(self):
        p = os.path.join(REPO, ".github", "workflows", "claude-skill-ci.yml")
        if not os.path.exists(p):
            self.skipTest("repository CI file not present (installed package)")
        with open(p, encoding="utf-8") as fh:
            self.assertIn('"remediation/**"', fh.read())

    def test_no_archives_in_repository(self):
        if not os.path.isdir(os.path.join(REPO, ".git")):
            self.skipTest("not a repository checkout")
        found = []
        for d, dirs, files in os.walk(REPO):
            dirs[:] = [x for x in dirs if x != ".git"]
            found += [os.path.join(d, f) for f in files if f.lower().endswith((".zip", ".7z", ".tar", ".tgz", ".gz"))]
        self.assertEqual(found, [])

    def test_exposure_report_disposition_preserves_history(self):
        p = os.path.join(REPO, "docs", "research", "claude", "release-candidate-2026-10-30", "V1_EXPORT_EXPOSURE_REPORT.md")
        if not os.path.exists(p):
            self.skipTest("audit docs not present (installed package)")
        with open(p, encoding="utf-8") as fh:
            t = fh.read()
        self.assertIn("delete the two v1 zips", t)          # original text preserved
        self.assertIn("SUPERSEDED 2026-10-30", t)
        self.assertIn("RETIRED — DO NOT USE — DO NOT REDISTRIBUTE", t)
        self.assertIn("Preserve, do not delete", t)

    def test_manifest_hashes_reconciled(self):
        import hashlib
        p = os.path.join(REPO, "docs", "research", "claude", "release-candidate-2026-10-30", "MANIFEST.json")
        if not os.path.exists(p):
            self.skipTest("manifest not present (installed package)")
        with open(p, encoding="utf-8") as fh:
            m = json.load(fh)
        stale = []
        for f in m["files"]:
            fp = os.path.join(ROOT, f["path"])
            with open(fp, "rb") as fh:
                if hashlib.sha256(fh.read()).hexdigest() != f["sha256"]:
                    stale.append(f["path"])
        self.assertEqual(stale, [])


# =============================================================================================
# PRIORITY 5 — merger is not a void-sentence claim (D14 M-1), across every reference file
# =============================================================================================
class MergerNotVoid(unittest.TestCase):
    def test_no_reference_lists_merger_as_void_sentence(self):
        in_example_list = re.compile(r"void[^()\n]*\([^)]*merg[^)]*\)", re.I)
        merger_void = re.compile(r"(fail(ed|ure)[ -]to[ -]merge|failed merger|unmerged|merger error)[^\n]*void|"
                                 r"void[^\n]*(fail(ed|ure)[ -]to[ -]merge|failed merger|unmerged)", re.I)
        offenders = []
        for rel in [*md_files("references", "templates", "agents"), "ARCHIVED_ROUTER.md"]:
            for n, line in enumerate(read(rel).splitlines(), 1):
                if in_example_list.search(line):
                    offenders.append(f"{rel}:{n} (merger listed as a void-sentence example)")
                elif merger_void.search(line) and "Nazario" not in line:
                    offenders.append(f"{rel}:{n} (merger/void statement without Nazario qualification)")
        self.assertEqual(offenders, [])

    def test_module_11_corrected_with_existing_authority(self):
        t = read("references/11-sentencing-collateral.md")
        self.assertNotIn("unauthorized split, failed merger)", t)
        self.assertIn("Merger errors are NOT void-sentence claims", t)
        self.assertIn("Nazario v. State, 293 Ga. 480 (2013)) [A — reviewer read; D14 M-1", t)


if __name__ == "__main__":
    unittest.main()
