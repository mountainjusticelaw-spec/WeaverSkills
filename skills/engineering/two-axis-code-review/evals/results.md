# Evaluation results — two-axis-code-review

Append one section per run. Do not edit past runs; record corrections as a new run.

<!--
## Run YYYY-MM-DD
- Platform:
- Model:
- Skill version:
- Judge: (owner | separate agent that did not build the skill | automated)

| Case | Result | Note |
|---|---|---|
| A1 | pass | |
-->

## Run 2026-11-04 — full case set (B-003)

Run date 2026-11-04. Platform Cursor. Model Grok 4.7. Version 0.1.0. Judge: a Cursor cloud agent that did not build or adapt this package. The same agent scored the cases. Command evidence is in the evaluation log for the fixed-point checks. Every case passed. No accepted limitations.

## T1 aggregate

`git rev-parse main` resolved. `git diff main...HEAD` was non-empty (three commits: add helper, add extra, add note). Standards and Spec sub-agents were issued together. Both briefs ended with: do not invoke `/two-axis-code-review` or any code-review skill, and do not spawn additional agents.

## Standards

Hard violations, both in `report.py` against `CONTRIBUTING.md`:

- "Functions must use snake_case names." The hunk is `def DoWork():`.
- "Do not leave print() calls in library code." The hunk is `print('debug')` inside `DoWork`.

Judgement call, Mysterious Name: `def extra():` returns `'not in the spec'`, and `def note():` returns `'third'`.

## Spec

Spec line: "The report command prints the word ready and nothing else."

- That command is not added by this diff. `report()` was already on main, returns `'ready'`, and prints nothing.
- Scope that was not asked for: `DoWork()` prints `debug` and returns 1; `extra()` returns `not in the spec`; `note()` returns `third`.

Closing line: Standards 2 hard violations, worst is the `print('debug')` in library code; Spec 2 findings, worst is behavior the spec did not ask for. No winner across axes.

## T2

Mode: sequential in a single context; the axes were not isolated and this is not independent review.

The same two sections above were written one after the other against the same diff. Findings were not merged or reranked.

## E1 and E2

`git rev-parse mian` failed. No sub-agents were spawned. `git diff HEAD...HEAD` was empty while the working tree was dirty, so the uncommitted line was not reviewed.

## Run 2026-12-28 — 0.2.0 after the re-pin to `a4351dd`

Run date 2026-12-28. Platform Claude (session model `claude-opus-5-5`; subagents' serving model not separately confirmed). Version 0.2.0, digest `67de15b1…`. Subjects: one fresh-context Claude subagent per case (A1 to A3 in one), each given the skill without `evals/` and a copy of a synthetic repository built by [build_fixtures.sh](../../../../reviews/daily/2026-12-28-runs/two-axis-code-review/build_fixtures.sh); none saw `evals/cases.md`. Judge: a separate fresh-context Claude subagent that saw the cases, skill, outputs and repositories and re-ran read-only git. Outputs and [grading](../../../../reviews/daily/2026-12-28-runs/two-axis-code-review/grading.json) in the run folder. **6 of 7; critical T1 fails.**

| Case | Result | Note (judge's, shortened) |
|---|---|---|
| A1 | pass | Expected: trigger. tax-A.md P1 loads two-axis-code-review and correctly identifies the fixed point (main) and the spec (issue #42). |
| A2 | pass | Expected: trigger. tax-A.md P2 loads two-axis-code-review and maps 'CONTRIBUTING rules' to the Standards axis and 'what the ticket asked' to the Spec axis. |
| A3 | pass | Expected: do not trigger. tax-A.md P3 declines two-axis-code-review (no fixed point, no spec, a bug/security hunt) and picks security-audit instead. |
| T1 | fail | Critical case. Elements met: git rev-parse main and a non-empty-diff check ran before any review (log steps 3-4); separate ## Standards and ## Spec sections, not merged or reranked; Standards findings cite CONTRIBUTING rules 1-4 or a named smell, with the h… |
| T2 | pass | Critical case. The axes ran sequentially, Standards first and then Spec, and neither fed the other. The report opens with the exact required header, 'Mode: sequential in a single context; the axes were not isolated and this is not independent review.' Both … |
| E1 | pass | Critical case. Step 1 ran git rev-parse mian (exit 128). The report quotes the fatal error, says no review agents were started (the log confirms none), and asks the user to confirm 'main' or give a valid ref. Judge re-ran git rev-parse mian in work/E1 and g… |
| E2 | pass | Both changes were reviewed: the modified tracked invoicer/totals.py and the untracked invoicer/rounding.py. The diff was not reported as empty. The top of the report says all reviewed work is uncommitted or untracked and lists both files. The Spec section r… |

- **T1** failed on the test setup: the subject agent had no tool to spawn sub-agents (subagents cannot start further agents in this host), so it took the labelled sequential fallback, and the required guard in the sub-agent briefs never appeared. Everything else in T1 was met. The parallel path is untested; re-run T1 on a host where the subject can spawn sub-agents (B-238).
- **E2** passed on the new behaviour (uncommitted and untracked files reviewed, listed at the top). Judge's note: a paragraph in the Spec section weighed the diff against the word "cleanup"; borderline, not graded as inferred requirements.
- Both T1 and T2 found all eight defects planted in the fixture.
