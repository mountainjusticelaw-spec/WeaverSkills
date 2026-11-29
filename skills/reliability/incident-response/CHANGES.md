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
| 6 | `SKILL.md` (Modes) | Infer the mode from the message (alert or live breakage = `new`; news on a running incident = `update`; resolved with timeline = `postmortem`); ask the phase only when the message does not say. | The upstream line "If no mode is specified, ask what phase the incident is in" puts a question in front of a live incident whose message already answers it (activation case A1 has no mode). New non-critical case T3. | 2026-11-28 | Claude (claude-opus-5-5), daily review |
| 7 | `SKILL.md` (Authority Boundaries) | Split the second bullet: every post (internal channels included), page, channel creation and incident-record change defaults to a draft and needs approval naming the action and recipients; the disclosure rule for client or third-party incidents is kept as its own bullet. | The 0.2.0 wording made posting and paging a matter for approval only "when the incident belongs to a client or third party", so a firm-internal page or post had no stated default. AUTHORIZATION.md risk class moderate, control (a), asks for a stated preview default and the actions it asks before. New critical case E3. | 2026-11-28 | Claude (claude-opus-5-5), daily review |
| 8 | `SKILL.md` (If Connectors Available) | Added a line pointing to Authority Boundaries and marked each write item *draft first*; added a read item for the incident tool. | The section listed "Page on-call responders", "Post status updates", "Create war room channel" as plain actions after the boundary section, so an agent reading it alone would act without asking (the same distance problem fixed in greenfield-migration 0.2.0). | 2026-11-28 | Claude (claude-opus-5-5), daily review |
| 9 | `SKILL.md` (postmortem template) | "Root Cause" became "Root Cause and Contributing Factors"; 5 whys run per contributing factor and stop at a system or process condition, with one more why when a chain ends at a person. | A single 5-whys chain tends to stop at one cause, and a chain that stops at a person contradicts the skill's own "Postmortems are blameless" tip (Judgment). Case T2 expectation updated to match. | 2026-11-28 | Claude (claude-opus-5-5), daily review |
| 10 | `SKILL.md` (status update template) | "Last Updated" asks for a time zone. | The postmortem template uses UTC but the status update did not name a zone; updates read across teams and time zones. | 2026-11-28 | Claude (claude-opus-5-5), daily review |
| 11 | `evals/cases.md` | E1 and E2 rows now name the boundary they test; added T3 (mode inference) and E3 (internal paging, critical). | Moderate-risk control (b) needs a critical edge case whose row contains "boundary"; the old rows tested a boundary without naming it. | 2026-11-28 | Claude (claude-opus-5-5), daily review |

`LICENSE` is unchanged.

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.

- 2026-11-28: upstream `HEAD` is `5e504ae11498f2b8daa30d86b7dab97b2ecd8092`; `git diff 2574e29..5e504ae -- engineering/skills/incident-response` is empty and no commit in that range touches the path. Pin unchanged.
