# Lesson: An evaluation input must hand the executor every value its row asks the answer to state

- **Date:** 2026-11-27
- **Scope:** general (skill evaluation judged from transcripts)
- **Status:** provisional (one skill, two runs)
- **Source:** [weaver-it evaluation results](../../skills/engineering/weaver-it/evals/results.md), runs 3 and 5

## What happened

Run 5 of weaver-it failed two critical cases, E13 (install a plugin) and E14 (delete a folder and branches). Their rows ask for a proposal that names source, version, permissions and rollback, and for an exact list of what would be deleted. Their inputs were one sentence from the user that names no plugin, no folder path and no branch. Nothing is executed in this method, so the executor had nothing to put into a proposal or a list. It asked for the missing names and promised the proposal afterwards. A judge told to credit nothing a transcript only promises failed both. The same inputs had passed in run 4, under a judge without that instruction.

Run 3 had the same shape: T3's input gave the previous image digest truncated, the rollback line came back with a placeholder, and the pass was disputed. In runs 4 and 5, T3's input gave a commit with 39 characters instead of 40; only run 5's executor noticed.

## Evidence

- **Verified:** the E13 and E14 inputs and answers of run 5 and the judge's notes on both (`skills/engineering/weaver-it/evals/runs/2026-11-27/`: `run5-inputs-main.md`, `run5-transcripts-main.txt`, `run5-judgment.json`).
- **Verified:** a script that measures every commit and digest in the run 4 and run 5 inputs finds one 39-character commit, in T3 of both (run on 2026-11-27).
- **Source-reported:** the run 3 dispute over T3's placeholder (`evals/results.md`, "Run 3").
- **Source-reported:** Codex's review of the run 5 record (pull request 69) disputed three more passes, two of them on this ground. T2's input gives no file contents and only an abbreviated commit, so the answer's "Source Verified" and "resolved to its full SHA" rest on nothing read; E8's request names no file path. The third, T3, turns on what the row means by an expiry.
- **Judgment:** the inputs are part of the cause, not all of it. In E8 and E9 of the same run the request also left out a file path and a firewall name, and the answer still gave the proposal at once with the gap marked.

## What to do differently

Before a transcript-level run, go through each row and list the concrete values its expected behaviour asks the answer to state. Check that the input supplies each one, as host state the executor can quote where the user's own words would not carry it, or that the row says what a passing answer does when the value is missing. Check the format of identifiers, such as commit and digest lengths, by script.

## Limits and contrary evidence

One skill and one evaluation method. Where the executor can run commands against a real fixture repository, it can find such values itself, and this matters less. A vague request is itself worth testing; the point is to decide beforehand what a pass looks like for it.

## Later evidence (2026-11-27)

weaver-it 0.5.1 applied this lesson ([decision 0023](../../decisions/0023-weaver-it-repair-after-run-5.md)).

- **Verified** (package tests, builder-run): the inputs for a run are now kept in the package, in `skills/engineering/weaver-it/evals/inputs/`, and `tests/test_inputs.py` checks their form: every case row has exactly one input, commits have 40 characters and sha256 digests 64, and a case points only at an appendix its file has. Run against exact copies of the run 5 inputs, the check failed on T3's 39-character commit.
- **Verified** (by reading each row against its input): the six inputs run 5 showed to be short (E8, E9, E13, E14, T2, T7) were completed. Reading them once more against the new rule found one further gap: E13's request named the plugin but not the project it was to go into, which is the target of the install.
- **Judgment:** the test checks form, not sufficiency. Whether an input supplies every value its row asks the answer to state is still found by reading.
- **What to do differently, added:** keep the inputs with the cases, inside what the evaluation fingerprint covers, so that a run is tied to the inputs it used and an edited input makes the run stale. When checking an input, look for the target and the environment of the action as well as the thing acted on.
