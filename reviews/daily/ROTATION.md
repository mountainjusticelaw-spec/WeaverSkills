# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19 from `catalog.json` on `main` at `f566455`.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here. New catalog entries join at their `updated` date. A skill on an open pull request is skipped for that day and stays in place.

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
| 22 | evidence-ingest-legal | research | 0.3.2 | structurally-checked | 2026-11-04 | — | |
| 23 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | — | |
| 24 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | — | |
| 25 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-11-04 | — | |
| 26 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | — | |
| 27 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | — | |
| 28 | security-and-hardening | security | 0.2.0 | evaluated | 2026-11-04 | — | |
| 29 | opportunity-development | consulting | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 30 | research-evidence-assessment | research | 0.1.0 | structurally-checked | 2026-10-31 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 31 | engagement-handoff | operations | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-19 | [2026-11-19](2026-11-19.md) |

## Not in the catalog yet

Packages on open pull requests (for example `skills/legal/` on PR #21, `ga-criminal-deadline-sentinel` on PR #26) join the rotation when they merge into `main`.
