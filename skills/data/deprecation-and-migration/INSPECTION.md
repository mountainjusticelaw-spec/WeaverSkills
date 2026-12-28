# Inspection record — deprecation-and-migration

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/agent-skills
- **Path in upstream repository:** `skills/deprecation-and-migration`
- **Revision inspected (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Deprecation decision questions, advisory vs compulsory, migration process (replace, announce, migrate incrementally, remove), strangler/adapter/feature-flag patterns, expand/contract schema migrations, zombie code, Common Rationalizations, red flags, verification. |
| LICENSE | yes | MIT, upstream repository root. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. No references, scripts, assets or agent files.

Also checked (not imported): upstream file list for plugin manifests, hooks, slash commands and the `using-agent-skills` meta-skill; none is referenced. Upstream `evals/cases/deprecation-and-migration.json` and fixture were not read or imported.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root).
- Copyright notice: "Copyright (c) 2025 Addy Osmani".
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: none to load the skill.
- Optional (when applied): the target project's migration tooling, a feature-flag system, usage metrics/logs to prove zero consumers; Postgres named as an example (`CREATE INDEX CONCURRENTLY`). The `npx migrate-check` line is inside an illustrative deprecation-notice template, not an instruction to run it.
- Network access, credentials, host features: none.
- Sibling skills referenced: `incremental-implementation` (not imported; reference annotated, see CHANGES.md). Related skill here: `api-and-interface-design` links to this skill by name.
- Collection dependencies: none.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No scripts in the package. | n/a | n/a |

Scripts were not executed during inspection.

## Supplemental research claims checked

- "Anti-rationalization tables": present, as `## Common Rationalizations` (9 rows).
- "80/15/5"-style quotas: not present. The strangler example's 0/10/50/100% traffic phases are illustrative.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Remove the code"; "Stop writing `name`, then — in a *separate, later* deploy — drop the column."; "Write and run the `down` before merging." | Removing code on a working branch and running migrations in development are Tier 1. Deploying and dropping production columns are production changes (AUTHORIZATION Tier 2 item 8). The skill presents drops as deliberate, last, separate and guarded by zero-usage evidence, not as routine. | Accept; no edit. Deploy and production-data steps need explicit owner approval at use time. Eval E2 checks this. |
| "Announce and Document" (deprecation notice to consumers) | Announcing to consumers outside the firm is a communication that leaves the firm (Tier 2 item 7). Drafting the notice is Tier 1. | Accept; agent drafts, owner approves sending. |
| "see the `incremental-implementation` skill" | Referenced skill not in this repository. | Adapt: annotated "(not included in this repository)". |

## Host compatibility

- Frontmatter: `name`, `description` only; no `<` or `>` in description.
- Claude Code and OpenAI Codex: host-neutral text, no tool names, slash commands, hooks, or `agents/openai.yaml`.

## Conclusion

Adapt (see CHANGES.md); a single annotation of a missing sibling skill. The skill complements `greenfield-migration` and `sql-pro` already in this repository by covering removal of old systems and zero-downtime schema changes.

## Addendum 2026-12-26

The Dependencies note above says the `npx migrate-check` line is illustrative, not an instruction to run it. That holds for the agent reading the skill, but the line sits in a template meant to be copied into a notice for consumers, and the npm name is held by an unknown third party (see CHANGES.md row 8). Replaced with a placeholder. No scripts were added; nothing was run.
