# Adaptation record — testing-strategy

One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 §4(b) requires modified files to carry a notice of the change; this file plus a one-line comment after the frontmatter of each modified file satisfies that.

- **Upstream revision adapted from (full SHA):** `2574e29377c7173d0cecffef29a6ecbd7f8ccb5d` (https://github.com/anthropics/knowledge-work-plugins, path `engineering/skills/testing-strategy`). Upstream `HEAD` on 2026-11-27 is `5e504ae11498f2b8daa30d86b7dab97b2ecd8092`; `git diff 2574e29 5e504ae -- engineering/skills/testing-strategy` is empty.
- **Upstream license:** Apache License 2.0 (repository-root `LICENSE`, no copyright line; `engineering/.claude-plugin/plugin.json` names Anthropic)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Added `<!-- Modified by WeaverSkills on 2026-11-27; see CHANGES.md. -->` after the frontmatter. | Apache-2.0 §4(b) notice for a modified file. | 2026-11-27 | Claude (claude-opus-5-5), daily review |
| 2 | `SKILL.md` (description) | Removed the trigger phrase "write tests for"; added "for a system or release" and a routing sentence to `test-driven-development` (tests for a specific change) and `systematic-debugging` (one failing test). | The inspection of 2026-10-31 recorded that "write tests for" competes with `test-driven-development`, whose description claims "implementing any feature or bugfix". A user asking to write tests for a function wants tests, not a plan. New activation case A4 tests the split. | 2026-11-27 | Claude (claude-opus-5-5), daily review |
| 3 | `SKILL.md` (opening) | One paragraph: start from what is in scope; if the system is not described, ask rather than invent an architecture. | Eval E1 expects this and the upstream text gave no guidance; FOUNDATION.md forbids inventing facts. | 2026-11-27 | Claude (claude-opus-5-5), daily review |
| 4 | `SKILL.md` (What to Cover, Output) | Coverage targets are set per area by risk, not as one percentage; output says "risk-based coverage targets". | FOUNDATION.md "Avoid rigid test percentages"; eval T2 (critical) expects risk-based targets, and the upstream output line "coverage targets" alone invites a blanket number. | 2026-11-27 | Claude (claude-opus-5-5), daily review |
| 5 | `SKILL.md` (new "Production boundary") | The skill plans and runs nothing; load, soak and chaos tests go to non-production first; any against production or production data are marked as needing the owner's explicit approval. | AUTHORIZATION.md Tier 2 item 8; eval E2 (critical) expected this while the upstream text listed "chaos engineering, load tests" with no boundary. The skill stays risk class low: it plans, and a person decides. | 2026-11-27 | Claude (claude-opus-5-5), daily review |

## Upstream changes since adaptation

None (checked 2026-11-27).
