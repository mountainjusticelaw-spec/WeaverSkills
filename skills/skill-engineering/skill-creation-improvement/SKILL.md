---
name: skill-creation-improvement
description: Create a new agent skill (SKILL.md package) or improve an existing one so it triggers at the right times, does its job reliably on both Claude and ChatGPT or Codex, and carries the evidence its status claims. Covers capturing intent, checking for existing skills first, writing a trigger-accurate description, structuring instructions with progressive disclosure, writing evaluation cases before trusting the skill, running and judging evaluations, improving from failures and feedback without overfitting, versioning, and updating the catalog. Use when someone asks to make, write, build, draft, turn a workflow into, fix, tune, or improve a skill, or when a skill misfires, under-triggers, or gives poor results.
---

# Skill Creation and Improvement

## Purpose

Turn recurring work into skills that are worth having: specific enough to help, general enough to reuse, honest about their status. A skill is not competent because it is packaged; it is competent when its evaluation says so.

## When to use

- "Make a skill for X", "turn what we just did into a skill", "draft a skill for the office's intake process".
- "This skill doesn't trigger when it should", "it gives poor results", "update it for the new process".
- Feedback or an improvement request arrives from a consuming project.

## When not to use

- Looking for an existing skill to reuse: `skill-discovery-assessment` (run it first when building something new).
- One-off work that will not recur: just do the work.

## Inputs

What the skill should enable, when it should trigger (and similar situations when it should not), what good output looks like, who will use it, which platforms, and any examples of the work done well or badly. If the current conversation already contains the workflow, extract it first and confirm gaps with the person.

## Create

### 1. Capture intent and check for prior art

Write a one-paragraph brief: purpose, users, triggers, non-triggers, inputs, outputs, failure modes that matter. Run `skill-discovery-assessment` briefly: if a sound, licensed skill exists, adapting it may beat writing a new one.

### 2. Design

Follow [references/authoring-guide.md](references/authoring-guide.md):

- **Name**: lowercase, hyphenated, at most 64 characters, equal to its folder name.
- **Description**: the main trigger. Say what the skill does *and* the concrete situations and phrasings that should invoke it, at most 1024 characters, no angle brackets. Be specific enough to trigger reliably, but do not demand use ("always use this for everything"); over-triggering costs the owner time and conflicts with proportional process.
- **Body**: purpose, when and when not to use, inputs, method, output, quality bar, known limitations. Explain why steps matter instead of stacking MUSTs; capable models follow reasons better than commands.
- **Progressive disclosure**: keep `SKILL.md` under about 500 lines; move detail into `references/` and link it one level deep with a note on when to read it. Add `scripts/` only for deterministic, repeated operations.
- **Portability**: no platform-specific tool names in the method; add a short "Platform notes" section if needed.

### 3. Write evaluation cases before trusting the skill

In `evals/cases.md`: activation cases (should and should-not, including near misses that share keywords), core tasks with checkable expected behavior, and edge and failure cases (missing input, bad input, out of scope, things to refuse or flag). Mark **critical** any case whose failure would make the skill unsafe or useless. See [references/evaluation-guide.md](references/evaluation-guide.md).

### 4. Build and check structure

In WeaverSkills: start from `templates/skill/`, place the skill at `skills/<category>/<name>/`, add the `catalog.json` entry in the same commit, and run the repository checks. Passing structural checks supports status `structurally-checked`, nothing more.

### 5. Evaluate

Run the cases on a named platform and model. Where possible compare with a baseline (no skill, or the previous version). Prefer a judge who did not build the skill: the owner, or a separate agent without the builder's context. Record each run in `evals/results.md` with date, platform, model, skill version, judge, and pass or fail per case with notes on failures. Status `evaluated` requires every critical case to pass and every non-critical failure to be fixed or recorded as an accepted limitation.

## Improve

1. **Reproduce** the failure or feedback as a case in `evals/cases.md` before changing anything.
2. **Diagnose**: is it triggering (description), method (body), knowledge (references), or environment (missing tool)? Read transcripts if available, not just final outputs.
3. **Generalize the fix**: change what would help across many prompts, not just the failing example. Remove instructions that are not pulling their weight. If several runs reinvent the same helper, bundle it as a script.
4. **Re-run** the whole case set, not only the new case, and record the run.
5. **Version** (semantic versioning): patch for wording fixes with no behavior change, minor for new capability, major for a changed contract (inputs, outputs, or triggers). A material change reverts `evaluated` to `structurally-checked` until re-run.
6. **Update** the catalog entry's version, status, and date. Never push an update into a consuming project silently; installing or updating there needs the owner's approval.

## Output

The skill package (or a diff to it), its eval cases, the catalog change, the check results, and a short report: what changed, why, what was run, results, status claimed and the evidence for it, and remaining limitations.

## Quality bar

- Description names concrete trigger situations and stays within limits.
- Body explains reasons; no unexplained absolute rules.
- Evaluation cases exist with critical markers before any claim beyond `structurally-checked`.
- Status claimed matches evidence recorded.

## Known limitations

- Trigger behavior varies by platform and model; a description tuned on one may need re-testing on the other.
- Self-judged evaluations are weak evidence; note when the builder was the only judge.

## Credits

Method informed by Anthropic's skill-creator guidance, the Agent Skills specification, and the subagent pressure-testing idea in obra/superpowers `writing-skills`; see [references/authoring-guide.md](references/authoring-guide.md) for sources. No text copied.
