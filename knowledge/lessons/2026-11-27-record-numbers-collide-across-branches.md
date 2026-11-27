# Lesson: A record number taken on a branch is only safe if something checks it again at merge time

- **Date:** 2026-11-27
- **Scope:** general (numbered records kept in a repository that several sessions write to)
- **Status:** provisional (seen once; the new check has not yet stopped a real collision)
- **Source:** pull requests 65, 66 and 67, and the check added to `scripts/validate.py` with this lesson

## What happened

Two branches each gave a new decision record the number 0021. Both pull requests were merged within fifteen minutes of each other, and `main` held two records numbered 0021 until a third pull request renumbered one of them. Nothing failed along the way: the validator and CI were green on both pull requests and on `main`.

## Evidence

- **Verified** (GitHub and `git log`, 2026-11-27): pull request 66 merged at 04:05 UTC and pull request 65 at 04:19 UTC; `main` at `6f3a9e9` holds both `decisions/0021-*.md` files; pull request 67, merged at 04:37 UTC, renumbered the second to 0022.
- **Verified** (`git log`): the record in pull request 65 was first committed at 03:38 UTC and the record in pull request 66 at 04:05 UTC, so the later record took a number that a remote branch already used.
- **Verified** (builder-run 2026-11-27): the validator with the new check, run against `main` at `6f3a9e9`, reports "2 records share number 0021" and exits 1. On the current repository it passes.
- **Judgment:** a look at the remote branches when a record is created (foundation/OPERATING.md section 4) depends on every session doing it. A check in the validator runs on every pull request without anyone remembering.
- **Assumption:** CI checks a pull request merged with its base, because the workflow runs on `pull_request` with the default checkout. If that is wrong, the check only fails once both records are on `main`.
- **Open question:** a pull request whose checks finished before the other one merged stays green, and nothing runs them again. Whether that gap matters in practice is not known; a required "branch is up to date" setting on `main` would close it, and that is the owner's to decide.

## What to do differently

- Keep taking the next free number as OPERATING.md section 4 says.
- Let the validator catch what that misses: it now fails when two decision records share a number, or when a record's first line is not a heading that starts with the number of its file.
- Before merging a pull request that adds a numbered record, if another one merged after its last check run, run its checks again or look at `decisions/` on `main`.

## Limits and contrary evidence

The check covers decision records only. BACKLOG item ids and engagement task ids are numbered the same way and are not checked. It reads the number from the first line of a record, so a record must start with its heading.

## Later evidence (2026-11-27)

Found while numbering BACKLOG item B-133:

- **Verified** (this clone's git configuration and `git ls-remote`): in the cloud session's clone, `git fetch origin` fetches only `main`; the fetch refspec is `+refs/heads/main:refs/remotes/origin/main`. `git branch -r` therefore shows every other branch as it was when it was last fetched, and it did not show two branches pushed from that same session. The look at the remote branches in OPERATING.md section 4, run as written, would not see a number taken on a branch that was pushed later.
- **What to do differently, added:** before taking a number, fetch every branch explicitly (`git fetch origin '+refs/heads/*:refs/remotes/fresh/*'`) or list them with `git ls-remote`, and read the records from that.
- This time the stale view missed nothing: of 55 branches on GitHub, the two it did not show were the session's own, and no branch uses B-133 or a decision number above 0022.
