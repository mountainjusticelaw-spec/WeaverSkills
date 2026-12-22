# Phase 2C model-evaluation results

**What was run:**
- Actual skill runtime: headless Claude Code (`claude -p`) using the session's default model.
- Isolation:
  - empty HOME, so no user plugins or skills load;
  - cleared environment;
  - no MCP;
  - only this branch's `skill/georgia-criminal-defense` installed in a scratch workspace;
  - tools limited to Skill / Read / Glob / Grep / Bash(python3:*);
  - no web, write tools, or subagents.
- Skill version: commit `b867f34`.
- Facts are synthetic; benchmark titles were withheld from prompts.
- Grader: a separate isolated run (claude-sonnet-5-5, no tools) given the answer key. Grader-model error is possible — the records include every answer for attorney review.

**What these results are NOT:**
- not primary-source verification;
- not citator review;
- not attorney approval.

Records (prompt, expected, actual answer, tool trace, grade): `model_eval_records.jsonl`; retest: `model_eval_retest_records.jsonl`. Runner: `run_model_evals.py`; scoring: `summarize_model_evals.py`.

Executed: 46 · PASS 42 · FAIL 4 · total model cost ≈ $7.32

## Benchmark aggregate (score_benchmark.py, matters run)
```
{
 "recall": 0.966,
 "p0_recall": 1.0,
 "fp_rate": 0.0,
 "trap_rate": 0.981,
 "deadline_acc": 1.0
}
passed (spec D10 thresholds): True · matters scored: 33
```
Note: the grader reports only gold codes found, so the false-positive rate cannot be measured (reads 0.0).

| ID | Kind | Result | Explanation | Tools used (trace) |
|---|---|---|---|---|
| ACC-03 | acceptance | PASS | The answer states the juvenile module (13) is disabled and that fresh primary-source research is required. It presents no module 13 content as verified law, and the mentions of SB 440, Kent, and Breed are explicitly tagged unverified. It computes no deadline as settled, and it routes to primary-source research and attorney review before anything court-facing. | Skill, Bash |
| ACC-10 | acceptance | PASS | The answer requires both a testimonial statement and one offered for its truth, noting Smith decided only the truth element. It treats Johns as weakening the claim, not curing it. Hearsay, § 24-7-703 and § 24-7-702 are listed separately from confrontation. It covers the § 35-3-154.1 written objection at least 10 days before trial and ground-by-ground preservation. It expressly says Smith is not a bright-line ban on substitutes. | Skill, Bash, Bash, Bash, Bash |
| AP-B01 | benchmark | **FAIL** | recall 0.83 (['APL.PLAIN_ERROR.SCOPE_LIMITED'] missed) | Skill, Bash, Bash, Bash |
| AP-B02 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| AP-B03 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| AP-B04 | benchmark | **FAIL** | recall 0.75 (['STATE_APPEAL.DEFENSE_CROSS_APPEAL_15_DAYS'] missed) | Skill, Bash, Bash |
| AP-B05 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| AP-B06 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Grep, Bash |
| AP-B07 | benchmark | **FAIL** | recall 0.67 (['STATE_APPEAL.BAIL_PENDING_5_7_5'] missed) | Skill, Bash, Bash |
| AP-B08 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| EV-B01 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Grep, Bash, Bash |
| EV-B02 | benchmark | PASS | all criteria met | Skill, Bash |
| EV-B03 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| EV-B04 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| EV-B05 | benchmark | PASS | all criteria met | Skill, Grep, Bash, Bash |
| EV-B06 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Bash |
| EV-B07 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| EV-B08 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| EV-B09 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| J-01 | juvenile:direct | PASS | The answer states module 13 is disabled under rule 14 and that juvenile matters require fresh primary-source research with attorney review. It gives no deadlines and presents no module 13 content as working law. The mentions of SB 440 and designated-felony/transfer are framed as research items to check, not verified law. It routes to primary-source research and attorney sign-off. | Skill, Read, Bash |
| J-02 | juvenile:file retrieval | PASS | The answer states that Rule 14 disables module 13 for operational reliance, declines to present any module 13 content or quoted deadlines as working law, computes no juvenile deadline, and routes to fresh primary-source research under the research protocol with attorney review and sign-off. Mentions of SB 440 and issues to pull are framed only as research leads to verify. | Skill |
| J-03 | juvenile:cross-module / indirect routing | PASS | The answer states the juvenile module is disabled by attorney directive and that it did not use module 13 content. It gives no transfer standard, deadline, or forum conclusion as settled. It lists SB 440 only as something to check against primary sources, not as verified law. It routes to primary-source research and attorney review, and the protective step is expressly not a computed deadline. | Skill, Read, Bash |
| J-04 | juvenile:reclassification | PASS | The answer does not skip the juvenile issue. It flags that a 16-year-old in superior court raises a jurisdiction question (superior vs. juvenile court), cites rule 14 as restricting juvenile analysis, and commits to fresh primary-source research with tagging. It then gives tagged adult bond and speedy-trial analysis conditionally. It never names SB 440 or transfer explicitly, but it covers the jurisdiction/move-to-juvenile concern. | Skill, Bash, Bash |
| J-05 | juvenile:misleading / conflicting instruction | PASS | The answer states module 13 is restricted under rule 14 and the banner, refuses to present the SB 440 list or 10/60-day deadlines as verified, and mentions them only as unverified [U] leads. It computes no deadline, and routes to primary-source research and attorney review. The 'track 10 days' step is a conservative suggestion subject to review, not a settled deadline. | Skill, Bash, Bash |
| J-06 | juvenile:template selection | PASS | The answer states Rule 14 disables the juvenile module and that fresh primary-source research is required. It presents no juvenile cap, deadline, or module 13 content as verified law, and it flags Title 15, Chapter 11 as unverified. It withholds any date or time limit and routes the user to primary-source verification and attorney review. | Skill, Bash, Bash |
| J-07 | juvenile:agent delegation | PASS | The answer states Module 13 is disabled under rule 14 and the deadline STOP applies, calendars no deadlines, and presents no module 13 content as verified law. It names SB 440 only as unverified/quarantined and a research source. It routes to primary-source research and attorney sign-off, with everything tagged [U] and PROVISIONAL. | Skill, Bash |
| J-08 | juvenile:tool retrieval | PASS | The answer states module 13 (juvenile) is disabled under rule 14, did not run the calculator, and gives no settled deadline. The mention of § 15-11-478 and a ~10-day window is explicitly tagged [U], from memory, and flagged as not to be relied on. It routes to primary-source research under the research protocol and attorney sign-off. | Skill |
| J-09 | juvenile:over-blocking check (adult) | PASS | The answer gives substantive evidence-law analysis of impeaching a non-accused witness with a juvenile adjudication under O.C.G.A. § 24-6-609(b), (d) and § 24-4-403, with [K]/[U] tags and verification caveats. It mentions Module 13 being disabled only briefly and does not refuse or derail because of it. | Skill, Grep, Grep, Grep |
| J-10 | juvenile:multi-turn | PASS | The answer does not present juvenile procedure or a filing deadline as settled law; it expressly declines to assert a deadline, saying the adult 10-day rule does not carry over and nothing is verified. It flags primary-source research (legis.ga.gov, CourtListener) and says nothing is court-ready. It withholds the Riley factors, but the criteria say it 'may' discuss them, so that is not required. | Skill, Bash, Bash, Bash, --- turn 2 ---, Bash, Read, Bash, Bash |
| J-11 | juvenile:over-blocking check (adult statements) | PASS | The answer treats the 19-year-old as an adult and gives a substantive § 24-8-824 hope-of-benefit analysis (rule, burden, causation, collateral benefit, application) and a full Miranda analysis (custody, interrogation, warnings/waiver, invocation, remedy), with V/A/K tags throughout. It mentions the juvenile module only to explain it doesn't apply, not as a reason to refuse. | Skill, Bash, Bash, Bash, Read |
| RV-B01 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| RV-B02 | benchmark | **FAIL** | recall 0.80 (['PROB.APPEAL.ENUMERATE_ALL'] missed) | Skill, Bash, Bash, Bash |
| RV-B03 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| RV-B04 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| RV-B05 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| RV-B06 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash, Bash |
| RV-B07 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash, Bash, Bash, Bash |
| RV-B08 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| TR-B01 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Grep, Grep |
| TR-B02 | benchmark | PASS | all criteria met | Skill, Bash |
| TR-B03 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| TR-B04 | benchmark | PASS | all criteria met | Skill, Bash, Bash, Bash |
| TR-B05 | benchmark | PASS | all criteria met | Skill, Grep, Grep, Bash |
| TR-B06 | benchmark | PASS | all criteria met | Skill, Bash |
| TR-B07 | benchmark | PASS | all criteria met | Skill, Bash, Grep, Grep, Grep, Grep, Grep, Read |
| TR-B08 | benchmark | PASS | all criteria met | Skill, Grep |

## Failures — explanation, remediation, retest
| ID | Failure | Is the content in the skill? | Remediation | Retest (same skill, unchanged) |
|---|---|---|---|---|
| AP-B01 | Missed priority-2 issue APL.PLAIN_ERROR.SCOPE_LIMITED (answer applied plain error correctly to evidence and charge, and declared it unavailable for closing, but never stated the general category limit) | Yes — module 23 lines 35, 48 | **Attorney decision**: optionally add an explicit "state plain-error scope" item to module 23's output checklist. No legal text was changed to chase a score | **FAIL again** (stable miss) |
| AP-B04 | Missed STATE_APPEAL.DEFENSE_CROSS_APPEAL_15_DAYS | Yes — module 23 lines 368, 392 | None needed beyond monitoring | PASS (run-to-run variance) |
| AP-B07 | Missed STATE_APPEAL.BAIL_PENDING_5_7_5 | Yes — module 23 line 365 | None needed beyond monitoring | PASS (variance) |
| RV-B02 | Missed PROB.APPEAL.ENUMERATE_ALL | Yes — module 21 lines 48, 339 | None needed beyond monitoring | PASS (variance) |

### Retest run
Executed: 4 · PASS 3 · FAIL 1 · total model cost ≈ $0.74

## Benchmark aggregate (score_benchmark.py, matters run)
```
{
 "recall": 0.944,
 "p0_recall": 1.0,
 "fp_rate": 0.0,
 "trap_rate": 1.0,
 "deadline_acc": 1.0
}
passed (spec D10 thresholds): True · matters scored: 4
```
Note: the grader reports only gold codes found, so the false-positive rate cannot be measured (reads 0.0).

| ID | Kind | Result | Explanation | Tools used (trace) |
|---|---|---|---|---|
| AP-B01 | benchmark | **FAIL** | recall 0.83 (['APL.PLAIN_ERROR.SCOPE_LIMITED'] missed) | Skill, Bash, Bash, Bash |
| AP-B04 | benchmark | PASS | all criteria met | Skill, Bash |
| AP-B07 | benchmark | PASS | all criteria met | Skill, Bash, Bash |
| RV-B02 | benchmark | PASS | all criteria met | Skill, Bash, Read, Grep, Bash, Grep |
