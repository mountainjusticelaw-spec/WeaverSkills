# Inspection record — ga-first-30-days

- **Upstream URL:** https://github.com/codearranger/claude-legal
- **Path in upstream repository:** plugins/ga-court-docs/skills/ga-first-30-days
- **Revision inspected (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Retrieved into this repository at commit:** branch `skill/ga-court-docs-import`, first commit of that branch
- **Inspector:** Claude (claude-opus-5-5), the same agent that retrieved and adapted the package; not an independent inspection.
- **Date:** 2026-11-17

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 302 lines after adaptation |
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

- **Demonstrated defect, repaired:** the § 9-11-55(b) conditions listed payment of costs as the fourth condition and omitted announcing ready to proceed with trial. The statute text bundled in `ga-law-references` (FindLaw snapshot) lists oath, meritorious defense, offer to plead instanter, and announcement of readiness, plus payment of costs. `ga-consumer-debt` and `ga-post-judgment` already state it correctly.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none) | No line conflicts with FOUNDATION.md or AUTHORIZATION.md. Templates for emails or filings are drafts; sending or filing remains the user's act. | accept |

## Conclusion

Adapt (see CHANGES.md). The package is a useful, well-structured Georgia civil drafting aid. Its legal content is upstream-asserted and only partly checked here (see findings); it is not evaluated, and it must not be relied on without attorney review of every rule, deadline, and citation.

## Later review — 2026-12-07

Daily review (Claude, same model family as the inspector; not independent). Findings and repairs are recorded in CHANGES.md rows dated 2026-12-07 and in `reviews/daily/2026-12-07.md`.
