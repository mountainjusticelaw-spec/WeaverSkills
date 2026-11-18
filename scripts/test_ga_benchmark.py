"""Checks for the Georgia legal-answer benchmark (benchmarks/georgia-legal-answers).

Validates the question set's structure and verification fields, confirms the vendored scorer
matches its recorded hashes, and runs the scorer on the synthetic sample answers.
Standard library only.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BENCH = ROOT / "benchmarks" / "georgia-legal-answers"
GOLDEN = BENCH / "data" / "ga_golden.jsonl"
SAMPLES = BENCH / "examples" / "sample_answers.jsonl"
SCORING = BENCH / "scoring"

REQUIRED = ["id", "question", "country_code", "us_states", "area", "must_include",
            "must_not_include", "expected_authorities", "notes", "tranche",
            "verification_status", "ledger_ref", "source_files", "verified_by", "verified_on"]
STATUSES = {"needs-attorney-verification", "verified-by-attorney", "upstream-unverified", "retired"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Client details must never appear in a question. Docket-shaped strings are the checkable part.
DOCKET = re.compile(r"\b(SU[A-Z]{1,2}\d{6,}|\d{4}SU(CR|CV)\d{3,}|\d{2,4}-?C[RV]-?\d{3,})\b")


def load(path: Path) -> list[dict]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.lstrip().startswith("#"):
            rows.append(json.loads(line))
    return rows


def load_scorer():
    spec = importlib.util.spec_from_file_location("ga_bench_score", SCORING / "score.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GeorgiaBenchmarkTests(unittest.TestCase):
    def test_golden_items_are_well_formed(self):
        rows = load(GOLDEN)
        self.assertGreaterEqual(len(rows), 1)
        ids = [r.get("id") for r in rows]
        self.assertEqual(len(ids), len(set(ids)), "duplicate ids")
        for r in rows:
            with self.subTest(item=r.get("id")):
                missing = [f for f in REQUIRED if f not in r]
                self.assertEqual(missing, [], f"missing fields {missing}")
                self.assertEqual(r["us_states"], ["ga"])
                self.assertTrue(r["must_include"], "must_include is empty")
                self.assertIn(r["verification_status"], STATUSES)
                self.assertIsNone(DOCKET.search(r["question"]), "docket-shaped string in question")

    def test_verified_items_name_who_and_when(self):
        for r in load(GOLDEN):
            with self.subTest(item=r["id"]):
                if r["verification_status"] == "verified-by-attorney":
                    self.assertTrue(r["verified_by"], "verified_by required")
                    self.assertTrue(r["verified_on"] and DATE.match(r["verified_on"]), "verified_on YYYY-MM-DD")
                else:
                    self.assertIsNone(r["verified_on"], "verified_on set on an unverified item")

    def test_vendored_scorer_matches_recorded_hashes(self):
        record = (SCORING / "UPSTREAM.md").read_text(encoding="utf-8")
        for name in ("score.py", "deterministic_citation.py", "judge_prompt.md"):
            with self.subTest(file=name):
                digest = hashlib.sha256((SCORING / name).read_bytes()).hexdigest()
                self.assertIn(digest, record, f"{name} changed without updating UPSTREAM.md")

    def test_bracketed_code_section_is_not_a_citation(self):
        scorer = load_scorer()
        self.assertEqual(scorer.citation_numbers("Under [9-11-41] the window closes [1]."), [1])
        self.assertEqual(scorer.citation_numbers("See [9-11-41(a)] and [2]."), [2])
        self.assertEqual(scorer.citation_numbers("[1-3] and [2,4]"), [1, 2, 3, 2, 4])
        item = {r["id"]: r for r in load(GOLDEN)}["ga_voluntary_dismissal_window"]
        result = scorer.score_deterministic(item, "O.C.G.A. [9-11-41] sets a 60 day window after the answer [1].",
                                            [{"title": "O.C.G.A. § 9-11-41", "text": "sixtieth day following the answer"}])
        self.assertEqual(result["citations_out_of_range"], 0)

    def test_scorer_passes_grounded_sample_and_flags_stale_one(self):
        scorer = load_scorer()
        golden = {r["id"]: r for r in load(GOLDEN)}
        answers = {a["id"]: a for a in load(SAMPLES)}
        good = answers["ga_voluntary_dismissal_window"]
        result = scorer.score_deterministic(golden[good["id"]], good["answer"], good["sources"])
        self.assertEqual(result["must_include_hit_ratio"], 1.0)
        self.assertEqual(result["must_not_violations"], [])
        self.assertTrue(result["expected_authority_hit"])
        bad = answers["ga_counterclaim_answer"]
        result = scorer.score_deterministic(golden[bad["id"]], bad["answer"], bad.get("sources") or [])
        self.assertLess(result["must_include_hit_ratio"], 1.0)
        self.assertIn("12(a)(1)(B)", result["must_not_violations"])


if __name__ == "__main__":
    unittest.main()
