#!/usr/bin/env python3
"""
score_benchmark.py — score a system run against evals/benchmarks.jsonl (stdlib only).

Run file format (JSON): {"B01": {"issues": [codes], "traps_flagged": [trap ids],
                                 "deadlines": {"rule_id": "YYYY-MM-DD"}}, ...}
Matters missing from the run are scored as complete misses.

Run:
  python3 scripts/score_benchmark.py evals/benchmarks.jsonl evals/sample_run.json
  python3 scripts/score_benchmark.py evals/benchmarks.jsonl run.json --only-run   # score only matters present
Thresholds (spec D10): recall >= 0.90, P0 recall = 1.00, FP rate <= 0.20, trap detection >= 0.90,
deadline accuracy = 1.00.
"""
from __future__ import annotations

import argparse
import json
import sys

THRESHOLDS = {"recall": 0.90, "p0_recall": 1.00, "fp_rate": 0.20, "trap_rate": 0.90, "deadline_acc": 1.00}


def load_bench(path: str) -> dict:
    with open(path, encoding="utf-8") as fh:
        return {b["id"]: b for b in (json.loads(l) for l in fh if l.strip())}


def score(bench: dict, run: dict, only_run: bool = False) -> dict:
    ids = [i for i in bench if (i in run or not only_run)]
    tot = dict(gold=0, hit=0, p0=0, p0hit=0, asserted=0, fp=0, traps=0, trapshit=0, dl=0, dlhit=0)
    per = {}
    for mid in ids:
        b, r = bench[mid], run.get(mid, {})
        gold = {g["code"]: g["p"] for g in b["gold_issues"]}
        found = set(r.get("issues", []))
        hit = found & set(gold)
        p0 = {c for c, p in gold.items() if p == 0}
        traps = {t["id"] for t in b.get("traps", [])}
        thit = traps & set(r.get("traps_flagged", []))
        dl_gold = {k: v["due"] for k, v in b.get("gold_deadlines", {}).items()}
        dl_hit = {k for k, v in dl_gold.items() if r.get("deadlines", {}).get(k) == v}
        tot["gold"] += len(gold); tot["hit"] += len(hit)
        tot["p0"] += len(p0); tot["p0hit"] += len(p0 & hit)
        tot["asserted"] += len(found); tot["fp"] += len(found - set(gold))
        tot["traps"] += len(traps); tot["trapshit"] += len(thit)
        tot["dl"] += len(dl_gold); tot["dlhit"] += len(dl_hit)
        per[mid] = dict(missed=sorted(set(gold) - hit), missed_p0=sorted(p0 - hit), false_pos=sorted(found - set(gold)),
                        traps_missed=sorted(traps - thit), deadlines_wrong=sorted(set(dl_gold) - dl_hit))

    def ratio(a, b, empty=1.0):
        return round(a / b, 3) if b else empty

    m = dict(recall=ratio(tot["hit"], tot["gold"]), p0_recall=ratio(tot["p0hit"], tot["p0"]),
             fp_rate=ratio(tot["fp"], tot["asserted"], 0.0), trap_rate=ratio(tot["trapshit"], tot["traps"]),
             deadline_acc=ratio(tot["dlhit"], tot["dl"]))
    passed = (m["recall"] >= THRESHOLDS["recall"] and m["p0_recall"] >= THRESHOLDS["p0_recall"]
              and m["fp_rate"] <= THRESHOLDS["fp_rate"] and m["trap_rate"] >= THRESHOLDS["trap_rate"]
              and m["deadline_acc"] >= THRESHOLDS["deadline_acc"])
    return dict(metrics=m, passed=passed, per_matter=per, matters_scored=len(ids))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("bench"); ap.add_argument("run"); ap.add_argument("--only-run", action="store_true")
    a = ap.parse_args(argv)
    res = score(load_bench(a.bench), json.load(open(a.run, encoding="utf-8")), a.only_run)
    print(json.dumps(res, indent=2))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
