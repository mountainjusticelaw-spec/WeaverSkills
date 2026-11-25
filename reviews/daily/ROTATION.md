# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28).

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | institutional-learning | operations | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 2 | skill-discovery-assessment | skill-engineering | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 3 | skill-creation-improvement | skill-engineering | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 4 | security-audit | security | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 5 | accessibility | web | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 6 | core-web-vitals | web | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 7 | performance | web | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 8 | frontend-design | web | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 9 | mcp-builder | integrations | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 10 | architecture-designer | architecture | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 11 | sql-pro | data | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 12 | greenfield-migration | data | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 13 | testing-strategy | engineering | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 14 | incident-response | reliability | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 15 | promptfoo-evals | ai-engineering | 0.2.0 | structurally-checked | 2026-10-31 | — | |
| 16 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 17 | documentation-and-adrs | architecture | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 18 | observability-and-instrumentation | reliability | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 19 | deprecation-and-migration | data | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 20 | performance-optimization | engineering | 0.1.0 | structurally-checked | 2026-10-31 | — | |
| 21 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | — | |
| 22 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | — | |
| 23 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | — | |
| 24 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-11-04 | — | |
| 25 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | — | |
| 26 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | — | |
| 27 | security-and-hardening | security | 0.2.0 | evaluated | 2026-11-04 | — | |
| 28 | ga-cobb | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 29 | ga-consumer-debt | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 30 | ga-county-courts | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 31 | ga-deadlines | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 32 | ga-discovery | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 33 | ga-draft-declaration | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 34 | ga-draft-motion | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 35 | ga-draft-note | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 36 | ga-draft-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 37 | ga-fact-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 38 | ga-family-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 39 | ga-family-law | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 40 | ga-file-packet | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 41 | ga-first-30-days | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 42 | ga-fulton | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 43 | ga-gwinnett | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 44 | ga-hearings | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 45 | ga-law-references | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 46 | ga-magistrate | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 47 | ga-post-judgment | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 48 | ga-pro-se | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 49 | ga-quality-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 50 | ga-schedule-hearing | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 51 | ga-state-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 52 | ga-statewide-format | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 53 | ga-submit-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — | |
| 54 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — | |
| 55 | evidence-ingest-legal | research | 0.4.0 | structurally-checked | 2026-11-18 | — | |
| 56 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — | |
| 57 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — | |
| 58 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — | |
| 59 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — | |
| 60 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — | |
| 61 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — | |
| 62 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — | |
| 63 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — | |
| 64 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 65 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 66 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
