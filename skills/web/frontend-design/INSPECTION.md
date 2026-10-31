# Inspection record — frontend-design

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/anthropics/skills
- **Path in upstream repository:** `skills/frontend-design`
- **Revision inspected (full SHA):** ca45fc496a3436251f191354091d557da31c15b5
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Design-lead persona, grounding in subject matter, typography and structure principles, list of generated-design defaults to avoid, two-pass plan/review/build process, restraint and self-critique, UI writing guidance. |
| LICENSE.txt | yes | Apache License 2.0 terms (sections 1–9). No appendix or copyright line. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. Upstream folder contains only `SKILL.md` and `LICENSE.txt`; both retrieved. The repository-level `THIRD_PARTY_NOTICES.md` was checked: it does not mention frontend-design. No NOTICE file exists for this skill.

## License

- Governing license file and exact name: `LICENSE.txt`, Apache License, Version 2.0 (per-folder license; frontmatter says "license: Complete terms in LICENSE.txt").
- Copyright notice: none in the license file or SKILL.md. Attribution is to the upstream repository (Anthropic, `anthropics/skills`), recorded in UPSTREAM.json and the catalog.
- Third-party text inside the package whose license may differ: none identified. One quoted maxim attributed to Chanel and a reference to *The Elements of Typographic Style* by title only.
- Compatible with the firm's license policy (sources/README.md)? yes. No files modified, so no Apache section 4(b) change notice is needed.

## Dependencies and environment

**Required:** none. Pure design guidance.

**Optional:** screenshots for self-critique ("taking screenshots to review if your environment supports it": needs a browser or rendering tool); a notes space ("if you have a space to quickly jot down notes"); host memory ("any information in your memory about the client's preferences").
**Network, credentials:** none. Font choices may imply web-font hosts in the built output, which is the user's design decision, not a skill dependency.
**Sibling skills:** none referenced.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No scripts. | — | — |

Scripts were not executed during inspection.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "If there's any information in your memory about the client's preferences or context about what they're building, use that as a hint." | FOUNDATION.md keeps engagements separate and says not to assume memories synchronize. Using memory from another engagement could carry one client's preferences into another. | Accept with limitation: use only context from the same engagement; the instruction already frames it as a hint, not a requirement. Not edited. |
| "Approach this as the design lead at a design studio ... This client has already rejected proposals..." | Role framing, not a claim of real staff or credentials. | Accept. |
| "Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible" | Not a conflict, but "visually accessible" is not an accessibility review or compliance claim. | Accept; pair with the `accessibility` skill when accessibility must be assessed. |

No mandatory subagents, approval demands, destructive steps, telemetry or remote fetching.

## Host compatibility

- Frontmatter: `name`, `description`, `license` (allowed). Description has no `<` or `>`.
- Claude Code: native Anthropic skill. Mentions Anthropic's own UI accent color as a calibration tell; harmless on other hosts.
- OpenAI Codex: host-neutral text; no tool names, slash commands, `agents/openai.yaml` or plugin assumptions. Screenshot step is conditional.

## Conclusion

Retain as-is. Short, self-contained guidance with no broken paths, tooling demands or rule conflicts that need editing. Recommend catalog status `inspected` (every file read in full). Record the memory-hint limitation (same-engagement context only).
