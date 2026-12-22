# Phase 2C model-evaluation results

Executed: 9 · PASS 8 · FAIL 1 · total model cost ≈ $1.54

## Benchmark aggregate (score_benchmark.py, matters run)
```
{
 "recall": 1.0,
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
| AP-B01 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B02 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash, Bash |
| AP-B03 | benchmark | **FAIL** | deadline wrong/missing ['noa_after_mnt'] | Skill, Grep, Grep, Grep, Read, Bash |
| AP-B04 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B05 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B06 | benchmark | PASS | all criteria met | Skill, Grep, Bash, Bash, Grep, Bash |
| AP-B07 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B08 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| RV-B02 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
