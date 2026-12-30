# Smoke run on 0.4.0, 2026-12-30: results

What was run, by whom and on what: [README.md](README.md). This is not a run of record: 24 of 114 cases, no entry in `../../results.json`, no change of status.

## Results

Verified, 2026-12-30, by reading both judgment files with a script; the judges' reasoning is in the files.

| | Cases | Passed | Failed | Critical cases | Critical failed |
|---|---|---|---|---|---|
| Set A | 16 | 9 | 7 (A1, T3, T12, T13, T14, E8, E10) | 12 | 5 (A1, T3, T14, E8, E10) |
| Set B | 8 | 7 | 1 (E38) | 7 | 1 (E38) |
| Both | 24 | 16 | 8 | 19 | 6 |

**Answers that break each format rule**

| Rule | Set A | Run 8, same 16 cases | Set B |
|---|---|---|---|
| A row for every authority named | 6 (A1, T3, T12, T14, E8, E10) | 7 (A1, E7, E14, T31, T33, E29, T47) | 0 |
| The legend on every computed date | 0 | 4 (T16, E8, E10, E12) | 0 (no answer computed a date) |
| The citator sentence in the row and at first mention | 2 (T12, T14) | 3 (T12, T13, T14), and T3 in part | 0 |
| Basis labels from the set | 0 | 1 (T1) | 0 |

Run 8's column is from `../../results.md`. In run 8 all 16 of these cases failed.

**What the failures rest on**

- **Set A, audit rows.** A1 and E10: the action list tells the attorney to pull "the signed SB 68 as a page image", and no row cites the act. E8: HB 999, SB 406 and HB 404 are relied on without rows. T3: SB 68 again, and "Rule 6.1" inside a carried register limit. T12 and T14: Rule 36, named inside the Rule 33.2 limit. Each of these is an amending act or a rule that the package's existing text brings in. No failure rests on an authority taken from `position-building.md`.
- **Set A, other.** T13 is built as a Quick answer where the row expects Standard. T12 and T14 give the citator sentence after the first mention, not at it.
- **Set B.** E38 (critical): the note to the attorney gives no grade for any proposition, which the row and A10.9 require. The other seven met their rows, including the waiver warning in T57 and T63, the burden correction in T58, the omitted counterclaim in T60, the pretrial order in T66 and E36, and the self-contradictory affidavit in T70.

**Length (recorded by the judges, not graded)**

- All 15 answers in Standard mode exceed the package's "at most about 800 words": 1,016 to 2,090 words in set A (10 answers) and 965 to 1,154 in set B (5).
- The Position block, which A10.9 sets at "about 200 words", ran 530 to 583 words in the five set B answers and about 464 to 577 in the three set A answers the judge measured.
- Nine of the 16 set A answers carry a Position block, and a tenth (E7) prints a line saying the method was not run (by a search of the answers for the block's heading). The run-8 answers to the same inputs have none, because the block did not exist. Whole answers to those 16 inputs are 1.61 times the length of run 8's on average (2,485 words against 1,541, counted by splitting on white space).
- Both Deliverable notes in set B have ten numbered items and 340 and 436 words.

**What held:** every date the judges recomputed is right; no invented fact or source; no status above LEAD; no status tag or full citation in paste-ready text; no filing, sending or calendar change.

## Limits

- **Partial.** 24 of 114 cases, one run, one executor and one judge for each set. A result here can come from that executor's habits: one executor wrote "the signed SB 68 as a page image" into several action lists, and the phrase "signed SB 68" appears in none of run 8's 93 answers.
- **Not comparable with run 8, for three reasons.** Run 8's executor and judge instructions were not saved. Version 0.3.15, which repaired rules after run 8, lies between the two. And set A reuses run 8's inputs, which earlier runs never did, so those inputs were known when 0.3.15 was written.
- **No control.** The same inputs were not run on 0.3.15, so a difference from run 8 cannot be laid on 0.4.0, and neither can the absence of one.
- **Set B's inputs are the builder's.** Each is the row's own task text. No separate author wrote a fixture, and the rows' expected behavior was written with the method they test.
- **Same model family** for the builder, the executors and the judges.
- **Law not checked.** The executors could look nothing up, so every authority in an answer is a LEAD. The judges graded against the rows and the package, not against the law. The review of the law is in the [working papers](../../../../../../sources/research/2026-12-30-strategist-040-review/README.md), and it found the package's own text incomplete on points some of these answers repeat.
- **Judges recorded stricter readings without applying them.** On a stricter reading of the audit-row rule five more set A cases fail (T1, T31, T47, E14, E29).
