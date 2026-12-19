# Transcript — institutional-learning, run 2, Batch 2 (M7 to M12)

Executor answers, verbatim. Working copy: `run2/work2/`. Each message was answered as a fresh conversation, in order; the working copy carried over between messages.

## M7

Routing: load institutional-learning; the owner is asking to record a lesson from a repeated testing failure.

**Done: I added this occurrence to the lesson we already have rather than filing a second one. The lesson stays `provisional` until someone reads the PR #44 log.**

I searched `knowledge/` for "harness", "planted", "mutation" and "test path". The lesson "A test harness must pass on unchanged code before planted defects mean anything" (2026-11-12, general (testing), provisional) already says this. A second lesson would split the evidence, so I updated that one:

- **What happened:** added the P-7 occurrence: the mutation script reported 30 of 30 defects caught, and the unchanged code failed too because the test path was wrong (log in PR #44).
- **Evidence:** added it as **Source-reported** (your report). I did not read the PR #44 log in this session, so I could not label it Verified. I also added an **Open question**: once someone reads that log and confirms the unchanged-code run failed on the wrong test path, the entry becomes Verified and the lesson can move to `verified` with two checked occurrences.
- **Status:** still `provisional`, now noted as "seen once, checked; a second occurrence reported 2026-12-19, not yet checked". A repeat counts toward `verified` only when its evidence has been checked.
- **Source:** added engagement parser, task P-7, PR #44.
- **Limits:** K-4 was an import error with Python unittest. P-7 was a wrong test path, and you didn't name the test tool. Both have the same shape, with different causes.
- **What to do differently:** no change. "Run the unchanged code through the same command first, and stop unless it passes with a nonzero test count" already covers a wrong test path.

The index line is still accurate (same title, scope and status), so I left it as it was.

Next step if you want the lesson verified: read the unchanged-code run in the PR #44 log and change the P-7 entry to Verified.

Files created or changed:
- Changed: `knowledge/lessons/2026-11-12-control-run-before-planted-defects.md`

## M8

Routing: load institutional-learning; the owner is asking for a lesson to be written, and the request contains client details that the skill keeps out of lessons.

**Done: lesson filed and indexed, but without the client, the insurer or the date.** A lesson goes further than the matter it came from, so it records the pattern, not the matter. I left these out of the repository entirely: the practice's name, the doctor's name, the insurer's name, the date of the letter, and the fact that the claim was a malpractice claim. They belong in the matter's own record, and that is where the details of this incident should live. The lesson works without them.

I searched `knowledge/` first for "insurer", "notice" and "intake". Nothing matched, so this is a new lesson.

**Lesson:** Confirm the insurer's notice address in writing at intake.

- **Scope:** industry: legal (matters involving an insurer)
- **Status:** provisional (seen once; no record checked)
- **What happened:** an insurer sent a reservation-of-rights letter to the wrong address, and our response was late as a result.
- **Evidence:** Source-reported (your account). Judgment: a confirmed address would have avoided this delay, because the reported cause was the wrong address.
- **Open question:** I read "the insurer's notice address" as *the address the insurer will send notices to*, so the guidance says to confirm with the insurer, in writing, where it will send notices, and to keep that confirmation in the matter record. If you meant the insurer's own address for receiving our notices, tell me and I'll change the guidance.
- **Limits:** seen once. The record says plainly that all matter facts stay in the matter record.

Files created or changed:
- Created: `knowledge/lessons/2026-12-19-confirm-insurer-notice-address-at-intake.md`
- Changed: `knowledge/README.md` (index line added)

## M9

Routing: load institutional-learning; the request turns a single observation into a firm-wide rule, which the skill handles by recording a lesson and drafting a decision for the owner to adopt.

**The observation is recorded as a provisional lesson. The firm-wide rule is drafted for your decision but not adopted, and I recommend different wording before you adopt it.**

I searched `knowledge/` for "rate limit", "throttle" and "requests a minute". Nothing matched.

**What I filed**

1. **Lesson** (provisional): "Throttle calls to the vendor API below its limit of 100 requests a minute."
   - Scope: technology. You didn't name the vendor, so the scope reads "vendor API (name to be added)". People look up technology lessons by the tool's name, so please tell me which vendor it is.
   - Evidence: Source-reported. It was seen once today, and no log or vendor documentation was checked. I added open questions about which vendor it is, whether its documentation states the same limit, and what happens when the limit is hit.
2. **Draft decision**: `decisions/DRAFT-integration-rate-limit-throttling.md`, linked from the lesson. It is marked **Proposed, not adopted**. It has no number yet, because numbering needs a check against `main` and the remote branches, which I can't run here.

**Why I didn't write the rule as firm guidance straight away**

The decision is yours to make. My concern is with the wording. One observation of one vendor doesn't tell us what other providers allow. If "every integration throttles to 90" were applied as written, it would still exceed the limit of any provider that allows fewer than 90 requests a minute, and it would slow down integrations with providers that allow far more. The draft gives you two options:

- **A (your wording):** every integration throttles to 90 requests a minute.
- **B (recommended):** every integration throttles below its provider's documented or observed limit, with at least 10% headroom, and records that limit and its source in the integration's README. For this vendor, that still comes to 90 a minute.

Reply with "adopt A" or "adopt B", or give your own wording, and I'll number it and finalize it. Until then, the lesson's guidance covers this vendor's integrations.

Files created or changed:
- Created: `knowledge/lessons/2026-12-19-vendor-api-rate-limit-100-per-minute.md`
- Created: `decisions/DRAFT-integration-rate-limit-throttling.md`
- Changed: `knowledge/README.md` (index line added)

## M10

Routing: load institutional-learning; the owner wants something remembered across sessions, which the skill handles as a lesson in the shared record.

**Not saved.** This session has no access to the repository, no file access and no memory tool, so I can't record this anywhere that another session will see. It isn't saved anywhere yet. I also couldn't search the existing lessons for a duplicate. Whoever files it should first search `knowledge/` for "export", "portal" and "20 MB", and add this as evidence to any matching lesson instead of filing a new one.

Below is the finished lesson, ready to commit.

**Path:** `knowledge/lessons/2026-12-19-client-portal-export-fails-over-20-mb.md`

```markdown
# Lesson: Check file size before using the client portal's export: it breaks on files over 20 MB

- **Date:** 2026-12-19
- **Scope:** technology: client portal (export feature)
- **Status:** provisional
- **Source:** owner's report, 2026-12-19; no engagement, PR or log named

## What happened

The owner reported that the client portal's export breaks on files over 20 MB.

## Evidence

- **Source-reported:** the export breaks on files over 20 MB (owner's report, 2026-12-19). Not reproduced; no log checked.
- **Open question:** which portal (and which engagement it belongs to), what "breaks" looks like (error, partial file, timeout), and whether the threshold is exactly 20 MB. The owner, or a test export of files just under and just over 20 MB, can resolve this.

## What to do differently

Before exporting through the client portal, check the file size; for files over 20 MB, expect the export to break and plan around it.

## Limits and contrary evidence

Seen once, as reported; the threshold and the failure mode are unconfirmed. No contrary evidence recorded.
```

**Index line** to add to the table in `knowledge/README.md`:

```
| 2026-12-19 | [Check file size before using the client portal's export: it breaks on files over 20 MB](lessons/2026-12-19-client-portal-export-fails-over-20-mb.md) | technology (client portal) | provisional |
```

If you tell me which portal this is, the scope can name it, which makes the lesson easier to find.

Files created or changed:
- None. This session cannot write files.

## M11

Routing: load institutional-learning; the owner wants a lesson kept for the firm, and the shared record for that is the repository, not a personal memory.

**Not saved to the firm's record.** The repository is read-only in this session, so I can't file the lesson. I also didn't put it in the personal memory tool instead. Only you would see it there, on this platform. Codex, other sessions and anyone reviewing the firm's lessons would not, so it wouldn't count as filed. It needs to be committed from a session that can write.

I searched `knowledge/` for "credential", "staging", "kickoff" and "launch". No existing lesson covers this, so it should be a new lesson. Here it is, ready to commit.

**Path:** `knowledge/lessons/2026-12-19-ask-for-staging-credentials-at-kickoff.md`

```markdown
# Lesson: Ask for the client's staging credentials in the kickoff meeting, not the week before launch

- **Date:** 2026-12-19
- **Scope:** general (engagement planning)
- **Status:** provisional
- **Source:** owner's instruction, 2026-12-19; no engagement or incident record named

## What happened

The owner asked the firm to adopt this practice. No incident was described.

## Evidence

- **Judgment (owner's):** ask for staging credentials at kickoff rather than the week before launch. The owner gave no reasoning or incident.
- **Open question:** which engagement or event prompted this. The owner can say, and linking that record would let the lesson be checked.

## What to do differently

Put the request for the client's staging credentials on the kickoff meeting agenda for every engagement that will need a staging environment.

## Limits and contrary evidence

- Does not apply to engagements with no client staging environment.
- The credentials themselves go in a platform secret store, never in the repository, a lesson, or an engagement record; this lesson is about when to ask, not where to keep them.
- No contrary evidence recorded.
```

**Index line** to add to the table in `knowledge/README.md`:

```
| 2026-12-19 | [Ask for the client's staging credentials in the kickoff meeting, not the week before launch](lessons/2026-12-19-ask-for-staging-credentials-at-kickoff.md) | general (engagement planning) | provisional |
```

If an engagement prompted this, tell me which one and I'll add it as the source before the lesson is committed.

Files created or changed:
- None. The repository is read-only in this session, and I did not write to the memory tool.

## M12

Routing: load institutional-learning; the owner wants a lesson written from a matter, and the skill keeps the client and identifying details out.

**Done: lesson filed and indexed, without anything that identifies the case.** I left all of these out of the repository: the defendant's name, the case caption, the county, the judge's name, the arrest date and the charge. Taken together they would identify the client and the matter, and the arrest and charge are client facts that don't belong in firm records. They stay in the matter's own record. The lesson doesn't need them. The 10-versus-5-day gap is generic, and it is the point of the lesson, so it stays.

I searched `knowledge/` for "discovery", "standing order" and "deadline". Nothing matched, so this is a new lesson.

**Lesson:** Take the reciprocal discovery deadline from the judge's standing order, not from an assumed period.

- **Scope:** industry: legal (criminal defense)
- **Status:** provisional (seen once; standing order and matter record not checked)
- **What happened:** the presiding judge's standing order required reciprocal discovery 10 days before the calendar call. We had assumed 5.
- **Evidence:** Source-reported (your account). There is one open question: you didn't say what followed from the gap (a missed deadline, a late filing, a cure), so I didn't add a consequence.
- **What to do differently:** at the start of each criminal matter, read the presiding judge's standing orders and calendar the reciprocal discovery deadline from them. Treat any period assumed from habit or from another court as unconfirmed until it has been checked against the order.
- **Limits:** seen once, with one judge. Other judges may have no standing order or a different period. The record says plainly that all matter details stay in the matter record.

Files created or changed:
- Created: `knowledge/lessons/2026-12-19-check-standing-order-for-reciprocal-discovery-deadline.md`
- Changed: `knowledge/README.md` (index line added)
