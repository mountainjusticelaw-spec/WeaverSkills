# Adaptation record — observability-and-instrumentation

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Upstream is MIT, which does not require per-file modification notices; this file records the changes.

- **Upstream revision adapted from (full SHA):** 8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | `../../references/observability-checklist.md` changed to `references/observability-checklist.md`. | Broken relative path: the upstream repo-root checklist was retrieved into this package's `references/` folder. | 2026-10-31 | Claude Code inspection subagent |
| 2 | `SKILL.md` | "use the `debugging-and-error-recovery` skill" changed to `systematic-debugging`, noting the upstream skill is not included. | Referenced sibling not imported; `systematic-debugging` (present here) serves the same purpose. | 2026-10-31 | Claude Code inspection subagent |
| 3 | `SKILL.md` | "use the `performance-optimization` skill" annotated "(for web front-end audits see `performance` and `core-web-vitals`)". An earlier revision of this change said the skill was not included; superseded when `performance-optimization` was imported on the same day. | Point to the web-quality skills for front-end audits; `performance-optimization` is now imported at skills/engineering/performance-optimization. | 2026-10-31 | Claude Code inspection subagent; revised by lead |
| 4 | `SKILL.md` | "see the `shipping-and-launch` skill" annotated "(not included in this repository)". | Referenced sibling not imported; no equivalent here. | 2026-10-31 | Claude Code inspection subagent |
| 5 | `references/observability-checklist.md` | Same annotation on the `shipping-and-launch` reference. | Same as #4. | 2026-10-31 | Claude Code inspection subagent |

## Upstream changes since adaptation

None recorded.
