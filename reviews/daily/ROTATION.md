# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28). On 2026-11-26 three entries missing from the table were added at their `updated` dates (`ga-statute-authority-ledger`, `weaver-it`, `independent-technical-auditor`), and `mcp-builder` was skipped and kept first because dependabot PRs #38 and #39 change its `scripts/requirements.txt`. On 2026-11-27 it was skipped again for the same reason (both PRs still open), and three entries merged on 2026-11-26 were added at that date (`ga-research-standards`, `georgia-obligation-register-draft`, `claim-verification-states`). On 2026-11-28 it was skipped a third time (PRs #38 and #39 still open); no catalog entry was missing. On 2026-11-29 both PRs were merged, so `mcp-builder` was reviewed with the next two entries; no catalog entry was missing, and none of the three is on an open pull request (#50, #53, #82 checked). On 2026-11-30 the first three entries were taken; no catalog entry was missing, and neither open pull request (#50, #93) touches them. On 2026-12-01 `evidence-ingest` was skipped and kept first because dependabot PR #95 changes its `scripts/requirements.txt`; the next three were taken; no catalog entry was missing, and open PRs #50 and #101 do not touch them. On 2026-12-02 dependabot PR #95 had merged, but `evidence-ingest` was skipped again and kept first because open PR #103 changes its catalog entry (dependency pin and a limitation); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #104 do not touch them. On 2026-12-03 `evidence-ingest` was skipped again and kept first (open PR #103 still changes its catalog entry); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #105 do not touch them. On 2026-12-04 no pull request was open (PRs #50, #103, #105 and #106 had merged), so `evidence-ingest` was reviewed with the next two; `docket-calendar` (merged in PR #50, catalog `updated` 2026-11-26) was missing from the table and was added at that date, first among the 2026-11-26 entries (catalog order breaks the tie). On 2026-12-05 PR #107 (the 2026-12-04 review) was still open and changes this file, so this run's branch started from that branch; the first three entries were taken (none is on an open pull request: #107 touches `ga-deadlines`, `ga-discovery` and `evidence-ingest` only); no catalog entry was missing. On 2026-12-06 the first three entries were taken; no catalog entry was missing, and open PRs #107 and #108 do not touch them. On 2026-12-07 PR #108 (the 2026-12-05 and 2026-12-06 reviews) was still open and changes this file, so this run's branch started from that branch; the first three entries were taken (none is on #108); no catalog entry was missing. On 2026-12-08 PR #110 (the 2026-12-07 review, stacked on #108) was still open and changes this file, so this run's branch started from the head of #110; the first three entries were taken (none is on #108 or #110); no catalog entry was missing.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | ga-law-references | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 2 | ga-magistrate | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 3 | ga-post-judgment | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 4 | ga-pro-se | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 5 | ga-quality-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 6 | ga-schedule-hearing | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 7 | ga-state-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 8 | ga-statewide-format | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 9 | ga-submit-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 10 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — |  |
| 11 | evidence-ingest-legal | research | 0.4.0 | structurally-checked | 2026-11-18 | — |  |
| 12 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — |  |
| 13 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 14 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 15 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 16 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 17 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 18 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 19 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 20 | ga-statute-authority-ledger | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 21 | docket-calendar | operations | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 22 | weaver-it | engineering | 0.2.0 | structurally-checked | 2026-11-26 | — |  |
| 23 | independent-technical-auditor | engineering | 1.8.1 | structurally-checked | 2026-11-26 | — |  |
| 24 | ga-research-standards | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 25 | georgia-obligation-register-draft | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 26 | claim-verification-states | research | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 27 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 28 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 29 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 30 | institutional-learning | operations | 0.3.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 31 | skill-discovery-assessment | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 32 | skill-creation-improvement | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 33 | security-audit | security | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 34 | accessibility | web | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 35 | core-web-vitals | web | 0.2.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 36 | performance | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 37 | frontend-design | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 38 | architecture-designer | architecture | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 39 | sql-pro | data | 0.3.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 40 | greenfield-migration | data | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 41 | testing-strategy | engineering | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 42 | incident-response | reliability | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 43 | promptfoo-evals | ai-engineering | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 44 | mcp-builder | integrations | 0.3.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 45 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 46 | documentation-and-adrs | architecture | 0.2.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 47 | observability-and-instrumentation | reliability | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 48 | deprecation-and-migration | data | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 49 | performance-optimization | engineering | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 50 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 51 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 52 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-12-01 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 53 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 54 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 55 | security-and-hardening | security | 0.3.0 | structurally-checked | 2026-12-02 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 56 | ga-cobb | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 57 | ga-consumer-debt | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 58 | ga-county-courts | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 59 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 60 | ga-deadlines | legal | 0.3.0 | structurally-checked | 2026-12-04 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 61 | ga-discovery | legal | 0.3.0 | structurally-checked | 2026-12-04 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 62 | ga-draft-declaration | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 63 | ga-draft-motion | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 64 | ga-draft-note | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 65 | ga-draft-order | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 66 | ga-fact-check | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 67 | ga-family-court | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 68 | ga-family-law | legal | 0.3.0 | structurally-checked | 2026-12-07 | 2026-12-07 | [2026-12-07](2026-12-07.md) |
| 69 | ga-file-packet | legal | 0.3.0 | structurally-checked | 2026-12-07 | 2026-12-07 | [2026-12-07](2026-12-07.md) |
| 70 | ga-first-30-days | legal | 0.3.0 | structurally-checked | 2026-12-07 | 2026-12-07 | [2026-12-07](2026-12-07.md) |
| 71 | ga-fulton | legal | 0.3.0 | structurally-checked | 2026-12-08 | 2026-12-08 | [2026-12-08](2026-12-08.md) |
| 72 | ga-gwinnett | legal | 0.3.0 | structurally-checked | 2026-12-08 | 2026-12-08 | [2026-12-08](2026-12-08.md) |
| 73 | ga-hearings | legal | 0.3.0 | structurally-checked | 2026-12-08 | 2026-12-08 | [2026-12-08](2026-12-08.md) |
