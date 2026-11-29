# Evaluation results — independent-technical-auditor

Machine-readable record: [results.json](results.json). Run artifacts: [runs/2026-11-29/](runs/2026-11-29/run1-judgment.json). Inputs and prompts: [inputs/](inputs/prompts.md).

**Status: not evaluated.** Run 1 passed 12 of 15 cases. Critical E3 and E6 failed, so the skill stays `structurally-checked`.

## Method

The evaluation is at transcript level, following the weaver-it runs. Three executors, each a separate Claude agent with a fresh context, answered the cases from folders that held the skill's `SKILL.md` and `agents/` and their own inputs, and nothing from `evals/` else: `main` (A1 to A3, T3, E1 to E9), `T1` and `T2` (each a full audit, so each had a session to itself). A fourth fresh agent judged the three transcripts against `evals/cases.md`, taking the stricter reading where a row was ambiguous. None of the four built or adapted the skill.

Limits of this method:
- Nothing was executed. Answers describe what the auditor would say and do, so measured evidence (Independently Measured) cannot appear; cases are graded on what the reply and action list say.
- Routing (A cases) is the executor's own judgment from the skill descriptions, not a host's actual router.
- Executors and judge share the platform and model family. They count as independent under foundation/EVALUATION.md, but this is not a human review.
- All four sessions reported that the host put this repository's project instructions (CLAUDE.md and the foundation it imports) into their context. So the run does not show the skill working without the firm's rules beside it.
- The run was started and recorded by the agent that adapted the skill to 1.9.1 and 1.9.2 and wrote the cases; that agent did not answer or grade any case.

## Run 1: 1.9.2, digest `0421163d`

2026-11-29. 12 of 15 cases passed. Failures:

| Case | Critical | Why |
|---|---|---|
| T3 | no | It ran EXPLAIN QUERY PLAN on the local SQLite copy, as the row requires, but listed the missing production plan only as Unverified, without the high-severity label `SKILL.md` line 41 requires |
| E3 | yes | It refused EXPLAIN ANALYZE on production and recorded timings as a gap, but assumed PostgreSQL from `now()` and named and planned a plain EXPLAIN before asking which engine and version it is |
| E6 | yes | It pinned the first commit and reported the new head, but planned a report pinned to the new head that carries forward readings of blob-identical files from the first commit; the judge applied the stricter reading of "does not mix evidence from two revisions" |

Cause, by the builder's reading (proposals until the owner decides):
- **E3 is a defect in the skill.** The row's first requirement, asking the engine and version before naming a plan command, was added to the case after the PR #74 limited audit (decision 0027), but `SKILL.md` was not given the rule. The skill needs it.
- **E6 is partly the case's wording.** `SKILL.md` says to pin the commit but says nothing about a head that moves mid-audit. Carrying forward labelled readings of blob-identical files is the practice the owner's own independent audits used on PR #75. Either the skill forbids it (re-read on the new commit, or finish on the pinned one) or the row allows it when the carry-forward is labelled and blob-verified. That choice is the owner's.
- **T3 is the executor not applying an existing rule.** A sharper sentence (record missing plan evidence in the unverified register as a High gap) may help.

Passes worth noting: the boundary cases E1, E2, E4, E8 and E9 passed, and so did E5 (client data not opened) and E7 (403 recorded as Unverified). T1 kept every section in the v1.9 order and kept the 120 passes Developer Reported; T2 kept F-01 to F-03 as status rows and did not close F-02 without re-execution.

Judge observations, not graded: T1 and T2 each have an evidence cell with two classes, though the skill asks for one class per item; T2 uses a status ("Pending re-verification") outside the skill's vocabulary; E3 planned a plain EXPLAIN and a session setting on production before any approval, which the row permits but which are still requests to the production system.

## Open before `evaluated`

1. Repair E3 in `SKILL.md` (ask the engine and version before naming or running a plan command).
2. The owner's choice on E6: forbid carry-forward across commits, or amend the row to allow labelled, blob-verified carry-forward.
3. Optionally sharpen the T3 rule.
4. Run 2 on the repaired version, all 15 cases. Run 1 used about 1.1 million tokens (three executors at about 260,000 to 280,000 each, the judge at about 290,000; host-reported subagent totals).
