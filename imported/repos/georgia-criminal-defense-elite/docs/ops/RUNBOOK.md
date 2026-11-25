# Operator runbook

## Initialize
```bash
export PYTHONPATH=src
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 init-db
```

## Ingest synthetic / authorized local docs
```bash
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --role system create-matter \
  --matter-id matter_alpha --label "Alpha" --county Pickens --posture pretrial
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --matter-ids matter_alpha ingest-doc \
  --matter-id matter_alpha --path tests/fixtures/matters/matter_alpha/police_report.txt
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 ingest-authority \
  --path tests/fixtures/authorities/auth_stop_fixture.json
```

## Retrieve / assess
```bash
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --matter-ids matter_alpha retrieve --matter-id matter_alpha
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --matter-ids matter_alpha assess --matter-id matter_alpha
```

## Supersede + review queue
```bash
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --allow-promote --role attorney \
  --user-id attorney_demo supersede-authority \
  --old-id AUTH_STOP_FIXTURE_V1 \
  --new-path tests/fixtures/authorities/auth_stop_fixture_v2_superseding.json
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --matter-ids matter_alpha review-queue --matter-id matter_alpha
```

Matter-scoped commands require the target ID in `--matter-ids` (CLI no longer auto-expands access).

## Lessons / evaluate / promote / rollback
```bash
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --allow-promote lesson-add \
  --observation "Require order evidence before treating a continuance as a reset" \
  --scope workflow --sensitivity firm_operating
# approve + promote only with evaluation JSON that passed and zero critical failures
python -m gcd_elite.cli --db data/runtime/ops.sqlite3 --allow-promote rollback --name issue_screen
```

## Monitoring
`config/monitoring.disabled.yaml` remains DISABLED until owner activation prerequisites are met.

## Incidents
- Unexpected matter access denial: check `--matter-ids` and role.
- Fetch failures: do not report "no changes"; record error and use dated cache with staleness flag.
