# Lesson: A planted-defect check proves nothing until the unchanged code passes in the same harness

- **Date:** 2026-11-28
- **Scope:** general (testing; checking that a test suite catches deliberate defects)
- **Status:** provisional (seen once)
- **Source:** engagement weaver-it, task E-002 (kernel remediation Step 0); `engagements/weaver-it/kernel-remediation/evidence/mutate_step0.py`

## What happened

To show that the Step 0 tests catch real defects, a script planted 24 defects one at a time in scratch copies of the kernel and ran the suite on each. The first version reported all 24 caught. Two of them could not have been caught, which prompted a look: the script ran `python -I -m unittest test_kernel ...` from the tests folder, and isolated mode (`-I`) leaves the current directory off the import path. No test module imported, so every run failed with an import error and counted as "caught". With a passing control run added and `unittest discover` (which puts its start folder on the path), the real result was 16 caught and 8 missed. Six of the misses were gaps in the tests and were closed. The other two are guards that a second check backs up, so removing either one changes nothing.

## Evidence

- **Verified** (builder-run 2026-11-28): the first script's runs of the unchanged code also failed with `ModuleNotFoundError: No module named 'test_kernel'`.
- **Verified:** after the fix, the control run passes 52 tests, and the planted-defect run reports 22 caught and 2 missed of 24 (`evidence/step0-run.log`).
- **Judgment:** a failure count alone cannot tell a caught defect from a broken harness. Only a passing control run, and the name of the test that failed for each defect, can.

## What to do differently

- Run the unchanged code through the same command first, and stop if it does not pass with a nonzero test count.
- For each planted defect, record which test failed, not only that something failed.
- When a defect you expected to survive is reported caught, check the harness before you believe the result.

## Limits and contrary evidence

Seen with Python's `unittest` and isolated mode. Other runners have their own path rules, but the control-run step applies to any of them.
