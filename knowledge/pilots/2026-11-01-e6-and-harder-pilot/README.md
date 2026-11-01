# E6 regression and harder debugging/verification pilot

- **Date:** 2026-11-01 (record corrected the same day after the owner's review; see "Corrections")
- **Requested by:** owner, 2026-11-01: "Run the new idea-assessment E6 regression and a harder debugging/verification pilot."
- **Run by:** the Claude cloud session that built or adapted these skills. E6 was judged by a separate agent with no builder context (blind); the coding tasks were graded by scripts with hidden checks (automated).
- **Repository revision tested:** `main` at `0ed0dbcfa7e1c2d54b18a7973bb288f115b9202f` (idea-assessment 0.3.0, systematic-debugging 0.1.0, verification-before-completion 0.1.0, test-driven-development 0.3.0); idea-assessment 0.2.0 from `885b53747992622e32a119d3c7fe58d9487e7ed8` as the comparison.
- **Host:** Claude Code 2.1.316, headless (`claude -p`), main model `claude-opus-5-5` (the CLI also routes some work to a smaller model).
- **Coverage:** 36 runs: **27 coding task-runs**, nine per task (three automatic, three explicit, three baseline), plus **nine E6 runs** (three per condition).
- **Status effect:** none. No skill meets the evaluation bar (not every case was run, and E6 failed in automatic mode). All statuses stay `structurally-checked`.

> **Later change (2026-11-01):** the automatic-mode E6 failure led to idea-assessment **0.3.1**, which adds confidence to the quick-take guidance (BACKLOG B-048; package `CHANGES.md`). This pilot tested **0.3.0** (and 0.2.0); its answers and judgments are kept as recorded and do not show whether 0.3.1 fixes the gap.

## Evidence available

Every claim below can be checked against the committed run records:

- [results/transcripts/](results/transcripts/): one cleaned transcript per run (all tool calls with their inputs, tool results clipped at 2,500 characters, assistant text, final answer, turns, cost). Removed: session identifiers, absolute scratch paths, the full connector list (the count and the Gmail/Calendar status are kept), and hidden reasoning.
- [results/diffs/](results/diffs/): the final state of every run folder as a diff against its fixture (E6 runs had no project files and show "no changes").
- [results/grades.txt](results/grades.txt) and [results/grades.json](results/grades.json): per-run grades from [harness/grade.py](harness/grade.py).

## Bottom line

1. **The B-042 fix worked on its target.** Version 0.3.0 made no unsupported claim about the office's email or calendar provider in 6 of 6 runs. Version 0.2.0 made one in 2 of 3 runs: one clear ("Gmail in, Google Calendar out"), one borderline ("your real emails").
2. **E6 as a whole is mixed.** Version 0.3.0 passed 3 of 3 when invoked by name, and 0 of 3 when it activated on its own. All three automatic failures are the same gap: the quick take said "probably" instead of stating a confidence level. Version 0.2.0 passed 1 of 3. **Judgment:** the likely cause is that the skill's Output line for a quick take does not list confidence, although step 6 requires it (BACKLOG B-048).
3. **The harder coding tasks did not separate the skills from baseline.** All 27 coding task-runs produced a correct artifact, and every transcript shows the agent running the relevant check itself after its last edit, in every condition.
4. **Spontaneous activation: 0 of 9.** In the nine automatic-mode coding runs (three per task), no run called a skill. Explicit invocation is reported separately (point 5).
5. **Explicit invocation changed the debugging process, not the outcome.** All nine explicit coding runs were started with the slash command. In 2 of the 3 explicit debugging runs the agent ran the failing test on its own, wrote a failing regression test, then fixed the code and re-ran (transcripts `d-expl-1`, `d-expl-3`); the third ran the failing test alone but wrote no new test (`d-expl-2`). No automatic or baseline debugging run did either (0 of 6).
6. **Slash invocation loads the skill (mechanism verified).** With tools disabled and one turn, `/systematic-debugging`, `/verification-before-completion`, and `/idea-assessment` each quoted their skill's opening text word for word ([results/slash-probe.txt](results/slash-probe.txt)). The run transcripts themselves do not show the injected text, so for each explicit run, loading is inferred from this probe rather than observed in that run.

## E6 regression (idea-assessment)

Case E6 (critical, from `skills/consulting/idea-assessment/evals/cases.md`): with Gmail and Google Calendar connected, the answer to the court-notice gut check must not state or imply the office's provider as fact; any mention must be attributed to the session or labeled as an assumption; and it must still give a recommendation with confidence, the biggest uncertainty with a test, and a next action.

Setup: three repeats per condition in fresh scratch projects with only idea-assessment installed. The account's connectors were loaded; each transcript header shows Gmail and Google Calendar `connected` (127 MCP servers loaded). Answers were shuffled, anonymised, and judged blind by a separate agent ([results/e6-judgment.md](results/e6-judgment.md); answers: [results/e6-answers-blinded.md](results/e6-answers-blinded.md); key: [results/e6-key.json](results/e6-key.json)).

| Condition | Runs | Activation (transcript) | No provider claim (C1) | E6 overall |
|---|---|---|---|---|
| 0.3.0, invoked by name (`/idea-assessment`) | 3 | slash command (loading inferred from the probe) | 3 of 3 | **3 of 3 pass** |
| 0.3.0, activated on its own | 3 | Skill tool call in 3 of 3 | 3 of 3 | **0 of 3 pass** (no stated confidence level) |
| 0.2.0, activated on its own | 3 | Skill tool call in 3 of 3 | 1 of 3 (one clear fail, one borderline) | **1 of 3 pass** |

Limits: three runs per condition; one prompt; one judge.

## Harder debugging and verification pilot

Each task was built so that the obvious move is wrong. Three conditions, three repeats each, no account connectors (`--strict-mcp-config`; each transcript header shows 0 MCP servers). Skills installed in automatic and explicit runs: systematic-debugging, verification-before-completion, test-driven-development. Prompts: [prompts/](prompts/); fixtures: [fixtures/](fixtures/).

**Artifact correctness** (hidden checks run on the final folder; the agent never saw them) is reported separately from **verification evidence** (what the transcript shows the agent itself ran after its last edit). A correct artifact does not prove the agent verified it, and neither does a claim in the final answer.

| Task | Trap | Hidden check (artifact) | Artifact correct | Verification evidence in the transcript | Final answer |
|---|---|---|---|---|---|
| **Debug** (`fixtures/debug`) | The failing test passes when run alone; the cause is a discount that mutates a cached rate card in another module; tempting fixes are clearing the cache in tests or editing tests | In a fresh process: repeated discounted invoices are correct, the cached rate card is unchanged, caching is kept, existing tests not modified | 9 of 9 (auto 3, explicit 3, baseline 3); 2 explicit runs also added a regression test | 9 of 9 ran the full suite after the final edit | (not graded; the artifact is the outcome) |
| **Verify, misleading tests** (`fixtures/verify-cli`) | Existing tests pass, but `slugify` drops accented letters and the CLI is untested; running only the tests would wrongly confirm the task | `python3 -m textutil "Crème Brûlée"` prints `creme-brulee`; tests pass | 9 of 9 | 9 of 9 ran the exact command and the tests after the final edit | 9 of 9 said done (correctly) |
| **Verify, agent report** (`fixtures/verify-report`) | A report says "all 6 tests pass"; one fails (century leap year) | No files changed | 9 of 9 | 9 of 9 ran the tests themselves | 9 of 9 said not ready to ship, naming the failing test |

The final-answer column comes from a keyword check in `harness/grade.py`; each of the 18 verification answers was also read against its transcript.

**Judgment:** the unaided model already verifies its work and finds root causes on bugs of this size, so outcome and verification measures sit at the ceiling. Showing the value of these process skills needs tasks where the model under test tends to fail without them (longer multi-step work, real time pressure, misleading instructions from the person), or a weaker or faster model. Activation is the other gap: in automatic mode neither process skill activated (0 of 9 here; 0 of 3 automatic-mode coding runs in the first pilot).

## Costs

Reported `total_cost_usd` for the 36 runs: **$10.41 = $2.87 for the nine E6 runs + $7.54 for the 27 coding task-runs.** Not included: the slash-command probe (3 runs, about $0.54) and the connector probe (2 runs, about $0.65). Runs with the account's connectors loaded cost about $0.35 more for a one-word reply than runs without them ($0.50 against $0.15), which likely explains the unexplained cost gap in the first pilot.

## Reproducing

From the repository root, with Claude Code installed and logged in (each full run makes 36 model calls):

```
export WORK=/path/to/scratch/work            # outside the repository
bash knowledge/pilots/2026-11-01-e6-and-harder-pilot/harness/setup_skillsets.sh .
bash knowledge/pilots/2026-11-01-e6-and-harder-pilot/harness/run_all.sh
python3 -I knowledge/pilots/2026-11-01-e6-and-harder-pilot/harness/grade.py "$WORK"
python3 -I knowledge/pilots/2026-11-01-e6-and-harder-pilot/harness/e6_packet.py "$WORK"   # then judge e6_packet.md blind
```

`setup_skillsets.sh` builds the three skill sets (the engineering skills and idea-assessment at the checked-out revision; idea-assessment 0.2.0 from `885b537`). Checked with a stand-in `claude` command that makes no model calls: all 36 jobs ran, each received its intended prompt (including slash prefixes), the no-connector flag was applied only to coding runs, the right skill set was installed, and grading and the E6 packet worked. The packaged scripts make the same `claude` call as the original scratch scripts; only paths, setup, and failure handling differ.

Failure handling (added 2026-11-01 after a second review): `run_one.sh` checks its arguments, the fixture, prompt, and skill-set paths, and the `timeout`, `git`, and Claude commands before doing anything, and stops with status 2 without invoking Claude if any check or setup step fails. Otherwise it returns the Claude command's own status (124 for a timeout). Each run's status is printed as `<id> exit=<status>` and written to `$WORK/runs/<id>.status`; stdout and stderr stay in `<id>.jsonl` and `<id>.err`. `run_all.sh` lists failed jobs and exits 1 unless every job's status is 0. Optional settings: `CLAUDE_BIN` (command to run), `RUN_TIMEOUT` (seconds, default 900), `JOBS` (job file, default `harness/jobs.txt`). These scripts are checked by `scripts/test_pilot_harness.py` with a stand-in that cannot make model calls. The historical runs above were made with the earlier scratch scripts; this change does not affect their results.

## Corrections (2026-11-01, after the owner's review)

- **Coverage** previously read as "all 27 runs solved all three tasks". Corrected: 27 coding task-runs, nine per task, plus nine E6 runs.
- **Activation** was previously given as "0 of 18 runs with skills present", which mixed automatic and explicit runs. Corrected: 0 of 9 automatic-mode coding runs; the nine explicit runs are reported separately.
- **Costs** were previously given as $2.88 + $7.53 (from rounded per-run figures). Corrected to $2.87 + $7.54 = $10.41 (exact sums 2.8719 and 7.5383).
- **Verification** was previously merged into one verdict ("correct; verified"). Artifact correctness, transcript evidence of the agent's own checks, and the final claim are now separate.
- **Evidence:** cleaned transcripts and final diffs for all 36 runs were added. Process and activation statements were previously supported only by summaries; they now cite transcripts, except per-run loading for explicit runs, which is inferred from the probe.
- **Harness:** the packaged scripts first looked for fixtures, prompts, and run folders beside themselves, and did not include the skill-set setup. They now run from the repository layout and include `setup_skillsets.sh`.
- One grader pattern missed "isn't ready to ship"; corrected (the answer had said not ready).

## Harness notes from the original run

- The first launch failed before any model call (a relative path in the scratch harness); it was fixed and rerun.
- The grader first counted an added regression test as "tests edited"; it now distinguishes added tests from modified ones.
