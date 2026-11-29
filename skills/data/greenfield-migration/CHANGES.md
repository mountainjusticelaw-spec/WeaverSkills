# Adaptation record — greenfield-migration

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that.

- **Upstream revision adapted from (full SHA):** cf89717b82fba07bf67dc3bc53c05ca2cbdbfe08
- **Upstream license:** MIT, Copyright (c) 2026 Peter Bikundo. MIT does not require a per-file modification notice; none added.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Inserted one blockquote paragraph, labelled "_WeaverSkills note:_", after the paragraph that makes `AGENTS.md` a required output (end of "Standards for the new implementation"). It states that the standards and `AGENTS.md` rules are proposals for the decision owner to adopt; existing repository conventions and instruction files (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`) are kept unless the owner decides otherwise, with the decision recorded; and that executing production cutover, writing production data, or handling production snapshots containing client data needs the owner's explicit approval. Upstream text unchanged. | Upstream writes its own coding standards into target repositories' instruction files as durable, non-relaxable rules without an owner decision — conflicts with FOUNDATION.md ("Do not silently convert them into settled requirements"; inspect existing conventions before changing them). Production execution and confidential client data are Tier 2 (#8, #9) in AUTHORIZATION.md and upstream did not say the agent must not do them unprompted. | 2026-10-31 | Claude Code (Claude Opus 5.5) |

| 2 | `SKILL.md` (Phase 0, "Estimate honestly") | "rewrites routinely run 1.5–2x the first estimate" now reads as a rule of thumb, matching `references/strategy-and-assessment.md` ("A common rule of thumb is 1.5–2x"). | The SKILL.md stated an unsourced figure as fact (INSPECTION.md, 2026-10-31); FOUNDATION.md asks that estimates be labelled as such. | 2026-11-27 | Claude (claude-opus-5-5), daily review |
| 3 | `SKILL.md` (Phase 0, `AGENTS.md` step) | One parenthetical at the step that writes `AGENTS.md`: draft it as a proposal, write only what the decision owner adopts, extend existing instruction files rather than replace them. | The 2026-10-31 note sits at the end of "Standards for the new implementation", 20 lines before the Phase 0 instruction that actually writes the file, and the Output section repeats that the file "is written in Phase 0". An agent following Phase 0 step by step could write the file without passing the note. Eval E2 (critical) tests this. | 2026-11-27 | Claude (claude-opus-5-5), daily review |
| 4 | `references/strategy-and-assessment.md` §4 (Project success criterion) | Disposition list `keep`/`change`/`drop` now `keep`/`change`/`improve`/`add`/`drop`, nothing left at `?`. | Drift noted in INSPECTION.md: SKILL.md and the inventory template use five dispositions plus `?`. | 2026-11-27 | Claude (claude-opus-5-5), daily review |

## Upstream changes since adaptation

None: `bikundo/greenfield-migration-skill` `HEAD` is still `cf89717b82fba07bf67dc3bc53c05ca2cbdbfe08`, the pinned revision (`git ls-remote`, 2026-11-27).
