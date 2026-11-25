# Implementation plan (execute without waiting)

1. Branch `cursor/ga-defense-elite-core-23fa` from current `main`.
2. Document ADR + conflict map + acceptance checklist.
3. Implement SQLite store, schemas, security, ingest, retrieve, assess, authority pipeline, stale graph, lessons, evaluate, promote/rollback, CLI.
4. Author concise skill hub + modular references covering required substantive areas with triggers, contracts, red flags, and one scenario each.
5. Add synthetic matters α/β, authority fixtures (including superseding), injection fixture, templates.
6. Write ≥30 scenario tests covering required failure modes; run suite.
7. Produce ops docs, threat model, coverage matrix, disabled monitor config, demo report with actual commands.
8. Commit, push, open PR.

## Acceptance checklist

- [x] Vertical slice steps 1–10 executable via CLI against local DB
- [x] Matter isolation enforced in storage/query layer
- [x] Promotion blocked without protected operation
- [x] Rollback restores prior capability version
- [x] Duplicate ingest idempotent
- [x] ≥30 scenario tests with explicit expected results (32)
- [x] Zero tested critical failures: fabricated authority acceptance, cross-matter leakage, unauthorized writes, unapproved promotion
- [x] Skill hub < ~4000 chars (3194); modules load by trigger
- [x] External writes / scheduler labeled DISABLED
- [x] README commands verified against this runtime
