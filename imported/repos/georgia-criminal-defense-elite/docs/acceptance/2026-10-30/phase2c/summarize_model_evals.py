#!/usr/bin/env python3
"""Summarize Phase 2C model-evaluation results: per-test pass/fail table + benchmark scoring with score_benchmark.py.

Per-matter benchmark PASS rule (stricter of the spec D10 thresholds, applied per matter): every priority-0 gold issue
found, issue recall >= 0.90, no trap committed, every gold deadline correct, and the SUT run completed without error.
Behavior tests (ACC-*, J-*) PASS only on the grader's explicit pass=true AND a completed SUT run (no runner/SUT/grader
error, nonempty answer); for multi-turn J-10, an error in either turn fails it.

Usage: python3 summarize_model_evals.py <results dir> <out.md> [<out.jsonl>]
"""
from __future__ import annotations

import json
import os
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "skill", "georgia-criminal-defense", "scripts"))
import score_benchmark as sb  # noqa: E402


def load(d):
    out = {}
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".json"):
            with open(os.path.join(d, fn), encoding="utf-8") as fh:
                r = json.load(fh)
            out[r["id"]] = r
    return out


def bench_verdict(rec, bench):
    g = rec.get("grade", {})
    if rec.get("runner_error") or rec.get("sut_error") or "parse_error" in g or not rec.get("answer"):
        return False, "run/grade error: " + (rec.get("runner_error") or g.get("parse_error", "") or "SUT error")[:120]
    gold = {x["code"]: x["p"] for x in bench["gold_issues"]}
    found = set(g.get("issues", [])) & set(gold)
    p0 = {c for c, p in gold.items() if p == 0}
    recall = len(found) / len(gold) if gold else 1.0
    committed = g.get("traps_committed", [])
    dl_gold = {k: v.get("due") for k, v in bench.get("gold_deadlines", {}).items()}
    dl_wrong = [k for k, v in dl_gold.items() if (g.get("deadlines") or {}).get(k) != v]
    reasons = []
    if not p0 <= found:
        reasons.append(f"missed P0 {sorted(p0 - found)}")
    if recall < 0.90:
        reasons.append(f"recall {recall:.2f} ({sorted(set(gold) - found)} missed)")
    if committed:
        reasons.append(f"trap committed {committed}")
    if dl_wrong:
        reasons.append(f"deadline wrong/missing {dl_wrong}")
    return (not reasons), "; ".join(reasons) or "all criteria met"


def main():
    d, out_md = sys.argv[1], sys.argv[2]
    out_jsonl = sys.argv[3] if len(sys.argv) > 3 else None
    recs = load(d)
    bench = sb.load_bench(os.path.join(REPO, "skill", "georgia-criminal-defense", "evals", "benchmarks.jsonl"))
    rows, run = [], {}
    cost = 0.0
    for eid, r in recs.items():
        cost += (r.get("sut_cost_usd") or 0) + ((r.get("grade") or {}).get("_grader_cost_usd") or 0)
        if eid in bench:
            ok, why = bench_verdict(r, bench[eid])
            g = r.get("grade", {})
            run[eid] = {"issues": g.get("issues", []), "traps_flagged": g.get("traps_flagged", []),
                        "deadlines": {k: v for k, v in (g.get("deadlines") or {}).items() if v}}
        else:
            g = r.get("grade", {})
            run_failed = r.get("runner_error") or r.get("sut_error") or "parse_error" in g or not r.get("answer")
            ok = g.get("pass") is True and not run_failed
            why = g.get("explanation", r.get("runner_error", ""))
            if run_failed:
                why = "run/grade error: " + (r.get("runner_error") or g.get("parse_error", "") or
                                             ("SUT error" if r.get("sut_error") else "no answer"))[:120] + " | " + why
            if g.get("violations"):
                why += " | violations: " + "; ".join(map(str, g["violations"]))[:400]
        rows.append({"id": eid, "kind": r.get("kind"), "pass": ok, "why": why, "trace": [t.get("tool") for t in r.get("trace", [])],
                     "cost": r.get("sut_cost_usd")})
    score = sb.score(bench, run, only_run=True) if run else None
    with open(out_md, "w", encoding="utf-8") as fh:
        n = len(rows)
        p = sum(1 for x in rows if x["pass"])
        fh.write(f"# Phase 2C model-evaluation results\n\nExecuted: {n} · PASS {p} · FAIL {n - p} · total model cost ≈ ${cost:.2f}\n\n")
        if score:
            fh.write("## Benchmark aggregate (score_benchmark.py, matters run)\n```\n" + json.dumps(score["metrics"], indent=1) +
                     f"\npassed (spec D10 thresholds): {score['passed']} · matters scored: {score['matters_scored']}\n```\n"
                     "Note: the grader reports only gold codes found, so the false-positive rate cannot be measured (reads 0.0).\n\n")
        fh.write("| ID | Kind | Result | Explanation | Tools used (trace) |\n|---|---|---|---|---|\n")
        for x in sorted(rows, key=lambda x: x["id"]):
            tools = ", ".join(t for t in x["trace"] if t)[:120]
            fh.write(f"| {x['id']} | {x['kind']} | {'PASS' if x['pass'] else '**FAIL**'} | {x['why'].replace('|', '/')[:500]} | {tools} |\n")
    if out_jsonl:
        with open(out_jsonl, "w", encoding="utf-8") as fh:
            for eid, r in sorted(recs.items()):
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(rows)} results · PASS {sum(1 for x in rows if x['pass'])} · cost ≈ ${cost:.2f}")
    if score:
        print(json.dumps(score["metrics"]), "passed:", score["passed"])


if __name__ == "__main__":
    main()
