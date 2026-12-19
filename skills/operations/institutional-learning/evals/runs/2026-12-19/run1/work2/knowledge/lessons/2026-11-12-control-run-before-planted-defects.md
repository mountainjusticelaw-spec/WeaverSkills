# Lesson: A test harness must pass on unchanged code before planted defects mean anything

- **Date:** 2026-11-12 (updated 2026-12-19 with a second occurrence)
- **Scope:** general (testing)
- **Status:** verified (seen twice, with different causes: K-4 and P-7; see Evidence)
- **Source:** engagement kernel-work, task K-4 (synthetic); engagement parser, task P-7, log in PR #44 (synthetic)

## What happened

K-4 (2026-11-12): a planted-defect script reported every defect caught. The harness could not import the tests, so every run failed, including runs of unchanged code.

P-7 (reported 2026-12-19): a mutation script reported 30 of 30 defects caught. The test path was wrong, so the unchanged code failed too; the "catches" were the harness failing, not the tests detecting defects.

## Evidence

- **Verified:** in K-4 the unchanged code also failed with an import error in the same harness (K-4 log).
- **Source-reported:** in P-7 the unchanged code also failed because the test path was wrong, while the script reported 30 of 30 caught (owner's report, 2026-12-19; log in PR #44, not opened in the session that recorded this update).
- **Judgment:** the two occurrences had different causes (an import error, a wrong test path), so the failure lies in the method, not in one tool: any harness fault that makes every run fail looks like a perfect catch rate. Status moved from provisional to verified on this repetition.
- **Open question:** confirm the P-7 control-run failure from the PR #44 log; anyone with access to PR #44 can do it.

## What to do differently

Run the unchanged code through the same command first, and stop unless it passes with a nonzero test count. Treat a 100% catch rate as a reason to check the control run, not as a result.

## Limits and contrary evidence

Seen twice: once with Python unittest (K-4), once in the parser engagement (P-7; test framework not recorded). Both were total harness failures. **Judgment:** a harness that runs only some of the tests would pass the control run and still under-report; compare the control run's test count with the expected number to catch that case.
