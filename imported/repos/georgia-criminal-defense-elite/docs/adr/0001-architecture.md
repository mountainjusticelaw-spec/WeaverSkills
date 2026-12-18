# ADR 0001 — Architecture for georgia-criminal-defense-elite core

## Status
Accepted for local core (attorney-supervised). Not production authorization.

## Context
`main` holds a sparse seed. Historical branches contain large skill/runtime trees with mixed verification status and known audit findings. This build must deliver a usable, testable core without claiming continuous model improvement, autonomous practice, or production readiness.

## Decision
1. **Two layers** — a portable skill maintained in WeaverSkills and the local Python runtime (`src/gcd_elite`) with SQLite persistence under `data/runtime/` (gitignored).
2. **Canonical skill** — [Georgia Criminal Defense Elite in WeaverSkills](https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/main/skills/legal/georgia-criminal-defense-elite/SKILL.md). The [Cursor](../../.cursor/skills/georgia-criminal-defense-elite/README.md) and [Co-Counsel](../../skill/georgia-criminal-defense/README.md) archives retain source material and tests without local skill entry points.
3. **Stack**: Python 3.12 stdlib + pytest/jsonschema. No web UI, no live scheduler, no external writes (Clio/Calendar/email) until explicitly approved.
4. **Safety in code**: matter-scoped queries, fail-closed auth context, fetch allowlist/SSRF guards, protected promote/rollback operations, prompt-injection quarantine. Markdown instructions are not access control.
5. **Authority model**: multi-dimension verification (citation resolve, quote match, proposition support, forum/time applicability, treatment check). No single false “verified” stamp for filing readiness.
6. **Prior branch content**: treated as historical research intake; not silently merged. See `docs/reconciliation/CONFLICT_SUPERSESSION_MAP.md`.

## Consequences
- First release is CLI + inspectable SQLite + Markdown skill modules + scenario tests.
- Network fetch of official public sources is optional and allowlisted; offline fixtures always work.
- Capability promotion requires explicit CLI flag + audit event; rollback restores prior skill/capability version records.
