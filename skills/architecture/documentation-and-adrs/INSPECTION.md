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

## Re-inspection at a new upstream revision (2026-11-29)

- **Revision:** `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (upstream `HEAD` on 2026-11-29).
- **Inspector:** Claude (claude-opus-5-5), daily skill review.
- **Read in full:** the whole upstream diff `8bfcc1f..e997ac5` for the package path (only `SKILL.md` changed, 23 lines added, 1 changed) and the four commit messages. `LICENSE` compared byte for byte (identical).
- **New content:** a "Documentation Drift" section with a shell check comparing the last commit that touched a code path with the last commit that touched its doc, and a rule to append to change logs rather than rewrite them; matching rationalization, red-flag and verification lines; a broader description.
- **Ran:** the upstream drift script in a scratch repository against together, code-later, doc-later, divergent-merge, misspelled-path, one-missing-path, renamed-doc and uncommitted-edit cases. Defect found: two misspelled paths report "current: changed together". Adapted; see CHANGES.md. A second defect, found by Cursor Bugbot on PR #83 and reproduced: a rename-only commit counts as the doc changing, so a rename after the code's last change read as no drift (CHANGES.md row 3).
- **Conflicts with firm rules:** none. The append-only change-log rule matches the firm's own records (decision records are never deleted; CHANGELOG and STATUS change logs append).
- **Conclusion:** adapt. Status stays `structurally-checked`; the new cases T3 and E3 have not been run.

## Re-review 2026-12-24 (daily review)

Upstream `HEAD` `702dac3` (2026-12-22) changes the package twice since `e997ac5`: `98fcd37` and `3ae8214`, shallow-clone handling in the drift check. The firm's script had the same defect (a `--depth 1` clone printed "no drift signal" where the full clone printed "review"); taken as CHANGES.md #7 and retested. Record: [reviews/daily/2026-12-24.md](../../../reviews/daily/2026-12-24.md).
