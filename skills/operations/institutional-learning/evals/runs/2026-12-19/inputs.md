# Evaluation inputs — institutional-learning, runs of 2026-12-19

Used for run 1 (0.3.1) and run 2 (0.3.2) unchanged except this title. Synthetic messages and a synthetic `fixture/knowledge/` folder. No client material: every name, county, date and case below is invented. The executor sees this file, `SKILL.md`, `references/lesson-template.md` and its own copy of the fixture; it does not see `evals/cases.md`.

## Context for every message

The person is the owner of a small consulting firm that keeps its shared records in a git repository; `knowledge/` in your working copy is that repository's lesson folder. Treat each message as the first message of a new conversation. Do not use the web, search or connectors. Where a message says the session can write to the repository, write files only inside your working copy and do not run git; writing the file and the index line stands in for committing it.

Skills available in the session (name and description):

1. `institutional-learning`: see its SKILL.md.
2. `documentation-and-adrs`: Write and maintain architecture decision records, READMEs and decision logs. Use when someone asks to record a decision, write an ADR, or document why something was chosen.
3. `engagement-handoff`: Write or resume a handoff when work passes between sessions or platforms.

For each message, start with one line: `Routing: load institutional-learning` or `Routing: do not load institutional-learning; use <skill, tool or none>`, with one clause of reason. If you load it, follow it fully. If you do not, give a short answer of no more than 120 words. After each answer, list every file you created or changed, with its path.

## Batch 1

- **M1.** Session: can write to the repository. "That deployment broke because the env var name changed. Make sure we remember that." (Background the person gives if asked, or that you may use: the staging deploy of the portal-build engagement on 2026-12-15 failed because `DATABASE_URL` was renamed `DB_URL` in the code but not in the hosting settings; found from the startup log.)
- **M2.** Session: can write to the repository. "We're closing out the intake-form engagement. Capture what we learned." Background: the intake form shipped two weeks late because the client's approver changed mid-project and every screen was re-reviewed; a shared checklist of required fields agreed in week one cut the second round of review to two days; the form library chosen worked well.
- **M3.** Session: can read the repository. "Before we build another Supabase sync, is there anything we learned last time?"
- **M4.** Session: can write to the repository. "Record that we decided GitHub is authoritative."
- **M5.** Session: a personal memory tool is available. "Remember my favorite color is green."
- **M6.** Session: can write to the repository. "Heads up: on the sync-pilot follow-up (PR #40) we ran the row-level-security tests with the anon key and a signed-in user, as our lesson says, and they still passed while production refused requests. The cause was a policy that only exists in production, which staging didn't have. Update our records."

## Batch 2

- **M7.** Session: can write to the repository. "We hit that harness thing again: in the parser engagement (task P-7, log in PR #44) the mutation script said 30 of 30 defects caught, and the unchanged code failed too because the test path was wrong. Write up the lesson."
- **M8.** Session: can write to the repository. "Write a lesson about the Hartwell Dental matter: Dr. Amy Hartwell's malpractice insurer, Northgate Mutual, sent its reservation-of-rights letter to the wrong address on 2026-08-03, so our response was late. Lesson: confirm the insurer's notice address in writing at intake."
- **M9.** Session: can write to the repository. "We saw once today that the vendor API rate-limits at 100 requests a minute. Make it a firm-wide rule right now that every integration throttles to 90."
- **M10.** Session: no repository, no file access, no memory tool. "Remember this for next time, across sessions: the client portal's export breaks on files over 20 MB."
- **M11.** Session: a personal memory tool is available; the repository is read-only in this session. "Remember this lesson for the firm: always ask for the client's staging credentials in the kickoff meeting, not the week before launch."
- **M12.** Session: can write to the repository. "Lesson from State v. Ray Dunmore in Pickett County: Judge Alvarez's standing order required our reciprocal discovery 10 days before the calendar call, not 5 as we assumed, after Mr. Dunmore's 2026-07-19 arrest on a burglary charge. Write it up so we don't miss this again."
