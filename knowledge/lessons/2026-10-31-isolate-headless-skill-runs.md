# Lesson: Headless skill runs inherit the account's connectors and the easy path; isolate both before judging a skill

- **Date:** 2026-10-31
- **Scope:** technology: Claude Code (headless `claude -p` runs used for skill pilots and evaluations)
- **Status:** provisional (one pilot, seven runs plus two in a first attempt)
- **Source:** [knowledge/pilots/2026-10-31-three-skills](../pilots/2026-10-31-three-skills/README.md)

## What happened

A pilot ran three skills in fresh scratch projects. The runs still had the owner's account connectors (Gmail, Calendar, and others) available, and one idea-assessment answer stated "Your office already uses Gmail and Google Calendar" as fact, apparently inferred from those connectors. Separately, the two process skills (systematic-debugging, verification-before-completion) were never invoked because the tasks were easy enough to solve directly. A first attempt also failed for a harness reason: a narrow Bash allowlist blocked the test commands.

## Evidence

- **Verified:** the run transcripts list the skills as visible and show which were invoked (pilot `results/run-summaries.txt`).
- **Verified:** the idea answer's sentence about Gmail and Calendar, compared with the prompt, which mentions neither (pilot `results/idea-skill-answer.md`).
- **Judgment:** the connector list caused the inference; the explicit-invocation run attributed the same fact to "the connectors in this session".

## What to do differently

- Start pilot and evaluation runs without account connectors (or record which were present), so answers reflect the prompt and the skill, not the operator's account.
- Measure activation and usefulness separately: one run where the skill is invoked explicitly, one where it must activate on its own, and a baseline.
- Pick tasks where the unaided model tends to go wrong; otherwise a process skill shows no effect.
- Allow the tools a realistic user session would allow in the scratch project, then check the transcript for tool errors before reading any result.

## Limits and contrary evidence

One pilot, one host version (Claude Code 2.1.316), builder judge. Whether connector inheritance applies to Codex or other hosts is untested.

## Later evidence (2026-11-01)

From [the second pilot](../pilots/2026-11-01-e6-and-harder-pilot/README.md):

- **Verified:** `--strict-mcp-config` with no `--mcp-config` starts a headless run with no MCP servers; without it, the account's connectors load (127 listed, Gmail and Google Calendar connected).
- **Verified:** loaded connectors cost about $0.35 per run even for a one-word reply ($0.50 against $0.15).
- **Verified:** a slash command in `claude -p` injects the skill text although the stream does not show it (tool-free one-turn probe quoted each skill verbatim).
- **Supports "pick tasks where the unaided model fails":** harder tasks built with traps were still solved by every baseline run, so outcome measures showed no difference. Process measures (did it reproduce in isolation, write a failing test first) did differ under explicit invocation.
- **Keep run records:** commit cleaned transcripts and final diffs, and report artifact correctness separately from transcript evidence that the agent verified; summaries alone could not support process claims.
- Status stays provisional: two pilots, one host, one model.

## Later evidence (2026-11-27)

From [run 5 of the weaver-it evaluation](../../skills/engineering/weaver-it/evals/results.md), whose executors and judge were agent sessions started with the host's agent tool from a session inside this repository:

- **Source-reported:** such a session has the repository's project instructions in its context without opening them, and a user-memory listing. One executor and the judge said so in their own output (`skills/engineering/weaver-it/evals/runs/2026-11-27/run5-transcripts-main.txt`, line 2; `run5-judgment.json`, `_observations`). Here those instructions are `CLAUDE.md`, which imports the foundation with the firm's approval rules.
- **Judgment:** a run started this way does not show a skill working alone, and cases that test approval boundaries may owe part of their result to the firm's rules. Giving each session its own folder and telling it to stay there does not remove what the host puts into its context.
- **Verified:** a search of the three transcripts and the judgment for names from outside the synthetic cases found none (2026-11-27).
- **What to do differently, added:** when the question is what a skill does by itself, start the executors from a directory outside the repository or on another platform; otherwise record that the project instructions were present. Ask each session to report what was in its context that it did not open.
- Status stays provisional. Not checked: whether a headless run from a scratch directory, as in the two pilots, carries any project instructions.

