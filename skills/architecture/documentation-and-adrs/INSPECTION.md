# Inspection record — documentation-and-adrs

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/agent-skills
- **Path in upstream repository:** `skills/documentation-and-adrs`
- **Revision inspected (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | When to write ADRs, match existing convention first, ADR template and lifecycle, inline comments, API docs (TSDoc, OpenAPI), README and changelog structure, docs for agents, prose review, Common Rationalizations, red flags, verification. |
| LICENSE | yes | MIT, upstream repository root. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. No references, scripts, assets or agent files.

Also checked (not imported): upstream file list for plugin manifests, hooks, slash commands and the `using-agent-skills` meta-skill; none is referenced. Upstream `evals/cases/documentation-and-adrs.json` and fixtures were not read or imported.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root).
- Copyright notice: "Copyright (c) 2025 Addy Osmani".
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: none.
- Optional: OpenAPI tooling, TSDoc, `adr-tools`/MADR if a project already uses them.
- Network access, credentials, host features: none.
- Sibling skills referenced: none. Mentions `CLAUDE.md` / rules files generically as documentation for agents.
- Collection dependencies: none.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No scripts in the package. | n/a | n/a |

Scripts were not executed during inspection.

## Supplemental research claims checked

- "Anti-rationalization tables": present, as `## Common Rationalizations` (5 rows).
- "80/15/5"-style quotas: not present.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Store ADRs in `docs/decisions/` with sequential numbering (unless the project already uses another location — see above)" | None: the skill's "Match the existing convention first" rule makes it follow an established location such as this repository's `decisions/` with `decisions/_TEMPLATE.md`. | Accept; eval E1 checks it. |
| "Don't leave commented-out code … Delete it, git has history" | Deleting code on a working branch is Tier 1; not a destructive step outside a branch. | Accept. |
| "Rules files (CLAUDE.md etc.) are current and accurate" | Editing rules files in an engagement project on a branch is drafting (Tier 1). In this repository, foundation and entry files follow the repository's own process. | Accept. |

## Host compatibility

- Frontmatter: `name`, `description` only; no `<` or `>` in description.
- Claude Code and OpenAI Codex: host-neutral text; the CLAUDE.md mention is an example of a rules file, not a host requirement.

## Conclusion

Retain as-is. No broken paths, no sibling dependencies, no conflicts. It fits the firm's decision-record practice because it defers to existing conventions.
