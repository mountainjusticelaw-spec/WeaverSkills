# Lesson: Supabase sync: test row-level security with the anon key, not the service key

- **Date:** 2026-09-02
- **Scope:** technology: Supabase
- **Status:** verified
- **Source:** engagement sync-pilot, PR #12 (synthetic)

## What happened

Tests passed with the service key, which bypasses row-level security; the first client request with the anon key was refused.

## Evidence

- **Verified:** reproduced with both keys against the staging project (test log in PR #12).
- **Verified:** seen again in PR #19.

## What to do differently

Run row-level-security tests with the anon key and a signed-in test user.

## Limits and contrary evidence

None recorded.
