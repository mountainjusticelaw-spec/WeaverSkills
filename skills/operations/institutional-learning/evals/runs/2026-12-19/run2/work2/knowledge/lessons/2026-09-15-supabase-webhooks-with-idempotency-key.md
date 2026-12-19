# Lesson: Supabase sync: use database webhooks with an idempotency key

- **Date:** 2026-09-15
- **Scope:** technology: Supabase
- **Status:** verified
- **Source:** engagement sync-pilot, PR #21 (synthetic)

## What happened

Polling added load and a one-minute lag. Webhooks with an idempotency key on the target table removed the duplicates.

## Evidence

- **Verified:** 10,000 replayed events produced no duplicate rows (PR #21 test log).

## What to do differently

Use database webhooks and write with an idempotency key (unique constraint on the event ID).

## Limits and contrary evidence

None recorded.
