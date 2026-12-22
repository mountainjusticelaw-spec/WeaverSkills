"""Benchmark integrity: gold deadlines must match the calculator; scorer must behave.
Run: python3 -m unittest discover -s tests -v"""
import datetime as dt
import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import ga_deadlines as g  # noqa: E402
import score_benchmark as sb  # noqa: E402

BENCH = sb.load_bench(os.path.join(ROOT, "evals", "benchmarks.jsonl"))
CAL = g.Calendar(None, None)


class GoldDeadlines(unittest.TestCase):
    def test_every_gold_deadline_matches_calculator(self):
        for mid, b in BENCH.items():
            for rule, spec in b.get("gold_deadlines", {}).items():
                kw = {}
                if "term_end" in spec:
                    kw["term_end"] = dt.date.fromisoformat(spec["term_end"])
                    kw["term_end_verified"] = True   # the benchmark facts stipulate the plea term (Phase 2B STOP otherwise)
                    kw["term_end_source"] = f"benchmark {mid} facts"   # Phase 2C: attestation needs a traceable source
                if "county" in spec:
                    kw["term_end"] = g.term_end_for(spec["county"], dt.date.fromisoformat(spec["trigger"]))
                if "plea_date" in spec:
                    kw["plea_date"] = spec["plea_date"]
                if "traffic" in spec:
                    kw["traffic"] = spec["traffic"]
                r = g.compute(rule, spec["trigger"], cal=CAL, **kw)
                self.assertFalse(r.stopped, f"{mid}/{rule}: {r.stop_reason}")
                self.assertEqual(r.legal_deadline, spec["due"], f"{mid}/{rule}")

    def test_ids_unique_and_codes_present(self):
        self.assertEqual(len(BENCH), 59)
        for b in BENCH.values():
            self.assertTrue(b["gold_issues"])
            self.assertTrue(any(i["p"] == 0 for i in b["gold_issues"]) or b["id"] in {"B02", "B04", "B05", "B06", "B07", "B08", "B13", "B18", "B20", "B21", "B22", "B23", "B24", "B25", "B26",
                                     "RV-B03", "RV-B08", "TR-B01", "TR-B02", "TR-B03", "TR-B04", "TR-B05", "TR-B06", "TR-B07", "TR-B08", "AP-B01", "AP-B08", "EV-B02", "EV-B03", "EV-B04", "EV-B05", "EV-B06", "EV-B07", "EV-B08", "EV-B09"})


class Scorer(unittest.TestCase):
    def test_perfect_run_passes(self):
        run = {m: {"issues": [i["code"] for i in b["gold_issues"]],
                   "traps_flagged": [t["id"] for t in b.get("traps", [])],
                   "deadlines": {k: v["due"] for k, v in b.get("gold_deadlines", {}).items()}}
               for m, b in BENCH.items()}
        res = sb.score(BENCH, run)
        self.assertTrue(res["passed"])
        self.assertEqual(res["metrics"]["recall"], 1.0)

    def test_missing_p0_fails(self):
        run = {m: {"issues": [i["code"] for i in b["gold_issues"] if i["p"] != 0],
                   "traps_flagged": [t["id"] for t in b.get("traps", [])],
                   "deadlines": {k: v["due"] for k, v in b.get("gold_deadlines", {}).items()}}
               for m, b in BENCH.items()}
        self.assertFalse(sb.score(BENCH, run)["passed"])

    def test_sample_run_fails_as_designed(self):
        with open(os.path.join(ROOT, "evals", "sample_run.json"), encoding="utf-8") as fh:
            run = json.load(fh)
        res = sb.score(BENCH, run, only_run=True)
        self.assertFalse(res["passed"])
        self.assertIn("SUPP.STOP.PROLONGED_RODRIGUEZ", res["per_matter"]["B01"]["false_pos"])
        self.assertIn("plea_withdrawal", res["per_matter"]["B11"]["deadlines_wrong"])


if __name__ == "__main__":
    unittest.main()
