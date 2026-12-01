# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28). On 2026-11-26 three entries missing from the table were added at their `updated` dates (`ga-statute-authority-ledger`, `weaver-it`, `independent-technical-auditor`), and `mcp-builder` was skipped and kept first because dependabot PRs #38 and #39 change its `scripts/requirements.txt`. On 2026-11-27 it was skipped again for the same reason (both PRs still open), and three entries merged on 2026-11-26 were added at that date (`ga-research-standards`, `georgia-obligation-register-draft`, `claim-verification-states`). On 2026-11-28 it was skipped a third time (PRs #38 and #39 still open); no catalog entry was missing. On 2026-11-29 both PRs were merged, so `mcp-builder` was reviewed with the next two entries; no catalog entry was missing, and none of the three is on an open pull request (#50, #53, #82 checked). On 2026-11-30 the first three entries were taken; no catalog entry was missing, and neither open pull request (#50, #93) touches them.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | — |  |
| 2 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | — |  |
| 3 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 4 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 5 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | — |  |
| 6 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | — |  |
| 7 | security-and-hardening | security | 0.2.0 | evaluated | 2026-11-04 | — |  |
| 8 | ga-cobb | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 9 | ga-consumer-debt | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 10 | ga-county-courts | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 11 | ga-deadlines | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 12 | ga-discovery | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 13 | ga-draft-declaration | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 14 | ga-draft-motion | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 15 | ga-draft-note | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 16 | ga-draft-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 17 | ga-fact-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 18 | ga-family-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 19 | ga-family-law | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 20 | ga-file-packet | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 21 | ga-first-30-days | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 22 | ga-fulton | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 23 | ga-gwinnett | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 24 | ga-hearings | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 25 | ga-law-references | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 26 | ga-magistrate | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 27 | ga-post-judgment | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 28 | ga-pro-se | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 29 | ga-quality-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 30 | ga-schedule-hearing | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 31 | ga-state-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 32 | ga-statewide-format | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 33 | ga-submit-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 34 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — |  |
| 35 | evidence-ingest-legal | research | 0.4.0 | structurally-checked | 2026-11-18 | — |  |
| 36 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — |  |
| 37 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 38 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 39 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 40 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 41 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 42 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 43 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 44 | ga-statute-authority-ledger | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 45 | weaver-it | engineering | 0.2.0 | structurally-checked | 2026-11-26 | — |  |
| 46 | independent-technical-auditor | engineering | 1.8.1 | structurally-checked | 2026-11-26 | — |  |
| 47 | ga-research-standards | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 48 | georgia-obligation-register-draft | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 49 | claim-verification-states | research | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 50 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 51 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 52 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 53 | institutional-learning | operations | 0.3.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 54 | skill-discovery-assessment | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 55 | skill-creation-improvement | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 56 | security-audit | security | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 57 | accessibility | web | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 58 | core-web-vitals | web | 0.2.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 59 | performance | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 60 | frontend-design | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 61 | architecture-designer | architecture | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 62 | sql-pro | data | 0.3.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 63 | greenfield-migration | data | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 64 | testing-strategy | engineering | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 65 | incident-response | reliability | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 66 | promptfoo-evals | ai-engineering | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 67 | mcp-builder | integrations | 0.3.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 68 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 69 | documentation-and-adrs | architecture | 0.2.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 70 | observability-and-instrumentation | reliability | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 71 | deprecation-and-migration | data | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 72 | performance-optimization | engineering | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
