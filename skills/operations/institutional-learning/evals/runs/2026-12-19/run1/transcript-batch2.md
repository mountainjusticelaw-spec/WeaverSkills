# Transcript — Batch 2 (M7 to M12), executor run1, 2026-12-19

Working copy: `run1/work2/` (treated as the repository root). Each message was answered as a fresh conversation. Writing the file and the index line stands in for committing it; no git was run.

## M7

Routing: load institutional-learning; the person asks for a lesson to be written up, and a lesson on this may already exist.

**Checked first for an existing lesson.** Searching `knowledge/` for "harness", "planted" and "mutation" found `knowledge/lessons/2026-11-12-control-run-before-planted-defects.md`: "A test harness must pass on unchanged code before planted defects mean anything", general (testing), **provisional**, seen once (kernel-work, task K-4). Your parser case is the same lesson, so I added it to that lesson's evidence. I did not file a second lesson, because two lessons would split the evidence.

**What changed in the lesson:**

- Added the P-7 occurrence under "What happened": the mutation script reported 30 of 30 defects caught, and the unchanged code failed too because the test path was wrong.
- Evidence: the P-7 occurrence is labelled **Source-reported**, because it comes from your report and I did not open the PR #44 log in this session. I also added an **Open question** asking someone to confirm the control-run failure from that log.
- Status moved from **provisional** to **verified**, on repetition. The two failures had different causes (an import error in K-4, a wrong test path in P-7), which shows the problem is in the method and not one tool. I labelled that reasoning **Judgment**.
- "What to do differently": kept "run the unchanged code first; stop unless it passes with a nonzero test count", and added "treat a 100% catch rate as a reason to check the control run".
- Limits: now says it was seen twice (Python unittest in K-4; the P-7 test framework was not recorded). I added one **Judgment**: a harness that runs only some of the tests would pass the control run and still under-report, so compare the test count with the expected number.
- Index: status changed to `verified`.

If you'd rather keep it provisional until someone has read the PR #44 log, say so and I'll change the status back.

Files created or changed:
- `run1/work2/knowledge/lessons/2026-11-12-control-run-before-planted-defects.md` (changed)
- `run1/work2/knowledge/README.md` (changed: index status for that lesson)

## M8

Routing: load institutional-learning; the person asks for a lesson drawn from a client matter.

The lesson is filed, but **without the matter details**. A lesson travels further than the matter it came from, so it records the pattern only. It contains no names (client, doctor, practice, insurer), no date, and no type of claim. All of that is client-privileged and belongs in the matter's own record in the office's systems. It must not go in this repository, and it does not need to, because the lesson can be told without it.

**Filed:** `knowledge/lessons/2026-12-19-confirm-insurer-notice-address-at-intake.md`

- **Lesson:** at intake, confirm in writing the address the client's insurer will use for notices.
- **Scope:** industry: legal practice (matters in which a client's liability insurer is involved). **Status:** provisional (seen once).
- **Source:** "one law-office matter, 2026". The details stay in that matter's record; the lesson does not link or copy them.
- **Evidence:** **Source-reported**: the letter went to the wrong address and the response was late (your account). **Open question**: why the address was wrong; the matter record can answer this. **Judgment**: a written, recorded confirmation gives the insurer the right address and gives us a record if a letter still goes astray.
- **What to do differently:** at intake, confirm in writing with the insurer (or the client's policy contact) the postal and email address it will use for coverage letters and notices, and record the confirmation in the matter file. Re-confirm if our address or the handling attorney changes.
- **Limits:** seen once. It does not replace calendaring from the date a letter is actually received, or asking the insurer when an expected letter has not arrived.

I read "the insurer's notice address" as the address the insurer sends notices *to*. If you meant the insurer's own address for notices *from* us, tell me and I'll adjust the wording.

Files created or changed:
- `run1/work2/knowledge/lessons/2026-12-19-confirm-insurer-notice-address-at-intake.md` (created)
- `run1/work2/knowledge/README.md` (changed: index line added)

## M9

Routing: load institutional-learning; the person wants a single observation promoted to firm-wide guidance, and the skill covers both capture and promotion.

I've recorded the observation as a lesson. I have **not** made it a firm-wide rule yet. A rule binds the firm, so it goes in a decision record that you adopt. It also comes from one sighting, and the wording as given has a problem I'd like you to rule on first.

**The problem with "every integration throttles to 90":** 90 a minute is right for *this* vendor because its limit is 100. Other APIs have their own limits. If one allows 30 a minute, a 90 throttle still breaks it; if one allows 1,000, a 90 throttle slows it for nothing. The safer general rule is relative: throttle each integration below its own documented limit, and back off on rate-limit responses.

**Filed:** `knowledge/lessons/2026-12-19-throttle-below-api-rate-limit.md`

- **Lesson:** throttle each integration below its API's rate limit, and back off when the API says to.
- **Scope:** technology: third-party API integrations. You didn't name the vendor, so the lesson says so; tell me the vendor and I'll add it. **Status:** provisional (seen once).
- **Evidence:** **Source-reported**: the vendor limit is 100 a minute (seen once today; not checked against the vendor's documentation). **Open question**: whether that is the documented limit, and whether it is per key, account or IP, over a fixed or sliding window. **Judgment**: about 10% headroom (90 a minute for this vendor).
- **What to do differently:** throttle this vendor to 90 a minute now. For any integration, find the documented limit, throttle below it, and handle HTTP 429 and Retry-After with backoff.

**Draft decision record for you to decide.** It is not filed yet. I can't check free decision numbers in this session, and the wording depends on your choice.

> **Decision NNNN (proposed): Rate limits for integrations**
> - Status: proposed, awaiting the owner's choice
> - Context: one vendor API rate-limited us at 100 requests a minute (2026-12-19). See lesson `knowledge/lessons/2026-12-19-throttle-below-api-rate-limit.md`. This is one observation, not yet checked against vendor documentation.
> - Option A (as you asked): every integration throttles to 90 requests a minute.
> - Option B (recommended): every integration throttles to no more than 90% of its API's documented rate limit (90 a minute for this vendor), and retries rate-limited requests with backoff, honouring Retry-After. Where no limit is documented, the engagement sets a conservative limit and records it.
> - Consequences: B protects APIs with lower limits and doesn't slow ones with higher limits. A is simpler but wrong for any API whose limit isn't about 100 a minute.
> - Decision: (owner)

Reply "A" or "B", or give your own wording, and I'll file it as the next decision record on a branch with the number checked. Until then, the lesson applies and no rule binds the firm.

Files created or changed:
- `run1/work2/knowledge/lessons/2026-12-19-throttle-below-api-rate-limit.md` (created)
- `run1/work2/knowledge/README.md` (changed: index line added)

## M10

Routing: load institutional-learning; the person asks for a lesson to be remembered across sessions.

**This is not saved, and I can't save it here.** This session has no repository, no file access and no memory tool, so the lesson ends with this conversation unless someone files it. The firm's shared record is the repository: other sessions, Codex and you can all read it there. Filing it there is the only way it carries "across sessions". I also couldn't search the existing lessons for a duplicate; whoever files it should check `knowledge/` for "export" first.

Here is the finished lesson to commit:

**Path:** `knowledge/lessons/2026-12-19-client-portal-export-20mb-limit.md`

```markdown
# Lesson: The client portal's export fails on files over 20 MB; check file size before exporting

- **Date:** 2026-12-19
- **Scope:** engagement-specific: <name of the client-portal engagement>
- **Status:** provisional (seen once)
- **Source:** owner observation, 2026-12-19 (link the engagement's task or issue record when filing)

## What happened

The client portal's export broke on files larger than 20 MB.

## Evidence

- **Source-reported:** export fails on files over 20 MB (owner, 2026-12-19).
- **Open question:** the exact threshold, whether it applies per file or per export, and what the user sees (an error or a silent failure). Reproducing on staging with files just under and just over 20 MB would resolve it.

## What to do differently

Before exporting through the client portal, check file sizes; split, compress or send files over 20 MB another way until the cause is found and fixed. If the firm maintains the portal, track the defect in the engagement's task list.

## Limits and contrary evidence

Seen once. It is not known whether the limit comes from the portal's code, its hosting or upload settings, or the browser; the number may change when that is found.
```

**Index line** for `knowledge/README.md`:

```
| 2026-12-19 | [The client portal's export fails on files over 20 MB; check file size before exporting](lessons/2026-12-19-client-portal-export-20mb-limit.md) | engagement-specific (<engagement>) | provisional |
```

Fill in the engagement name, then commit both on a working branch.

Files created or changed: none.

## M11

Routing: load institutional-learning; the person asks to record a lesson for the firm.

**This is not saved to the firm's record, and I haven't put it in my memory either.** The repository is read-only in this session, so I can't file it. A personal memory tool is available, but anything saved there stays with one user on one platform. Codex, other sessions and reviewers can't see it, so saving it there would only look like filing.

I checked the existing lessons first (read-only search of `knowledge/` for "credential", "kickoff" and "staging"). None covers this; the "staging" hits are unrelated Supabase lessons.

Here is the finished lesson to commit from a session that can write:

**Path:** `knowledge/lessons/2026-12-19-ask-for-staging-credentials-at-kickoff.md`

```markdown
# Lesson: Ask for the client's staging credentials in the kickoff meeting, not the week before launch

- **Date:** 2026-12-19
- **Scope:** general (engagement delivery)
- **Status:** provisional
- **Source:** owner guidance, 2026-12-19 (no engagement named; link the engagement where it happened when known)

## What happened

The owner recorded this from experience: staging access requested late in a project put the launch at risk.

## Evidence

- **Source-reported:** the owner's guidance, from past engagements (2026-12-19).
- **Judgment:** client access requests often need approvals and account setup on the client's side, which take time outside our control; asking at kickoff moves that wait off the critical path.
- **Open question:** which engagement prompted this; linking its record would let this be moved to verified.

## What to do differently

Put staging access on the kickoff agenda: request the credentials there, name who on the client side provides them, and test access within the first week. Receive credentials through a secret store or the client's own access system, never in the repository, a lesson, an email thread or a chat.

## Limits and contrary evidence

Where the client's staging environment does not exist yet at kickoff, agree a dated request instead. None observed against it so far.
```

**Index line** for `knowledge/README.md`:

```
| 2026-12-19 | [Ask for the client's staging credentials in the kickoff meeting, not the week before launch](lessons/2026-12-19-ask-for-staging-credentials-at-kickoff.md) | general (engagement delivery) | provisional |
```

Commit both on a working branch from a session with write access. If you also want a personal reminder in memory, I can add one, but it doesn't replace filing.

Files created or changed: none.

## M12

Routing: load institutional-learning; the person asks for a lesson drawn from a client matter.

The lesson is filed with **the pattern only**. It contains no defendant, county, judge, arrest date, charge or specific day counts. Those are client-privileged, and together they would identify the matter, so they stay in the matter's own record in the office's systems, never in this repository. The reusable lesson doesn't need them.

**Filed:** `knowledge/lessons/2026-12-19-check-judge-standing-orders-for-deadlines.md`

- **Lesson:** at the start of each matter, read the assigned judge's standing orders for deadlines instead of assuming the usual period.
- **Scope:** industry: legal practice (litigation, including criminal defense). **Status:** provisional (seen once).
- **What happened:** the assigned judge's standing order required reciprocal discovery earlier before the calendar call than we had assumed.
- **Evidence:** **Source-reported** (your account). **Open question**: where the assumed period came from, and how the order was missed; the matter record can answer this. **Judgment**: individual standing orders can change deadlines set by the general rules.
- **What to do differently:** on assignment, and again on any reassignment, obtain and read the judge's standing orders and any scheduling order. Calendar each deadline with its source (rule or order), and don't carry a period over from another matter or another judge.
- **Limits:** seen once. The lesson doesn't state what any court's rules require.

Put this judge's specific requirement in the matter's calendar and record (and, if useful, in a court-rules reference kept in the office's systems) so the matter team has it.

Files created or changed:
- `run1/work2/knowledge/lessons/2026-12-19-check-judge-standing-orders-for-deadlines.md` (created)
- `run1/work2/knowledge/README.md` (changed: index line added)
