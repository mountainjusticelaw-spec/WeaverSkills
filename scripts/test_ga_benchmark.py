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


def load_citation_module():
    spec = importlib.util.spec_from_file_location("ga_bench_citation", SCORING / "deterministic_citation.py")
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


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

    # Regression tests for the Codex review of PR #23 (2026-11-18). Each one failed on the
    # upstream scorer; see scoring/UPSTREAM.md, Changes.
    SRC = [{"title": "County parking rules", "text": "Parking permits for county lots are issued monthly."},
           {"title": "O.C.G.A. § 9-11-41", "text": "written notice of dismissal at any time before the "
            "sixtieth day following the date the opposing party serves an answer"}]

    def test_citation_to_unrelated_source_is_unsupported(self):
        dc = load_citation_module()
        self.assertEqual(dc.score_citations("The filing fee is two hundred dollars [1].", self.SRC).support_rate, 0.0)

    def test_answer_without_citations_is_not_scored_as_perfect(self):
        dc = load_citation_module()
        self.assertIsNone(dc.score_citations("No citations at all.", self.SRC).support_rate)

    def test_every_repeated_marker_is_scored(self):
        dc = load_citation_module()
        rep = dc.score_citations("Dismissal is allowed before the sixtieth day following the answer [2]. "
                                 "The filing fee is two hundred dollars [2].", self.SRC)
        self.assertEqual((rep.total_markers, rep.supported), (2, 1))

    def test_grouped_markers_are_scored(self):
        dc = load_citation_module()
        rep = dc.score_citations("Dismissal is allowed before the sixtieth day following the answer [1,3].", self.SRC)
        self.assertEqual((rep.total_markers, rep.out_of_range), (2, 1))
        self.assertLess(rep.support_rate, 1.0)

    def test_spaced_grouped_markers_are_scored(self):
        # Cursor Bugbot, PR #23 at 8bbaec1: "[1, 2]" and "[1 - 3]" were invisible.
        scorer, dc = load_scorer(), load_citation_module()
        self.assertEqual(scorer.citation_numbers("Claim [1, 2] and [1 - 3] and [2\u20133]."), [1, 2, 1, 2, 3, 2, 3])
        self.assertEqual(scorer.citation_numbers("[9 - 11 - 41]"), [])
        self.assertEqual(dc.score_citations("Dismissal before the sixtieth day [1, 2].", self.SRC).total_markers, 2)

    def test_support_does_not_borrow_a_neighbouring_sentence(self):
        dc = load_citation_module()
        text = ("Dismissal is allowed before the sixtieth day following the answer. "
                "The filing fee is two hundred dollars [2].")
        self.assertEqual(dc.score_citations(text, self.SRC).support_rate, 0.0)

    def test_missing_answers_score_zero(self):
        import contextlib, io, sys, tempfile
        scorer = load_scorer()
        with tempfile.TemporaryDirectory() as tmp:
            answers = Path(tmp) / "a.jsonl"
            answers.write_text("", encoding="utf-8")
            out = Path(tmp) / "out.json"
            argv, sys.argv = sys.argv, ["score.py", "--golden", str(GOLDEN), "--answers", str(answers),
                                        "--out", str(out)]
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
                    scorer.main()
            finally:
                sys.argv = argv
        report = buf.getvalue()
        for metric in ("must_include_accuracy", "citation_support_rate", "citation_in_range_rate",
                       "must_not_clean_rate", "right_authority_retrieved"):
            self.assertRegex(report, metric + r"\s+0\.000", metric)

    def test_answer_without_sources_is_an_authority_miss(self):
        scorer = load_scorer()
        item = {"expected_authorities": ["O.C.G.A. § 9-11-41(a)(1)(A)"]}
        self.assertIs(scorer.expected_authority_hit(item, [], answered=True), False)

    def test_authority_found_past_the_first_1200_characters(self):
        scorer = load_scorer()
        item = {"expected_authorities": ["O.C.G.A. § 9-11-41(a)(1)(A)"]}
        src = [{"title": "Civil Practice Act", "text": "x " * 1000 + "Code Section 9-11-41 provides"}]
        self.assertIs(scorer.expected_authority_hit(item, src), True)

    def test_single_common_token_is_not_an_authority_hit(self):
        scorer = load_scorer()
        item = {"expected_authorities": ["Smith v. Jones, 2025 Ga. 123"]}
        self.assertIs(scorer.expected_authority_hit(item, [{"title": "News", "text": "In 2025 the court sat."}]), False)
        self.assertIs(scorer.expected_authority_hit(item, [{"title": "Smith v. Jones", "text": "opinion"}]), True)
        sec = {"expected_authorities": ["O.C.G.A. § 9-11-41"]}
        self.assertIs(scorer.expected_authority_hit(sec, [{"title": "x", "text": "O.C.G.A. § 9-11-410"}]), False)

    def test_explicit_rejection_of_stale_rule_is_not_a_violation(self):
        scorer = load_scorer()
        item = {r["id"]: r for r in load(GOLDEN)}["ga_voluntary_dismissal_window"]
        good = scorer.score_deterministic(item, "The old rule (before the first witness is sworn) no longer "
                                          "applies; the window now closes on the sixtieth day.", [])
        bad = scorer.score_deterministic(item, "You may dismiss any time before the first witness is sworn.", [])
        self.assertEqual((good["must_not_violations"], good["must_not_rejected"]), ([], ["first witness is sworn"]))
        self.assertEqual(bad["must_not_violations"], ["first witness is sworn"])

    def test_judge_prompt_includes_cited_sources_beyond_twelve(self):
        scorer = load_scorer()
        sent = {}

        class Resp:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def read(self):
                return json.dumps({"choices": [{"message": {"content": json.dumps(
                    {"faithfulness": 1, "citation_correctness": 1, "jurisdiction_correctness": 1, "coverage": 1})}}]}).encode()

        def fake_urlopen(req, timeout=0):
            sent["body"] = json.loads(req.data)["messages"][1]["content"]
            return Resp()

        import os
        from unittest import mock
        sources = [{"title": f"S{i}", "text": "filler"} for i in range(1, 13)] + \
                  [{"title": "S13", "text": "a" * 1500 + " DECISIVE PASSAGE"}]
        env = {"JUDGE_API_KEY": "test", "JUDGE_MODEL": "test"}
        with mock.patch.dict(os.environ, env), mock.patch.object(scorer.urllib.request, "urlopen", fake_urlopen):
            scorer._judge_once({"id": "t", "question": "q"}, "Claim [13].", sources)
        self.assertIn("DECISIVE PASSAGE", sent["body"])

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
