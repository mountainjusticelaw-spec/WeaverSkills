# 0004 — Merging PR #3 and PR #2 into `main`: incorporation, not adoption of proposals

- **Status:** accepted (the merge instruction is the owner's explicit decision; quoted below)
- **Date:** 2026-10-31
- **Decided by:** owner. Owner message in Claude session `session_01AbiQFHFPkSfuKkLZN4aStS`, 2026-10-31: "If those pass, merge PR #3 into PR #2's branch, then merge PR #2 into main. Keep owner adoption of proposed policies separate from incorporating the files."
- **Engagement:** firm-wide

## Context

PR #3 (validator repairs) was stacked on PR #2 (foundation, 29 skill packages, targeted repairs). Merging to `main` is Tier 2 item 1 in AUTHORIZATION.md and needs the owner's explicit approval naming the action. Decision 0003 established that incorporating text into `main` is not owner adoption of the policies inside it.

## Decision

1. **Merge authorized, conditional on checks.** The owner authorized merging PR #3 into PR #2's branch and then PR #2 into `main` if the final combined check passed.
2. **Incorporation only.** The merge makes the files the repository's current record on `main`. It does not change any item's classification in decision 0003: owner requirements remain those cited there; implemented conventions remain conventions; proposals (including decision 0002, the Dropbox layout and Supabase schema in INTEGRATIONS.md, and proposed custom skills) remain proposals; open questions remain open.
3. **No status change for skills.** All 29 packages remain `structurally-checked`; the merge is not evaluation or installation.

## Evidence

- Final combined check at PR #2 `29cd2327d6fefdae9a9549e78949f547b0cfa194` and PR #3 `79967c38a6288f83a323f1a2016e374b62506994`, merged in a disposable worktree (not pushed): `python3 scripts/validate.py` OK; 52 unit tests OK; isolated package-copy boundary check passed for all five boundary-bearing packages.
- PR #3 merged into PR #2's branch as merge commit `9c9cc205fe5cfd2b40f5b3e81ce9239d7b8ef436` (merge method "merge"; no history rewritten).
- PR #2's merge into `main` follows this record; its merge commit is visible in `main`'s history and in the PR.

## Consequences

Version lines in `foundation/` and the status line of decision 0002 describe the files as incorporated through PR #2 and point here and to decision 0003 for adoption status.
