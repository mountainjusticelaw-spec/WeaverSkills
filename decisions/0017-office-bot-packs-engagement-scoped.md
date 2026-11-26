# 0017 — Office bot instruction packs stay engagement-scoped

- **Status:** proposed
- **Date:** 2026-11-26
- **Decided by:** the agent, as an implemented convention within Tier 1 (build placement). Owner acceptance of the pack-scoping policy is still required before any install of Shared Bot Instructions, Docket packs, or Criminal Elite packs.
- **Engagement:** weaver-law-office

## Context

Uploaded office-bot / Docket v7.2 / Criminal Elite materials describe full instruction packs (shared layer, division bots, schedules). Dumping those packs into `skills/` as firm defaults would bypass EVALUATION.md and AUTHORIZATION.md Tier 2 install rules, and would collide with existing Georgia deadline calculators already on `main`.

## Decision

1. Keep Shared Bot Instructions, Docket division packs, and Criminal Elite instruction packs under `engagements/weaver-law-office/` (or linked research notes) until the owner explicitly approves a Tier 2 install naming the consuming project and exact package versions.
2. Promote only reusable **workflow patterns** into firm catalog skills after structural checks: (a) `georgia-obligation-register-draft` — Identified→Proposed register, kinds/tiers, Conflict/Coverage registers, draft-only calendar discipline, orchestrating existing `ga-deadlines` / `ga-criminal-deadline-sentinel` arithmetic; (b) `claim-verification-states` — claim states and verification dimensions A–E.
3. Do not ship a second Georgia day-count calculator. Arithmetic stays in the existing deadline skills.

## Alternatives considered

- Install the uploaded packs as catalog skills immediately. Rejected: no independent evaluation; packs assume connectors and write paths this repository does not authorize by default.
- Fold claim states into `research-evidence-assessment` only. Deferred: a dedicated skill is clearer for high-consequence gates; merging remains available later.
- Rebuild `georgia-obligation-deadline-draft` with its own counting script. Rejected: duplicates `ga-deadlines` / the criminal sentinel after those landed on `main`.

## Consequences

- Catalog gains two draft/structurally-checked skills; neither is installed.
- Bot packs remain engagement material; installing them needs a separate owner decision with an Install approval line.
- Status of this record stays `proposed` until the owner affirms the scoping rule (or supersedes it).

## Evidence

- `sources/research/2026-11-26-office-bot-concepts-rebuild/README.md`
- `engagements/weaver-law-office/README.md`
- Prior analysis session concepts (Docket v7.2 lifecycle; CL-001 calendar write refusal) — packs not committed
