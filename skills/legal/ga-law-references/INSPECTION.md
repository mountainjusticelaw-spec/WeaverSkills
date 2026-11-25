# Inspection record — ga-law-references

- **Upstream URL:** https://github.com/codearranger/claude-legal
- **Path in upstream repository:** plugins/ga-court-docs/skills/ga-law-references
- **Revision inspected (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Retrieved into this repository at commit:** branch `skill/ga-court-docs-import`, first commit of that branch
- **Inspector:** Claude (claude-opus-5-5), the same agent that retrieved and adapted the package; not an independent inspection.
- **Date:** 2026-11-17

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 294 lines after adaptation |
| LICENSE | yes | MIT, Copyright (c) 2026 codearranger |
| references/court-rules/README.md | yes | |
| references/court-rules/_manifest.json | yes | |
| references/court-rules/court-of-appeals-rules.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/court-rules/supreme-court-rules.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/court-rules/uniform-magistrate-court-rules.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/court-rules/uniform-state-court-rules.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/court-rules/uniform-superior-court-rules.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/README.md | yes | |
| references/ga-statutes-debt/_manifest.json | yes | |
| references/ga-statutes-debt/title-10-ch-1-fair-business-practices-act.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-11-ucc.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-15-courts.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-18-ch-4-garnishment.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-19-domestic-relations.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-24-evidence.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-44-ch-13-exemptions.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-44-ch-7-landlord-tenant.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-7-ch-3-installment-loan-act.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-9-ch-11-civil-practice-act.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |
| references/ga-statutes-debt/title-9-ch-3-limitations.md | partly | verbatim statute or rule snapshot; checked provenance labels, snapshot dates, and specific sections (§ 9-11-12(j), § 9-11-55, § 44-7-50 to -55, USCR 5–6.4) |

Files present but not read, and why: the statute and rule snapshots were not read line by line. They are verbatim reference text (about 470 KB); they were checked for provenance, snapshot date, injected or generated text (a search found none), and the sections the skills rely on most.

## License

- Governing license file and exact name: `LICENSE`, MIT License, copied unchanged from the upstream repository root.
- Copyright notice: Copyright (c) 2026 codearranger.
- Third-party text inside the package whose license may differ: O.C.G.A. text from codes.findlaw.com and court-rule text from courtrules.net. Statutes and court rules are generally not copyrightable as law, but the official O.C.G.A. annotations are LexisNexis property; the snapshot carries statute text only, not annotations.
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

- Statute corpus: 67 sections from codes.findlaw.com, each labeled "Current as of March 28, 2024" — about 2.5 years old at retrieval. Currency is unverified; check the current O.C.G.A. text for any section relied on (Georgia amended civil-practice provisions in 2024–2025).
- Court-rule corpus comes from courtrules.net, which the upstream manifest itself warns interleaves LLM-generated "Plain-English Summary" text with the rule text. A search for summary or paraphrase text found none in the captured rules, but the canonical source is georgiacourts.gov. USCR 5 is a placeholder ("could not retrieve verbatim text").
- Three upstream symlinks (`federal-debt-laws/`, `federal-bankruptcy/`, `ucc-model/`) point into the separate `claude-legal-federal-laws` plugin and were excluded; the skill's own note tells the agent to use that plugin when they are missing.
- Says Cobb and Gwinnett use PeachCourt and Fulton uses eFileGA; Gwinnett is wrong (official Gwinnett courts site: Odyssey eFileGA). Corrected by a note.
- Says the corpus puller scripts are "to be added"; they exist upstream at the repository root and were not imported (they fetch from the web).

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| (none) | No line conflicts with FOUNDATION.md or AUTHORIZATION.md. Templates for emails or filings are drafts; sending or filing remains the user's act. | accept |

## Conclusion

Adapt (see CHANGES.md). The package is a useful, well-structured Georgia civil drafting aid. Its legal content is upstream-asserted and only partly checked here (see findings); it is not evaluated, and it must not be relied on without attorney review of every rule, deadline, and citation.
