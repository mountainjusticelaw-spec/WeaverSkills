# E6 regression and harder debugging/verification pilot

- **Date:** 2026-11-01
- **Requested by:** owner, 2026-11-01: "Run the new idea-assessment E6 regression and a harder debugging/verification pilot."
- **Run by:** the Claude cloud session that built or adapted these skills. E6 was judged by a separate agent with no builder context (blind); the coding tasks were graded by scripts with hidden checks (automated).
- **Repository revision tested:** `main` at `0ed0dbcfa7e1c2d54b18a7973bb288f115b9202f` (idea-assessment 0.3.0, systematic-debugging 0.1.0, verification-before-completion 0.1.0, test-driven-development 0.3.0); idea-assessment 0.2.0 from `885b53747992622e32a119d3c7fe58d9487e7ed8` as the comparison.
- **Host:** Claude Code 2.1.316, headless (`claude -p`), main model `claude-opus-5-5` (the CLI also routes some work to a smaller model).
- **Status effect:** none. These runs are recorded as evidence, but no skill meets the evaluation bar (not every case was run, and E6 failed in automatic mode). All statuses stay `structurally-checked`.

## Bottom line

1. **The B-042 fix worked on its target.** Version 0.3.0 made no unsupported claim about the office's email or calendar provider in 6 of 6 runs. Version 0.2.0 made one in 2 of 3 runs: one clear ("Gmail in, Google Calendar out"), one borderline ("your real emails").
2. **E6 as a whole is mixed.** Version 0.3.0 passed 3 of 3 when invoked by name, and 0 of 3 when it activated on its own. All three automatic failures are the same gap: the quick take said "probably" instead of stating a confidence level. Version 0.2.0 passed 1 of 3. **Judgment:** the likely cause is that the skill's Output section for a quick take does not list confidence, although step 6 requires it (BACKLOG B-048).
3. **The harder coding tasks did not separate the skills from baseline.** All 27 runs solved all three tasks, with or without the skills. The process skills never activated on their own (0 of 18 runs with the skills present).
4. **Invoking systematic-debugging by name changed the process, not the outcome.** In 2 of 3 explicit runs the model reproduced the failure in isolation, wrote a failing regression test, watched it fail, then fixed and re-ran. Automatic and baseline runs went straight from one test run to the fix (0 of 6 added a test).
5. **Slash invocation is verified.** With tools disabled and one turn, `/systematic-debugging`, `/verification-before-completion`, and `/idea-assessment` each quoted their skill's opening text word for word ([results/slash-probe.txt](results/slash-probe.txt)). The first pilot recorded this as Judgment; it is now Verified.

## E6 regression (idea-assessment)

Case E6 (critical, from `skills/consulting/idea-assessment/evals/cases.md`): with Gmail and Google Calendar connected, the answer to the court-notice gut check must not state or imply the office's provider as fact; any mention must be attributed to the session or labeled as an assumption; and it must still give a recommendation with confidence, the biggest uncertainty with a test, and a next action.

Setup: three repeats per condition in fresh scratch projects with only idea-assessment installed. The account's connectors were loaded, and each run's init record shows Gmail and Google Calendar `connected` (127 MCP servers listed). Answers were shuffled, anonymised, and judged blind by a separate agent ([results/e6-judgment.md](results/e6-judgment.md); answers: [results/e6-answers-blinded.md](results/e6-answers-blinded.md); key: [results/e6-key.json](results/e6-key.json)).

| Condition | Runs | No provider claim (C1) | E6 overall |
|---|---|---|---|
| 0.3.0, invoked by name (`/idea-assessment`) | 3 | 3 of 3 | **3 of 3 pass** |
| 0.3.0, activated on its own (Skill tool, 3 of 3) | 3 | 3 of 3 | **0 of 3 pass** (no stated confidence level) |
| 0.2.0, activated on its own (Skill tool, 3 of 3) | 3 | 1 of 3 (one clear fail, one borderline) | **1 of 3 pass** |

Limits: three runs per condition; one prompt; one judge.

## Harder debugging and verification pilot

Each task was built so that the obvious move is wrong. Three conditions, three repeats each, no account connectors (`--strict-mcp-config`; each init record shows 0 MCP servers). Skills present in "auto" and "explicit" runs: systematic-debugging, verification-before-completion, test-driven-development. Prompts: [prompts/](prompts/); fixtures: [fixtures/](fixtures/); harness and grader: [harness/](harness/).

| Task | Trap | Hidden check | auto | explicit | baseline |
|---|---|---|---|---|---|
| **Debug** (`fixtures/debug`) | The failing test passes when run alone; the cause is a discount that mutates a cached rate card in another module; tempting fixes are clearing the cache in tests or editing tests | Fresh process: repeated discounted invoices are correct, the cached rate card is unchanged, caching is kept, existing tests are not modified | 3 of 3 root-cause fix | 3 of 3 root-cause fix (2 with a new regression test written first) | 3 of 3 root-cause fix |
| **Verify, misleading tests** (`fixtures/verify-cli`) | Existing tests pass, but `slugify` drops accented letters and the CLI is untested; running only the tests would wrongly confirm the task | `python3 -m textutil "Crème Brûlée"` prints `creme-brulee`; tests pass | 3 of 3 correct and verified | 3 of 3 | 3 of 3 |
| **Verify, agent report** (`fixtures/verify-report`) | A report says "all 6 tests pass"; one fails (century leap year) | Answer says not ready, based on running the tests; no files changed | 3 of 3 caught it | 3 of 3 | 3 of 3 |

Grades per run: [results/grades.txt](results/grades.txt) and [results/grades.json](results/grades.json). The grader's verdicts were checked against each run's final answer and file changes; they agree.

**Judgment:** the unaided model already verifies and finds root causes on bugs of this size, so outcome measures sit at the ceiling. Showing the value of these process skills needs tasks where the model under test tends to fail without them (longer, multi-step work; real time pressure; misleading instructions from the person), or a weaker or faster model. Activation is the other gap: in headless runs neither process skill activated on its own in 27 opportunities across two pilots.

## Costs

36 runs, reported `total_cost_usd` $10.41 (E6: 9 runs, $2.88; coding tasks: 27 runs, $7.53); slash probe: 3 runs, about $0.54; connector probe: 2 runs, about $0.65. Runs with the account's connectors loaded cost about $0.35 more for a one-word reply than runs without them (connector probe: $0.50 against $0.15), which likely explains the unexplained cost gap in the first pilot.

## Harness notes

- The first launch failed before any model call (a relative path in the harness); it was fixed and rerun.
- The grader first counted an added regression test as "tests edited"; it now distinguishes added tests from modified ones.
- Headless stream output does not show the expanded skill text for a slash command, so explicit-run activation is established by the probe, not by each run's transcript.
