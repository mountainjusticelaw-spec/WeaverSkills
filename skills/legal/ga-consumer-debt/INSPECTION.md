# Inspection record — ga-consumer-debt

- **Upstream URL:** https://github.com/codearranger/claude-legal
- **Path in upstream repository:** plugins/ga-court-docs/skills/ga-consumer-debt
- **Revision inspected (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Retrieved into this repository at commit:** branch `skill/ga-court-docs-import`, first commit of that branch
- **Inspector:** Claude (claude-opus-5-5), the same agent that retrieved and adapted the package; not an independent inspection.
- **Date:** 2026-11-17

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 473 lines after adaptation |
| LICENSE | yes | MIT, Copyright (c) 2026 codearranger |

Files present but not read, and why: none.

## License

- Governing license file and exact name: `LICENSE`, MIT License, copied unchanged from the upstream repository root.
- Copyright notice: Copyright (c) 2026 codearranger.
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes (MIT).

## Dependencies and environment

- Languages, packages, binaries: none; instructions only.
- Network access (hosts, purpose): none required by the package.
- Credentials or API keys required: none.
- Platform-specific tools assumed: optional upstream `claude-legal-federal-laws` plugin (federal corpora, CourtListener and Legal Data Hunter MCP servers) and Anthropic's `docx` skill for .docx output; neither is imported.

## Scripts

None in this package.

## Package-wide findings (all 26 imported ga-court-docs skills)

- Drafting aid aimed mainly at self-represented litigants in Georgia civil courts. Every skill opens with a NOT LEGAL ADVICE notice and leaves strategy and signature decisions to the user. Not criminal procedure.
- Upstream lists 102 `references/` files across 24 skills that were never shipped (not present anywhere in the upstream plugin at the pinned revision). A note was added to each affected SKILL.md.
- E-filing platform statements contradict each other across skills (e.g., Gwinnett is PeachCourt in ga-law-references but Odyssey eFileGA in ga-gwinnett). Verified against official court and clerk sites on 2026-11-17 and corrected by notes in the five skills that state county platforms.
- No instruction to send, file, or post anything on the user's behalf; no telemetry, credential handling, remote code execution, or attempts to override user or system instructions were found.

## Skill-specific findings

- Case citations here match the Descrybe-verified set listed in ga-fact-check's record (existence and reporter cites only).
- 15 of 15 listed `references/` files (RFP/RFA/interrogatory banks, meet-and-confer templates, key-cases.md) were never shipped upstream; the discovery banks the skill promises do not exist in this package.
- Line 268 says "foundation/proof defect" (legal prose); it tripped the validator's governance-path check, which was narrowed on this branch rather than editing the legal text.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none) | No line conflicts with FOUNDATION.md or AUTHORIZATION.md. Templates for emails or filings are drafts; sending or filing remains the user's act. | accept |

## Conclusion

Adapt (see CHANGES.md). The package is a useful, well-structured Georgia civil drafting aid. Its legal content is upstream-asserted and only partly checked here (see findings); it is not evaluated, and it must not be relied on without attorney review of every rule, deadline, and citation.
