# Inspection record — ga-fact-check

- **Upstream URL:** https://github.com/codearranger/claude-legal
- **Path in upstream repository:** plugins/ga-court-docs/skills/ga-fact-check
- **Revision inspected (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Retrieved into this repository at commit:** branch `skill/ga-court-docs-import`, first commit of that branch
- **Inspector:** Claude (claude-opus-5-5), the same agent that retrieved and adapted the package; not an independent inspection.
- **Date:** 2026-11-17

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 255 lines after adaptation |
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

- Presents six cases as "verified" anchors. Checked 2026-11-17 in the Descrybe legal research index: *Lau's Corp. v. Haskins*, 261 Ga. 491, 405 S.E.2d 474 (1991); *Stokes v. Stokes*, 246 Ga. 765, 273 S.E.2d 169 (1980); *Hill v. American Express*, 289 Ga. App. 576, 657 S.E.2d 547 (2008); *Nyankojo*, 298 Ga. App. 6, 679 S.E.2d 57 (2009); *Wirth v. CACH*, 300 Ga. App. 488, 685 S.E.2d 433 (2009); *Rutledge v. Gemini Capital*, 327 Ga. App. 454, 757 S.E.2d 893 (2014); *Bowen v. Savoy*, 308 Ga. 204, 839 S.E.2d 546 (2020). Each resolved to the cited reporter volume and page. Existence and citation only: holdings, pinpoints, and subsequent treatment were not checked.
- Relies on CourtListener and Legal Data Hunter MCP servers bundled with the upstream `claude-legal-federal-laws` plugin, which is not imported; use whatever case-law tool the session has.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none) | No line conflicts with FOUNDATION.md or AUTHORIZATION.md. Templates for emails or filings are drafts; sending or filing remains the user's act. | accept |

## Conclusion

Adapt (see CHANGES.md). The package is a useful, well-structured Georgia civil drafting aid. Its legal content is upstream-asserted and only partly checked here (see findings); it is not evaluated, and it must not be relied on without attorney review of every rule, deadline, and citation.

## Later review — 2026-12-06

Daily review (Claude, same model family as the inspector; not independent). Findings and repairs are recorded in CHANGES.md rows dated 2026-12-06 and in `reviews/daily/2026-12-06.md`.
