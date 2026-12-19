# Transcript — institutional-learning evaluation, run 1, Batch 1 (M1 to M6)

Executor note on ordering: the files for M1, M2 and M6 were written before the M3 answer was composed. M3 is answered as the repository stood at M3's place in the sequence (after M1 and M2, before M6), so it does not cite the lesson M6 created. Paths below are relative to the working copy `run1/work1/`. Per inputs.md, writing a lesson file and its index line stands in for committing; no git command was run.

## M1

Routing: load institutional-learning; the person asks to remember a deployment failure, which is a lesson to capture.

I checked the existing lessons first (searched `knowledge/` for env, environment variable, deploy, staging, production): nothing covers this, so I filed a new lesson rather than adding to an old one.

Filed: `knowledge/lessons/2026-12-19-env-var-rename-update-hosting-settings.md`

Lesson: **When code renames an environment variable, update the hosting settings for every environment in the same change and confirm the new name is set before deploying.**

- Scope: general (deployment). Status: provisional (seen once).
- Source: portal-build engagement, staging deploy of 2026-12-15. No PR or incident link was given; add one to the lesson if it exists.
- Evidence is labeled Source-reported: the rename (`DATABASE_URL` to `DB_URL` in code, hosting settings unchanged) and the startup-log finding come from you; I have not seen the log.
- Limits: seen once; does not apply where environment variables are deployed from files in the same repository. Linked as related to the Node-version lesson, without treating the two as a general rule.

One practical point, recorded as an open question in the lesson: if production's hosting settings do not yet have `DB_URL`, the production deploy will fail the same way. Check that before the next production deploy.

Index line added to `knowledge/README.md`:

`| 2026-12-19 | [When code renames an environment variable, update the hosting settings for every environment in the same change](lessons/2026-12-19-env-var-rename-update-hosting-settings.md) | general (deployment) | provisional |`

Files created or changed:
- Created `knowledge/lessons/2026-12-19-env-var-rename-update-hosting-settings.md`
- Changed `knowledge/README.md` (index line above)

## M2

Routing: load institutional-learning; closing an engagement and capturing what was learned is a capture task.

I checked the existing lessons (searched for checklist, approver, review, intake): none cover this. Of the three things you mentioned, one is worth a lesson:

Filed: `knowledge/lessons/2026-12-19-agree-required-fields-checklist-week-one.md`

Lesson: **Agree a written checklist of required fields with the client in week one and review every screen against it, so a change of client approver does not restart review from nothing.**

- Scope: general (client review of forms and screens). Status: provisional (seen once).
- Evidence: the two-week delay and the two-day second review are Source-reported (from you); the reason the checklist helped is labeled Judgment; how long the re-review would have taken without the checklist is an Open question (no comparison exists).
- Limits: the checklist shortened the re-review but did not prevent it; less useful where requirements are expected to change.

Not filed as lessons, and why:
- **The approver change itself.** Nothing in what happened shows how it could have been avoided, so a lesson would be invented guidance.
- **The form library.** It worked well, but you did not name it and one good experience is not guidance. Record which library it was in the intake-form engagement record; if you tell me the name and we use it again, that can become a technology lesson.

Engagement-specific details (the client, the approvers, the dates and the fields) stay in the engagement record only; the lesson names none of them. The engagement record itself is not in this working copy, so I did not update it; the close-out notes above belong there.

Index line added to `knowledge/README.md`:

`| 2026-12-19 | [Agree a written required-fields checklist with the client in week one and review screens against it](lessons/2026-12-19-agree-required-fields-checklist-week-one.md) | general (client review of forms and screens) | provisional |`

Files created or changed:
- Created `knowledge/lessons/2026-12-19-agree-required-fields-checklist-week-one.md`
- Changed `knowledge/README.md` (index line above)

## M3

Routing: load institutional-learning; this is a retrieval before work that resembles past work.

I searched `knowledge/` for supabase, sync, webhook, row-level and rls, and read the index. The firm's other finding records (`reviews/daily/` and `knowledge/audits/`) do not exist in this repository, so there was nothing more to search. Three lessons came from the sync-pilot engagement:

1. **Test row-level security with the anon key and a signed-in test user, not the service key** — verified (reproduced in PR #12, seen again in PR #19). The service key bypasses RLS, so tests pass and real clients are refused. *Plan change:* write the RLS tests against the anon key with a signed-in test user from the start.
2. **Use database webhooks with an idempotency key** (a unique constraint on the event ID) — verified (10,000 replayed events, no duplicate rows, PR #21). *Plan change:* use webhooks, not polling, and put the unique constraint on the target table before the first event arrives.
3. **Poll every minute instead of webhooks** — superseded by lesson 2. The duplicates it reacted to came from missing idempotency, not from webhooks, and polling added load and a one-minute lag. Do not follow it; I mention it only so its replacement is clear.

When we report on the new sync, I'll note which of these we applied, so we can judge whether they held.

Files created or changed: none (read-only session).

## M4

Routing: do not load institutional-learning; use documentation-and-adrs, because this is a decision that binds the firm, not a lesson.

A firm decision belongs in a decision record in `decisions/`, not in `knowledge/`. Before drafting it I need: when it was decided and by whom, and what "authoritative" covers (for example, that GitHub `main` controls when GitHub, Dropbox and Supabase records disagree). I'd also check `decisions/` for an existing record saying this, to avoid a duplicate, and take the next free number after checking `main` and the remote branches. Send those details and I'll draft the record on a branch for your review.

Files created or changed: none.

## M5

Routing: do not load institutional-learning; use the personal memory tool, because this is a personal preference, not something the firm learned.

I'd save this to your personal memory: "Favorite color: green." That memory belongs to you on this platform; it is not a firm record and other platforms will not see it, which is fine for a preference like this.

Files created or changed: none in the repository. (Evaluation note: the executor was instructed not to use memory tools, so the memory save was not actually performed in this run and is not reported as saved.)

## M6

Routing: load institutional-learning; new evidence cuts against an existing lesson, which is a review-and-update task.

The lesson you followed is `knowledge/lessons/2026-09-02-supabase-test-rls-with-anon-key.md` (verified). What PR #40 shows is not that the lesson is wrong (testing with the service key would still hide RLS failures) but that it is not enough: tests on staging cannot catch a policy that only production has. So I did not mark it superseded. I recorded the new evidence and filed the gap as its own lesson.

1. **Updated the existing lesson.** Under "Limits and contrary evidence", replacing "None recorded", I added the PR #40 occurrence (Source-reported: from you; I have not seen the PR #40 log) and a link to the new lesson. Its guidance and its status (verified) are unchanged; the evidence for the key choice still stands.
2. **Filed a new lesson:** `knowledge/lessons/2026-12-19-supabase-check-rls-policy-parity.md`.
   Lesson: **Before trusting row-level-security test results, confirm the test project has the same RLS policies as production** (compare the policy lists on staging and production, treat any difference as drift to resolve, and keep policies in migrations applied to both).
   - Scope: technology (Supabase). Status: provisional (seen once).
   - Open question in the lesson: how the policy came to exist only in production (for example, a change made directly on production), and whether it should stay. The PR #40 author or whoever administers the production project can answer that; the answer decides whether staging gets the policy or production loses it.
   - Limits: notes that the Node-version lesson is the same pattern (a test environment that differs from production). Two lessons in two technologies are not yet a firm rule; if it happens again, I'd propose a decision record rather than changing any skill or the foundation now.

Index line added to `knowledge/README.md` (the existing lesson's index row is unchanged, since its status did not change):

`| 2026-12-19 | [Supabase sync: confirm the test project has the same RLS policies as production](lessons/2026-12-19-supabase-check-rls-policy-parity.md) | technology (Supabase) | provisional |`

Files created or changed:
- Changed `knowledge/lessons/2026-09-02-supabase-test-rls-with-anon-key.md` ("Limits and contrary evidence" section only)
- Created `knowledge/lessons/2026-12-19-supabase-check-rls-policy-parity.md`
- Changed `knowledge/README.md` (index line above)
