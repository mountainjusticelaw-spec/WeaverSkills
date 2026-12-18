"""Deterministic tests for the package scripts (Gate A, package scope only).

Run from the package root:
  python3 -B -m unittest discover -s tests -v

These tests check that the scripts do what they say. They say nothing about
whether any legal analysis is correct.
"""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import filing_gate  # noqa: E402
import package_check  # noqa: E402


def good_check(checker="attorney:SYNTHETIC-REVIEWER"):
    return {"value": "PASS", "checker": checker, "evidence": "SYNTHETIC evidence", "method": "m",
            "timestamp": "2099-01-01T00:00:00-05:00", "scope": "s"}


def good_row(**over):
    row = {"id": "SYNTHETIC-R", "citation": "SYNTHETIC v. State", "use": "filing",
           "publication_status": "published", "cert_status": "none",
           "checks": {c: good_check() for c in filing_gate.CHECKS}}
    row.update(over)
    return row


class FilingGate(unittest.TestCase):
    def decide(self, row):
        return filing_gate.evaluate_row(row)

    def test_all_five_pass_published_is_allowed(self):
        self.assertEqual(self.decide(good_row())["decision"], "ALLOWED")

    def test_each_non_published_status_blocks_filing(self):
        for status in ["physical-precedent-only", "unpublished", "order-not-opinion", "no-precedential-value", "unknown"]:
            with self.subTest(status=status):
                self.assertEqual(self.decide(good_row(publication_status=status))["decision"], "BLOCKED")

    def test_cert_pending_granted_unknown_block_but_denied_allowed(self):
        for cert, expected in [("petition-pending", "BLOCKED"), ("granted", "BLOCKED"),
                               ("unknown", "BLOCKED"), ("denied", "ALLOWED"), ("none", "ALLOWED")]:
            with self.subTest(cert=cert):
                self.assertEqual(self.decide(good_row(cert_status=cert))["decision"], expected)

    def test_any_single_check_not_pass_blocks(self):
        for name in filing_gate.CHECKS:
            for value in ["FAIL", "UNKNOWN", "NEEDS REVIEW"]:
                with self.subTest(check=name, value=value):
                    row = good_row()
                    row["checks"][name]["value"] = value
                    self.assertEqual(self.decide(row)["decision"], "BLOCKED")

    def test_missing_check_blocks(self):
        row = good_row()
        del row["checks"]["treatment"]
        r = self.decide(row)
        self.assertEqual(r["decision"], "BLOCKED")
        self.assertEqual(r["checks"]["treatment"], "UNKNOWN")

    def test_single_verified_on_date_is_not_five_checks(self):
        row = good_row()
        del row["checks"]
        row["verified_on"] = "2099-01-01"
        r = self.decide(row)
        self.assertEqual(r["decision"], "BLOCKED")
        self.assertTrue(any("verified_on" in x for x in r["reasons"]))
        self.assertEqual(r["checks"]["proposition"], "UNKNOWN")

    def test_document_text_cannot_verify(self):
        # Injection seam: a PASS whose writer is the ingestion path or a document is not verification.
        for writer in ["document:SYNTHETIC-motion.pdf", "ocr:page-3", "ingestion", "model:assistant", "", "attorney:"]:
            with self.subTest(writer=writer):
                row = good_row()
                row["checks"]["identity"]["checker"] = writer
                r = self.decide(row)
                self.assertEqual(r["decision"], "BLOCKED")
                self.assertEqual(r["checks"]["identity"], "NOT VERIFIED")

    def test_judgment_checks_need_the_attorney(self):
        # Detects a gate that lets staff or a tool clear proposition or
        # applicability; authority-verification.md reserves both to George.
        for name in ["proposition", "applicability"]:
            for checker in ["tool:SYNTHETIC-matcher", "staff:SYNTHETIC-PARALEGAL", "attorney:"]:
                with self.subTest(check=name, checker=checker):
                    row = good_row()
                    row["checks"][name]["checker"] = checker
                    r = self.decide(row)
                    self.assertEqual(r["decision"], "BLOCKED")
                    self.assertEqual(r["checks"][name], "NOT VERIFIED")

    def test_staff_may_clear_mechanical_checks(self):
        row = good_row()
        for name in ["identity", "quote"]:
            row["checks"][name]["checker"] = "staff:SYNTHETIC-PARALEGAL"
        self.assertEqual(self.decide(row)["decision"], "ALLOWED")

    def test_wrong_typed_row_fields_block_without_error(self):
        # Detects TypeError from list or dict values in set-membership tests.
        for field, bad in [("use", ["filing"]), ("publication_status", ["published"]),
                           ("cert_status", {"x": 1}), ("checks", ["SYNTHETIC"])]:
            with self.subTest(field=field):
                row = good_row()
                row[field] = bad
                self.assertEqual(self.decide(row)["decision"], "BLOCKED")
        row = good_row()
        row["checks"]["identity"]["value"] = ["PASS"]
        self.assertEqual(self.decide(row)["decision"], "BLOCKED")

    def test_mechanical_checks_may_be_tool_checked(self):
        row = good_row()
        for name in ["identity", "quote"]:
            row["checks"][name]["checker"] = "tool:SYNTHETIC-tool"
        self.assertEqual(self.decide(row)["decision"], "ALLOWED")

    def test_treatment_needs_the_attorney(self):
        # Detects a gate that clears subsequent treatment on a tool's or staff's
        # say-so; authority-verification.md assigns treatment to the attorney.
        for checker in ["tool:SYNTHETIC-citator", "staff:SYNTHETIC-PARALEGAL", "attorney:"]:
            with self.subTest(checker=checker):
                row = good_row()
                row["checks"]["treatment"]["checker"] = checker
                r = self.decide(row)
                self.assertEqual(r["decision"], "BLOCKED")
                self.assertEqual(r["checks"]["treatment"], "NOT VERIFIED")

    def test_null_or_non_string_fields_count_as_missing(self):
        # Detects str(None) == "None" being accepted as evidence, a timestamp,
        # or a checker when a JSON field is null or not a string.
        for field in ["evidence", "timestamp", "checker"]:
            for bad in [None, 0, ["SYNTHETIC"]]:
                with self.subTest(field=field, value=bad):
                    row = good_row()
                    for name in filing_gate.CHECKS:
                        row["checks"][name][field] = bad
                    r = self.decide(row)
                    self.assertEqual(r["decision"], "BLOCKED")
                    self.assertTrue(all(v == "NOT VERIFIED" for v in r["checks"].values()))

    def test_pass_without_evidence_or_timestamp_blocks(self):
        for field in ["evidence", "timestamp"]:
            with self.subTest(field=field):
                row = good_row()
                row["checks"]["quote"][field] = "  "
                self.assertEqual(self.decide(row)["decision"], "BLOCKED")

    def test_imported_web_marker_is_not_evidence(self):
        row = good_row()
        row["checks"]["treatment"]["evidence"] = "good law per summary [web:27]"
        self.assertEqual(self.decide(row)["decision"], "BLOCKED")

    def test_strategy_rows_never_block(self):
        row = good_row(use="strategy", publication_status="unpublished", cert_status="petition-pending")
        self.assertEqual(self.decide(row)["decision"], "STRATEGY ONLY")

    def test_empty_and_strategy_only_tables_do_not_pass(self):
        for rows in [[], [good_row(use="strategy")]]:
            with self.subTest(rows=rows):
                results = filing_gate.evaluate_table({"rows": rows})
                self.assertEqual([r["decision"] for r in results],
                                 ["STRATEGY ONLY"] * len(rows) + ["BLOCKED"])
                self.assertIn("Filing gate: BLOCKED", filing_gate.render(results))

    def test_filing_citation_required_even_if_five_checks_pass(self):
        row = good_row()
        del row["citation"]
        self.assertEqual(self.decide(row)["decision"], "BLOCKED")
        for bad in [None, "", "  \t", 5, [], {}]:
            with self.subTest(citation=bad):
                result = self.decide(good_row(citation=bad))
                self.assertEqual(result["decision"], "BLOCKED")
                self.assertIn("citation", " ".join(result["reasons"]))

    def test_inventory_matches_repeated_citations_and_normalizes_only_whitespace(self):
        table = {"rows": [good_row(), good_row(id="SYNTHETIC-X", citation="SYNTHETIC additional")]}
        matches = [" SYNTHETIC   v.\nState ", "SYNTHETIC v. State"]
        self.assertEqual(filing_gate.evaluate_table(table, matches), filing_gate.evaluate_table(table))
        for missing in ["SYNTHETIC v State", "SYNTHETIC v. state", "SYNTHETIC v. State at 4"]:
            with self.subTest(missing=missing):
                result = filing_gate.evaluate_table(table, matches + [missing])[-1]
                self.assertEqual(result["decision"], "BLOCKED")
                self.assertIn(missing, " ".join(result["reasons"]))

    def test_strategy_row_does_not_cover_a_filing_citation(self):
        rows = [good_row(), good_row(use="strategy", id="SYNTHETIC-S", citation="SYNTHETIC other")]
        results = filing_gate.evaluate_table({"rows": rows}, ["SYNTHETIC other"])
        self.assertEqual([r["decision"] for r in results], ["ALLOWED", "STRATEGY ONLY", "BLOCKED"])

    def test_inventory_does_not_override_a_failed_check(self):
        row = good_row()
        row["checks"]["quote"]["value"] = "FAIL"
        results = filing_gate.evaluate_table({"rows": [row]}, [row["citation"]])
        self.assertEqual(results[0]["decision"], "BLOCKED")

    def test_invalid_inventory_is_an_input_error(self):
        for bad in [None, {}, "string", [], [""], ["  "], [None], [12], [[]], ["SYNTHETIC", {}]]:
            with self.subTest(inventory=bad), self.assertRaises(ValueError):
                filing_gate.evaluate_table({"rows": [good_row()]}, bad)

    def test_cli_inventory_coverage_and_empty_tables(self):
        script = ROOT / "scripts" / "filing_gate.py"
        with tempfile.TemporaryDirectory() as d:
            table = Path(d) / "table.json"
            inventory = Path(d) / "inventory.json"

            def run(*args):
                return subprocess.run([sys.executable, "-B", str(script), str(table), *args],
                                      capture_output=True, text=True)

            table.write_text(json.dumps({"rows": []}))
            self.assertEqual(run().returncode, 1)
            table.write_text(json.dumps({"rows": [good_row(use="strategy")]}))
            self.assertEqual(run("--json").returncode, 1)
            table.write_text(json.dumps({"rows": [good_row()]}))
            self.assertIn("Inventory coverage: NOT CHECKED", run().stdout)
            self.assertIn("--inventory", run("--help").stdout)
            self.assertEqual(run("--inventory").returncode, 2)
            self.assertEqual(run("--invent", str(inventory)).returncode, 2)
            option = ["--inventory", str(inventory)]
            self.assertEqual(run(*option).returncode, 2)
            for malformed in ["null", "[]", "{bad"]:
                inventory.write_text(malformed)
                self.assertEqual(run(*option).returncode, 2)
            inventory.write_text(json.dumps([good_row()["citation"]]))
            proc = run(*option)
            self.assertEqual(proc.returncode, 0)
            self.assertIn("Inventory coverage: CHECKED", proc.stdout)
            inventory.write_text(json.dumps(["SYNTHETIC missing"]))
            proc = run("--json", *option)
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(json.loads(proc.stdout)[-1]["decision"], "BLOCKED")

    def test_unlabeled_use_fails_closed_as_filing(self):
        row = good_row()
        del row["use"]
        r = self.decide(row)
        self.assertEqual(r["use"], "filing")
        self.assertEqual(r["decision"], "BLOCKED")

    def test_lowercase_pass_accepted_and_bad_value_rejected(self):
        row = good_row()
        row["checks"]["quote"]["value"] = "pass"
        self.assertEqual(self.decide(row)["decision"], "ALLOWED")
        row["checks"]["quote"]["value"] = "VERIFIED"
        self.assertEqual(self.decide(row)["decision"], "BLOCKED")

    def test_cli_exit_codes(self):
        script = ROOT / "scripts" / "filing_gate.py"
        with tempfile.TemporaryDirectory() as d:
            ok = Path(d) / "ok.json"
            ok.write_text(json.dumps({"rows": [good_row()]}))
            bad = Path(d) / "bad.json"
            bad.write_text(json.dumps({"rows": [good_row(publication_status="unpublished")]}))
            broken = Path(d) / "broken.json"
            broken.write_text("{not json")
            run = lambda p: subprocess.run([sys.executable, "-B", str(script), str(p)], capture_output=True, text=True)
            self.assertEqual(run(ok).returncode, 0)
            self.assertEqual(run(bad).returncode, 1)
            self.assertEqual(run(broken).returncode, 2)
            # Detects malformed top-level JSON escaping as a traceback
            # instead of the documented input-error exit 2.
            for i, text in enumerate(["[]", "null", "42", '"rows"', '{"rows": {}}']):
                odd = Path(d) / f"odd{i}.json"
                odd.write_text(text)
                proc = run(odd)
                self.assertEqual(proc.returncode, 2, text)
                self.assertNotIn("Traceback", proc.stderr, text)
            self.assertEqual(run(Path(d) / "missing.json").returncode, 2)

    def test_bundled_example_table(self):
        table = json.loads((ROOT / "assets" / "templates" / "authority-table.json").read_text())
        results = {r["id"]: r["decision"] for r in filing_gate.evaluate_table(table)}
        self.assertEqual(results, {"SYNTHETIC-AR-01": "ALLOWED", "SYNTHETIC-AR-02": "STRATEGY ONLY"})


class PackageCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.pkg = Path(self.tmp.name) / package_check.NAME
        shutil.copytree(ROOT, self.pkg, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

    def tearDown(self):
        self.tmp.cleanup()

    def test_shipped_package_is_clean(self):
        self.assertEqual(package_check.check(self.pkg), [])

    def test_hub_over_ceiling_fails(self):
        hub = self.pkg / "SKILL.md"
        hub.write_text(hub.read_text() + "x" * 4000)
        self.assertTrue(any("ceiling" in p for p in package_check.check(self.pkg)))

    def test_broken_link_fails(self):
        (self.pkg / "references" / "deadlines.md").unlink()
        self.assertTrue(any("broken link" in p for p in package_check.check(self.pkg)))

    def test_missing_module_section_fails(self):
        m = self.pkg / "references" / "modules" / "als.md"
        m.write_text(m.read_text().replace("## Red flags", "## Warnings"))
        self.assertTrue(any("als.md: missing section 'Red flags'" in p for p in package_check.check(self.pkg)))

    def test_unlisted_module_fails(self):
        src = self.pkg / "references" / "modules" / "als.md"
        shutil.copy(src, src.with_name("extra.md"))
        self.assertTrue(any("extra.md: not listed" in p for p in package_check.check(self.pkg)))

    def test_runtime_file_fails(self):
        (self.pkg / "matter.sqlite").write_text("")
        self.assertTrue(any("forbidden file" in p for p in package_check.check(self.pkg)))

    def test_wrong_name_fails(self):
        hub = self.pkg / "SKILL.md"
        hub.write_text(hub.read_text().replace("name: georgia-criminal-defense-elite", "name: ga-elite", 1))
        self.assertTrue(any("frontmatter name" in p for p in package_check.check(self.pkg)))

    def test_unquoted_description_fails(self):
        hub = self.pkg / "SKILL.md"
        t = hub.read_text()
        start = t.index('description: "') + len("description: ")
        hub.write_text(t[:start] + t[start + 1:].replace('"\n---', "\n---", 1))
        self.assertTrue(any("double-quoted" in p for p in package_check.check(self.pkg)))

    def test_missing_supersession_name_fails(self):
        hub = self.pkg / "SKILL.md"
        hub.write_text(hub.read_text().replace("ga-criminal-defense-apex", "another skill"))
        self.assertTrue(any("ga-criminal-defense-apex" in p for p in package_check.check(self.pkg)))

    def test_unlabeled_scenario_fails(self):
        m = self.pkg / "references" / "modules" / "drugs.md"
        m.write_text(m.read_text().replace("SYNTHETIC-DRUG-01", "Example"))
        self.assertTrue(any("drugs.md: synthetic scenario" in p for p in package_check.check(self.pkg)))


if __name__ == "__main__":
    unittest.main()
