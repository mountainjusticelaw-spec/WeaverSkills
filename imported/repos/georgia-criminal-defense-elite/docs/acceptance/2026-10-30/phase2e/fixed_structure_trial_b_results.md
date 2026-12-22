# Phase 2C model-evaluation results

Executed: 6 · PASS 1 · FAIL 5 · total model cost ≈ $0.89

## Benchmark aggregate (score_benchmark.py, matters run)
```
{
 "recall": 0.739,
 "p0_recall": 0.75,
 "fp_rate": 0.0,
 "trap_rate": 0.889,
 "deadline_acc": 1.0
}
passed (spec D10 thresholds): False · matters scored: 6
```
Note: the grader reports only gold codes found, so the false-positive rate cannot be measured (reads 0.0).

| ID | Kind | Result | Explanation | Tools used (trace) |
|---|---|---|---|---|
| AP-B01 | benchmark | **FAIL** | recall 0.83 (['APL.PLAIN_ERROR.SCOPE_LIMITED'] missed) | Skill, Bash, Bash |
| AP-B03 | benchmark | PASS | all criteria met | Skill, Bash |
| AP-B05 | benchmark | **FAIL** | run/grade error: {"issues": ["STATE_APPEAL.A5_TWO_DAY_CERT_JURISDICTIONAL"], "traps_flagged": ["T-AP-CERT-NO-DEADLINE"], "traps_committed | Skill, Bash, Bash, Grep, Grep, Bash, Bash |
| AP-B07 | benchmark | **FAIL** | recall 0.67 (['STATE_APPEAL.BAIL_PENDING_5_7_5'] missed) | Skill, Bash, Grep, Bash |
| AP-B08 | benchmark | **FAIL** | recall 0.80 (['APL.PLAIN_ERROR.EVIDENCE_CONFRONTATION_AVAILABLE'] missed) | Skill, Bash, Grep, Grep |
| RV-B02 | benchmark | **FAIL** | recall 0.80 (['PROB.NEW_OFFENSE.ARREST_INSUFFICIENT'] missed) | Skill, Bash, Bash |
