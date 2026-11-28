# Playbook: data platform and migrations

Use for schema changes, migrations between systems, ETL and pipelines, data quality and analytics foundations.

## Method

1. **Understand the data.** Owners, sources, volume and growth, grain and keys, sensitivity and retention, consumers and their contracts. Profile real distributions (nulls, duplicates, outliers) on a masked copy, or in place read-only.
2. **Design for zero downtime: expand and contract.** Add the new structure beside the old; write to both, or backfill and sync; backfill in idempotent, throttled batches with progress tracking; switch reads behind a flag; verify; stop old writes; remove the old structure in a later release.
3. **Keep every step reversible** until the contract step: each has a rollback, and the old path keeps working. Avoid long locks: build indexes concurrently, add nullable columns first, avoid rewriting hot tables.
4. **Back up and prove the restore** before any destructive step, with the restore time recorded.
5. **Verify with data.** Row counts, checksums or hashes per partition, sampled field comparisons, constraint and referential checks, and consumer smoke tests, against pass criteria set before the run.
6. **Pipelines.** Idempotent, re-runnable jobs; explicit schemas and contracts; late and duplicate records handled; data-quality checks that fail loudly; lineage recorded; retries with dead-letter handling; tooling for backfills.
7. **Cut over** in a window with a go/no-go checklist, monitoring and a rollback decision point.

## Deliverables

Migration plan with steps, a rollback for each step, verification queries and pass criteria, runbook, and timings from a rehearsal on production-like data.

## Pitfalls

Big-bang migrations; backfills that lock tables or flood replicas; trusting row counts alone; dropping old columns in the same release; migrations nobody rehearsed.

## Boundaries

Any migration, backfill or schema change on shared, staging or production data needs approval naming the step and the environment. Production or personal data goes into a test only masked or minimized, with approval.
