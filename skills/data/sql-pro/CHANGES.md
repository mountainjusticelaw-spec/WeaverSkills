# Adaptation record — sql-pro

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that.

- **Upstream revision adapted from (full SHA):** 078a25cc5bfd8011459be7b91d004e900c1d02d3
- **Upstream license:** MIT (repository root `LICENSE`, "Copyright (c) 2025", no holder name). MIT does not require a per-file modification notice; none added.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Added one sub-bullet under Core Workflow step 4 (**Verify**), labelled "_WeaverSkills safeguard:_": `EXPLAIN ANALYZE` executes the statement; run it only on a non-production database the user made available; wrap `INSERT`/`UPDATE`/`DELETE` in a rolled-back transaction; do not assume database access or credentials; production needs the owner's explicit approval; if no database is available, work from supplied schema/plans and say performance was not measured. Upstream text unchanged. | Upstream step 4 assumes database access with no environment limit, and `EXPLAIN ANALYZE` performs writes for DML — conflicts with AUTHORIZATION.md Tier 2 #8 (production data stores) and the lead's requirement that production access not be assumed. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 2 | `references/query-patterns.md` (Performance Tips 1) | Corrected "PostgreSQL 12+ materializes CTEs by default": a non-recursive, side-effect-free CTE is folded into the parent query by default when referenced once and computed separately when referenced more than once; data-modifying CTEs run exactly once. | PostgreSQL documentation, WITH Queries, section 7.8.3 (https://www.postgresql.org/docs/current/queries-with.html, PostgreSQL 18, accessed 2026-10-31): "if a WITH query is non-recursive and side-effect-free ... it can be folded into the parent query ... By default, this happens if the parent query references the WITH query just once, but not if it references the WITH query more than once." | 2026-10-31 | Claude (lead), targeted repairs |

## Upstream changes since adaptation

None recorded.
