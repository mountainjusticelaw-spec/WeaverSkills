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

None recorded.
