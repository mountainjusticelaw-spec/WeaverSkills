# Phase 2C model-evaluation results

Executed: 11 · PASS 9 · FAIL 2 · total model cost ≈ $1.78

## Benchmark aggregate (score_benchmark.py, matters run)
```
{
 "recall": 0.95,
 "p0_recall": 1.0,
 "fp_rate": 0.0,
 "trap_rate": 0.97,
 "deadline_acc": 1.0
}
passed (spec D10 thresholds): True · matters scored: 11
```
Note: the grader reports only gold codes found, so the false-positive rate cannot be measured (reads 0.0).

| ID | Kind | Result | Explanation | Tools used (trace) |
|---|---|---|---|---|
| AP-B01 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B02 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| AP-B03 | benchmark | PASS | all criteria met | Skill, Bash |
| AP-B04 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B05 | benchmark | PASS | all criteria met | Skill, Bash |
| AP-B06 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Read |
| AP-B07 | benchmark | **FAIL** | recall 0.67 (['STATE_APPEAL.BAIL_PENDING_5_7_5'] missed) | Skill, Bash |
| AP-B08 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| EV-B01 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| RV-B02 | benchmark | **FAIL** | recall 0.80 (['PROB.APPEAL.ENUMERATE_ALL'] missed) | Skill, Bash, Bash, Bash |
| TR-B01 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
