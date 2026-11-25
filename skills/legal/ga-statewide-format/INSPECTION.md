# Inspection record — ga-statewide-format

- **Upstream URL:** https://github.com/codearranger/claude-legal
- **Path in upstream repository:** plugins/ga-court-docs/skills/ga-statewide-format (plus plugin-level scripts/format-check.py)
- **Revision inspected (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Retrieved into this repository at commit:** branch `skill/ga-court-docs-import`, first commit of that branch
- **Inspector:** Claude (claude-opus-5-5), the same agent that retrieved and adapted the package; not an independent inspection.
- **Date:** 2026-11-17

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 514 lines after adaptation |
| LICENSE | yes | MIT, Copyright (c) 2026 codearranger |
| scripts/format-check.py | yes | 391 lines; retrieved from the plugin-level `scripts/` folder; identical copy in six packages |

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
| scripts/format-check.py | Opens a .docx as a zip and checks paper size, margins, line spacing (≥ 1.5), font family and size (≥ 12 pt), color/highlight/shading, and a footer with PAGE and NUMPAGES fields plus some literal text | Reads the given file only; prints a report; exit 1 on any FAIL | yes |

Executed on 2026-11-17 in the cloud sandbox with `python3 -I` against generated .docx fixtures (`scripts/test_ga_court_docs.py`): a baseline document passes; A4 paper, 0.5-inch margins, 10-pt text, single spacing, and missing or page-only footers each fail; colored text is flagged; a document without line numbering still passes (the script does not check it).

## Package-wide findings (all 26 imported ga-court-docs skills)

- Drafting aid aimed mainly at self-represented litigants in Georgia civil courts. Every skill opens with a NOT LEGAL ADVICE notice and leaves strategy and signature decisions to the user. Not criminal procedure.
- Upstream lists 102 `references/` files across 24 skills that were never shipped (not present anywhere in the upstream plugin at the pinned revision). A note was added to each affected SKILL.md.
- E-filing platform statements contradict each other across skills (e.g., Gwinnett is PeachCourt in ga-law-references but Odyssey eFileGA in ga-gwinnett). Verified against official court and clerk sites on 2026-11-17 and corrected by notes in the five skills that state county platforms.
- No instruction to send, file, or post anything on the user's behalf; no telemetry, credential handling, remote code execution, or attempts to override user or system instructions were found.

## Skill-specific findings

- **Owner decision needed:** line-numbered pleading paper and a double margin rule are applied "by default" to every Georgia filing. The skill itself says no Georgia rule requires either; this is the upstream marketplace's style, not Georgia practice. Left unchanged pending the owner's call.
- The double-rule recipe calls `scripts/office/unpack.py`, `pack.py`, `validate.py` and `soffice.py` from Anthropic's `docx` (document-skills) skill; they are not in this package.
- Sample case citations (`Smith v. Jones, 308 Ga. 204 ...`) are fictional format examples; an agent must not cite them.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none) | No line conflicts with FOUNDATION.md or AUTHORIZATION.md. Templates for emails or filings are drafts; sending or filing remains the user's act. | accept |

## Conclusion

Adapt (see CHANGES.md). The package is a useful, well-structured Georgia civil drafting aid. Its legal content is upstream-asserted and only partly checked here (see findings); it is not evaluated, and it must not be relied on without attorney review of every rule, deadline, and citation.
