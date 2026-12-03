# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28). On 2026-11-26 three entries missing from the table were added at their `updated` dates (`ga-statute-authority-ledger`, `weaver-it`, `independent-technical-auditor`), and `mcp-builder` was skipped and kept first because dependabot PRs #38 and #39 change its `scripts/requirements.txt`. On 2026-11-27 it was skipped again for the same reason (both PRs still open), and three entries merged on 2026-11-26 were added at that date (`ga-research-standards`, `georgia-obligation-register-draft`, `claim-verification-states`). On 2026-11-28 it was skipped a third time (PRs #38 and #39 still open); no catalog entry was missing. On 2026-11-29 both PRs were merged, so `mcp-builder` was reviewed with the next two entries; no catalog entry was missing, and none of the three is on an open pull request (#50, #53, #82 checked). On 2026-11-30 the first three entries were taken; no catalog entry was missing, and neither open pull request (#50, #93) touches them. On 2026-12-01 `evidence-ingest` was skipped and kept first because dependabot PR #95 changes its `scripts/requirements.txt`; the next three were taken; no catalog entry was missing, and open PRs #50 and #101 do not touch them. On 2026-12-02 dependabot PR #95 had merged, but `evidence-ingest` was skipped again and kept first because open PR #103 changes its catalog entry (dependency pin and a limitation); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #104 do not touch them. On 2026-12-03 `evidence-ingest` was skipped again and kept first (open PR #103 still changes its catalog entry); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #105 do not touch them.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | — |  |
| 2 | ga-deadlines | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 3 | ga-discovery | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 4 | ga-draft-declaration | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 5 | ga-draft-motion | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 6 | ga-draft-note | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 7 | ga-draft-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 8 | ga-fact-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 9 | ga-family-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 10 | ga-family-law | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 11 | ga-file-packet | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 12 | ga-first-30-days | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 13 | ga-fulton | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 14 | ga-gwinnett | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 15 | ga-hearings | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 16 | ga-law-references | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 17 | ga-magistrate | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 18 | ga-post-judgment | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 19 | ga-pro-se | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 20 | ga-quality-check | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 21 | ga-schedule-hearing | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 22 | ga-state-court | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 23 | ga-statewide-format | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 24 | ga-submit-order | legal | 0.2.0 | structurally-checked | 2026-11-17 | — |  |
| 25 | skill-library | operations | 0.1.0 | structurally-checked | 2026-11-17 | — |  |
| 26 | evidence-ingest-legal | research | 0.4.0 | structurally-checked | 2026-11-18 | — |  |
| 27 | ga-criminal-deadline-sentinel | legal | 0.1.0 | structurally-checked | 2026-11-18 | — |  |
| 28 | ga-civil-litigation | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 29 | ga-domestic-relations | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 30 | ga-real-property | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 31 | ga-estates-trusts | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 32 | ga-personal-injury | legal | 0.1.0 | structurally-checked | 2026-11-19 | — |  |
| 33 | elite-georgia-civil-litigation-strategist | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 34 | ga-proposed-order-candor-gate | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 35 | ga-statute-authority-ledger | legal | 0.1.0 | structurally-checked | 2026-11-25 | — |  |
| 36 | weaver-it | engineering | 0.2.0 | structurally-checked | 2026-11-26 | — |  |
| 37 | independent-technical-auditor | engineering | 1.8.1 | structurally-checked | 2026-11-26 | — |  |
| 38 | ga-research-standards | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 39 | georgia-obligation-register-draft | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 40 | claim-verification-states | research | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 41 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 42 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 43 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 44 | institutional-learning | operations | 0.3.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 45 | skill-discovery-assessment | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 46 | skill-creation-improvement | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 47 | security-audit | security | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 48 | accessibility | web | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 49 | core-web-vitals | web | 0.2.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 50 | performance | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 51 | frontend-design | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 52 | architecture-designer | architecture | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 53 | sql-pro | data | 0.3.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 54 | greenfield-migration | data | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 55 | testing-strategy | engineering | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 56 | incident-response | reliability | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 57 | promptfoo-evals | ai-engineering | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 58 | mcp-builder | integrations | 0.3.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 59 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 60 | documentation-and-adrs | architecture | 0.2.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 61 | observability-and-instrumentation | reliability | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 62 | deprecation-and-migration | data | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 63 | performance-optimization | engineering | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 64 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 65 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 66 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-12-01 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 67 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 68 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 69 | security-and-hardening | security | 0.3.0 | structurally-checked | 2026-12-02 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 70 | ga-cobb | legal | 0.2.0 | structurally-checked | 2026-11-17 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 71 | ga-consumer-debt | legal | 0.2.0 | structurally-checked | 2026-11-17 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 72 | ga-county-courts | legal | 0.2.0 | structurally-checked | 2026-11-17 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
