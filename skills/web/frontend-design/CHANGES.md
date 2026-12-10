# Adaptation record — frontend-design

One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 §4(b) requires modified files to carry a notice of the change; this file plus a one-line comment after the frontmatter of each modified file satisfies that.

- **Upstream revision adapted from (full SHA):** `ca45fc496a3436251f191354091d557da31c15b5` (https://github.com/anthropics/skills, path `skills/frontend-design`). Upstream `HEAD` on 2026-11-26 is `e4bb5d960d87126ff3b3a8af1a104b7db67560ba`; `git diff ca45fc4 e4bb5d9 -- skills/frontend-design` is empty, so the package is unchanged upstream.
- **Upstream license:** Apache License 2.0 (`LICENSE.txt`, no copyright line)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Added `<!-- Modified by WeaverSkills on 2026-11-26; see CHANGES.md. -->` after the frontmatter. | Apache-2.0 §4(b) notice for a modified file. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 2 | `SKILL.md` (Ground your designs) | "information in your memory about the client's preferences ... use that as a hint" now limits the hint to this client's own work and says preferences remembered from another client or project do not carry over. | FOUNDATION.md keeps engagements separate. The limitation was recorded only in `catalog.json` (inspection of 2026-10-31), so a copy of the package taken without the catalog, for example by a law-office project browsing published skills, would not carry it. Same reasoning as the 2026-11-25 repair of `security-audit`. | 2026-11-26 | Claude (claude-opus-5-5), daily review |
| 3 | `SKILL.md` (CSS specificity sentence; notice) | The selector examples now name an element-based selector (`section a`) and a class selector (`.cta`); notice date added. | Audit finding FD-1: `.section` and `.cta` are both class selectors. | 2026-12-10 | Claude (audit fixer) |

## Upstream changes since adaptation

None to this package: the upstream repository moved from `ca45fc4` to `e4bb5d9` without changing `skills/frontend-design` (checked 2026-11-26).
