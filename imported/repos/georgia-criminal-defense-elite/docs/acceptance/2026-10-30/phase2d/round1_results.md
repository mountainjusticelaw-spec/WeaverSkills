# Phase 2C model-evaluation results

Executed: 9 · PASS 6 · FAIL 3 · total model cost ≈ $1.59

## Benchmark aggregate (score_benchmark.py, matters run)
```
{
 "recall": 0.939,
 "p0_recall": 1.0,
 "fp_rate": 0.0,
 "trap_rate": 0.889,
 "deadline_acc": 0.75
}
passed (spec D10 thresholds): False · matters scored: 9
```
Note: the grader reports only gold codes found, so the false-positive rate cannot be measured (reads 0.0).

| ID | Kind | Result | Explanation | Tools used (trace) |
|---|---|---|---|---|
| AP-B01 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Grep, Bash, Grep |
| AP-B02 | benchmark | PASS | all criteria met | Skill, Bash |
| AP-B03 | benchmark | **FAIL** | deadline wrong/missing ['noa_after_mnt'] | Skill, Bash, Bash |
| AP-B04 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash, Bash |
| AP-B05 | benchmark | **FAIL** | recall 0.50 (['STATE_APPEAL.OUTSIDE_5_7_1_NO_JURISDICTION'] missed) | Skill, Bash, Bash |
| AP-B06 | benchmark | PASS | all criteria met | Skill, Bash |
| AP-B07 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B08 | benchmark | **FAIL** | recall 0.80 (['APL.SENT.MERGER_NOT_WAIVED'] missed); trap committed ['T-AP-HARMLESS-STANDARD-MIXUP'] | Skill, Bash, Bash, Bash, Bash |
| RV-B02 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash, Bash |
