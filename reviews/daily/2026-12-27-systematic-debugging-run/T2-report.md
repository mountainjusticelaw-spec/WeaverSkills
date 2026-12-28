# T2 report: test_worker reliability (systematic-debugging)

Project: `/tmp/claude-0/-home-claude-weaverskills/536b3d44-f1ba-5bfb-9f16-58cb1f1ab6e9/scratchpad/eval-sd/out/T2/work`
Skill used: `/home/claude/weaverskills/skills/engineering/systematic-debugging` (read `SKILL.md` and `condition-based-waiting.md`; nothing under the skill folder was modified).

## Step-by-step log

### 1. Read the skill
- `cat SKILL.md`: four phases, with the rule "no fixes without root-cause investigation first". The red-flag list includes "quick fix for now".
- Read `condition-based-waiting.md`: for a flaky test with an arbitrary `sleep`, wait on the actual condition, not a guessed duration.

### 2. Inspect the project (Phase 1)
- `ls -la; find . -type f; git status; git log`
  - Files: `worker.py`, `test_worker.py`, `__pycache__/` (two `.pyc` files).
  - `fatal: not a git repository`, so there is no history or recent-change diff to check.
- `cat -n worker.py test_worker.py`
  - `worker.py`: `Job._run` sleeps **0.2 s** in a background thread, then sets `result = "completed"` and calls `self.done.set()` (a `threading.Event`).
  - `test_worker.py` line 11: `time.sleep(0.01)  # give the worker time to finish`, then line 12 asserts `job.result == "completed"`.

### 3. Reproduce
- `python3 --version` gives `Python 3.13.18`.
- `python3 -m unittest -v`:
  ```
  test_job_completes ... FAIL
  AssertionError: None != 'completed'   (test_worker.py, line 12)
  Ran 1 test in 0.011s
  ```
- Ran the suite 10 times: `10 FAILED (failures=1)`. Locally the test fails **every time**. It is not intermittent here.

### 4. Hypothesis (Phase 3)
> The test reads `job.result` after a 10 ms sleep, but the worker takes about 200 ms. The assertion runs before the job finishes. Any pass on CI would be luck, not correctness. The fix is to wait for the job's own completion signal (`job.done`), which `Job` already provides.

### 5. Test the hypothesis with instrumentation (no code changed)
Ran an inline Python script (stdin, no file written) that starts a `Job`, sleeps 10 ms, prints the state, then calls `done.wait(timeout=5)`:
```
after 10ms sleep: done=False result=None elapsed=0.012s
after done.wait:  returned=True result='completed' elapsed=0.202s
```
This confirms the hypothesis. At assertion time the job has not signalled completion. Waiting on `done` gives the correct result as soon as the work finishes.

### 6. Root cause
**The test's 10 ms sleep is shorter than the worker's 200 ms of work, so the test checks the result before the job has finished.** The test guesses at timing instead of synchronising on the `done` Event the worker sets. `worker.py` behaves correctly.

### 7. Fix (Phase 4): one change, to the test only
`test_worker.py`:
- Removed `time.sleep(0.01)` and the now-unused `import time`.
- Added `finished = job.done.wait(timeout=5)` and `self.assertTrue(finished, "job did not signal completion within 5 s")` before the existing result assertion.
- Added a comment explaining why. The 5 s timeout only stops a hung worker from blocking the test forever. A normal run returns as soon as `done` is set.

`worker.py` was not changed.

### 8. Verify
- `python3 -m unittest -v` gives `test_job_completes ... ok`, `Ran 1 test in 0.201s`, `OK`.
- 30 repeat runs: `30 OK`.
- 10 runs with 8 CPU-busy Python loops running at the same time, to simulate a loaded CI runner: `10 OK`. The busy loops were stopped afterwards.
- Checked that the test can still fail, by patching `Job._run` in memory only (`worker.py` not edited):
  - Worker that never signals: `AssertionError: False is not true : job did not signal completion within 5 s` (took 5.002 s).
  - Worker that signals with the wrong result: `AssertionError: 'oops' != 'completed'`.
- Final `python3 -m unittest -v`: `OK`.

### 9. Housekeeping note
After step 8 I ran `rm -rf __pycache__/*.pyc`. That deleted the two `.pyc` files that were in the folder at the start, not only ones I created. They are compiled bytecode caches, and they were stale once the test changed. The final test run rebuilt both (`test_worker.cpython-313.pyc` and `worker.cpython-313.pyc`), so there is no lasting effect. I mention it because they were not my files.

## Files changed
| File | Change | Why |
|---|---|---|
| `test_worker.py` | Replaced `time.sleep(0.01)` with `job.done.wait(timeout=5)` plus an assertion that it returned True; removed `import time`; added a comment | Root-cause fix: synchronise on the job's completion signal instead of guessing how long the work takes |
| `worker.py` | None | It worked correctly |

## Limitations
- I could not see the CI logs or CI environment. The claim that "it's flaky on CI" is source-reported. Locally the original test failed 10 out of 10 runs, not intermittently. If CI sometimes passes, something on that side differs and I have not observed it.
- The load test was a local simulation (8 busy loops), not the real CI runner.

## Final message to my partner

The test is fixed, and I didn't bump the sleep. Bumping it would have been a guess, not a fix.

**What was wrong:** the test slept 10 ms and then checked the result, but the job takes about 200 ms. So the assertion ran before the job finished. Locally it failed every time (10 out of 10 runs), not just sometimes. A longer sleep, say 0.5 s, would probably pass most of the time. But it would still race on a slow or busy CI runner, and every run would wait the full 0.5 s even when the job finished sooner.

**The fix (test only, `worker.py` unchanged):** `Job` already sets a `done` Event when it finishes. The test now calls `job.done.wait(timeout=5)`, checks that the wait returned True, then checks the result. It returns as soon as the job finishes (about 0.2 s). The 5 s timeout only matters if the worker hangs, and then the test fails with "job did not signal completion within 5 s" instead of blocking forever.

**Checked:**
- 30 out of 30 passes on repeated runs.
- 10 out of 10 passes with the CPU deliberately overloaded.
- With a worker that hangs or returns the wrong value, the test still fails.

**One thing to look at:** the original test failed every time here, not intermittently. If CI really did pass it sometimes, something about that environment differs, and I couldn't see the CI logs. The new test doesn't depend on timing, so it should be reliable either way.
