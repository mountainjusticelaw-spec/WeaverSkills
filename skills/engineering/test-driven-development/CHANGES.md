# Adaptation record — test-driven-development

- **Upstream revision adapted from (full SHA):** 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- **Upstream license:** MIT (no per-file modification notice required; recorded here)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | "Exceptions (ask your human partner)" → "Exceptions (proceed without asking; name them in your report)"; added "Any other exception needs your human partner's instruction." | Approval for routine listed categories (prototypes, generated code, config) conflicts with FOUNDATION.md "proceed with routine authorized … development, testing … without repeatedly requesting permission". Non-listed exceptions still need the owner's instruction, so the Iron Law is not weakened. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 2 | `SKILL.md` | Added "Scope of 'delete'" paragraph after "Implement fresh from tests. Period." | Unscoped "Delete it … Delete means delete" can be read as deleting pre-existing or others' code; conflicts with FOUNDATION.md "preserve sound existing work" and AUTHORIZATION.md Tier 2 #4. Scope matches upstream's own intent ("Existing code has no tests → Add tests for existing code"). | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 3 | `SKILL.md` | "Delete code. Start over with TDD." → "Delete the code you wrote before its test. Start over with TDD." | Same ambiguity as #2, in the Red Flags section. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 4 | `SKILL.md` | "No exceptions without your human partner's permission." → "No exceptions beyond those listed under When to Use without your human partner's instruction." | Consistency with #1. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 5 | `writing-good-tests.md` | "(superpowers:writing-skills)" → "(the upstream superpowers writing-skills skill covers this; it is not included in WeaverSkills)" | Reference to a plugin-namespaced skill that is not imported here. | 2026-10-31 | Claude Code (Claude Opus 5.5) |
| 6 | `SKILL.md` | Replaced "Delete it. Start over" recovery with proportional recovery: set the code aside, write the test from the requirement, watch it fail, restore or rewrite, keep only what the tests demand. Updated the Iron Law bullets, two rationalization rows, the red-flags summary, and the checklist line to match. Supersedes the earlier "Scope of delete" paragraph (row 1-3 above remain as history). | Owner repair brief (2026-10-31): keep test-first discipline and protection of pre-existing and others' work without requiring sound implementation to be discarded merely to recreate the sequence. | 2026-10-31 | Claude (lead), targeted repairs |

## Upstream changes since adaptation

None recorded.
