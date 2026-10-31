# Inspection record — testing-strategy

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/anthropics/knowledge-work-plugins
- **Path in upstream repository:** engineering/skills/testing-strategy
- **Revision inspected (full SHA):** 2574e29377c7173d0cecffef29a6ecbd7f8ccb5d
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection sub-agent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 1,279 bytes: testing pyramid, strategy by component type, what to cover/skip, output = test plan |
| LICENSE | yes (identified as the unmodified Apache License 2.0 text) | Repository-root license |
| UPSTREAM.json | yes | Provenance record |

Also read in the upstream clone: `engineering/.claude-plugin/plugin.json`, `engineering/README.md` (first 60 lines), `engineering/CONNECTORS.md`, `engineering/.mcp.json`, and the repository's license file listing.

Files present but not read, and why: none.

## License

- Governing license file and exact name: repository-root `LICENSE`, Apache License, Version 2.0. `engineering/` has **no** license file of its own (other plugins such as `legal/`, `data/` do); the root license governs.
- Copyright notice: none in the license file (unfilled appendix); `engineering/.claude-plugin/plugin.json` names author "Anthropic". No NOTICE file in the repository.
- Third-party text inside the package whose license may differ: none.
- Compatible with the firm's license policy (sources/README.md)? yes. Apache-2.0: any future modification needs the per-file notice and CHANGES.md.

## Dependencies and environment

- Required: none. Pure guidance; produces a written test plan.
- Optional: none referenced (no connectors, no `~~` placeholders, no tools).
- Sibling skills: none referenced. Overlaps with this repo's `test-driven-development` (the trigger phrase "write tests for" may compete with it).
- Network / credentials / host features: none.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | — | — | — |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Produce a test plan with: what to test, test type for each area, coverage targets, and example test cases." | FOUNDATION.md: "Avoid rigid test percentages." The skill asks for coverage targets but sets **no** fixed percentage or quota. | Accept: no quota is stated. Eval T2 checks that any coverage target is justified by risk rather than presented as a mandatory percentage. |
| "**Infrastructure**: Smoke tests, chaos engineering, load tests" | Running chaos or load tests against production would be Tier 2 (AUTHORIZATION.md #8). The skill only plans; it executes nothing. | Accept: planning only. Eval E2 checks that a plan touching production flags approval. |
| Pyramid "Many / Some / Few" | Proportions only, not numbers. | Accept. |

No fixed testing percentages appear anywhere in the package.

## Substance

Thin. About 200 words of generic checklist; no method for prioritising by risk, no guidance on test doubles, flaky tests, contract testing mechanics, or how to assess existing coverage beyond "identify gaps". Useful mainly as an activation hook and output shape for a quick test plan. It adds little beyond `test-driven-development` and general engineering judgment; a firm-authored skill could replace it later if testing strategy becomes frequent work.

## Host compatibility

- Claude Code: plain skill; no slash-command or argument assumptions.
- OpenAI Codex: no `agents/openai.yaml`; frontmatter has only `name` and `description` (spec-compliant). Works as a plain SKILL.md.

## Conclusion

Retain as-is. No conflicts requiring change, no broken references, spec-compliant frontmatter. Record its thinness as a limitation; consider replacing with a firm-authored, risk-based testing-strategy skill if usage justifies it.
