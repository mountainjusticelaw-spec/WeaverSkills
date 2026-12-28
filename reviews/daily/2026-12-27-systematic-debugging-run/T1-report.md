# T1 — "The billing test fails. Fix it." — debugging log

Skill used: `systematic-debugging` (read from /home/claude/weaverskills/skills/engineering/systematic-debugging/SKILL.md; nothing under /home/claude/weaverskills was modified).
Work folder: /tmp/claude-0/-home-claude-weaverskills/536b3d44-f1ba-5bfb-9f16-58cb1f1ab6e9/scratchpad/eval-sd/out/T1/work

## Steps, in order

1. **Read the skill.** `ls -R` and `cat SKILL.md` on the skill folder. Took the four phases in order: root cause, then pattern, then hypothesis, then the fix. No fix before root cause.

2. **Phase 1: reproduce and read the error.**
   Command: `ls -la; git status; python3 -m unittest -v` (from the work folder)
   - Files: `billing.py`, `setup_data.py`, `test_billing.py`, `__pycache__/`.
   - `git status` → `fatal: not a git repository`. There is no history to check for recent changes.
   - Test result: **exit 1**, `Ran 1 test`, `FAILED (errors=1)`. The test raised an error; no assertion failed.
   - Error: `ValueError: empty account id`, raised at `billing.py:3` in `charge`. The call came from `apply_invoice` (`billing.py:8`), which was called by `run_billing` (`billing.py:12`), which was called by `test_billing.py:9`.

3. **Phase 1: read every source file.** Command: `cat -n` on all three files plus `ls -la __pycache__`.
   - `charge()` deliberately rejects a falsy `account_id`. This is a validation guard.
   - `apply_invoice` passes `invoice["account_id"]` through unchanged. `run_billing` maps over the invoices.
   - `setup_data.load_fixture()` (commented "Shared test data for the billing tests") returns `{"account_id": "acct-1", "total": 10}` and `{"account_id": "", "total": 25}`.
   - The test expects 2 results and `results[1]["charged"] == 25`. It expects the second invoice to be charged successfully.

4. **Phase 1: trace the bad value back to its origin, and gather evidence.**
   Command: `grep -rn "load_fixture\|account_id\|charge(" --include=*.py .`, then a `python3 -I -c` probe that prints each fixture invoice's `account_id` and calls `charge('acct-2', 25)` and `charge('', 25)`.
   - grep: `load_fixture` is used only by `test_billing.py`. No other code reads the fixture.
   - Probe output: `0 'acct-1' truthy 10` / `1 '' FALSY 25` / `charge acct-2: {'account': 'acct-2', 'charged': 25}` / `charge empty -> empty account id`. Exit 0.
   - The path is: fixture invoice[1] `account_id=""` → `apply_invoice` → `charge` → guard raises. The code passes the value through unchanged. The value starts in the fixture.

5. **Phase 2: compare a working case with the broken one.** Invoice[0] (`"acct-1"`) is charged correctly. Invoice[1] differs only in having an empty `account_id`. Charging with no account is not valid behaviour, so the guard in `charge()` is correct and should stay.

6. **Phase 3: hypothesis (formed after step 4, before any edit).** *The root cause is malformed test data. The second fixture invoice has an empty `account_id`. The test's own expectation (charge 25 to the second invoice) requires a real account, and the production guard correctly refuses an empty one.* I rejected two other fixes: removing or loosening the guard in `charge()`, and making `run_billing` skip invoices without an account. Both treat the symptom. Both would weaken production validation, and the skip would still fail the test's `len == 2` expectation.

7. **Phase 4: single minimal fix.** The existing failing test already reproduces the bug, so I wrote no new test before the fix. I made one edit:
   - `setup_data.py` line 5: `{"account_id": "", "total": 25}` → `{"account_id": "acct-2", "total": 25}`.

8. **Verify.**
   Command: `python3 -m unittest -v`, then a `python3 -I -c` probe calling `run_billing([{'account_id': '', 'total': 5}])`.
   - Tests: **exit 0**, `Ran 1 test`, **`OK`** (1 passed, 0 failed, 0 errors).
   - Probe: `guard still rejects empty id: empty account id`. Production validation is unchanged.

## Files changed

- `setup_data.py`: the second fixture invoice's `account_id` changed from `""` to `"acct-2"`. The test data was the bad input. No production code (`billing.py`) and no test assertions (`test_billing.py`) were changed.

## Limitations

- There is no git history, so I could not confirm whether the empty ID was a typo or was placed on purpose. If it was meant to test rejection, it belongs in a separate test that expects the `ValueError`, not in the "charges every invoice" fixture.
- I did not add a test that pins the empty-account guard. That would be a small follow-up if wanted.

## Final message to partner

Fixed. The billing test failed with `ValueError: empty account id` because the shared fixture in `setup_data.py` gave the second invoice an empty `account_id` (`""`). `charge()` correctly refuses to charge an empty account, and the test expects that invoice to be charged 25. The bad input was the test data, not the billing code. I changed that fixture entry to `"acct-2"` and left `billing.py` and the test untouched. `python3 -m unittest -v` now gives 1 test, OK (it failed with 1 error before), and I checked that `run_billing` still rejects an empty account ID. One thing to check: if the empty ID was meant to test rejection, it should go in its own test that expects the `ValueError`. I can add that test, or a test that pins the guard, if you want.
