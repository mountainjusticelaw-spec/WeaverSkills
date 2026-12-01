# Adaptation record — systematic-debugging

- **Upstream revision adapted from (full SHA):** 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- **Upstream license:** MIT (no per-file modification notice required; recorded here)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | `superpowers:test-driven-development` → `test-driven-development` (Phase 4, step 1) | Plugin-namespaced reference; the skill is imported here under its plain name (`skills/engineering/test-driven-development`). | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 2 | `SKILL.md` | `superpowers:verification-before-completion` → `verification-before-completion` (Phase 4, step 3) | Plugin-namespaced reference; imported here under its plain name (`skills/engineering/verification-before-completion`). | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 3 | `root-cause-tracing.md` | Invocation changed from `bash ./find-polluter.sh …` to `bash <this-skill-directory>/find-polluter.sh …`, and "run from the project root" added | Broken relative path: the script searches `.` for test files, so it must run from the project root, where `./find-polluter.sh` does not exist. | 2026-10-31 | Claude Code (Claude Opus 5.5) |

No other file changed. `CREATION-LOG.md`, `test-academic.md`, and `test-pressure-1..3.md` are retained unmodified (see INSPECTION.md).

## Upstream changes since adaptation

- **2026-12-01 (daily review):** upstream release v7.0.2 (`22f0b463e7a5e579904dd6211a520321035526f7`, 2026-11-03) deletes `CREATION-LOG.md`, `test-academic.md`, and `test-pressure-1..3.md` from `skills/systematic-debugging`; `SKILL.md` and the other technique files are unchanged (Verified: `git diff 2ce8aa15 22f0b46 -- skills/systematic-debugging` in a fresh clone). Not re-pinned: `evals/cases.md` T2 and E2 use the pressure scenarios, and any package change makes the 2026-11-04 evaluation stale. Re-pin, move the scenarios into the cases, and re-evaluate together (BACKLOG B-152).
- **Defect found in the retained upstream script (2026-12-01):** `find-polluter.sh` skips every test when the checked path exists before the run and then prints "No polluter found - all tests clean!" with exit status 0 (Verified: scratch project with two test files, a stub `npm`, and a pre-existing `.pollution` file). Recorded as a catalog limitation; the fix is in B-152.
