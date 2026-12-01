# Adaptation record — performance-optimization

- **Upstream revision adapted from (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani)

`references/performance-checklist.md` was retrieved from the upstream repository root (`references/performance-checklist.md`) because the skill links to it; see UPSTREAM.json.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Two links `../../references/performance-checklist.md` changed to `references/performance-checklist.md`. | The repository-root checklist now lives inside the package; the upstream path would not resolve. | 2026-10-31 | Claude (lead) |
| 2 | `SKILL.md` (Step 3) | Added a "WeaverSkills safeguard" paragraph: `EXPLAIN ANALYZE` only against a non-production database the user provides, DML in a rolled-back transaction, no assumed access, production needs owner approval, report when no plan was measured. | `EXPLAIN ANALYZE` executes the statement; production data writes and production access are Tier 2 (AUTHORIZATION.md item 8). Same safeguard as `sql-pro`. | 2026-10-31 | Claude (lead) |
| 3 | `SKILL.md` (Step 5) | Added a note that the budget numbers are upstream example starting budgets, not firm policy. | Fixed numeric targets must not become mandatory firm defaults; the project's requirements govern. | 2026-10-31 | Claude (lead) |
| 4 | `references/optimization-patterns.md` | Two links `../../../references/performance-checklist.md` (one with `#caching-strategies`) changed to `performance-checklist.md`. | Same as row 1. | 2026-10-31 | Claude (lead) |
| 5 | `SKILL.md` (Step 5 budgets) | Example budget "Time to Interactive: < 3.5s on 4G" replaced by "LCP: ≤ 2.5s and INP: ≤ 200ms at the 75th percentile (field data)", with a note saying why. | Lighthouse removed Time to Interactive as a metric in version 10 (Chrome for Developers, "Time to Interactive" page, as quoted in search results 2026-11-30). The replacement thresholds match `web-vitals` 6.2.3's `LCPThresholds` and `INPThresholds` constants, read in the package source. | 2026-11-30 | Claude (daily review) |
| 6 | `SKILL.md` (Step 5 CI); `references/performance-checklist.md` | Note that `bundlesize` has had one release since 2021, `size-limit` is an alternative, and CI tools should be pinned. | npm registry: `bundlesize` releases 0.18.1 (2021-01-07) and 0.18.2 (2024-03-15); `size-limit` 14.3.0, modified 2026-10-22. The recommendation to pin is the firm's existing limitation on unpinned `npx`. | 2026-11-30 | Claude (daily review) |
| 7 | `references/performance-checklist.md` | `isInputPending()` removed from the recommended scheduling APIs, with the reason; `scheduler.yield()` noted as feature-detected with a fallback. | web.dev "Optimize long tasks" says "We no longer recommend using this API"; MDN marks `isInputPending()` deprecated (both read as search-result excerpts, 2026-11-30). | 2026-11-30 | Claude (daily review) |
| 8 | `references/performance-checklist.md` | Anti-pattern table: large bundles now map to slow LCP and INP instead of "Slow Time to Interactive". | Same as row 5. | 2026-11-30 | Claude (daily review) |

`LICENSE` is unchanged. `references/performance-checklist.md` was unchanged until rows 6 to 8.

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.

- 2026-11-30: upstream `HEAD` `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` reviewed (`git diff 8bfcc1f..e997ac5 -- skills/performance-optimization`). The commits move the checklist into `references/shared/` inside the skill and update three links to it; no text changes. Not taken: this package already carries the checklist at `references/performance-checklist.md`, so the pin stays at `8bfcc1f`.
