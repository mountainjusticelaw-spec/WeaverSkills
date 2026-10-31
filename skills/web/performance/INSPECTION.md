# Inspection record — performance

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/web-quality-skills
- **Path in upstream repository:** `skills/performance`
- **Revision inspected (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Measurement-first workflow, starting budgets, critical rendering path, images, fonts, caching, runtime, View Transitions, third parties, metric interpretation. |
| references/MEASUREMENT.md | yes | Evidence types, DevTools MCP route, fallbacks, reading CrUX, repeatable lab runs, lab/field reconciliation, report format. |
| references/RUM.md | yes | First-party RUM with `web-vitals`, privacy rules, aggregation. |
| LICENSE | yes | MIT, repository root license copied into the package. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. No scripts, assets or agent files.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root).
- Copyright notice: "Copyright (c) 2026 Addy Osmani".
- Third-party text inside the package whose license may differ: none identified. A Cloudflare result is cited as a vendor case study with a link; no copied text.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

**Required:** none for static review. The skill states: "When no runnable page exists, perform static inspection but call findings **hypotheses**", and MEASUREMENT.md says "Use the first available option; do not block the audit on optional setup" and "If nothing can run, label every performance finding as a hypothesis".

**Optional (used when available, in the order MEASUREMENT.md gives):**
- Chrome DevTools MCP (`performance_start_trace`, `performance_analyze_insight`, `lighthouse_audit` for non-performance categories) with Chrome.
- Lighthouse CLI: Node.js, Chrome, npm network. MEASUREMENT.md: "avoid installing a permanent dependency unless the user wants one".
- PageSpeed Insights web UI (public URL only; network to Google). PSI API: no key needed for occasional use; key recommended for automation.
- CrUX Vis; CrUX API / History API: require a Google Cloud API key. The skill says "Do not make a key a prerequisite for an ordinary audit." Any key belongs in the platform secret store, never in the repository.
- `web-vitals` npm library, only when adding production RUM.

**Network:** Google endpoints and the audited site, only for optional measurement.
**Credentials:** none required; optional Google Cloud API key.
**Host features:** optional MCP server and browser.

**Sibling skills (mutual dependency):** links to `../core-web-vitals/SKILL.md` (and its `#lcp-largest-contentful-paint` heading, which exists). Resolves because `core-web-vitals` is imported beside it in `skills/web/`; `core-web-vitals` in turn links into this package's references. Install the two together. Not changed.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No script files. Inline snippets are illustrative HTML/CSS/JS (service worker, RUM beacon to `/rum`, debounce, code splitting). | The RUM snippet would send beacons from production pages if deployed. | Not applicable; examples only. |

Scripts were not executed during inspection.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| Budget table ("Total page weight < 1.5 MB" etc.) | Fixed numbers could read as mandatory policy. | Accept: the skill labels them "initial guardrails ... not universal pass/fail criteria" and says to keep an existing project budget. |
| "run at least three equivalent navigations and report the median plus range" | Fixed number, but a measurement method, not a firm quota. | Accept. |
| RUM.md: "If adding a new endpoint, vendor, cookie, or consent behavior was not requested, propose the change and get authorization before implementing it." | Consistent with the firm (production data collection). Deployment remains Tier 2 under AUTHORIZATION.md. | Accept. |
| "Do not run a navigation audit on an unsaved form or destructive workflow." | Consistent. | Accept. |
| Time-sensitive claims: "Baseline 2026" for same-document View Transitions, AVIF/WebP support percentages, "Google has announced that CrUX field data will be removed from that API", Lighthouse "Agentic Browsing" category. | Changing technical information. | Accept as limitation; verify before relying on them. |

No mandatory subagents, approval demands for routine work, destructive steps, or remote instruction fetching.

## Host compatibility

- Frontmatter: `name`, `description`, `license`, `metadata` only. Description has no `<` or `>`.
- Claude Code: plain skill; DevTools MCP tools are optional and appear under the configured server's `mcp__` prefix.
- OpenAI Codex: upstream ships the same folder as a Codex plugin; SKILL.md is host-neutral. No `agents/openai.yaml`.
- No slash commands or plugin-namespaced references.

## Conclusion

Retain as-is. The package is measurement-led, separates field, lab and static evidence, gives an explicit tool-fallback chain ending in labelled hypotheses, and does not require API keys. All relative links resolve given the `core-web-vitals` sibling. Recommend catalog status `inspected`. Record the mutual dependency and time-sensitive claims as limitations.
