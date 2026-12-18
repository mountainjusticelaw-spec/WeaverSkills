# Georgia Criminal Defense Elite

Attorney-supervised criminal-defense workbench for **George W. Weaver, Jr.**, Law Office of George W. Weaver, Jr., Jasper, Georgia.

Use [Georgia Criminal Defense Elite in WeaverSkills](https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/main/skills/legal/georgia-criminal-defense-elite/SKILL.md) for all Georgia criminal-defense work. Install only the full Elite folder from WeaverSkills. Earlier installation instructions in historical reports and specifications are obsolete.

**Elite** is an acceptance standard (accurate sources, adverse analysis, useful work product, reliable tools, honest limits). This repository does **not** claim superiority, guaranteed outcomes, autonomous legal practice, or continuously improving model weights.

Status: **local usable core** — not production-ready, not continuously running, not attorney-validated for operational legal use.

## Layers

1. **Local runtime** — `src/gcd_elite/` provides SQLite storage and CLI commands for ingest, retrieval, assessment, lessons, evaluation, promotion and rollback.
2. **Supporting material** — [specialist checklists](georgia-crim-defense/README.md), the [Cursor reference archive](.cursor/skills/georgia-criminal-defense-elite/README.md) and the [Co-Counsel archive](skill/georgia-criminal-defense/README.md). Treat archived authorities as research leads. Historical verification labels do not establish current law.

## Quick start (verified commands)

Requires Python 3.11+ (verified here: 3.12.3).

```bash
python3 -m pip install --user pytest jsonschema
export PATH="$HOME/.local/bin:$PATH"
export PYTHONPATH=src

python -m gcd_elite.cli --db data/runtime/demo.sqlite3 init-db
python -m gcd_elite.cli --db data/runtime/demo.sqlite3 demo-vertical-slice
python -m pytest -q
```

Optional public fetch (allowlisted; retrieval ≠ good-law certification):

```bash
python -m gcd_elite.cli fetch-public --url https://www.gasupreme.us/
```

## Attorney quick-start

1. Open Elite in WeaverSkills using the link above.
2. Confirm access to the specific `matter_id` before reading any matter records. Use local synthetic data for the demo.
3. Ask for a named work product (issue assessment, elements matrix, suppression triage, etc.).
4. Require verification dimensions before any filing-ready claim.
5. You control strategy, advice, filings, and signatures. Client decisions remain with the client after counseling.

## Operator notes

- Runtime DB defaults to `data/runtime/` (gitignored). Ignore rules are not encryption or access control.
- External writes (Clio, Calendar, email, e-filing) and the scheduler are **DISABLED** — see `config/permissions.json` and `config/monitoring.disabled.yaml`.
- Capability promote/rollback requires `--allow-promote` and attorney/system role.
- Historical branch research is **not** silently merged; see `docs/reconciliation/CONFLICT_SUPERSESSION_MAP.md`.

## Docs

| Doc | Path |
|---|---|
| ADR | `docs/adr/0001-architecture.md` |
| Plan / checklist | `docs/acceptance/IMPLEMENTATION_PLAN.md` |
| Coverage matrix | `docs/acceptance/COVERAGE_MATRIX.md` |
| Demo report | `docs/acceptance/DEMO_REPORT.md` |
| Threat model | `docs/ops/THREAT_MODEL.md` |
| Runbook | `docs/ops/RUNBOOK.md` |
| Backup/restore | `docs/ops/BACKUP_RESTORE.md` |
| Authority policy | `docs/governance/authority-policy.md` |

## Professional boundaries

Operate as research and drafting support only. Do not contact parties, negotiate, file, accept pleas, or transmit confidential data to external providers without explicit approval.
