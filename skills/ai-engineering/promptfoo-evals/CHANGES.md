# Adaptation record — promptfoo-evals

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that. (This package is MIT; no per-file notice is required.)

- **Upstream revision adapted from (full SHA):** 5582f347bbc5359b201ce2d48c9c7fbebd8dcbd9
- **Upstream license:** MIT (Copyright (c) Promptfoo 2025)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (description) | Appended "(those upstream skills are not included in this repository)". | Reference to skills not in this repository. | 2026-10-31 | Claude (inspection sub-agent) |
| 2 | `SKILL.md` (step 1) | Added three lines: the sibling Promptfoo skills are not included; without them use a known native provider or report the connection unresolved; do not start adversarial scanning from this skill. | Reference to skills not in this repository; state standalone behaviour. | 2026-10-31 | Claude (inspection sub-agent) |
| 3 | `SKILL.md` (step 4) | `npx promptfoo@latest` changed to a pinned version `npx promptfoo@<x.y.z>`. | Avoid run-time fetching and execution of an unpinned package version. | 2026-10-31 | Claude (inspection sub-agent) |
| 4 | `references/eval-patterns.md` | After the `promptfoo-provider-setup` pointer, added that the skill is not included and to report the connection unresolved rather than guess mappings. | Reference to a skill not in this repository. | 2026-10-31 | Claude (inspection sub-agent) |
| 5 | `SKILL.md` | Added a "Spending and data boundary" section before section 4: run hosted-model or model-graded evals only under an approved budget or specific spending authorization and only with data authorized for each provider; `--no-share` is not a data boundary and sharing needs its own authorization; otherwise stay local (validate config, calibrate with `echo` or a local provider, telemetry and update checks disabled); an available key is not authorization. Section 4 now points the `eval` command at that boundary. | Owner repair brief (2026-10-31): portable spending and disclosure boundary that travels with the package and does not depend on WeaverSkills root instructions. Telemetry and update-check facts from Promptfoo's docs at the pinned revision (`site/docs/configuration/telemetry.md`); sharing contents from `site/docs/usage/sharing.md`. | 2026-10-31 | Claude (lead), targeted repairs |
| 6 | `references/eval-patterns.md` | Added a spending/disclosure note at the top and at each executable example that calls hosted providers or graders (known providers, model-graded rubric, focused reruns, CI gate); noted that the echo calibration runs without paid calls and how to keep it fully local. | Same brief: the reference's executable examples must carry the boundary, not only SKILL.md. | 2026-10-31 | Claude (lead), targeted repairs |

`agents/openai.yaml` and `LICENSE` are unchanged.

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
