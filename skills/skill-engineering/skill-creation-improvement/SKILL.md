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

**Keep client material out of the package.** Examples of real work often come from real matters. A skill is copied, shared, and published far beyond the matter, so generalize: replace names, case and matter numbers, and identifying facts with invented ones, and keep the real examples where they came from. If a step only makes sense with a specific client's facts, it belongs in that engagement's records, not in a reusable skill.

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
- **Credentials**: if the skill needs an API key or other secret, say what it needs and where it must come from (the platform's secret store or the person's environment) in two places: the body, which every platform loads, and the `compatibility` field, which tells a host before loading. If the target installer rejects `compatibility` (one ChatGPT installer has), drop the field for that package and say so in the body; the body statement is never optional. Never put a credential, or a placeholder file meant to hold one, in the package.

### 3. Write evaluation cases before trusting the skill

In `evals/cases.md`: activation cases (should and should-not, including near misses that share keywords), core tasks with checkable expected behavior, and edge and failure cases (missing input, bad input, out of scope, things to refuse or flag). Give each case an ID that starts with `A`, `T`, or `E` and a number (`A1`, `T2`, `E3`), and mark **critical** (`yes` in the last column) any case whose failure would make the skill unsafe or useless. See [references/evaluation-guide.md](references/evaluation-guide.md).

### 4. Build and check structure

In WeaverSkills: start from `templates/skill/`, place the skill at `skills/<category>/<name>/`, add the `catalog.json` entry in the same commit, and run the repository checks. Set the entry's `risk` (low, moderate, or high) by what the skill can do, not its topic, per `foundation/AUTHORIZATION.md` section 5; when unsure use the higher class and say why. A moderate or high skill also needs, before installation, a boundary section in `SKILL.md` (what it may touch, send, or spend, that it defaults to a preview or dry run, and what it asks before doing) and a critical edge case in `evals/cases.md` whose row contains the word "boundary". Passing structural checks supports status `structurally-checked`, nothing more. If the skill has scripts, give them tests that run on synthetic input. Write the package as text the model reads, not as something the host runs: leave out `allowed-tools`, `hooks`, and body lines that start with `` !`command` ``, because a host such as Claude Code acts on them without asking the person (pre-approved tools, commands on events, shell commands run when the skill loads). If one is truly needed, record why, set the risk class to at least moderate, and name it in the boundary section ([references/authoring-guide.md](references/authoring-guide.md) has the details). Text pasted from documents, web pages, or chat can carry invisible characters into a package without anyone seeing them; run a hidden-text check on your own package before calling it done (`skill-discovery-assessment` has one).

### 5. Evaluate

Run the cases on a named platform and model. Where possible compare with a baseline (no skill, or the previous version). Prefer a judge who did not build the skill: the owner, or a separate agent without the builder's context.

Record each run in a form a script can check, not only as prose: date, platform, exact model, skill version, a fingerprint of the package content and cases at the time of the run, the judge and their relationship to the skill (independent, builder, or automated), and pass or fail for every case with a note on each failure. In WeaverSkills this is `evals/results.json` (template in `templates/skill/evals/results.json`; fingerprint from `python3 scripts/validate.py --digest skills/<category>/<name>`), and the validator rejects incomplete, failing, or stale evidence; `evals/results.md` may hold the readable narrative but is not evidence on its own. Status `evaluated` requires a run for the current version and fingerprint in which every critical case passes and every non-critical failure is fixed or recorded as an accepted limitation, in the record and in `SKILL.md`.

## Improve

1. **Reproduce** the failure or feedback as a case in `evals/cases.md` before changing anything.
2. **Diagnose**: is it triggering (description), method (body), knowledge (references), or environment (missing tool)? Read transcripts if available, not just final outputs.
3. **Generalize the fix**: change what would help across many prompts, not just the failing example. Remove instructions that are not pulling their weight. If several runs reinvent the same helper, bundle it as a script.
4. **Re-run** the whole case set, not only the new case, and record the run.
5. **Version** (semantic versioning): patch for wording fixes with no behavior change, minor for new capability, major for a changed contract (inputs, outputs, or triggers). Any change to fingerprinted content (instructions, supporting files, eval cases and fixtures) changes the fingerprint, so earlier runs no longer count for the new content: the skill is `structurally-checked` again until a run on the new version is recorded. Change logs, provenance records (`UPSTREAM.json`, `INSPECTION.md`, `CHANGES.md`), and result files are outside the fingerprint, so editing only those does not reset the status. Record what changed and why in a change log (`CHANGES.md`).
6. **Update** the catalog entry's version, status, and date, and re-check its risk class if what the skill can do changed. Never push an update into a consuming project silently; installing or updating there needs the owner's approval.

## Output

The skill package (or a diff to it), its eval cases, the catalog change, the check results, and a short report: what changed, why, what was run, results, status claimed and the evidence for it, and remaining limitations.

## Quality bar

- Description names concrete trigger situations and stays within limits.
- Body explains reasons; no unexplained absolute rules.
- Evaluation cases exist with critical markers before any claim beyond `structurally-checked`.
- Status claimed matches evidence recorded, for the current version and content.
- No client material or credential anywhere in the package.

## Known limitations

- Trigger behavior varies by platform and model; a description tuned on one may need re-testing on the other.
- Self-judged evaluations are weak evidence; note when the builder was the only judge.

## Credits

Method informed by Anthropic's skill-creator guidance, the Agent Skills specification, and the subagent pressure-testing idea in obra/superpowers `writing-skills`; see [references/authoring-guide.md](references/authoring-guide.md) for sources. No text copied.
