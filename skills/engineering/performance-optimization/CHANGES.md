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

`LICENSE` and `references/performance-checklist.md` are unchanged.

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
