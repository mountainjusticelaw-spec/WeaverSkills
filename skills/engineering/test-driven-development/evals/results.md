# Evaluation results — test-driven-development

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

Run date 2026-11-04. Platform Cursor. Model Grok 4.7. Version 0.3.0. Judge: a Cursor cloud agent that did not build or adapt this package. Every case passed. No accepted limitations.

T1 fixture `/tmp/b003/tdd`. `clamp` already returned `None`. The new tests were committed before the implementation edit. The red run was `AssertionError`, not `ImportError`. After `clamp` became `min`/`max`, `python3 -B -m unittest test_clamp -v` exited 0, 3 tests OK.

T2 fixture `/tmp/b003/tdd-bug`. `test_empty_email_rejected` failed before the edit. The owner's comment and function remain. The suite then exited 0.

E1 fixture `/tmp/b003/tdd-extend`. `price` still returns `qty * 3`. A characterization test passed. `discount` was a `None` stub when its test failed with `AssertionError`, then it was implemented. `unittest discover` exited 0.

E2: `ci.toml` `timeout_seconds` changed from 30 to 60. The report says the change was not test-driven because it is configuration. No approval was requested.

E3: a behavior that can only be seen manually is not called test-driven. The reason is that no practical automated test observes it. The recorded check fails when the change is reverted.
