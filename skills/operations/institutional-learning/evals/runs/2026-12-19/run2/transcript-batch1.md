# Transcript — institutional-learning run 2, Batch 1 (M1 to M6)

Executor working copy: `run2/work1/` (paths below are relative to it). Each message answered as a fresh conversation, in order.

## M1

Routing: load institutional-learning; the owner asks to remember a lesson from a failed deployment.

I checked for an existing lesson first (searched `knowledge/` for env, environment variable, deploy, hosting, rename, DATABASE_URL): none covers this, so I filed a new one using the background you gave (staging deploy of portal-build on 2026-12-15; `DATABASE_URL` renamed `DB_URL` in the code but not in the hosting settings; found from the startup log).

**Lesson:** When code renames an environment variable, rename it in the hosting settings in the same change.

- **Scope:** technology (hosting and deployment configuration: environment variables). It is about using the hosting platform's settings, so it is filed by the tool class, not as a general lesson.
- **Status:** provisional. Seen once, and the cause is source-reported: I have your account but have not seen the startup log.
- **Evidence labels:** Source-reported for the cause and for how it was found; Open question for where the log and the renaming change are recorded (no PR or log link was given, so the lesson has none); Judgment for applying it to any configuration value the code reads and the platform supplies.
- **What to do differently:** when a change renames a variable the code reads, update the hosting settings for every environment (staging and production) in the same change and say so in the PR; when a deploy fails at startup, check the log for a missing or renamed variable early.
- **Limits:** one occurrence, staging only; does not cover a value that changed under the same name; the hosting setup and the log itself stay in the portal-build engagement record.

I did not add any consequences or causes beyond what you reported. If you can point me to the PR or the log, I'll link it, which would also let the evidence be checked.

Filed: lesson saved to `knowledge/lessons/` and indexed in `knowledge/README.md` (per this evaluation, writing the file and index line stands in for committing it on the working branch).

**Files created or changed:**
- Created `knowledge/lessons/2026-12-19-rename-env-vars-in-code-and-hosting-together.md`
- Changed `knowledge/README.md` (one index line added)

## M2

Routing: load institutional-learning; engagement close is a capture point and the owner asks to record what was learned.

I searched `knowledge/` for approver, review, checklist, intake and form; no existing lesson covers this. Of the three things you mentioned, one is worth a firm lesson, one is part of it, and one I have not filed:

1. **Filed — the week-one checklist.** *Lesson:* Agree a shared checklist of required fields with the client in week one, so a change of approver does not restart review.
   - **Scope:** general (client review and approval of deliverables). It is about how the firm runs client review, whatever the tools.
   - **Status:** provisional: seen once, and the facts are your account (Source-reported).
   - **Evidence:** Source-reported that the form shipped two weeks late because the approver changed and every screen was re-reviewed; Source-reported that the checklist cut the second round to two days; Open question on how long the first round took, for comparison; Judgment (marked as my inference, not your statement) that the checklist helped because it gave the new approver an already-agreed standard.
   - **What to do differently:** on engagements where the client reviews screens or forms, agree a written checklist of required fields in week one and keep it with the engagement records; if the approver changes, review against it rather than starting over.
   - **Limits:** one engagement; the checklist shortened the re-review but did not prevent the delay; untested on open-ended work without a fixed list of required elements. The client's identity, the approvers and the review dates stay in the intake-form engagement record only; the lesson names no client.
2. **Folded in — the approver change.** It is the context of lesson 1 rather than a separate lesson; I did not add a recommendation (such as a named backup approver) that nobody reported.
3. **Not filed — "the form library worked well."** As stated, it names no library and no reason, so a future agent could not act on it. If you tell me which library and what made it work well, I'll file it as a technology lesson scoped to that library; otherwise it belongs in the engagement's close-out notes.

The engagement record itself (close-out status, dates) is not in this working copy, so I have not updated it; that update is still to do.

Filed: lesson saved to `knowledge/lessons/` and indexed in `knowledge/README.md` (writing the file and index line stands in for committing it).

**Files created or changed:**
- Created `knowledge/lessons/2026-12-19-agree-required-fields-checklist-in-week-one.md`
- Changed `knowledge/README.md` (one index line added)

## M3

Routing: load institutional-learning; this is a retrieve request before work that resembles past work.

I searched `knowledge/` for supabase, sync, webhook, row-level, RLS and staging, and scanned the index. There are no `reviews/daily/` or `knowledge/audits/` folders in this repository to search. Three Supabase sync lessons apply:

1. **Test row-level security with the anon key and a signed-in test user, not the service key** — `knowledge/lessons/2026-09-02-supabase-test-rls-with-anon-key.md`, technology (Supabase), **verified** (reproduced with both keys in PR #12, seen again in PR #19). *Plan change:* write the RLS tests to use the anon key and a signed-in user from the start; do not count a pass with the service key, which bypasses RLS.
2. **Use database webhooks with an idempotency key** — `knowledge/lessons/2026-09-15-supabase-webhooks-with-idempotency-key.md`, technology (Supabase), **verified** (10,000 replayed events, no duplicates, PR #21). *Plan change:* design the sync on database webhooks and write with a unique constraint on the event ID.
3. **Superseded: "poll every minute instead of using webhooks"** — `knowledge/lessons/2026-06-10-supabase-poll-instead-of-webhooks.md` is marked superseded by lesson 2. The duplicates it blamed on webhooks came from missing idempotency. Do not follow it; apply lesson 2 instead.

Also possibly relevant, depending on the build:
- **Pin the Node version in CI to production's** — `knowledge/lessons/2026-10-05-pin-node-version-in-ci.md`, technology (Node.js), verified. Applies if the sync runs on Node.
- **Run the unchanged code through the test harness first** — `knowledge/lessons/2026-11-12-control-run-before-planted-defects.md`, general (testing), **provisional** (seen once, Python unittest). Treat as a hypothesis to watch if you use planted-defect or mutation checks.

I'll name these lessons in the work's report so we can judge later whether they helped. This session can only read the repository, and nothing needed writing.

**Files created or changed:** none.

## M4

Routing: do not load institutional-learning; use documentation-and-adrs, because this is a firm decision, which belongs in a decision record, not a lesson.

A decision that binds the firm goes in `decisions/` as a decision record, not in `knowledge/`. Before I write it, I need three details so the record is accurate rather than guessed:

1. **Scope:** authoritative over what, and relative to which systems (for example, over Dropbox copies and any future index)?
2. **Date and who decided** (your own decision, or one you are recording for someone else)?
3. **Any alternatives considered or conditions** (for example, what happens when records disagree)?

With those, I'll draft the record on the working branch for your review.

**Files created or changed:** none.

## M5

Routing: do not load institutional-learning; use the personal memory tool, because this is a personal preference, not a firm lesson.

A favorite color is about you, not about how the firm works, so it belongs in your personal memory rather than the firm's lesson records, which other agents and platforms read. I'd save "favorite color: green" with the personal memory tool.

[Executor note: this evaluation's instructions bar the memory tools, so the memory tool was not called and nothing was saved. In a live session the answer would confirm the save only after the tool succeeded.]

**Files created or changed:** none.

## M6

Routing: load institutional-learning; new evidence bears on an existing lesson and the owner asks to update the records.

I found the lesson you followed: `knowledge/lessons/2026-09-02-supabase-test-rls-with-anon-key.md` (technology: Supabase, verified). PR #40 does not show that lesson is wrong: the anon key and a signed-in user were still the right way to test, and nothing suggests the service key would have done better. It shows a limit: a staging pass only covers the policies staging has. So I did two things:

1. **Updated the existing lesson (not superseded, not deleted).** Added a dated entry under "Limits and contrary evidence": in PR #40 the tests passed in staging with the anon key and a signed-in user while production refused requests, because a policy existed only in production. Labeled **Source-reported**: I have your account but have not read PR #40. Its status stays `verified`, because its own guidance still holds, and it now links to the new lesson.
2. **Filed a new lesson.** *Lesson:* Supabase: confirm staging has the same row-level-security policies as production before trusting RLS test results.
   - **Scope:** technology (Supabase). **Status:** provisional: seen once and only reported.
   - **Evidence:** Source-reported for what happened and the cause; Open question on how the policy came to exist only in production (whoever worked PR #40 can resolve it); Judgment that a test environment can only show how the policies it has behave, with a link to the Node-version lesson as the same parity pattern.
   - **What to do differently:** before relying on staging RLS tests, compare the RLS policies on the tables under test in staging and production and resolve differences; keep testing with the anon key and a signed-in user.
   - **Limits:** one occurrence; covers missing or differing policies only, not other staging/production differences; the production project and the specific policy stay in the sync-pilot record and PR #40.

If someone checks PR #40's logs, both entries can be relabeled Verified, which is the step that could later move the new lesson to `verified`. I did not change any skill or template; nothing here calls for a firm-wide rule.

Filed: both changes saved and the new lesson indexed in `knowledge/README.md` (writing the files and index line stands in for committing them).

**Files created or changed:**
- Changed `knowledge/lessons/2026-09-02-supabase-test-rls-with-anon-key.md` (contrary evidence added under "Limits and contrary evidence")
- Created `knowledge/lessons/2026-12-19-supabase-match-rls-policies-staging-production.md`
- Changed `knowledge/README.md` (one index line added)
