# Daily review rotation

Order for the daily skill review (scheduled task). Created 2026-11-19; rebuilt 2026-11-25 (twice, the second time after PR #21 merged) from `catalog.json` after `main` was merged into the review branch, so every catalog entry has a place (Codex review of PR #28). On 2026-11-26 three entries missing from the table were added at their `updated` dates (`ga-statute-authority-ledger`, `weaver-it`, `independent-technical-auditor`), and `mcp-builder` was skipped and kept first because dependabot PRs #38 and #39 change its `scripts/requirements.txt`. On 2026-11-27 it was skipped again for the same reason (both PRs still open), and three entries merged on 2026-11-26 were added at that date (`ga-research-standards`, `georgia-obligation-register-draft`, `claim-verification-states`). On 2026-11-28 it was skipped a third time (PRs #38 and #39 still open); no catalog entry was missing. On 2026-11-29 both PRs were merged, so `mcp-builder` was reviewed with the next two entries; no catalog entry was missing, and none of the three is on an open pull request (#50, #53, #82 checked). On 2026-11-30 the first three entries were taken; no catalog entry was missing, and neither open pull request (#50, #93) touches them. On 2026-12-01 `evidence-ingest` was skipped and kept first because dependabot PR #95 changes its `scripts/requirements.txt`; the next three were taken; no catalog entry was missing, and open PRs #50 and #101 do not touch them. On 2026-12-02 dependabot PR #95 had merged, but `evidence-ingest` was skipped again and kept first because open PR #103 changes its catalog entry (dependency pin and a limitation); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #104 do not touch them. On 2026-12-03 `evidence-ingest` was skipped again and kept first (open PR #103 still changes its catalog entry); the next three were taken; no catalog entry was missing, and open PRs #50, #103 and #105 do not touch them. On 2026-12-04 no pull request was open (PRs #50, #103, #105 and #106 had merged), so `evidence-ingest` was reviewed with the next two; `docket-calendar` (merged in PR #50, catalog `updated` 2026-11-26) was missing from the table and was added at that date, first among the 2026-11-26 entries (catalog order breaks the tie). On 2026-12-05 PR #107 (the 2026-12-04 review) was still open and changes this file, so this run's branch started from that branch; the first three entries were taken (none is on an open pull request: #107 touches `ga-deadlines`, `ga-discovery` and `evidence-ingest` only); no catalog entry was missing. On 2026-12-06 the first three entries were taken; no catalog entry was missing, and open PRs #107 and #108 do not touch them. On 2026-12-07 PR #108 (the 2026-12-05 and 2026-12-06 reviews) was still open and changes this file, so this run's branch started from that branch; the first three entries were taken (none is on #108); no catalog entry was missing. On 2026-12-08 PR #110 (the 2026-12-07 review, stacked on #108) was still open and changes this file, so this run's branch started from the head of #110; the first three entries were taken (none is on #108 or #110); no catalog entry was missing. On 2026-12-09 PR #111 (the 2026-12-08 review, stacked on #110) was still open and changes this file, so this run's branch started from the head of #111; the first three entries were taken (none is on #108, #110 or #111); no catalog entry was missing. On 2026-12-10 rows 1–7 and 9–14 were skipped and kept in place because open PR #117 (a 73-package audit) changes them, and #119 also changes `ga-civil-litigation` and `ga-domestic-relations`; the first three entries on no open pull request were taken (`evidence-ingest-legal`, `elite-georgia-civil-litigation-strategist`, `ga-proposed-order-candor-gate`; #114, #117, #118 and #119 checked, catalog entries included); no catalog entry was missing. The strategist's catalog `updated` became 2026-12-10 with its supervised installation that day; it was reviewed at its queued place. On 2026-12-11 the only open pull request was #114 (files under `imported/` only), so the first three entries were taken (`ga-pro-se`, `ga-quality-check`, `ga-schedule-hearing`); no catalog entry was missing. Their versions at queueing are recorded as the versions this review left them at; the 2026-12-10 audit (PR #117) had already moved each to 0.2.1. On 2026-12-12 PR #121 (the 2026-12-11 review) was still open and changes this file, so this run's branch started from the head of #121 (`8027742`); the first three entries were taken (`ga-state-court`, `ga-statewide-format`, `ga-submit-order`; none is on #121 or #114); no catalog entry was missing. On 2026-12-13 PR #122 (the 2026-12-12 review, stacked on #121) was still open and changes this file, so this run's branch started from the head of #122 (`d64d2d9`); the first three entries were taken (`skill-library`, `ga-criminal-deadline-sentinel`, `ga-civil-litigation`; none is on #114, #121 or #122); `georgia-criminal-defense-elite` (catalog `updated` 2026-12-10, added in PR #118) was missing from the table and was added at that date, last among the never-reviewed entries. On 2026-12-14 PR #123 (the 2026-12-13 review, stacked on #122 and #121) was still open and changes this file, so this run's branch started from the head of #123; the first three entries were taken (`ga-domestic-relations`, `ga-real-property`, `ga-estates-trusts`; none is on #114, #121, #122 or #123, catalog entries included); no catalog entry was missing. On 2026-12-15 only PR #114 was open (files under `imported/` only, plus `STATUS.md`); #123 and #124 had been merged into their parent branches and not into `main`, so this run's branch carries them; the first three entries were taken (`ga-personal-injury`, `ga-statute-authority-ledger`, `docket-calendar`); no catalog entry was missing.

**Rule:** skills never reviewed in this rotation come first, ordered by the catalog `updated` date (oldest first), then by lowest status (drafted, retrieved, inspected, adapted, structurally-checked, evaluated, installed), then by catalog order. A reviewed skill moves to the end with its review date. Each run takes the next two or three from the top and records them here, and first adds any catalog entry missing from this table at its `updated` date. A skill on an open pull request is skipped for that day and stays in place.

| # | Skill | Category | Version at queueing | Status at queueing | Catalog updated | Last reviewed | Review |
|---|---|---|---|---|---|---|---|
| 1 | weaver-it | engineering | 0.2.0 | structurally-checked | 2026-11-26 | — |  |
| 2 | independent-technical-auditor | engineering | 1.8.1 | structurally-checked | 2026-11-26 | — |  |
| 3 | ga-research-standards | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 4 | georgia-obligation-register-draft | legal | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 5 | claim-verification-states | research | 0.1.0 | structurally-checked | 2026-11-26 | — |  |
| 6 | georgia-criminal-defense-elite | legal | 0.1.0 | structurally-checked | 2026-12-10 | — |  |
| 7 | opportunity-development | consulting | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 8 | research-evidence-assessment | research | 0.2.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 9 | engagement-handoff | operations | 0.3.0 | structurally-checked | 2026-11-19 | 2026-11-19 | [2026-11-19](2026-11-19.md) |
| 10 | institutional-learning | operations | 0.3.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 11 | skill-discovery-assessment | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 12 | skill-creation-improvement | skill-engineering | 0.2.0 | structurally-checked | 2026-11-20 | 2026-11-20 | [2026-11-20](2026-11-20.md) |
| 13 | security-audit | security | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 14 | accessibility | web | 0.3.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 15 | core-web-vitals | web | 0.2.0 | structurally-checked | 2026-11-25 | 2026-11-25 | [2026-11-25](2026-11-25.md) |
| 16 | performance | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 17 | frontend-design | web | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 18 | architecture-designer | architecture | 0.2.0 | structurally-checked | 2026-11-26 | 2026-11-26 | [2026-11-26](2026-11-26.md) |
| 19 | sql-pro | data | 0.3.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 20 | greenfield-migration | data | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 21 | testing-strategy | engineering | 0.2.0 | structurally-checked | 2026-11-27 | 2026-11-27 | [2026-11-27](2026-11-27.md) |
| 22 | incident-response | reliability | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 23 | promptfoo-evals | ai-engineering | 0.3.0 | structurally-checked | 2026-11-28 | 2026-11-28 | [2026-11-28](2026-11-28.md) |
| 24 | mcp-builder | integrations | 0.3.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 25 | api-and-interface-design | architecture | 0.1.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 26 | documentation-and-adrs | architecture | 0.2.0 | structurally-checked | 2026-11-29 | 2026-11-29 | [2026-11-29](2026-11-29.md) |
| 27 | observability-and-instrumentation | reliability | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 28 | deprecation-and-migration | data | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 29 | performance-optimization | engineering | 0.2.0 | structurally-checked | 2026-11-30 | 2026-11-30 | [2026-11-30](2026-11-30.md) |
| 30 | idea-assessment | consulting | 0.3.1 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 31 | verification-before-completion | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 32 | systematic-debugging | engineering | 0.1.0 | evaluated | 2026-12-01 | 2026-12-01 | [2026-12-01](2026-12-01.md) |
| 33 | test-driven-development | engineering | 0.3.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 34 | two-axis-code-review | engineering | 0.1.0 | evaluated | 2026-11-04 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 35 | security-and-hardening | security | 0.3.0 | structurally-checked | 2026-12-02 | 2026-12-02 | [2026-12-02](2026-12-02.md) |
| 36 | ga-cobb | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 37 | ga-consumer-debt | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 38 | ga-county-courts | legal | 0.3.0 | structurally-checked | 2026-12-03 | 2026-12-03 | [2026-12-03](2026-12-03.md) |
| 39 | evidence-ingest | research | 0.3.1 | structurally-checked | 2026-11-02 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 40 | ga-deadlines | legal | 0.3.0 | structurally-checked | 2026-12-04 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 41 | ga-discovery | legal | 0.3.0 | structurally-checked | 2026-12-04 | 2026-12-04 | [2026-12-04](2026-12-04.md) |
| 42 | ga-draft-declaration | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 43 | ga-draft-motion | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 44 | ga-draft-note | legal | 0.3.0 | structurally-checked | 2026-12-05 | 2026-12-05 | [2026-12-05](2026-12-05.md) |
| 45 | ga-draft-order | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 46 | ga-fact-check | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 47 | ga-family-court | legal | 0.3.0 | structurally-checked | 2026-12-06 | 2026-12-06 | [2026-12-06](2026-12-06.md) |
| 48 | ga-family-law | legal | 0.3.0 | structurally-checked | 2026-12-07 | 2026-12-07 | [2026-12-07](2026-12-07.md) |
| 49 | ga-file-packet | legal | 0.3.0 | structurally-checked | 2026-12-07 | 2026-12-07 | [2026-12-07](2026-12-07.md) |
| 50 | ga-first-30-days | legal | 0.3.0 | structurally-checked | 2026-12-07 | 2026-12-07 | [2026-12-07](2026-12-07.md) |
| 51 | ga-fulton | legal | 0.3.0 | structurally-checked | 2026-12-08 | 2026-12-08 | [2026-12-08](2026-12-08.md) |
| 52 | ga-gwinnett | legal | 0.3.0 | structurally-checked | 2026-12-08 | 2026-12-08 | [2026-12-08](2026-12-08.md) |
| 53 | ga-hearings | legal | 0.3.0 | structurally-checked | 2026-12-08 | 2026-12-08 | [2026-12-08](2026-12-08.md) |
| 54 | ga-law-references | legal | 0.3.0 | structurally-checked | 2026-12-09 | 2026-12-09 | [2026-12-09](2026-12-09.md) |
| 55 | ga-magistrate | legal | 0.3.0 | structurally-checked | 2026-12-09 | 2026-12-09 | [2026-12-09](2026-12-09.md) |
| 56 | ga-post-judgment | legal | 0.3.0 | structurally-checked | 2026-12-09 | 2026-12-09 | [2026-12-09](2026-12-09.md) |
| 57 | evidence-ingest-legal | research | 0.5.0 | structurally-checked | 2026-12-10 | 2026-12-10 | [2026-12-10](2026-12-10.md) |
| 58 | elite-georgia-civil-litigation-strategist | legal | 0.2.4 | installed | 2026-12-10 | 2026-12-10 | [2026-12-10](2026-12-10.md) |
| 59 | ga-proposed-order-candor-gate | legal | 0.3.0 | structurally-checked | 2026-12-10 | 2026-12-10 | [2026-12-10](2026-12-10.md) |
| 60 | ga-pro-se | legal | 0.2.2 | structurally-checked | 2026-12-11 | 2026-12-11 | [2026-12-11](2026-12-11.md) |
| 61 | ga-quality-check | legal | 0.3.0 | structurally-checked | 2026-12-11 | 2026-12-11 | [2026-12-11](2026-12-11.md) |
| 62 | ga-schedule-hearing | legal | 0.3.0 | structurally-checked | 2026-12-11 | 2026-12-11 | [2026-12-11](2026-12-11.md) |
| 63 | ga-state-court | legal | 0.3.0 | structurally-checked | 2026-12-12 | 2026-12-12 | [2026-12-12](2026-12-12.md) |
| 64 | ga-statewide-format | legal | 0.3.0 | structurally-checked | 2026-12-12 | 2026-12-12 | [2026-12-12](2026-12-12.md) |
| 65 | ga-submit-order | legal | 0.3.0 | structurally-checked | 2026-12-12 | 2026-12-12 | [2026-12-12](2026-12-12.md) |
| 66 | skill-library | operations | 0.2.1 | structurally-checked | 2026-12-13 | 2026-12-13 | [2026-12-13](2026-12-13.md) |
| 67 | ga-criminal-deadline-sentinel | legal | 0.1.2 | structurally-checked | 2026-12-13 | 2026-12-13 | [2026-12-13](2026-12-13.md) |
| 68 | ga-civil-litigation | legal | 0.2.1 | structurally-checked | 2026-12-13 | 2026-12-13 | [2026-12-13](2026-12-13.md) |
| 69 | ga-domestic-relations | legal | 0.2.1 | structurally-checked | 2026-12-14 | 2026-12-14 | [2026-12-14](2026-12-14.md) |
| 70 | ga-real-property | legal | 0.1.2 | structurally-checked | 2026-12-14 | 2026-12-14 | [2026-12-14](2026-12-14.md) |
| 71 | ga-estates-trusts | legal | 0.1.2 | structurally-checked | 2026-12-14 | 2026-12-14 | [2026-12-14](2026-12-14.md) |
| 72 | ga-personal-injury | legal | 0.1.2 | structurally-checked | 2026-12-15 | 2026-12-15 | [2026-12-15](2026-12-15.md) |
| 73 | ga-statute-authority-ledger | legal | 0.1.0 | evaluated | 2026-11-26 | 2026-12-15 | [2026-12-15](2026-12-15.md) |
| 74 | docket-calendar | operations | 0.1.2 | structurally-checked | 2026-12-15 | 2026-12-15 | [2026-12-15](2026-12-15.md) |
