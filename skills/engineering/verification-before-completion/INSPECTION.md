# Inspection record — verification-before-completion

- **Upstream URL:** https://github.com/obra/superpowers
- **Path in upstream repository:** skills/verification-before-completion
- **Revision inspected (full SHA):** 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 120 lines. Frontmatter has only `name` and `description`; description contains no `<` or `>`. |
| LICENSE | yes | MIT, repository-level license copied from upstream `LICENSE`. |
| UPSTREAM.json | yes | Provenance record written by `scripts/upstream.py`; not upstream content. |

Files present but not read, and why: none. The upstream folder contains only `SKILL.md`; nothing was excluded at retrieval.

## License

- Governing license file and exact name: `LICENSE` — MIT License.
- Copyright notice: "Copyright (c) 2025 Jesse Vincent".
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes (permissive; license file and notice retained).

## Dependencies and environment

- Required: none beyond a host that can run the project's own verification commands (shell / test runner / build tool). The skill names no specific runtime or package.
- Optional: version control (`VCS diff` check when verifying delegated agent work); a host with subagents only matters for the "Agent delegation" pattern, which tells the agent to verify the subagent's work rather than trust it.
- Network access: none requested by the skill.
- Credentials or API keys: none.
- Sibling skills referenced: none (the skill mentions "TDD Red-Green" as a pattern, not as a named skill dependency).
- Platform-specific tools assumed: none.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | — | — | — |

Scripts were not executed during inspection.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "If you haven't run the verification command in this message, you cannot claim it passes." | None. Matches FOUNDATION.md "Never claim that code was run … unless it actually occurred." | Accept. |
| "Agent reports success → Check VCS diff → Verify changes → Report actual state" | None. Consistent with FOUNDATION.md "Multiple role prompts do not by themselves establish independent verification." | Accept. |
| "Skip any step = lying, not verifying" | Strong wording, not a rule conflict. | Accept as upstream style. |
| (Gap) No guidance for when a verification command cannot be run (no sandbox, production-only, missing credentials). | Not a conflict; the Gate Function's "If NO: State actual status with evidence" already forces an honest report. Running against production would be Tier 2 (AUTHORIZATION.md #8) and is not instructed. | Accept as limitation; the firm rules govern. |

No mandatory subagents, no approval requirements, no destructive steps, no network fetches, no telemetry.

## Host compatibility

- Claude Code: works as a plain Agent Skill; activation relies on the description. Upstream superpowers normally injects a `using-superpowers` bootstrap via a SessionStart hook to push skill use; that hook is not imported, so activation here depends on description matching alone.
- OpenAI Codex: no Claude-specific tool names, slash commands, or frontmatter extensions; no `agents/openai.yaml`. Upstream also ships a `.codex-plugin` (not imported). Expected to work as plain instructions.

## Conclusion

**Retain as-is.** The skill is short, self-contained, and directly reinforces the firm's verification standard. No file was modified.

## Upstream check, 2026-12-01 (daily review)

Upstream `main` is at release v7.0.2 (`22f0b463e7a5e579904dd6211a520321035526f7`, 2026-11-03), one commit after the pinned v7.0.1 revision. `skills/verification-before-completion/` is unchanged between the two (Verified: `git diff 2ce8aa15 22f0b46 -- skills/verification-before-completion` in a fresh clone prints nothing). No re-pin is needed.

## Upstream check, 2026-12-27 (daily review)

Upstream `main` is at release v7.1.0 (`522986dabe61efd8bee711a6ffe30df679cf6195`, 2026-12-11). `skills/verification-before-completion/` is still unchanged from the pinned v7.0.1 revision (Verified: `git diff 2ce8aa15 522986d -- skills/verification-before-completion` in a fresh blobless clone prints nothing). No re-pin is needed, and the 2026-11-04 evaluation stays current for this package's fingerprint.
