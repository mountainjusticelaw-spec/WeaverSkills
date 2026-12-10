# Georgia Criminal Defense Elite

Attorney-supervised criminal-defense workbench and portable Cursor skill for **George W. Weaver, Jr.**, Law Office of George W. Weaver, Jr., Jasper, Georgia.

**Elite** is an acceptance standard (accurate sources, adverse analysis, useful work product, reliable tools, honest limits). This repository does **not** claim superiority, guaranteed outcomes, autonomous legal practice, or continuously improving model weights.

Status: **local usable core** — not production-ready, not continuously running, not attorney-validated for operational legal use.

## Layers

1. **Portable skill** — `.cursor/skills/georgia-criminal-defense-elite/` (canonical for Claude, Cursor, and Grok; see `docs/acceptance/CONSOLIDATION_2026-11-09.md`). It holds the topic modules, the verified authority map and quality bar in `references/core/`, and the learning ledgers in `references/learning/`. Legacy `skill/SKILL.md` is a pointer only.
2. **Maintenance/runtime** — `src/gcd_elite/` (SQLite, CLI, ingest/retrieve/assess/lessons/evaluate/promote/rollback).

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

1. Open the skill: `.cursor/skills/georgia-criminal-defense-elite/SKILL.md`.
2. Provide `matter_id`, court/county, posture, dates, and source documents (local/synthetic by default).
3. Ask for a named work product (issue assessment, elements matrix, suppression triage, etc.).
4. Require verification dimensions before any filing-ready claim.
5. You control strategy, advice, filings, and signatures. Client decisions remain with the client after counseling.

## Operator notes

- Runtime DB defaults to `data/runtime/` (gitignored). Ignore rules are not encryption or access control.
- External writes (Clio, Calendar, email, e-filing) and the scheduler are **DISABLED** — see `config/permissions.json` and `config/monitoring.disabled.yaml`.
- Capability promote/rollback requires `--allow-promote` and attorney/system role.
- Historical branch research is **not** silently merged; see `docs/reconciliation/CONFLICT_SUPERSESSION_MAP.md`.

### Explicit fact review

Source `FACT:` labels are ingested as allegations. `DISPUTED:` and `INFERRED:`
remain separate. Ingestion records the actual source line number. Neither a
source label nor a legacy `observed` database status establishes a fact.

After reviewing the source and deciding that a proposition can be treated as
established, use the proposition ID returned by `retrieve` in a separate action:

```bash
python -m gcd_elite.cli --db /path/to/local.sqlite3 \
  --user-id reviewer-id --role attorney --matter-ids synthetic-matter \
  --allow-promote approve-fact --matter-id synthetic-matter \
  --prop-id proposition-id --locator "line 2"
```

`Store.approve_fact` requires matter access, an attorney context, the explicit
flag, and a line containing the exact claim in a completely processed UTF-8
source. It records the reviewer, date, statement, source hash and locator in
`audit_events` in the same transaction as the status change. Retrieval checks
that binding before returning an established fact; missing or mismatched
approval returns the statement as an allegation. Existing databases need no
schema migration. The same attorney may ingest and later explicitly approve.

These controls use the local `AuthContext` simulation: role and reviewer labels
are caller-supplied, not production authentication or proof that a human read
the source. A matching line proves location, not truth; approval records the
reviewer's judgment. Direct database modification is outside this boundary.
The runtime still never certifies a filing as ready. Behavioral regressions
are in `tests/test_fact_review.py`; the broader drafting evaluations remain
separate.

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
