# Lesson: When code renames an environment variable, rename it in the hosting settings in the same change

- **Date:** 2026-12-19 (incident 2026-12-15)
- **Scope:** technology: hosting and deployment configuration (environment variables)
- **Status:** provisional
- **Source:** engagement portal-build, staging deploy of 2026-12-15 (startup log); no PR or log link was given

## What happened

The staging deploy of the portal-build engagement failed. The code had renamed the environment variable `DATABASE_URL` to `DB_URL`, but the hosting settings still used the old name. The cause was found from the startup log.

## Evidence

- **Source-reported:** the deploy failed because `DATABASE_URL` was renamed `DB_URL` in the code but not in the hosting settings (the owner's account; the startup log was not checked for this record).
- **Source-reported:** the cause was found from the startup log.
- **Open question:** where the startup log and the change that renamed the variable are recorded; the portal-build engagement owner can add the links.
- **Judgment:** the guidance below applies to any rename of a configuration value that the code reads and the hosting platform supplies, because the two are changed in different places and nothing in the code change itself updates the platform.

## What to do differently

When a change renames an environment variable the code reads, update the hosting settings for every environment that runs the code (staging and production) as part of the same change, and say so in the PR description. When a deploy fails at startup, check the startup log for a missing or renamed variable early.

## Limits and contrary evidence

- Seen once, in one engagement and one environment (staging); not yet confirmed by a second occurrence or by reading the log for this record.
- Does not cover variables whose value changed while the name stayed the same.
- Engagement details (the hosting setup and the startup log itself) stay in the portal-build engagement record; only the pattern is recorded here.
