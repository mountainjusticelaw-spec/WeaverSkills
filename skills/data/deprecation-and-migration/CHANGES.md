# Adaptation record — deprecation-and-migration

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Upstream is MIT, which does not require per-file modification notices; this file records the changes.

- **Upstream revision adapted from (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | "see the `incremental-implementation` skill" annotated "(not included in this repository)". | Referenced sibling skill not imported; no equivalent here. | 2026-10-31 | Claude Code inspection subagent |
| 2 | `SKILL.md` (Step 2) | New paragraph and example on signalling an HTTP API deprecation with the `Deprecation` header (RFC 9745), `Sunset` (RFC 8594) and `Link rel="deprecation"`, and on counting remaining callers per consumer. | Upstream's notice is human-facing only; client code reads headers. RFC 9745 read at rfc-editor.org (Proposed Standard, March 2025): value is a Structured Fields date, `Sunset` must not be earlier. Example dates checked to match the notice's 2025-03-01. | 2026-11-30 | Claude (daily review) |
| 3 | `SKILL.md` (expand/contract rules) | The down-path rule now says a dropped column's `down` restores the column, not its data, and requires a backup before the drop. | Upstream's rule read as if every migration, including the drop, were fully reversible. | 2026-11-30 | Claude (daily review) |
| 4 | `SKILL.md` (expand/contract rules) | Three rules added: additive `ALTER TABLE` still takes an `ACCESS EXCLUSIVE` lock (use `lock_timeout`; volatile defaults rewrite the table); `NOT NULL` through a `NOT VALID` check, `VALIDATE CONSTRAINT`, then `SET NOT NULL`; `CREATE INDEX CONCURRENTLY` cannot run in a transaction block and leaves an `INVALID` index on failure, which is removed with `DROP INDEX CONCURRENTLY` (a plain `DROP INDEX` takes `ACCESS EXCLUSIVE`) or rebuilt with `REINDEX INDEX CONCURRENTLY` (recovery wording revised after the Codex review of PR #94; PostgreSQL 19 `DROP INDEX` page read). A closing note says these are PostgreSQL's rules. | Upstream said adds are "safe in any deploy". Source: PostgreSQL 19 documentation, `ALTER TABLE` and `CREATE INDEX` pages, read 2026-11-30. The `lock_timeout` advice is judgment, not a documentation quote. Not run against a database in this session. | 2026-11-30 | Claude (daily review) |
| 5 | `SKILL.md` | New section "Boundary (WeaverSkills)": what the skill may do unasked, its plan-or-dry-run default, what it asks the owner first (production migrations, deploys and removals, outside notices), and that it never assumes access. | Risk class `moderate` requires a boundary section before installation (AUTHORIZATION.md section 5, control (a)); the package had none. | 2026-11-30 | Claude (daily review) |
| 6 | `SKILL.md` (red flags, verification) | Three red flags and two verification items matching rows 2 to 4. | Keep the checklists consistent with the rules. | 2026-11-30 | Claude (daily review) |
| 7 | `SKILL.md` (worked example, step 5) | Before stopping writes to `name`, drop its `NOT NULL` constraint or give it a default, while dual-writes continue. | Audit finding DEP-1: an INSERT that omits a NOT NULL column with no default fails, so stopping writes first breaks inserts during the window before the drop. Eval T1 not changed. | 2026-12-10 | Claude (audit fixer) |

## Upstream changes since adaptation

- 2026-11-30: upstream `HEAD` `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` reviewed; `git diff 8bfcc1f..e997ac5 -- skills/deprecation-and-migration` is empty. Pin unchanged.
