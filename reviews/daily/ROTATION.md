# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19 from `catalog.json` on `main` at `f566455`.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here. New catalog entries join at their `updated` date. A skill on an open pull request is skipped for that day and stays in place.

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
| 16 | evidence-ingest-legal | research | 0.3.2 | structurally-checked | 2026-11-04 | — |  |
| 17 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | — |  |
| 18 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 19 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 20 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | — |  |
| 21 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 22 | security-and-hardening | security | 0.2.0 | evaluated | 2026-11-04 | — |  |
| 23 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — |  |
| 24 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — |  |
| 25 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 26 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 27 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 28 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 29 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 30 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 31 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 32 | opportunity-development | consulting | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 33 | research-evidence-assessment | research | 0.1.0 | structurally-checked | 2026-10-31 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 34 | engagement-handoff | operations | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 35 | institutional-learning | operations | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 36 | skill-discovery-assessment | skill-engineering | 0.1.0 | structurally-checked | 2026-10-31 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 37 | skill-creation-improvement | skill-engineering | 0.1.0 | structurally-checked | 2026-10-31 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 38 | security-audit | security | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 39 | accessibility | web | 0.2.0 | structurally-checked | 2026-10-31 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 40 | core-web-vitals | web | 0.1.0 | structurally-checked | 2026-10-31 | 2026-11-25 | [2026-11-25](2026-11-25.md) |

## Not in the catalog yet

Packages on open pull requests (for example the Georgia court-document skills on PR #21) join the rotation when they merge into `main`. The six Georgia legal skills merged through PRs #26 and #29 joined on 2026-11-20 at their catalog `updated` dates. `skill-library`, `elite-georgia-civil-litigation-strategist`, and `ga-proposed-order-candor-gate` joined on 2026-11-25, when `main` was merged into this branch.
