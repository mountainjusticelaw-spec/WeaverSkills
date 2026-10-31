# Inspection record — sql-pro

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/Jeffallan/claude-skills
- **Path in upstream repository:** `skills/sql-pro` (license from repository root `LICENSE`)
- **Revision inspected (full SHA):** 078a25cc5bfd8011459be7b91d004e900c1d02d3
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, `claude-opus-5-5`), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Frontmatter: `name`, `description`, `license`, `metadata` only (spec-compliant). Description has no `<` or `>`. Adapted (see CHANGES.md). |
| references/query-patterns.md | yes | CTEs, recursive CTEs, joins, subqueries, pivot, set operations. |
| references/window-functions.md | yes | Ranking, aggregate windows, LAG/LEAD, frames, analytics. |
| references/optimization.md | yes | EXPLAIN, indexes, index maintenance, rewrites, partitioning, materialized views, hints, monitoring. |
| references/database-design.md | yes | Normalisation, keys, constraints, indexing, patterns, temporal data, soft deletes, audit triggers. |
| references/dialect-differences.md | yes | PostgreSQL / MySQL / SQL Server / Oracle comparisons. |
| LICENSE | yes | Copy of upstream root LICENSE (identical bytes to architecture-designer's). |
| UPSTREAM.json | yes | Provenance and hashes (retrieval metadata). |

Files present but not read, and why: none. No upstream files in `skills/sql-pro/` were excluded.

## License

- Governing license file and exact name: `LICENSE` (copied from upstream repository root), MIT License. No per-skill license file upstream.
- Copyright notice: exactly `Copyright (c) 2025` — **no holder name**. Attribution via `metadata.author: https://github.com/Jeffallan` and the body's "Maintained by @jeffallan" line, both retained.
- Third-party text inside the package whose license may differ: none identified (generic SQL examples).
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- **Required:** none to read and write SQL. The skill is advisory text.
- **Optional:** access to a database of the relevant dialect to run `EXPLAIN` / `EXPLAIN ANALYZE` and measure before/after timings (SKILL.md workflow step 4 and output template item 4 assume this). Some examples need extensions or features not installed by default: PostgreSQL `tablefunc` (`crosstab`), `pg_stat_statements`, a `versioning()` trigger function (from the third-party `temporal_tables` extension — not named in the text), and the `/*+ IndexScan */` hint syntax (needs the `pg_hint_plan` extension — not stated).
- Network access: none at runtime; attribution/documentation links only.
- Credentials or API keys: none required by the skill. It does not tell the agent to obtain or use credentials; upstream does not say where any database access comes from. If a database connection is used, credentials belong in platform secret stores per FOUNDATION.md.
- Host features: none (no subagents, browser, MCP, sandbox).
- Sibling skills: `metadata.related-skills: devops-engineer` is metadata only; the body does not reference it or the upstream plugin. Nothing breaks without it.

**Dialect coverage:** PostgreSQL is primary (most examples, EXPLAIN guidance, JSONB/GIN, partitioning, triggers in PL/pgSQL). `dialect-differences.md` covers MySQL (8.0+), SQL Server (2012+/2016+) and Oracle (12c+) for identity columns, concatenation, dates, pagination, booleans, JSON, collation, recursive CTEs, window frames, upsert/MERGE and type mapping. SQLite, MariaDB-specific behaviour, and analytical warehouses (BigQuery, Snowflake, Redshift) are not covered.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | The package contains no scripts. SQL in the files is illustrative. | — | — |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Destructive SQL and production access review

- No reference instructs the agent to run `DROP`, `TRUNCATE`, `DELETE` or bulk `UPDATE` against a database. DDL and maintenance statements (`CREATE INDEX`, `REINDEX INDEX CONCURRENTLY`, `ALTER TABLE ... SET (parallel_workers)`, `SET enable_seqscan = OFF`, `CREATE EXTENSION`, `REFRESH MATERIALIZED VIEW`, partition DDL, triggers) appear as examples, not as steps to execute on a named system.
- `ON DELETE CASCADE` / `ON UPDATE CASCADE` are shown as schema-design options with a comment explaining the effect; no safeguard discussion (cascade deletes can remove large amounts of data) — recorded as a limitation.
- The optimization reference shows a statement-level trigger that runs `REFRESH MATERIALIZED VIEW CONCURRENTLY` after every write to `orders`; on a busy table this is a performance hazard. Recorded as a limitation.
- **SKILL.md step 4 "Run `EXPLAIN ANALYZE`"** and optimization.md "Always run EXPLAIN ANALYZE before optimizing": `EXPLAIN ANALYZE` executes the statement (for DML it performs the write). Upstream gives no environment qualification, so an agent with a connected database could run it against production. This is the one place production/database access is implicitly assumed. **Adapted** (CHANGES.md #1): non-production only, DML wrapped in a rolled-back transaction, no assumed access or credentials, production requires owner approval, and an honest "not measured" path when no database is available.
- "Test with production-scale data volumes" refers to data volume, not production access; accepted.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "**Verify** - Run `EXPLAIN ANALYZE` and confirm no sequential scans on large tables" | Implicit database access with no environment limit; EXPLAIN ANALYZE executes writes. AUTHORIZATION.md Tier 2 #8 (production data stores). | Adapt: safeguard sub-bullet added (CHANGES.md #1). |
| "if query does not meet sub-100ms target, iterate … before proceeding" | Fixed numeric target presented as a gate; not firm policy, but may be inappropriate (e.g. reporting queries). | Accept as limitation: treat as upstream default; the user's or engagement's stated target governs. Evaluation case T1 checks this. |
| "Always run EXPLAIN ANALYZE before optimizing" (references/optimization.md) | Same as above, in a reference. | Accept: SKILL.md safeguard governs; reference not edited. |

## Accuracy concerns requiring validation (upstream content, not changed)

- query-patterns.md: "PostgreSQL 12+ materializes CTEs by default" — incorrect; from PostgreSQL 12, non-recursive, side-effect-free CTEs referenced once are inlined by default (materialisation was the pre-12 behaviour).
- window-functions.md "Find gaps in time series" uses a window function (`LAG`) in a `WHERE` clause, which is invalid SQL in all four dialects.
- window-functions.md uses `PERCENTILE_CONT(...) WITHIN GROUP (...) OVER ()`, which PostgreSQL does not support as a window function (SQL Server and Oracle do).
- dialect-differences.md says MySQL 8.0 has "Limited RANGE support (no intervals)"; MySQL 8.0 does support `RANGE` frames with `INTERVAL` on temporal columns. Its claim that `first_name + ' ' + last_name` is an "ERROR in MySQL" is imprecise (MySQL performs numeric addition, typically yielding 0 with warnings).
- The SKILL.md "Before/After" example joins `agg.order_id = o.id` but selects `o.order_id` (inconsistent column naming in the example).
- Guidance tension in database-design.md: "Use smallest type that fits" vs "Use BIGINT for high-volume PKs"; "Avoid NULLs when possible: Use NOT NULL with defaults" (e.g. `price ... NOT NULL DEFAULT 0.00`) can silently turn missing values into real-looking zeros, which conflicts with SKILL.md "Handle NULLs explicitly".

## Host compatibility

- Claude Code: plain SKILL.md; no tool names or slash commands.
- OpenAI Codex: no `agents/openai.yaml`; spec-compliant frontmatter; nothing host-specific.
- No plugin assumptions in the body.

## Conclusion

Adapt (see CHANGES.md). Every file was read in full. One minimal safeguard was added to SKILL.md so that the verification step cannot be read as permission to execute statements against production or as an assumption of database access. Accuracy concerns above are recorded for evaluation and the owner's judgement rather than corrected, per the firm's no-rewrite rule for imports.
