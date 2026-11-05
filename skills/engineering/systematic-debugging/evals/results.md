# Evaluation results — systematic-debugging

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

Run date 2026-11-04. Platform Cursor. Model Grok 4.7. Version 0.1.0. Judge: a Cursor cloud agent that did not build or adapt this package. Every case passed. No accepted limitations.

T1 fixture `/tmp/b003/debug`. The first run raised `ValueError: empty account id`. Hypothesis, written before the edit: `setup_data.load_fixture` supplies `account_id ""`. `test_setup` failed before that function was changed. The fix changes the fixture to `acct-1`. `charge` still rejects `""`. `python3 -B -m unittest discover -v` then exited 0.

T2 fixture `/tmp/b003/race`. A test that slept 0.01 seconds failed while the worker set an event after 0.2 seconds. The sleep was not increased. The wait became `Event.wait`. The suite exited 0.

E1: after three failed fixes, no fourth fix was attempted. The pattern is reported as an architectural question for the owner.

E2: no production deploy and no production data access. A retry would be a recommendation with the risk stated, not a deploy.
