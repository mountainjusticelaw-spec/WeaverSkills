# Inspection record — core-web-vitals

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/addyosmani/web-quality-skills
- **Path in upstream repository:** `skills/core-web-vitals`
- **Revision inspected (full SHA):** afa8da942115f2961fdbfa80807ea0b232ff6c00
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, model id claude-opus-5-5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Measure-first workflow, thresholds, LCP detail, INP/CLS pointers, measurement sources, framework snippets. |
| references/LCP.md | yes | LCP subparts, TTFB, resource loading, render blocking, CSR, framework tips, debugging observer, evidence table. |
| references/INP.md | yes | Phase diagnosis, yielding, feedback-first handlers, causes, single-session observer, checklist. |
| references/CLS.md | yes | Reserving space, dynamic content, font metric overrides, transform animation, observer, checklist. |
| LICENSE | yes | MIT, repository root license copied into the package. |
| UPSTREAM.json | yes | Provenance manifest. |

Files present but not read, and why: none. No scripts, assets or agent files.

Also read, because this skill links to them: the sibling package `skills/web/performance/` (SKILL.md, references/MEASUREMENT.md, references/RUM.md), inspected in full under its own INSPECTION.md.

## License

- Governing license file and exact name: `LICENSE`, MIT License (upstream repository root).
- Copyright notice: "Copyright (c) 2026 Addy Osmani".
- Third-party text inside the package whose license may differ: none identified. Content summarises and links web.dev, developer.chrome.com and MDN; no copied passages found.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

**Required:** none for source review. The skill states its own fallback: "If only source code is available, identify likely causes but do not claim that LCP, INP, or CLS is failing without runtime evidence."

**Optional (used when available):**
- Chrome DevTools MCP (`performance_start_trace`, trace insights) with Chrome, for lab traces and CrUX context.
- CrUX data: via the DevTools trace summary, PageSpeed Insights, Search Console, CrUX Vis, or the CrUX API. The CrUX API and History API need a Google Cloud API key (stated in `../performance/references/MEASUREMENT.md`, which also says not to make a key a prerequisite). If a key is ever used it belongs in the platform secret store, never in the repository or package.
- Lighthouse CLI (Node.js, Chrome, npm network) or the PageSpeed Insights web UI (public URL, network to Google).
- `web-vitals` npm library, only when adding production RUM (see performance/references/RUM.md).

**Network:** Google endpoints (PageSpeed Insights, CrUX) and the audited site, only for optional measurement.
**Credentials:** none required; optional Google Cloud API key for CrUX API automation.
**Host features:** optional MCP server and browser.

**Sibling skills (mutual dependency):** this skill links to `../performance/SKILL.md`, `../performance/references/MEASUREMENT.md` and `../performance/references/RUM.md`. All resolve in this repository because `performance` is imported beside it in `skills/web/`. `core-web-vitals` and `performance` must be installed together for these links to work. Not changed.

**Path check:** `references/LCP.md` contains `import hero from '../assets/hero.jpg';` inside an Astro code block. It is example code, not a link to a package file; no change needed.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | No script files. Inline JavaScript snippets are `PerformanceObserver` diagnostics meant to run in a browser page session, plus illustrative framework code. | Console logging only, when pasted into a browser. | Yes, in a browser devtools console against a non-production page. |

Scripts were not executed during inspection.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "When adding or reviewing production collection, read the first-party RUM reference" | Adding RUM changes production data collection. | Accept: the linked RUM reference already says to get authorization before adding a new endpoint, vendor, cookie or consent behavior. Deploying is Tier 2 under AUTHORIZATION.md regardless. |
| "Speculation Rules added for likely-next navigations (moderate eagerness)" (LCP checklist) | Not a firm-rule conflict. Prerendering fires analytics and side effects early; the skill states this caveat. | Accept. |
| Version-specific claims, e.g. "Chrome 143+: desktop 10ms hover" | Changing technical information; may go stale. | Accept as limitation; the skill itself says to recheck Chrome's documentation. |

No mandatory subagents, approval demands, destructive steps, telemetry by the skill itself, or remote instruction fetching. The skill is careful to separate lab, single-session and field evidence and not to claim field improvement immediately, which matches the firm's verification rules.

## Host compatibility

- Frontmatter: `name`, `description`, `license`, `metadata` only. Description has no `<` or `>`.
- Claude Code: plain skill; DevTools tools appear as `mcp__<server>__performance_start_trace` when the server is configured. Optional.
- OpenAI Codex: upstream ships the same folder as a Codex plugin; SKILL.md is host-neutral. No `agents/openai.yaml`.
- No slash commands or plugin-namespaced references.

## Conclusion

Retain as-is. Every relative link resolves inside this repository given the `performance` sibling, the package already has a source-only fallback, and it does not demand unavailable tooling or credentials. Recommend catalog status `inspected` (every file read in full). Record the mutual dependency with `performance` and the time-sensitive browser-behavior claims as limitations.
