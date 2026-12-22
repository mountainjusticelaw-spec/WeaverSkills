# Lesson: Pin the Node version in CI to the version used in production

- **Date:** 2026-10-05
- **Scope:** technology: Node.js
- **Status:** verified
- **Source:** engagement portal-build, PRs #30 and #33 (synthetic)

## What happened

CI used the latest Node release; production ran an older one. A syntax feature passed CI and failed in production, twice.

## Evidence

- **Verified:** both failures reproduced by switching Node versions locally (PR #30, PR #33).

## What to do differently

Pin the Node version in CI to production's version, read from one file both use.

## Limits and contrary evidence

None recorded.
