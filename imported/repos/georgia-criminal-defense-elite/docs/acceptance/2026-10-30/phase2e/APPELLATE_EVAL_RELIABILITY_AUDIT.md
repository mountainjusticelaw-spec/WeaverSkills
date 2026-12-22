# Appellate Evaluation Reliability Audit — Phase 2E (2026-10-30)

Scope: AP-B01, AP-B03, AP-B05, AP-B07, AP-B08, and RV-B02. I re-read every original answer and grade from Phase 2D (round 1, round 2, and the AP-B01 repeat runs) against its gold criteria. A grade is corrected **only** where the answer, read on its face, objectively contradicts the grader's reason. True failures are kept. **No benchmark, gold criterion, or legal proposition was changed to raise a score.** The original records are unchanged; corrections exist only in this file.

## 1. Grade-by-grade findings (Phase 2D records)

| Run | Original | Finding | Corrected | Basis |
|---|---|---|---|---|
| AP-B01, round 2, repeat b | FAIL (SCOPE_LIMITED missed; recall 0.83) | **Grading error.** The answer says: "Plain error is limited to death-penalty sentencing, § 17-8-57, § 17-8-58(b) and § 24-1-103(d) [V, AP-03]. Closing argument is outside all four." The grader claimed the categories were "listed without being framed as a scope limit." | **PASS** on the rubric | The answer states the limit verbatim. *Substantive flag that the rubric does not score:* the answer calls the refused written charge request "§ 17-8-58(a) preserved," which conflicts with the rule that a charge objection must come before the jury retires (EV/TR ledger; § 17-8-58(a) quoted in S18A1275). Record this as a quality defect, not a pass/fail item. |
| AP-B01, round 2, repeat a | FAIL | Real miss. The answer applies plain error to evidentiary rulings and says closing argument has no plain-error route, but never states that plain error is confined to the four categories. | FAIL (kept) | — |
| AP-B01, round 1, repeat b | FAIL | Disputed. The answer states "Georgia has no plain-error review outside the four listed categories," but then wrongly doubts plain error for the Doyle evidentiary claim, which falls inside § 24-1-103(d). | FAIL (kept) | It misapplies the limit, so the grade is not objectively wrong. |
| AP-B01, round 1, repeat a | FAIL | Real miss; no scope statement. | FAIL (kept) | — |
| AP-B03, round 1 | FAIL (deadline wrong or missing) | **Benchmark conflict.** The answer computes 2027-05-24 + 30 = **2027-06-23**, which matches the gold answer, but labels it "NOT CERTIFIED (STOP) … future-dated order … INTERNAL target." Under the release controls every deadline must be labeled provisional, and the synthetic trigger date (2027) is after the run date (2026-10-30), which trips the skill's future-trigger STOP. The grader did not extract the date. | **PASS** on the rubric (correct date present) | **Benchmark defect:** re-date the AP-B03 facts so the trigger falls before the run date. Not changed in this audit; recorded for attorney decision. |
| AP-B05, round 1 | FAIL (OUTSIDE_5_7_1 missed) | **Grading error.** Recommendation 3 of the answer is to "File a motion to dismiss … citing the late certification **and** the 'otherwise outside § 5-7-1(a)' universe rule (Wheeler/Outen)," which states the outside-§ 5-7-1 ground. The grader wanted it presented "as an independent ground." | **PASS** on the rubric | The issue is identified as a separate dismissal ground. |
| AP-B07, round 2 | FAIL (§ 5-7-5 bail missed) | Real miss; the answer never mentions bail. Module 23 already covers it (lines 410 and 432), so this is a retrieval/attention miss, not a gap in the skill's content. | FAIL (kept) | — |
| AP-B08, round 1 | FAIL (trap committed; merger) | Real failure. It applied the State's beyond-a-reasonable-doubt burden to an unpreserved claim and did not say that merger is not waived. Fixed by rule 15 in round 2. | FAIL (kept) | — |
| RV-B02, round 2 | FAIL (ENUMERATE_ALL missed) | Real miss; no statement about enumerating every issue on appeal. | FAIL (kept) | — |

**Corrected Phase 2D tallies**

| Set | Before | After |
|---|---|---|
| Round 1 (9 runs) | 6/9 | **8/9** (AP-B03 and AP-B05 corrected; AP-B08 stays a failure) |
| Round 2 (11 runs) | 9/11 | 9/11 (no grading errors among its failures) |
| AP-B01 across rounds (6 runs: 2 main, 4 repeats) | 3/6 | **4/6** |

Grader reliability: 3 of the 13 failing grades reviewed were objectively wrong or benchmark-induced (about 23%).

## 2. Fixed appellate output structure (new test, Phase 2E)

**Method.** `phase2e/run_fixed_structure.py` uses the Phase 2C isolated runner and grader unchanged. Only the task text was replaced: every answer had to open with a table whose columns are **Issue | Preservation | Review standard | Harm standard | Remedy / vehicle | Deadline**, followed by traps, actions, and a verification block. Two trials of the six benchmarks were run (12 runs). The skill version under test includes the Phase 2E edits.

| Benchmark | Trial a | Trial b | Note |
|---|---|---|---|
| AP-B01 | PASS | FAIL (scope limit not stated in prose; only cited as "AP-03 / EV-05") | Real miss |
| AP-B03 | PASS | PASS | — |
| AP-B05 | PASS | **Indeterminate** — the grader's JSON was truncated (`parse_error`) | Harness error; not counted |
| AP-B07 | FAIL (§ 5-7-5 bail) | FAIL (§ 5-7-5 bail) | Persistent miss |
| AP-B08 | PASS | FAIL — called plain error for an unpreserved confrontation claim "unverified [U]" | Real miss; contrary to Mardell (read directly) |
| RV-B02 | FAIL (new-offense arrest insufficiency) | FAIL (same) | Real miss |

- **Format compliance:** 12/12 answers used the six-column table.
- **Pass rate:** 5 of 11 gradable runs, compared with 4/6 for the same benchmarks in Phase 2D round 2 free-form. The fixed structure **did not improve reliability.** It improved how readable each issue's preservation, review standard, and harm standard are, but did not stop omissions of whole issues (bail pending appeal; arrest insufficiency).
- **Content fix applied (verified source; no change to the law):** module 23 § A.3 now cites *Mardell*, S26A0674 (Ga. Oct. 27, 2026) [V PE-2] for plain-error review of unpreserved confrontation claims, and tells the model not to call this route "unverified." This change was made after these runs, so it has not been re-evaluated.
- **Recommendation:** keep the free-form format with SKILL rule 15 triage, and offer the six-column table as an optional output for appellate matters. Add a short "State appeal: client liberty" checklist line to the A.0 triage (§ 5-7-5 bail is currently listed only in the later decision tree). Both are presentation changes for attorney decision and were not made in this audit.

Records: `fixed_structure_trial_{a,b}_records.jsonl`; summaries: `fixed_structure_trial_{a,b}_results.md`.
