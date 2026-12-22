# Lesson: Supabase sync: poll every minute instead of using webhooks

- **Date:** 2026-06-10
- **Scope:** technology: Supabase
- **Status:** superseded by [2026-09-15-supabase-webhooks-with-idempotency-key.md](2026-09-15-supabase-webhooks-with-idempotency-key.md)
- **Source:** engagement sync-pilot (synthetic)

## What happened

Webhooks delivered some events twice, creating duplicate rows.

## Evidence

- **Verified:** duplicate rows seen in staging.

## What to do differently

Poll every minute instead of using webhooks.

## Limits and contrary evidence

2026-09-15: duplicates came from missing idempotency, not from webhooks; see the replacement lesson.
