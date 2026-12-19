# Lesson: Supabase sync: before trusting row-level-security test results, confirm the test project has the same RLS policies as production

- **Date:** 2026-12-19
- **Scope:** technology: Supabase
- **Status:** provisional (seen once)
- **Source:** engagement sync-pilot follow-up, PR #40 (synthetic)

## What happened

Row-level-security tests were run as the [anon-key lesson](2026-09-02-supabase-test-rls-with-anon-key.md) says: with the anon key and a signed-in test user. They passed on staging while production refused requests. The cause was an RLS policy that existed in production but not in staging.

## Evidence

- **Source-reported:** the owner reports the tests passed with the anon key and a signed-in user while production refused requests (PR #40). The PR #40 log was not inspected in this session.
- **Source-reported:** the owner reports the cause was a policy present only in production.
- **Judgment:** tests on staging only predict production when both projects enforce the same policies. Using the right key cannot catch a difference between the environments.
- **Open question:** how the policy came to exist only in production (for example, a change made directly on production rather than through a migration), and whether it is meant to stay. The PR #40 author or whoever administers the production project can resolve it.

## What to do differently

Before relying on RLS test results from staging:

1. Compare the RLS policies on staging and production (for example, list the policies from Postgres's `pg_policies` view in both and diff them).
2. Treat any difference as drift to resolve before trusting the tests.
3. Keep policies in versioned migrations applied to both projects, so policy changes reach staging and production the same way.

This adds to the anon-key lesson; it does not replace it.

## Limits and contrary evidence

- Seen once, on one engagement.
- Does not apply where tests run against production itself or against a project rebuilt from the same migrations on every run.
- Related pattern: [Pin the Node version in CI to the version used in production](2026-10-05-pin-node-version-in-ci.md) also comes from a test environment that differed from production. Two lessons in two technologies are not yet a firm-wide rule; making one would need a decision record.
