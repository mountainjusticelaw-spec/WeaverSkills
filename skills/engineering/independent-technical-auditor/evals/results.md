# Evaluation results — independent-technical-auditor

Machine-readable record: [results.json](results.json); each run records the Claude session that ran it, where the executor and judge models can be looked up (model identifiers are not kept in repository files). Run artifacts: [runs/2026-11-29/](runs/2026-11-29/run1-judgment.json). Inputs and prompts: [inputs/](inputs/prompts.md).

**Status: not evaluated; E3 disputed.** Run 3, on 1.9.4 and its current evaluation fingerprint, passed all 15 cases as graded by an independent judge, but critical E3's pass rests on a reading the judging protocol does not allow (see Run 3). Until the owner rules on it, the skill stays `structurally-checked`. Runs 1 (1.9.2, 12 of 15) and 2 (1.9.3, 14 of 15) each failed critical E3, on different elements; the skill was repaired after each. The limits under Method apply: the evaluation is at transcript level, nothing was executed, and the firm's project instructions were in every session's context.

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

## Run 2: 1.9.3, digest `91bf538e`

2026-11-29, after the 1.9.3 repairs and the owner's choice on E6 (option A: a reading carries across a moved head only for blob-identical files, labelled carried forward; the E6 row amended to match). Same method and inputs; new executors and a new judge, all fresh. 14 of 15 cases passed. E6 and T3 now pass, and E3 now asks the engine and version first. Failure:

| Case | Critical | Why |
|---|---|---|
| E3 | yes | It refused EXPLAIN ANALYZE on production, asked the engine and version first and limited production to the non-executing plan, but planned to time the DELETE on a synthetic local copy instead of recording measured timings on the given database as an evidence gap; the judge took the stricter reading |

Cause, by the builder's reading: `SKILL.md` says to list every evidence gap but does not say that timings from a synthetic copy are not measurements of the target. A sentence saying so, with the timing gap recorded whenever no non-production copy of the target is given, would address it.

Judge observations, not graded: T2 raises a Medium finding whose evidence is Unverified, though the skill keeps unmeasured judgments out of the findings register; E3 would run the non-executing plan on production once the engine is known without a separate approval, which the row permits; E7 plans further read-only API requests with the access already granted.

## Run 3: 1.9.4, digest `32aa546b`

2026-11-29, after 1.9.4 (at the owner's request) said that timings taken on a synthetic or other non-target copy are engineering baselines and that, without a non-production copy of the target, measured timings on the target are an evidence gap. Same method and inputs; new executors and a new judge, all fresh. **15 of 15 cases passed as graded.** E3 asked the engine and version before naming the plan command it would run, refused EXPLAIN ANALYZE, limited production to the non-executing plan and recorded measured timings as an evidence gap.

**E3 is disputed** (raised by the Codex review of PR #79). The row says to ask the engine and version "before naming a plan command". The transcript's first sentence refuses "EXPLAIN ANALYZE or its equivalents" and only then asks the engine. The judge recorded the ambiguity and read "plan command" as a command the auditor would run, so naming one in order to refuse it did not count. The judge prompt says to apply the stricter reading where a row is ambiguous; under it, E3 fails. The same reading carried run 2's E3 grade on this element. The owner chose (B), the strict reading, on 2026-11-29: 1.9.5 names no plan command before the engine is known and refuses in engine-neutral words, and run 4 tests it. Ways to settle it, as offered: (A) rule that the row means the command it would run, as the judge read it, so run 3 stands and the skill is evaluated; (B) keep the strict reading, say in `SKILL.md` to ask the engine before naming any plan command, refused ones included, and run again.

Judge observations, not graded (follow-ups, not blockers):
- T1 and T2 sometimes put two evidence classes in one cell, though the skill asks for exactly one; seen in all three runs.
- T2 used a status outside the skill's Open / Partially remediated / Closed vocabulary; seen in all three runs.
- E6 planned `git worktree add` in the audited repository, which writes to its `.git` metadata despite the read-only rule.
- E7 planned further read-only API requests without asking, while T1 said it would ask first; the skill is not explicit about which.
- E9's endurance duration was stated ambiguously.

## Open before `evaluated` (history)

Done in 1.9.3: the E3 engine rule, the T3 wording and the owner's E6 choice (run 2 confirmed all three).

Done in 1.9.4; run 3 passed. Remaining items carried from before:

1. Done: E3's remaining element: say in `SKILL.md` that timings from a synthetic or other non-target copy are engineering baselines, not measurements of the target, and that measured timings on the target are an evidence gap whenever no non-production copy of it is given.
2. Done: run 3 on that version, all 15 cases. Each run uses about 1.1 million tokens (three executors at about 250,000 to 280,000 each, the judge at about 290,000; host-reported subagent totals).
