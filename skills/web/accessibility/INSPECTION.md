# Inspection record — accessibility

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/web-quality-skills
- **Path in upstream repository:** `skills/accessibility`
- **Revision inspected (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 464 lines upstream. Workflow, POUR guidance with code examples, testing checklist, impact list, references. |
| references/WCAG.md | yes | WCAG 2.2 success-criteria tables by level, ARIA snippets, 2.1→2.2 changes, testing tools. |
| references/A11Y-PATTERNS.md | yes | Focus trap, skip link, error handling, form labels, dragging, tabs, live regions, screen-reader commands. |
| LICENSE | yes | MIT, repository root license copied into the package. |
| UPSTREAM.json | yes | Provenance manifest written at retrieval. |

Files present but not read, and why: none. The package has no scripts, assets or agent files.

Outside the package, for context only: upstream `.claude-plugin/plugin.json`, `codex/.codex-plugin/plugin.json`, the first part of `docs/codex-setup.md`, and the frontmatter and opening of `skills/web-quality-audit/SKILL.md` (the sibling referenced by this skill, not imported). Read only to check host packaging and the missing sibling.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root `LICENSE`; the skill folder upstream has no license of its own).
- Copyright notice: "Copyright (c) 2026 Addy Osmani".
- Third-party text inside the package whose license may differ: none identified. WCAG criterion names and short descriptions are paraphrased summaries with links to W3C, not copied W3C text. Code examples look original.
- Compatible with the firm's license policy (sources/README.md)? yes (permissive; license file kept in the folder).

## Dependencies and environment

**Required:** none. The skill is guidance plus checklists and can be used for source review with no tools.

**Optional (used when available):**
- Chrome DevTools MCP server (`lighthouse_audit`, `take_snapshot`) for a live Lighthouse Accessibility audit and accessibility-tree snapshot. Needs a host with MCP and a Chrome browser.
- Lighthouse CLI (`npx lighthouse ...`): Node.js, a local Chrome/Chromium, and network access to npm (and to the audited URL).
- axe-core CLI (`npm install @axe-core/cli -g`, then `axe <url>`): Node.js, npm network access, Chrome/ChromeDriver. The example installs globally; see conflicts.
- Manual testing aids named in the checklist: VoiceOver, NVDA, TalkBack, Windows High Contrast Mode, WAVE, axe DevTools extension, Colour Contrast Analyser. These need a person or a desktop environment and are not available to a headless agent.

**Network:** only for the optional tools above and the audited site; W3C/Deque links are reference reading.
**Credentials or API keys:** none.
**Sibling skills:** references the upstream `web-quality-audit` skill, which is not imported. Link replaced with plain text (CHANGES.md #1). No other sibling dependency.

**Fallback when live tools are unavailable:** upstream falls back from DevTools MCP to Lighthouse CLI or axe, but says nothing for the case where those cannot run either. A one-sentence fallback to checklist and source review, with findings labelled as not confirmed by an automated or rendered-page check, was added (CHANGES.md #2).

## WCAG 2.2 coverage actually present

- `references/WCAG.md` lists every Level A criterion (31) and every Level AA criterion (24) of WCAG 2.2, with one-line descriptions, and records 4.1.1 Parsing as removed. Count checked by the inspector against the WCAG 2.2 criterion list from reviewer knowledge, not re-verified against the W3C page during this session.
- Level AAA is partial: 23 of 31 listed. Missing: 1.2.6, 1.2.7, 1.2.8, 1.2.9, 1.3.6, 1.4.7, 2.5.5, 2.5.6.
- SKILL.md gives worked guidance for a subset (text alternatives, contrast, media, keyboard, focus visible, the 2.2 additions 2.4.11, 2.5.7, 2.5.8, 3.2.6, 3.3.7, 3.3.8, plus language, navigation, labels, errors, ARIA, live regions).
- The package does **not** claim guaranteed compliance. It says the opposite: "a score of 100 is not WCAG conformance". The description's trigger phrase "WCAG compliance" is a user-request phrase, not a promise. The conformance table's "legal requirement in many jurisdictions" is a source-reported claim. No conflict with the firm's position that it does not guarantee accessibility compliance; outputs from this skill are reviews, not certifications.

Content accuracy concerns (reviewer judgment, not fixed; upstream content is not "improved" here):
- SKILL.md contrast table defines large text as "≥ 18px / ≥ 14px bold". WCAG defines it as 18 **point** (about 24 CSS px) or 14 point bold (about 18.7 CSS px). Using the table as written would under-apply the 4.5:1 rule.
- SKILL.md example ratios are approximate: `#999` on `#fff` is about 2.8:1 (stated 2.5:1); `#333` on `#fff` is about 12.6:1 (stated 7:1). Direction is right.
- A11Y-PATTERNS.md error-handling script uses an undefined `errors` variable and an `#error-summary` element not present in the markup; illustrative only.
- These are recorded as accepted limitations for evaluation to probe (evals E2).

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | The package has no script files. Inline shell examples: `npx lighthouse <url> --only-categories=accessibility`; `npm install @axe-core/cli -g`; `axe <url>`. | npx/npm download packages from npm; `-g` writes to the global Node prefix; both launch a browser and fetch the audited URL. | Lighthouse via npx in a development sandbox: yes. Global npm install: only in a disposable environment. |

Scripts were not executed during inspection.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| `[Web Quality Audit](../web-quality-audit/SKILL.md)` (References list) | Broken relative path: sibling skill not imported. | Adapt: replaced with plain text naming the upstream skill and saying it is not included (CHANGES.md #1). |
| "If the live tools are unavailable, use Lighthouse CLI or axe for automated coverage" | Demands tools that may be unavailable, with no further fallback. | Adapt: one sentence adds checklist/source review with findings labelled as unconfirmed (CHANGES.md #2). |
| "npm install @axe-core/cli -g" | Global install alters the host environment beyond the project. Not a skill install into a consuming project, so not the Tier 2 case, but it is not routine either. | Accept as limitation: use in a disposable or development environment, or prefer a project-local/npx run; record in catalog limitations. Not edited (would be a content improvement). |
| "Run a live Lighthouse Accessibility audit ... Use mobile navigation mode ... or snapshot mode when reloading would lose authenticated or user-created state." | Running audits against production or authenticated sites can touch live data. | Accept: auditing a page is read-only, but authenticated or production targets follow AUTHORIZATION.md (production writes and confidential material are Tier 2). |

No telemetry, no mandatory subagents, no remote instruction fetching, no approval demands, no destructive steps.

## Host compatibility

- Frontmatter uses only `name`, `description`, `license`, `metadata` (allowed). Description has no `<` or `>`.
- Claude Code: works as a plain skill. Tool names `lighthouse_audit`, `take_snapshot` are Chrome DevTools MCP tool names; in Claude Code they appear as `mcp__<server>__lighthouse_audit` when that server is configured. Optional.
- OpenAI Codex: upstream ships the same `skills/` folder as a Codex plugin (`codex/skills` symlink to `../skills`; `.codex-plugin/plugin.json`). No `agents/openai.yaml`. The SKILL.md is host-neutral. The upstream plugin manifests were not imported; they are not needed.
- No slash commands or plugin-namespaced references.

## Conclusion

Adapt (see CHANGES.md). Sound, evidence-led guidance that is honest about the limits of automated testing. Two minimal changes: replace a link to a sibling skill that is not imported, and add an explicit checklist fallback when no audit tool can run. Recommend catalog status `inspected` (every file read in full); `adapted` once the catalog records the modification. Record the contrast-size inaccuracy, partial AAA list and global-install example as limitations.
