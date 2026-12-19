# Lesson: Before changing a script's output, search every skill's text for instructions that rely on it

- **Date:** 2026-12-19
- **Scope:** general (skill maintenance)
- **Status:** provisional (seen once)
- **Source:** daily skill review of 2026-12-18 ([record](../../reviews/daily/2026-12-18.md), `ga-deadlines` section and independent review finding 3)

## What happened

`ga-deadlines` 0.3.3 changed the wording of its status line and added `--as-of`. The search for anything that depended on the old wording covered `scripts/` and the changed package, and found nothing. The independent reviewer then found that another skill, `georgia-obligation-register-draft`, told its user to ignore that status line when the cutoff is another day. That instruction was repaired in the same pull request (0.1.3).

## Evidence

- **Source-reported:** the 2026-12-18 review record (finding 3 and the `ga-deadlines` section) states the first search scope and the reviewer's finding.
- **Verified** (read 2026-12-19): `georgia-obligation-register-draft` 0.1.3 `SKILL.md` says to pass `--as-of`.
- **Judgment:** a skill's prose can depend on another skill's script as much as code does, and tests do not cover prose, so only a text search of every skill finds it.

## What to do differently

When a change alters a script's output, flags or file names, search all of `skills/` (and `plugins/` where the firm keeps agents) for the script's name and the old wording before calling the change complete, and list each dependent found in the review record.

## Limits and contrary evidence

Seen once. A search by script name misses a skill that describes the output without naming the script; search for distinctive output words too.
