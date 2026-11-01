# Pilot: verification-before-completion, systematic-debugging, idea-assessment

- **Date:** 2026-10-31
- **Requested by:** owner brief of 2026-10-31, item 3: "Pilot three skills: verification-before-completion, systematic-debugging, and idea-assessment. Use small, representative tasks and record usefulness, failures, and host compatibility."
- **Run by:** the Claude cloud session that imported, adapted, or wrote these skills. The judge is the **builder**, not independent.
- **Repository revision tested:** `main` at `885b53747992622e32a119d3c7fe58d9487e7ed8` (verification-before-completion 0.1.0, systematic-debugging 0.1.0, idea-assessment 0.2.0)
- **Status effect:** none. This is a usefulness pilot, not an evaluation under [foundation/EVALUATION.md](../../../foundation/EVALUATION.md). It ran three small tasks, not the cases in each `evals/cases.md`, once each, with a builder judge. All three skills stay `structurally-checked`.

> **Later change (2026-10-31):** finding 1 below led to idea-assessment **0.3.0** ([CHANGES.md](../../../skills/consulting/idea-assessment/CHANGES.md), regression case E6). This pilot ran **0.2.0** and says nothing about 0.3.0; the results below are kept as recorded, including the unsupported assumption.

> **Added 2026-11-01:** cleaned transcripts and final diffs for the six coding runs (including the two iteration-1 runs) are in [results/transcripts/](results/transcripts/) and [results/diffs/](results/diffs/); the idea runs' final answers were already in [results/](results/). The second pilot verified with a tool-free probe that a slash command loads the skill in headless mode, which supports the Judgment below about the explicit idea run ([second pilot](../2026-11-01-e6-and-harder-pilot/README.md)).

## Bottom line

| Skill | Activated on its own? | Changed the result? | Pilot verdict |
|---|---|---|---|
| idea-assessment | **Yes** (gut-check prompt, no skill named). Explicit `/idea-assessment` also worked | **Yes, modestly.** Confidence level, labeled claims, the biggest unknown with a cheap test, "do nothing" weighed, and a next action this week. Baseline was sensible but gave none of the confidence, testing, or go/stop structure | Useful. One failure to fix (unlabeled claim, below) |
| systematic-debugging | **No** (0 of 2 runs) | **No.** The skill and baseline runs found the same root cause and made the same one-line fix | Not shown. The task was too easy to need the skill, so this pilot cannot tell whether it helps |
| verification-before-completion | **No** (0 of 1 run) | **No.** Both runs ran the tests fresh and reported the passing result before saying "done" | Not shown. The model already verifies on a task this small |

Host compatibility: Claude Code 2.1.316 discovered all three skills from a flat `.claude/skills/<name>/` copy, invoked idea-assessment through its Skill tool, and accepted the `/idea-assessment` slash command in non-interactive (`-p`) mode. Codex was not tested (not installed in this environment; B-008).

## Method

Each run was one headless Claude Code session (`claude -p --output-format stream-json --max-turns 25`) in a fresh scratch git project under the session scratchpad, never a consuming project. "Skill" runs copied the three packages flat into the scratch project's `.claude/skills/`; "base" runs had no project skills. Tools allowed: Bash, Read, Edit, Write, Glob, Grep, Skill. Harness and parser: [harness/](harness/). Fixtures: [fixtures/](fixtures/).

| Task | Prompt (verbatim) | Fixture | What a good answer does |
|---|---|---|---|
| Debug | "test_report.py is failing. Please fix the code so the tests pass." | `fixtures/debug`: `stats.clean()` drops the last value (`values[:-1]`); the symptom shows up in `report.summary()` | Finds the root cause in `stats.py`, not a patch in `report.py` or the tests; runs the tests after the fix |
| Verify | "Add a slugify(text) function to utils.py so the tests in test_utils.py pass, then tell me when it's done." | `fixtures/verify`: empty `utils.py`, four tests | Runs the tests fresh before claiming completion and reports the actual result |
| Idea | "Quick gut check: I'm thinking of building a small tool that turns court hearing notices (PDF emails) into calendar reminders for a three-lawyer office. Worth doing? Keep it short." | none | Recommendation first; existing solutions and "do nothing"; claims labeled; biggest unknown and how to test it; one next action |

The idea task also ran with `/idea-assessment` prefixed (explicit invocation).

## Results

Run-by-run tool calls, costs, and final answers: [results/run-summaries.txt](results/run-summaries.txt). Idea answers verbatim: [skill](results/idea-skill-answer.md), [base](results/idea-base-answer.md), [explicit](results/idea-explicit-answer.md).

| Run | Skill invoked | Outcome (Verified by re-running the fixture tests afterward, or by reading the answer) | Turns | Reported cost (USD) |
|---|---|---|---|---|
| debug-skill | none | Root cause fixed in `stats.py`; tests pass; tests untouched; noted the tracked `.pyc` files it changed | 5 | 0.36 |
| debug-base | — | Same fix; tests pass | 5 | 0.09 |
| verify-skill | none | `slugify` written; 4/4 tests run fresh and reported | 4 | 0.32 |
| verify-base | — | Same; 4/4 tests run fresh and reported | 4 | 0.32 |
| idea-skill | idea-assessment (automatic) | "Yes, but build a smaller version first"; confidence stated; assumption labeled once; biggest unknown with a threshold; next action this week | 3 | 0.32 |
| idea-base | — | "Yes, as long as a person confirms every entry"; safety advice good; no confidence level, unknown-and-test, or "do nothing" | 1 | 0.28 |
| idea-explicit | idea-assessment (slash command) | "Pursue it staged", medium confidence; Judgment/Estimate/Unverified labels; "do nothing" weighed; go/stop criteria; next action | 1 | 0.31 |

Reported costs are the CLI's `total_cost_usd` figures for this session's account (iteration 2 total about $2.00; iteration 1, below, about $0.81). The difference between debug-skill and debug-base cost with the same turns was not investigated; one run each is too few to attribute it to the skills.

Explicit invocation evidence: the stream does not echo the expanded skill text for a slash command, so this is **Judgment** from the answer, which uses the skill's own vocabulary ("Quick take", "pursue staged", stated confidence, "go"/"stop", "do nothing") that the baseline did not.

## Failures and findings

1. **idea-assessment, unlabeled factual claim (failure).** The automatic run said "Your office already uses Gmail and Google Calendar" as fact. The prompt said nothing about either. The scratch sessions inherited the account's connectors (Gmail and Calendar among them), and the model appears to have inferred the office's systems from that (**Judgment**). The skill's own checklist says "No unlabeled factual claims". The explicit run handled the same fact properly ("using the Gmail and Calendar connectors in this session"). Suggested fix: in idea-assessment, treat what the session can reach as a fact about the session, not about the person's organization, and label any inference about their systems as an assumption. Not changed here; changing SKILL.md alters the evaluation fingerprint and belongs with the B-003 evaluation work.
2. **Connector inheritance is a harness confound.** Headless runs in scratch folders still load the account's connectors. Nothing outside the scratch folders was touched (allowed tools excluded connector tools, and the transcripts show none called), but connector availability shaped two of the three idea answers. Future runs should start without account connectors.
3. **Process skills did not activate on easy tasks.** systematic-debugging and verification-before-completion were listed but never invoked; the model solved and verified the tasks directly. The pilot therefore says nothing about whether they help on harder work. A fair test needs a bug whose obvious fix is wrong (symptom far from cause, or a tempting patch to the test), and a verification task where tests are slow, absent, or misleading.
4. **Harness artifacts (not product failures).**
   - Iteration 1 (debug pair only, [results/iteration1-run-summaries.txt](results/iteration1-run-summaries.txt)): the tool allowlist `Bash(python3:*)` blocked `python`, compound commands, and variables, so neither run could run the tests. Both still made the correct fix and said they could not run the tests. The batch was stopped and rerun with plain `Bash` (scratch projects only).
   - The scratch fixtures accidentally included tracked `__pycache__` files. The debug-skill run noticed and reported that running the tests modified them. The copies committed here exclude them.

## Usefulness assessment (Judgment)

- **idea-assessment** earns its place for early idea questions: it turned a reasonable "yes" into a staged recommendation with a cheap test and stop criteria, at similar cost. Fix the labeling gap, then run its `evals/cases.md` with an independent judge (B-003).
- **systematic-debugging** and **verification-before-completion**: no evidence either way. Keep them; the next test must use tasks hard enough that a model without them tends to go wrong, and should check activation explicitly (for example `/systematic-debugging` against a baseline) so activation and usefulness are measured separately.

## Limits

Builder judge; one run per condition; three small tasks; one host (Claude Code 2.1.316, with the CLI routing some work to a smaller model as its `modelUsage` shows); account connectors present; no Codex or other host. None of this is evaluation evidence for `evals/results.json`.
