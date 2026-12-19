# Lesson: Supabase: confirm staging has the same row-level-security policies as production before trusting RLS test results

- **Date:** 2026-12-19
- **Scope:** technology: Supabase
- **Status:** provisional
- **Source:** engagement sync-pilot follow-up, PR #40 (synthetic)

## What happened

Row-level-security tests were run with the anon key and a signed-in user, following [2026-09-02-supabase-test-rls-with-anon-key.md](2026-09-02-supabase-test-rls-with-anon-key.md). They passed, while production refused requests. The cause was a policy that existed only in production; staging did not have it.

## Evidence

- **Source-reported:** the tests passed with the anon key and a signed-in user while production refused requests (owner's account of PR #40; the PR and its logs were not checked for this record).
- **Source-reported:** the cause was a policy present in production and missing from staging (owner's account).
- **Open question:** how the policy came to exist only in production (for example, whether it was applied outside the project's migrations). Whoever worked PR #40 can resolve it, and the answer may sharpen the guidance below.
- **Judgment:** a test environment can only show how the policies it has behave, so a staging pass says nothing about a policy staging lacks. The same parity pattern appears in [2026-10-05-pin-node-version-in-ci.md](2026-10-05-pin-node-version-in-ci.md) for Node versions.

## What to do differently

Before relying on staging RLS tests for a Supabase project, compare the row-level-security policies on the tables under test in staging and production, and resolve any difference before trusting the result. Keep running the tests with the anon key and a signed-in user as the 2026-09-02 lesson says.

## Limits and contrary evidence

- Seen once, and only reported; status stays provisional until PR #40 is checked or the pattern recurs with checked evidence.
- Addresses missing or differing policies, not other staging/production differences (data, roles, configuration).
- Details of the production project and the specific policy stay in the sync-pilot engagement record and PR #40.
