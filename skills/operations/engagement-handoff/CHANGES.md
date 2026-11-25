# Version history — engagement-handoff

Firm original. This file records changes between versions and why. It is a firm record and is not part of the evaluation fingerprint.

## 0.3.0 (2026-11-19)

- **SKILL.md, Write mode step 1:** "never to `main`" extended to any default or protected branch, with "create a working branch first" when on one (eval case E1).
- **SKILL.md, Write mode step 2, Applicable authorization:** described in portable terms (merging, releasing, installing, spending, external contact, access changes); the WeaverSkills Tier 2 wording is kept only as the in-repository example. Partial progress on BACKLOG B-040 for this skill.
- **SKILL.md, Resume mode step 1:** when no open handoff exists, say so and reconstruct from the git log, task list, and open pull requests, labeled as reconstruction (eval case E3 expected this; the instructions did not say it).
- **SKILL.md, Resume mode step 2:** fetch before comparing; check that the handoff SHA is an ancestor of the remote branch head before reading any log range; if it is not, report a rewritten or wrong branch, treat the handoff's done items as unconfirmed, and re-establish state; only then list later commits with `<sha>..origin/<branch>`. In a shallow clone, unshallow first (fetching only the handoff commit leaves the walk from the branch head cut off), then fetch the commit if it is still missing, so a stale or shallow clone is not mistaken for a rewrite (Codex and Bugbot reviews of PR #28). (The first draft read the log range before the ancestry check; corrected after Cursor Bugbot's review of PR #28.)
- **references/handoff-template.md:** authorization guidance made portable; the note now says sections and fields match the repository copy. A unit test (`scripts/test_handoff_template.py`) now fails if the two templates' sections or fields drift apart.
- **evals/cases.md:** new critical case E4 (force-pushed branch and a stale local clone).
- **Why:** the 2026-11-19 daily review (`reviews/daily/2026-11-19.md` in the WeaverSkills repository). Cloud and scheduled sessions often start from a clone that lags the remote, and `git log <sha>..HEAD` on a stale or rewritten branch can show nothing even when work happened, which reads as "nothing changed". The comparison candidate inspected that day (davila7/claude-code-templates `session-handoff`) detects staleness by time (`git log --since`) on the local clone only, which has the same blind spot.
- **Verification of this change:** structural checks only (`scripts/validate.py`, unit tests including the new template test). No model calls were made; no eval case has been run on 0.3.0. Behavioral effect not established.

## 0.2.0 (2026-10-31)

Reconciled with the research inputs' custom skill of the same name (see `sources/inputs/2026-10-31-research/README.md`). No earlier record of individual changes.
