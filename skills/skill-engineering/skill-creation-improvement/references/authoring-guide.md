# Skill authoring guide

## Frontmatter (Agent Skills specification)

| Field | Required | Rule |
|---|---|---|
| `name` | yes | 1-64 chars; lowercase letters, digits, hyphens; no leading, trailing, or double hyphen; equals folder name |
| `description` | yes | 1-1024 chars; what it does and when to use it; no angle brackets (some validators reject them) |
| `license` | no | License name or bundled file name; set it for upstream-derived skills |
| `compatibility` | no | 1-500 chars; environment needs (tools, network, binaries) |
| `metadata` | no | String-to-string map |
| `allowed-tools` | no | Pre-approves tools. In Claude Code the listed tools run without asking while the skill is active, so leave it out unless the owner has a recorded reason; a package that carries it is at least risk class moderate |

**Fields and lines a host runs.** Claude Code also reads `hooks` (commands run on events), `context: fork` with `agent` (the skill runs as a separate agent), `disable-model-invocation`, `user-invocable` and `model`; the WeaverSkills validator rejects all of these. In the body, a line that starts with `` !`command` `` (or a ```` ```! ```` block) is run as a shell command when the skill loads, before the model reads anything, and its output replaces the line. None of these asks the person first. Write a firm skill as text the model reads: put commands in the method as steps the agent proposes or runs under its normal approvals, or in `scripts/` with tests. Source: Claude Code skills and hooks documentation (code.claude.com/docs/en/skills and /hooks, read through the Context7 index on 2026-12-19 and 2026-12-20).

Keep each frontmatter value on one line (a WeaverSkills validator rule; the specification itself allows `metadata` as a YAML mapping over several lines, see BACKLOG B-016). Any other field fails the WeaverSkills validator. Some installers are stricter than the specification: a ChatGPT personal-skill installer rejected `compatibility` (observed, recorded in `skills/VERIFICATION.md`), so state environment needs in the body too.

## Writing the description

The description is read by the model when deciding whether to load the skill, alongside many other descriptions. It should:

1. Open with what the skill does, in plain words.
2. Name the concrete situations, phrasings, and inputs that should trigger it, including indirect ones ("or simply describes an idea and asks for thoughts").
3. Distinguish it from neighbors when confusion is likely.

Avoid: vague verbs only ("helps with documents"), a list of keywords with no situations, and demands ("MUST be used for any task"). Models tend to under-trigger skills on complex tasks, so be specific and generous about situations; but forcing language overrides the owner's own judgment about proportional process.

Test triggering with should-trigger and near-miss should-not-trigger prompts (see evaluation-guide.md).

## Body structure

Recommended sections: Purpose; When to use; When not to use (and what to use instead); Inputs (and what to do when missing); Method; Output; Quality bar; Known limitations; Platform notes (optional); Credits (for adapted or informed work).

Style:

- Imperative, concrete steps.
- Explain why a step matters; reserve absolute rules for safety and authorization boundaries, and give the reason even then.
- Prefer one good example to many rules.
- Use tables for repeated structures (labels, decisions, checklists).

## Progressive disclosure

- Level 1: name and description, always loaded.
- Level 2: `SKILL.md` body, loaded when triggered; keep under about 500 lines.
- Level 3: `references/`, `scripts/`, `assets/`, loaded or run when needed. Link each reference from `SKILL.md` with when to read it. Keep links one level deep. Large references get a table of contents.

## Portability between Claude and ChatGPT/Codex

- Both consume `SKILL.md` with `name` and `description`. Codex packages may add `agents/openai.yaml`; add it at packaging time only if needed.
- Write methods in terms of actions ("search the web", "read the file"), not tool names.
- Put platform-specific instructions in a "Platform notes" section.
- Self-contained packages: copy small templates into `references/` rather than linking outside the skill folder, so the package works when published.

## Sources

- Agent Skills specification, agentskills/agentskills `docs/specification.mdx` at `69ef37e9424c0a7ea9dd2293b559e43ec8176379` (CC-BY-4.0). Summary: `sources/upstream/agentskills-specification.md` in the WeaverSkills repository. Re-checked 2026-11-20 at `83021e2be457a9b6679148719c1f6074f0ad975e` (2026-11-04): the frontmatter table above is unchanged; the last change to the specification file was 2026-08-04 (clarifying `metadata`).
- Anthropic skill-creator guidance as loaded in a Claude session on 2026-10-31; upstream at anthropics/skills `skills/skill-creator` (Apache-2.0), examined at `ca45fc496a3436251f191354091d557da31c15b5`. Ideas used: progressive disclosure levels, description as primary trigger, with-skill versus baseline comparison, generalizing from feedback. On 2026-11-20 the copy loaded in a Claude session stored test cases as one folder per case (`prompt.md`, `case.yaml`, `graders/`), a layout it says `claude plugin eval` reads, while the public repository at `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` (2026-11-16) still used `evals/evals.json`. Re-checked 2026-12-20: the public repository's `HEAD` is `c82f95bc9d46711013adb11f692bcd915f559ce0` and `skills/skill-creator` last changed there at `b9e19e6` (2026-04-20), still on `evals/evals.json`; the session copy still describes per-case folders. Its trigger tester (`scripts/run_eval.py`) writes a temporary command file into the nearest `.claude/commands/` above the working directory and runs `claude -p` three times per query, and its viewer (`eval-viewer/generate_review.py`) stops any process already listening on the port it wants. Run either only in a scratch project, not in a repository checkout or on a shared machine. The firm's `evals/cases.md` and `evals/results.json` remain the record here (BACKLOG B-007 and the daily review of 2026-12-20 in the WeaverSkills repository).
- obra/superpowers `skills/writing-skills` (MIT) at `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b`. Idea used: pressure-testing a skill with fresh subagents.
