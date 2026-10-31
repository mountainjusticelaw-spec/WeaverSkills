# 0001 — Bootstrap structure, record authority, and staging

- **Status:** implemented on `main` (incorporated by merge commit `030657d`); owner adoption of individual items is classified in [decision 0003](0003-owner-decisions-versus-incorporation.md). _Corrected 2026-10-31; this line originally read "accepted (bootstrap merged to `main` in merge commit `030657d`)", but a merge is not by itself owner acceptance of every item._
- **Date:** 2026-10-31
- **Decided by:** proposed by the bootstrap author (Claude, commit `139e5b8`); incorporated through the owner's GitHub account (merge commit `030657d`); not individually confirmed by the owner. _Originally read "owner, on merge"; corrected 2026-10-31 per decision 0003._
- **Engagement:** firm-wide

## Context

The original WeaverSkills instructions proposed GitHub, Dropbox, and Supabase as storage, and required that authoritative records, consequential-action authorization, and skill status evidence be defined. They did not define them.

## Decision

1. **One foundation, two entry points.** `foundation/FOUNDATION.md` is the common foundation. `CLAUDE.md` (imports it) and `AGENTS.md` (directs Codex to read it) are the platform entry points.
2. **GitHub is authoritative.** Dropbox is a derived published mirror written only from tagged releases. Supabase is a derived index.
3. **Staged storage.** Stage 1 is GitHub only, with `catalog.json` as the catalog. Dropbox is added at the first release. Supabase is added only when a recorded trigger justifies it.
4. **Authorization tiers** are defined in `foundation/AUTHORIZATION.md`.
5. **Status evidence and the evaluation bar** are defined in `foundation/EVALUATION.md` and partly enforced by `scripts/validate.py` in CI.

## Alternatives considered

- **All three systems from day one.** Rejected for now: three records of the same catalog before any skill exists adds synchronization risk with no current benefit.
- **Supabase as the authoritative catalog.** Rejected: skill source must be version-controlled and reviewable in pull requests; a database copy cannot be the source of truth for files that live in Git.
- **Separate foundations per platform.** Rejected: guarantees drift between Claude and Codex behavior.

## Consequences

- Catalog search is limited to the JSON file and repository search until Stage 3.
- Every skill change is reviewable as a pull request.
- The exact Dropbox path under `00_WeaverLawOS` is still unverified and must be recorded in a later decision before Stage 2.

## Evidence

Repository state at bootstrap: a single `README.md` on `main` (commit `e4677fa`). No prior skills, workflows, or integrations had been imported.
