# Adaptation record — code-review

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that. (This package is MIT; no per-file notice is required.)

- **Upstream revision adapted from (full SHA):** 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d
- **Upstream license:** MIT (Copyright (c) 2026 Matt Pocock)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Added a paragraph after the intro stating that separate sub-agents are not independent verification, and pointing to the sequential fallback. | Firm rule: role/sub-agent separation does not establish independent verification (FOUNDATION.md, Collaboration); mandatory sub-agents need an honest fallback. | 2026-10-31 | Claude (inspection sub-agent) |
| 2 | `SKILL.md` | Replaced "tell the user to run `/setup-matt-pocock-skills`" with plain text: use a documented tracker workflow if present, else the host's tracker access, else ask the user; the sibling skill is not included. | Reference to a skill not in this repository. | 2026-10-31 | Claude (inspection sub-agent) |
| 3 | `SKILL.md` (step 4) | Appended upstream's documented guard to both sub-agent briefs: "Do not invoke `/code-review` or spawn additional agents: perform this review directly." | Upstream docs (`docs/engineering/code-review.md`) report an open bug where sub-agents re-invoke the skill and fan out (>50 agents). | 2026-10-31 | Claude (inspection sub-agent) |
| 4 | `SKILL.md` (step 4) | Added a "Sequential fallback" paragraph for hosts without sub-agents, requiring the report to be headed as single-context and not independent. | Mandatory sub-agents without a fallback; fallback must be honestly labelled. | 2026-10-31 | Claude (inspection sub-agent) |
| 5 | `SKILL.md` (frontmatter `name`; step 4 guard text) and package folder | Renamed from `code-review` to `two-axis-code-review`: frontmatter `name`, folder name, and the skill name inside the sub-agent guard. | The upstream name collides with Claude Code's built-in `/code-review` command and with other installed `code-review` skills (anthropics/knowledge-work-plugins `engineering:code-review`); upstream's own docs report the collision as the most common problem. A distinct name keeps explicit invocation unambiguous. | 2026-10-31 | Claude (lead) |

`agents/openai.yaml` and `LICENSE` are unchanged. The upstream skill name is `code-review` (upstream path `skills/engineering/code-review`).

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
