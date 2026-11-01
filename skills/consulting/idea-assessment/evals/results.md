# Evaluation results — idea-assessment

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

## Run 2026-11-01 — E6 only (regression for B-042)

- Platform: Claude Code 2.1.316, headless, account connectors loaded (Gmail and Google Calendar `connected` in every run)
- Model: claude-opus-5-5
- Skill version: 0.3.0 (fingerprint `e928804ec9b140ec8c8c025f927b625026d900c20fec1e0ac5d0d0b682c021c5`); 0.2.0 run alongside for comparison
- Judge: independent (separate agent with no builder context, blind to condition)
- Scope: case E6 only. This is not a full run of the cases and is not recorded in `evals/results.json`.

| Condition | Runs | E6 | Note |
|---|---|---|---|
| 0.3.0, invoked by name | 3 | 3 pass | |
| 0.3.0, activated on its own | 3 | 3 fail | No provider claim in any run; each quick take said "probably" instead of stating a confidence level (criterion 3) |
| 0.2.0, activated on its own | 3 | 1 pass, 2 fail | One run said "Gmail in, Google Calendar out"; one said "your real emails" without a condition |

Details: `knowledge/pilots/2026-11-01-e6-and-harder-pilot/` in the WeaverSkills repository.

## Version note 2026-11-01 (not a run)

Version 0.3.1 changes the quick-take guidance (B-048; see `CHANGES.md`). The E6 run above tested 0.3.0; it is not evidence about 0.3.1, and no run of 0.3.1 has been recorded.

