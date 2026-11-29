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
