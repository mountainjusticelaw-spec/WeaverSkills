# Inspection record — ga-deadlines

- **Upstream URL:** https://github.com/codearranger/claude-legal
- **Path in upstream repository:** plugins/ga-court-docs/skills/ga-deadlines (plus plugin-level scripts/case-calendar.py)
- **Revision inspected (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Retrieved into this repository at commit:** branch `skill/ga-court-docs-import`, first commit of that branch
- **Inspector:** Claude (claude-opus-5-5), the same agent that retrieved and adapted the package; not an independent inspection.
- **Date:** 2026-11-17

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 286 lines after adaptation |
| LICENSE | yes | MIT, Copyright (c) 2026 codearranger |
| scripts/case-calendar.py | yes | 513 lines upstream; retrieved from the plugin-level `scripts/` folder |

Files present but not read, and why: none.

## License

- Governing license file and exact name: `LICENSE`, MIT License, copied unchanged from the upstream repository root.
- Copyright notice: Copyright (c) 2026 codearranger.
- Third-party text inside the package whose license may differ: none found.
- Compatible with the firm's license policy (sources/README.md)? yes (MIT).

## Dependencies and environment

- Languages, packages, binaries: Python 3 standard library only.
- Network access (hosts, purpose): none required by the package.
- Credentials or API keys required: none.
- Platform-specific tools assumed: optional upstream `claude-legal-federal-laws` plugin (federal corpora, CourtListener and Legal Data Hunter MCP servers) and Anthropic's `docx` skill for .docx output; neither is imported.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| scripts/case-calendar.py | Computes Georgia deadlines from a trigger date: § 1-3-1(d)(3) counting, sub-7-day exclusion, predictable § 1-4-1 holidays, § 9-11-6(e) mail days, named rules | Prints to stdout only; reads today's date for a status line | yes |

Executed on 2026-11-17 in the cloud sandbox with `python3 -I`: 26 tests in `scripts/test_ga_court_docs.py`, with hand-computed expected dates. Before repair, the two year-based cases failed as described below; after repair all pass.

## Package-wide findings (all 26 imported ga-court-docs skills)

- Drafting aid aimed mainly at self-represented litigants in Georgia civil courts. Every skill opens with a NOT LEGAL ADVICE notice and leaves strategy and signature decisions to the user. Not criminal procedure.
- Upstream lists 102 `references/` files across 24 skills that were never shipped (not present anywhere in the upstream plugin at the pinned revision). A note was added to each affected SKILL.md.
- E-filing platform statements contradict each other across skills (e.g., Gwinnett is PeachCourt in ga-law-references but Odyssey eFileGA in ga-gwinnett). Verified against official court and clerk sites on 2026-11-17 and corrected by notes in the five skills that state county platforms.
- No instruction to send, file, or post anything on the user's behalf; no telemetry, credential handling, remote code execution, or attempts to override user or system instructions were found.

## Skill-specific findings

- **Demonstrated defect, repaired:** year-based rules used fixed day counts (2,191 for six years, 365 for one), so dates landed early. Six years from 2019-03-15 returned Fri 2025-03-14, a day before the anniversary; that would treat a suit filed March 14–17, 2025 as time-barred when it was timely. One year from 2027-03-01 returned 2028-02-29. Reproduced by running the script; see CHANGES.md.
- **Limitation (documented upstream):** proclamation-driven Georgia state holidays (the deferred Washington's Birthday observance, the April "State Holiday") are not computed, so a deadline near late April or late December can land on a closed day.
- **Judgment:** backward periods (e.g., summary-judgment motion served at least 30 days before the hearing) roll earlier off non-court days, the safe direction for an "at least" requirement.
- **Concern requiring validation:** `dispossessory-answer` (7 days, § 44-7-51(b)) and the garnishment claim window ("~20 days", §§ 18-4-15, 18-4-93) are upstream-asserted and not checked against current text here.
- SKILL.md example showed 2019-03-15 as a Saturday (it was a Friday); corrected with the script repair.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none) | No line conflicts with FOUNDATION.md or AUTHORIZATION.md. Templates for emails or filings are drafts; sending or filing remains the user's act. | accept |

## Conclusion

Adapt (see CHANGES.md). The package is a useful, well-structured Georgia civil drafting aid. Its legal content is upstream-asserted and only partly checked here (see findings); it is not evaluated, and it must not be relied on without attorney review of every rule, deadline, and citation.

## Later review — 2026-12-04

Daily review (Claude, same model family as the inspector; not independent). Findings and repairs are recorded in CHANGES.md rows dated 2026-12-04 and in `reviews/daily/2026-12-04.md`.
