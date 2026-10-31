# Adaptation record — incident-response

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that.

- **Upstream revision adapted from (full SHA):** 2574e29377c7173d0cecffef29a6ecbd7f8ccb5d
- **Upstream license:** Apache-2.0 (repository-root LICENSE; `engineering/` has no license file of its own)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Moved top-level `argument-hint` under `metadata:` as a string value. | Frontmatter outside the Agent Skills spec. | 2026-10-31 | Claude (inspection sub-agent) |
| 2 | `SKILL.md` | Added the Apache-2.0 modification notice comment after the frontmatter. | Apache-2.0 §4(b) notice for modified files. | 2026-10-31 | Claude (inspection sub-agent) |
| 3 | `SKILL.md` | Replaced the link to `../../CONNECTORS.md` with plain text explaining `~~` placeholders and saying to skip connector steps when no tool is connected. | Broken path to a plugin-level file outside the package. | 2026-10-31 | Claude (inspection sub-agent) |
| 4 | `SKILL.md` | Added an "Authority Boundaries" section before "If Connectors Available": no production action without explicit approval; draft-then-approve for posting, paging, external incident creation and customer communication; keep confidential incident data out of repositories; severity table labelled as generic examples. | AUTHORIZATION.md Tier 2 #7 (external communication), #8 (production), #9 (confidential material); avoid presenting fixed response times as policy. | 2026-10-31 | Claude (inspection sub-agent) |
| 5 | `SKILL.md` (Authority Boundaries) | Production actions need explicit approval from whoever is responsible for the system (was "the owner"); outward messages are framed as disclosure outside the organization needing approval that names the message and recipients; a connected tool or credential is not approval. | Owner repair brief (2026-10-31): portable disclosure boundary. | 2026-10-31 | Claude (lead), targeted repairs |

`LICENSE` is unchanged.

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
