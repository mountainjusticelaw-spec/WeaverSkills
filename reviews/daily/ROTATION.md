# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28). On 2026-11-26 three entries missing from the table were added at their `updated` dates (`ga-statute-authority-ledger`, `weaver-it`, `independent-technical-auditor`), and `mcp-builder` was skipped and kept first because dependabot PRs #38 and #39 change its `scripts/requirements.txt`. On 2026-11-27 it was skipped again for the same reason (both PRs still open), and three entries merged on 2026-11-26 were added at that date (`ga-research-standards`, `georgia-obligation-register-draft`, `claim-verification-states`). On 2026-11-28 it was skipped a third time (PRs #38 and #39 still open); no catalog entry was missing. On 2026-11-29 both PRs were merged, so `mcp-builder` was reviewed with the next two entries; no catalog entry was missing, and none of the three is on an open pull request (#50, #53, #82 checked). On 2026-11-30 the first three entries were taken; no catalog entry was missing, and neither open pull request (#50, #93) touches them. On 2026-12-01 `evidence-ingest` was skipped and kept first because dependabot PR #95 changes its `scripts/requirements.txt`; the next three were taken; no catalog entry was missing, and open PRs #50 and #101 do not touch them. On 2026-12-02 dependabot PR #95 had merged, but `evidence-ingest` was skipped again and kept first because open PR #103 changes its catalog entry (dependency pin and a limitation); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #104 do not touch them. On 2026-12-03 `evidence-ingest` was skipped again and kept first (open PR #103 still changes its catalog entry); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #105 do not touch them. On 2026-12-04 no pull request was open (PRs #50, #103, #105 and #106 had merged), so `evidence-ingest` was reviewed with the next two; `docket-calendar` (merged in PR #50, catalog `updated` 2026-11-26) was missing from the table and was added at that date, first among the 2026-11-26 entries (catalog order breaks the tie). On 2026-12-05 PR #107 (the 2026-12-04 review) was still open and changes this file, so this run's branch started from that branch; the first three entries were taken (none is on an open pull request: #107 touches `ga-deadlines`, `ga-discovery` and `evidence-ingest` only); no catalog entry was missing. On 2026-12-06 the first three entries were taken; no catalog entry was missing, and open PRs #107 and #108 do not touch them.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | ga-family-law | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 2 | ga-file-packet | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 3 | ga-first-30-days | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 4 | ga-fulton | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 5 | ga-gwinnett | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 6 | ga-hearings | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 7 | ga-law-references | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 8 | ga-magistrate | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 9 | ga-post-judgment | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 10 | ga-pro-se | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 11 | ga-quality-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 12 | ga-schedule-hearing | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 13 | ga-state-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 14 | ga-statewide-format | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 15 | ga-submit-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 16 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — |  |
| 17 | evidence-ingest-legal | research | 0.4.0 | structurally-checked | 2026-11-18 | — |  |
| 18 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — |  |
| 19 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 20 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 21 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 22 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 23 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 24 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 25 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 26 | ga-statute-authority-ledger | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 27 | docket-calendar | operations | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 28 | weaver-it | engineering | 0.2.0 | structurally-checked | 2026-11-26 | — |  |
| 29 | independent-technical-auditor | engineering | 1.8.1 | structurally-checked | 2026-11-26 | — |  |
| 30 | ga-research-standards | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 31 | georgia-obligation-register-draft | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 32 | claim-verification-states | research | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 33 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 34 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 35 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 36 | institutional-learning | operations | 0.3.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 37 | skill-discovery-assessment | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 38 | skill-creation-improvement | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 39 | security-audit | security | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 40 | accessibility | web | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 41 | core-web-vitals | web | 0.2.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 42 | performance | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 43 | frontend-design | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 44 | architecture-designer | architecture | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 45 | sql-pro | data | 0.3.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 46 | greenfield-migration | data | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 47 | testing-strategy | engineering | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 48 | incident-response | reliability | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 49 | promptfoo-evals | ai-engineering | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 50 | mcp-builder | integrations | 0.3.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 51 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 52 | documentation-and-adrs | architecture | 0.2.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 53 | observability-and-instrumentation | reliability | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 54 | deprecation-and-migration | data | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 55 | performance-optimization | engineering | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 56 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 57 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 58 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-12-01 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 59 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 60 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 61 | security-and-hardening | security | 0.3.0 | structurally-checked | 2026-12-02 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 62 | ga-cobb | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 63 | ga-consumer-debt | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 64 | ga-county-courts | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 65 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 66 | ga-deadlines | legal | 0.3.0 | structurally-checked | 2026-12-04 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 67 | ga-discovery | legal | 0.3.0 | structurally-checked | 2026-12-04 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 68 | ga-draft-declaration | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 69 | ga-draft-motion | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 70 | ga-draft-note | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 71 | ga-draft-order | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 72 | ga-fact-check | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 73 | ga-family-court | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
