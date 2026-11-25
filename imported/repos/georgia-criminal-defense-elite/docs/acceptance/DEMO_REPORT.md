# Demonstration report — vertical slice

**Environment:** Python 3.12.3, pytest 9.2.0, jsonschema 4.26.0  
**Branch:** `cursor/ga-defense-elite-core-23fa`  
**Date (America/New_York):** 2026-11-04 evening

## Commands actually run

```bash
export PYTHONPATH=src
python3 -m gcd_elite.cli --db data/runtime/demo.sqlite3 init-db
python3 -m gcd_elite.cli --db data/runtime/demo.sqlite3 demo-vertical-slice
python3 -m gcd_elite.cli fetch-public --url https://www.gasupreme.us/
python3 -m pytest -q
```

## Vertical slice results

`demo-vertical-slice` → `all_ok: true`

| Step | Result |
|---|---|
| 1 Create matter_alpha / matter_beta | ok |
| 1b Ingest distinct docs + cross-matter deny | ok |
| 2 Ingest authority fixture + optional live fetch | ok (live GA Supreme portal HTTP 200; retrieval ≠ good law) |
| 3 Retrieve facts + authority with provenance | ok |
| 4 Issue assessment (deterministic core) | ok; filing cert blocked |
| 5 Superseding authority fixture | ok |
| 6 Dependent artifacts stale + review queue | ok |
| 7 Attorney correction → candidate lesson | ok |
| 8 Evaluate path + protected promote | ok |
| 9 Rollback restores prior version | ok |
| 10 Second ingest = duplicate (idempotent) | ok |

## Scenario evaluation

- Scenario JSON files: **32**
- Passed: **32** / Failed: **0** / Critical failures: **[]**
- Pytest: **13 passed** (includes the 32-scenario bundle test plus unit/security/vertical tests)

## Labels

- Deterministic assess outputs are **not** live model inference.
- Authority fixtures are **synthetic** unless noted.
- Live fetch recorded for `https://www.gasupreme.us/` as retrieval evidence only.
- Scheduler / external writes: **DISABLED**.
