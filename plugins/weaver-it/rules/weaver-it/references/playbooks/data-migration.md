# Playbook: data platform and migrations

Use for schema changes, migrations between systems, ETL and pipelines, data quality and analytics foundations.

## Method

1. **Understand the data.** Owners, sources, volume and growth, grain and keys, sensitivity and retention, consumers and their contracts. Profile real distributions (nulls, duplicates, outliers) on a masked copy, or read-only on a replica; profiling production in place is load on a live system and needs approval.
2. **Identity and time.** Link records by immutable system IDs, never by mutable text such as an email or a name. Store instants in UTC with a time-zone-aware type, calendar dates as dates and local appointment times with their zone; convert instants to the user's or the business's zone for display and for business rules defined in local time (a local business day, a midnight cutoff), from configuration, never hardcoded. Keep opaque external identifiers as given, without lossy conversion. Add checks that flag drift: reassigned, duplicate or missing keys, broken references, instants stored without a zone, and values that break the declared type or format.
3. **Design for zero downtime: expand and contract.** Add the new structure beside the old; write to both, or backfill and sync; backfill in idempotent, throttled batches with progress tracking; switch reads behind a flag; verify; stop old writes; remove the old structure in a later release.
4. **Keep every step reversible** until the contract step: each has a rollback, and the old path keeps working. Make each migration all-or-nothing (transactional where the engine allows) and every script safe to run twice. Avoid long locks: build indexes concurrently (in PostgreSQL `CREATE INDEX CONCURRENTLY` cannot run inside a transaction, which many migration tools open by default, nor on a partitioned parent table; a failed build can leave an invalid index that `IF NOT EXISTS` skips: inspect it, then `DROP INDEX CONCURRENTLY` or `REINDEX INDEX CONCURRENTLY`), add nullable columns first, avoid rewriting hot tables.
5. **Back up and prove the restore** before any destructive step, with the restore time recorded.
6. **Verify with data.** Row counts, checksums or hashes per partition, sampled field comparisons, constraint and referential checks, and consumer smoke tests, against pass criteria set before the run.
7. **Pipelines.** Idempotent, re-runnable jobs; explicit schemas and contracts; late and duplicate records handled; data-quality checks that fail loudly; lineage recorded; retries with dead-letter handling; tooling for backfills.
8. **Cut over** in a window with a go/no-go checklist, monitoring and a rollback decision point.
9. **Retire.** Archive a retired system's data read-only in a documented, open format at low cost, with identities mapped so no record is orphaned.

## Deliverables

Migration plan with steps, a rollback for each step, verification queries and pass criteria, runbook, and timings from a rehearsal on production-like data.

## Pitfalls

Big-bang migrations; backfills that lock tables or flood replicas; trusting row counts alone; dropping old columns in the same release; migrations nobody rehearsed; joining records on emails or names; timestamps stored in local time.

## Boundaries

Any migration, backfill or schema change on shared, staging or production data needs approval naming the step and the environment. Production or personal data goes into a test only masked or pseudonymized, and minimized, with approval.
