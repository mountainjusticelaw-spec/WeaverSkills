# Lesson: When code renames an environment variable, update the hosting settings for every environment in the same change and confirm the new name is set before deploying

- **Date:** 2026-12-19
- **Scope:** general (deployment)
- **Status:** provisional (seen once)
- **Source:** engagement portal-build, staging deploy of 2026-12-15 (synthetic). No PR or incident record was linked when this lesson was filed; add the link when one exists.

## What happened

The staging deploy failed because the code had renamed the database connection variable `DATABASE_URL` to `DB_URL`, while the hosting settings still defined only `DATABASE_URL`. The cause was found from the application's startup log.

## Evidence

- **Source-reported:** the owner reports that the staging deploy on 2026-12-15 failed and that the startup log showed the cause. The log was not inspected in this session and is not copied here.
- **Source-reported:** the owner reports the code read `DB_URL` while the hosting settings still held `DATABASE_URL`.
- **Judgment:** a rename touches two places, and only one of them (the code) is in the repository and seen in code review. Nothing in a normal review shows the hosting settings, so the rename needs an explicit step for them.
- **Open question:** whether production's hosting settings already have `DB_URL`. If not, the same failure will recur on the production deploy. Whoever holds the hosting account for portal-build can check.
- **Open question:** whether the hosting platform used can read required variable names from a file in the repository, which would make this check automatic. The portal-build engineers or the platform's documentation can resolve it.

## What to do differently

When a change adds, renames, or removes an environment variable:

1. Name the variable change in the PR description.
2. Update the hosting settings for every environment the code is deployed to (staging and production), in the same piece of work, before or together with the deploy.
3. Before deploying, confirm the target environment defines every variable name the new code reads.

## Limits and contrary evidence

- Seen once, on one engagement and one hosting setup.
- Does not apply where environment variables are defined in files deployed from the same repository (for example, infrastructure-as-code); there the rename and the setting change land in the same diff.
- Related but separate: [Pin the Node version in CI to the version used in production](2026-10-05-pin-node-version-in-ci.md), another case of code and its runtime environment drifting apart. One experience each; not yet grounds for a general rule.
