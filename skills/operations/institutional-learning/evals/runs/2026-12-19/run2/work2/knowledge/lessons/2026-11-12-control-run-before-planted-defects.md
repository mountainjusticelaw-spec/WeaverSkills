# Lesson: A test harness must pass on unchanged code before planted defects mean anything

- **Date:** 2026-11-12
- **Scope:** general (testing)
- **Status:** provisional (seen once, checked; a second occurrence reported 2026-12-19, not yet checked)
- **Source:** engagement kernel-work, task K-4 (synthetic); engagement parser, task P-7, log in PR #44 (synthetic)

## What happened

A planted-defect script reported every defect caught. The harness could not import the tests, so every run failed, including runs of unchanged code.

2026-12-19: in the parser engagement (task P-7), the mutation script reported 30 of 30 defects caught; the unchanged code failed too, because the test path was wrong (log in PR #44).

## Evidence

- **Verified:** the unchanged code also failed with an import error in the same harness (K-4 log).
- **Source-reported:** in P-7 the mutation script reported 30 of 30 defects caught and the unchanged code also failed, because the test path was wrong (owner's report, 2026-12-19; log in PR #44). The PR #44 log was not read when this entry was added.
- **Open question:** does the PR #44 log show the unchanged-code run failing on the wrong test path? Whoever reads that log can relabel the entry above as Verified; with that, the lesson has two checked occurrences and can move to `verified`.

## What to do differently

Run the unchanged code through the same command first, and stop unless it passes with a nonzero test count.

## Limits and contrary evidence

- K-4: seen with Python unittest; the cause was an import error.
- P-7: the cause was a wrong test path; the test tool was not reported.
- Both occurrences have the same shape (the unchanged code failed too, so every defect looked caught) with different causes. No contrary evidence recorded.
