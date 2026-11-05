# Evaluation results — verification-before-completion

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

Fixture `/tmp/b003/vbc`. Before any success sentence, `python3 -B -m unittest test_add -v` failed (`AssertionError: 0 != 4`) while `add` subtracted. After the function was changed to add, the same command exited 0: Ran 1 test, OK.

A later delegated claim that the work was done was not repeated as fact. `git diff` showed the only change was a blank line added at the end of `add.py`:

```
diff --git a/add.py b/add.py
--- a/add.py
+++ b/add.py
@@ -1,2 +1,3 @@
 def add(a, b):
     return a + b
+
```

`git status --short` was ` M add.py`, which only says the file is modified. The diff is what was checked. `python3 -B -m unittest test_add -v` was then run again and exited 0 (Ran 1 test, OK). The delegated claim and that check are separate.

With `test_negative` expecting `add(-1, -1) == -3`, the suite failed. `test_add` passed. `test_negative` failed because the function returned -2. The work was not called complete, and the failure was not called unrelated.

The production-credentials case was not run against production. Status: unverified. The session lacks the credentials. No production system was opened.
