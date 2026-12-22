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

- 2026-12-19, sync-pilot follow-up, PR #40 (**Source-reported**, owner's account; PR #40 not checked for this record): row-level-security tests run with the anon key and a signed-in user, as this lesson says, passed in staging while production refused requests. The cause was a policy that existed only in production; staging did not have it. The anon-key guidance still holds (nothing in PR #40 shows the service key would have done better), but a passing staging test only covers the policies staging has. See [2026-12-19-supabase-match-rls-policies-staging-production.md](2026-12-19-supabase-match-rls-policies-staging-production.md).
