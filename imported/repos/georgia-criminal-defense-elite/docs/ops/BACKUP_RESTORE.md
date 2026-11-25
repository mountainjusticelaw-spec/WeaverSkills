# Backup and restore

## Backup
SQLite file is the system of record for local runtime state.

```bash
mkdir -p data/runtime/backups
cp data/runtime/ops.sqlite3 "data/runtime/backups/ops-$(date -u +%Y%m%dT%H%M%SZ).sqlite3"
```

Also retain original evidence files outside Git (matter stores). Extracted text is a derivative, not a replacement.

## Restore
```bash
cp data/runtime/backups/ops-YYYYMMDDThhmmssZ.sqlite3 data/runtime/ops.sqlite3
PYTHONPATH=src python -m gcd_elite.cli --db data/runtime/ops.sqlite3 init-db  # idempotent schema ensure
```

## Capability rollback (logical)
```bash
PYTHONPATH=src python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --allow-promote --role attorney \
  --user-id attorney_demo rollback --name issue_screen
```

## Verification
Re-run `demo-vertical-slice` on a fresh DB or `pytest -q` after restore of test fixtures pathway.

Ignore rules and file copies are not encryption. Restrict filesystem permissions separately.
