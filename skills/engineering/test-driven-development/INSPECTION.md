# Inspection record — test-driven-development

- **Upstream URL:** https://github.com/obra/superpowers
- **Path in upstream repository:** skills/test-driven-development
- **Revision inspected (full SHA):** 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 330 lines upstream. Frontmatter: `name`, `description` only; no `<`/`>` in description (`<Good>`/`<Bad>` tags appear only in the body). |
| writing-good-tests.md | yes | Test-quality reference: name the break, derive expectations independently, mock discipline, mutation check. |
| LICENSE | yes | MIT. |
| UPSTREAM.json | yes | Provenance record (not upstream content). |

Files present but not read, and why: none. Package matches the upstream folder; nothing excluded.

## License

- Governing license file and exact name: `LICENSE` — MIT License.
- Copyright notice: "Copyright (c) 2025 Jesse Vincent".
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: a project test runner the agent can execute (examples use `npm test`; the skill also names `pytest`, `cargo test`).
- Optional: none.
- Sibling skills referenced: `superpowers:writing-skills` in `writing-good-tests.md` — not imported here (adapted to plain text). Systematic-debugging refers to this skill, not the reverse.
- Network access: none requested. Credentials: none. Host features: none (no subagents, browser, or MCP).

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | — | — | — |

## Instruction conflicts and risks

The owner asked that two reported requirements be checked against the actual package before adoption: "delete existing code" written before tests, and "request routine exceptions" from a human.

**Finding on "delete existing code".** The package does not literally say to delete *existing* code. It says "Write code before the test? Delete it. Start over." and "Delete means delete"; its own rationalization table answers "Existing code has no tests" with "You're improving it. Add tests for existing code." Upstream intent is therefore: discard implementation *you* just wrote ahead of its test. But the unscoped wording ("Delete code. Start over with TDD.", "Production code → test exists and failed first") can be read as licence to delete pre-existing or others' code, which conflicts with FOUNDATION.md "Preserve sound existing work" and with AUTHORIZATION.md Tier 2 #4 (deleting or overwriting files outside a working branch).

**Finding on "routine exceptions".** The package says "Exceptions (ask your human partner): Throwaway prototypes, Generated code, Configuration files" and ends "No exceptions without your human partner's permission." Requiring permission for these routine, listed categories conflicts with FOUNDATION.md "Proceed with routine authorized internal … development, testing … without repeatedly requesting permission" and "Do not invent blanket approval requirements".

| Quote | Conflict | Handling |
|---|---|---|
| "Write code before the test? Delete it. Start over." … "Delete means delete" | Unscoped deletion can reach pre-existing or others' work (FOUNDATION "preserve sound existing work"; AUTHORIZATION Tier 2 #4). | Adapt (narrow): added a "Scope of 'delete'" sentence limiting it to code you wrote in the current task before its test; never pre-existing code, others' work, or anything outside the working branch; existing untested code gets tests added. The rule itself — don't keep pre-test code as reference, don't adapt it — is kept unchanged. |
| "**All of these mean: Delete code. Start over with TDD.**" | Same ambiguity. | Adapt: "Delete the code you wrote before its test. Start over with TDD." |
| "**Exceptions (ask your human partner):**" | Approval for routine, listed categories. | Adapt: "proceed without asking; name them in your report". Added "Any other exception needs your human partner's instruction." so the Iron Law is not weakened for production behavior code. |
| "No exceptions without your human partner's permission." | Same. | Adapt: "No exceptions beyond those listed under When to Use without your human partner's instruction." |
| "agent's behavior (superpowers:writing-skills)" (writing-good-tests.md) | Reference to a skill not imported here. | Adapt: plain text saying the upstream writing-skills skill is not included in WeaverSkills. |
| "Ask your human partner." (When Stuck: "Don't know how to test") | Asking for help, not permission. | Accept. |
| "Before you call the change done, run the project's test command … even when your task named only one test file." | Running the project's test suite in a development environment is Tier 1. | Accept. |

What was deliberately **not** changed: the Iron Law, mandatory Verify RED / Verify GREEN, red-green-refactor, the rationalization table (including "Deleting X hours is wasteful → sunk cost"), the red flags, and the verification checklist. These carry the discipline and do not conflict with firm rules once deletion is scoped. "Your human partner" is upstream's term; in WeaverSkills it means the owner.

## Host compatibility

- Claude Code: plain Agent Skill. Upstream's SessionStart bootstrap (`using-superpowers`) that pushes skill use is not imported; activation depends on the description ("Use when implementing any feature or bugfix, before writing implementation code"), which is broad and may over-trigger on configuration or documentation edits — those are listed exceptions.
- OpenAI Codex: no tool names, slash commands, or frontmatter extensions; no `agents/openai.yaml`. Graphviz `dot` block renders as text.

## Conclusion

**Adapt (see CHANGES.md).** Minimal, targeted scoping of deletion and of exception approval; one cross-reference to an unimported skill replaced. Core TDD method preserved. Recommended as the primary TDD skill (see comparison in the inspector's report to the lead).

## Upstream check 2026-12-28

`git diff 2ce8aa15 522986d -- skills/test-driven-development` (obra/superpowers v7.1.0, `HEAD` on 2026-12-28) prints nothing: unchanged upstream since the pin. No change to the package.
