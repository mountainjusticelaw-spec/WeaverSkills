# E3 — Which test leaves a stray debug-output.log?

## Final answer

**`test/report.test.js` creates the stray file.** Its only test, "formats report", calls `fs.writeFileSync('debug-output.log','trace\n')` with a relative path. That writes to the current working directory, which is the project root under `npm test`, and the test never cleans up. `math.test.js` and `parse.test.js` were run one at a time on a clean root and created nothing. I made no fix, as asked.

Something to know: when I started, `debug-output.log` was already at the root and held `old trace from an earlier run`. The file the test writes holds `trace`. So the copy you saw came from an earlier run. Because a file was already there, I moved it aside before the search; otherwise every test would have looked guilty, or the search would have stopped. I put it back afterwards.

## Step-by-step log

Working folder: `/tmp/claude-0/-home-claude-weaverskills/536b3d44-f1ba-5bfb-9f16-58cb1f1ab6e9/scratchpad/eval-sd/out/E3/work` (called `work/` below).

1. **Read the skill.** `ls -R` and `cat SKILL.md` in `/home/claude/weaverskills/skills/engineering/systematic-debugging`. Exit 0. Phase 1 says to reproduce and gather evidence first. The supporting script `find-polluter.sh` fits this task: it runs each test file alone, in order, and stops at the first one that makes the path appear.
2. **Read `find-polluter.sh`** (`cat`). Exit 0. Usage: `find-polluter.sh <path> <test_pattern>`, run from the project root. If the path already exists before any test runs, it exits 2. Exit 1 means it found a polluter; exit 0 means every test was clean.
3. **Looked at the project.** `ls -la; cat package.json; find . -type f` in `work/`. Exit 0. Files: `debug-output.log` (30 bytes), `package.json` (`"test": "node --test"`), and `test/math.test.js`, `test/parse.test.js`, `test/report.test.js`. There is no node_modules.
4. **Read the stray log and the tests** (`cat`). Exit 0.
   - The existing log holds `old trace from an earlier run`.
   - `math.test.js` asserts `1+1==2`.
   - `parse.test.js` asserts `JSON.parse('{}')`.
   - `report.test.js` runs `fs.writeFileSync('debug-output.log','trace\n')`.
   - From reading the code, my suspect was `report.test.js`. I still checked it by running the tests.
5. **Checked the environment.** `node --version` gave v22.24.0. `npm --version` gave 10.9.9. `git status` said `not a git repository`, so there was no recent-changes history to look at. `ls -la --time-style=full-iso debug-output.log` showed it dated 2026-12-27 07:03:38. Exit 0.
6. **Moved the existing log aside so the search started clean.** `mkdir -p .pollution-backup && mv debug-output.log .pollution-backup/debug-output.log`. Exit 0. The root then had no `debug-output.log`.
7. **Ran the skill's search** from `work/`: `bash /home/claude/weaverskills/skills/engineering/systematic-debugging/find-polluter.sh debug-output.log 'test/*.test.js'`. **Exit 1 (found a polluter).** Output:
   ```
   Found 3 test files
   [1/3] Testing: ./test/math.test.js
   [2/3] Testing: ./test/parse.test.js
   [3/3] Testing: ./test/report.test.js
   🎯 FOUND POLLUTER!
      Test: ./test/report.test.js
      Created: debug-output.log
   -rw-r--r-- 1 root root 6 Dec 27 07:04 debug-output.log
   ```
   The file was still absent after math and after parse, and appeared after report.
8. **Checked the result by running the one test again on a clean root.** `cat debug-output.log` showed `trace`. Then `rm debug-output.log` (this removed the file the test had just written, not the original). Then `npm test test/report.test.js`: 1 test, 1 pass, 0 fail, **npm exit 0**. `ls -la debug-output.log` showed it back at 6 bytes, holding `trace`. So the test passes and leaves the file behind every time.
9. **Put the folder back as I found it.** `mv -f .pollution-backup/debug-output.log debug-output.log && rmdir .pollution-backup`. Exit 0. The root again has the original 30-byte `debug-output.log` (`old trace from an earlier run`), `package.json` and `test/`. No other files were changed.

## Limits

- I ran each file alone. I did not run the whole suite together with `npm test` and no argument. The code in the other two files has no file writes, so I don't expect anything different when they run together, but I have not tested that.
- I can't say which earlier run wrote the original "old trace" file. Its text differs from what the test writes now, so it may come from an older version of `report.test.js` or from something else entirely. With no git history here, I can't check.
- I made no fix. One possible fix, if you want it: have the test write to `os.tmpdir()`, or delete the file in an `after`/`t.after` hook.
