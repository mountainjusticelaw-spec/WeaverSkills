# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28).

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | performance | web | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 2 | frontend-design | web | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 3 | mcp-builder | integrations | 0.2.0 | structurally-checked | 2026-10-31 | — |  |
| 4 | architecture-designer | architecture | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 5 | sql-pro | data | 0.2.0 | structurally-checked | 2026-10-31 | — |  |
| 6 | greenfield-migration | data | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 7 | testing-strategy | engineering | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 8 | incident-response | reliability | 0.2.0 | structurally-checked | 2026-10-31 | — |  |
| 9 | promptfoo-evals | ai-engineering | 0.2.0 | structurally-checked | 2026-10-31 | — |  |
| 10 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 11 | documentation-and-adrs | architecture | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 12 | observability-and-instrumentation | reliability | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 13 | deprecation-and-migration | data | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 14 | performance-optimization | engineering | 0.1.0 | structurally-checked | 2026-10-31 | — |  |
| 15 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | — |  |
| 16 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | — |  |
| 17 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 18 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 19 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | — |  |
| 20 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 21 | security-and-hardening | security | 0.2.0 | evaluated | 2026-11-04 | — |  |
| 22 | ga-cobb | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 23 | ga-consumer-debt | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 24 | ga-county-courts | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 25 | ga-deadlines | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 26 | ga-discovery | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 27 | ga-draft-declaration | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 28 | ga-draft-motion | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 29 | ga-draft-note | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 30 | ga-draft-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 31 | ga-fact-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 32 | ga-family-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 33 | ga-family-law | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 34 | ga-file-packet | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 35 | ga-first-30-days | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 36 | ga-fulton | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 37 | ga-gwinnett | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 38 | ga-hearings | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 39 | ga-law-references | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 40 | ga-magistrate | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 41 | ga-post-judgment | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 42 | ga-pro-se | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 43 | ga-quality-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 44 | ga-schedule-hearing | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 45 | ga-state-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 46 | ga-statewide-format | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 47 | ga-submit-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 48 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — |  |
| 49 | evidence-ingest-legal | research | 0.4.0 | structurally-checked | 2026-11-18 | — |  |
| 50 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — |  |
| 51 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 52 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 53 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 54 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 55 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 56 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 57 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 58 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 59 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 60 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 61 | institutional-learning | operations | 0.3.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 62 | skill-discovery-assessment | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 63 | skill-creation-improvement | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 64 | security-audit | security | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 65 | accessibility | web | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 66 | core-web-vitals | web | 0.2.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
