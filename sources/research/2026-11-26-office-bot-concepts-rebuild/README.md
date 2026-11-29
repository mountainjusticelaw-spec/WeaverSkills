# Research: Office bot / Docket concepts rebuild (post-reset)

Date: 2026-11-26. Branch: `cursor/obligation-register-and-claim-states-88f7`. Labels per OPERATING.md §9.

## Context

A prior session (2026-11-05) analyzed uploaded bot-ecosystem / Docket v7.2 / Criminal Elite materials and began building `georgia-obligation-deadline-draft` plus `claim-verification-states`. The environment reset before that work merged. Since then, `main` gained substantial Georgia deadline and practice packages.

## Question

What from those concepts still improves WeaverSkills **without duplicating** skills now on `main`?

## Existing coverage on `main` (verified by reading SKILL.md)

| Package | Role | Gap relative to Docket v7.2 |
|---|---|---|
| `ga-deadlines` 0.2.0 | Civil day counting + named rules via `case-calendar.py` | Calculator; not an obligation register / conflict / coverage / Entered-gate workflow |
| `ga-criminal-deadline-sentinel` 0.1.0 | Criminal/DDS deadlines as PROPOSED | Strong PROPOSED discipline; still not multi-source de-dupe, kinds/tiers, calendar reconciliation |
| Practice-area `*-deadlines.md` modules | Domain clocks | Same: compute, not register |
| `ga-fact-check` | Filing citation / consistency passes | Not general claim-state + five verification dimensions |
| `ga-statute-authority-ledger` | Statute text ledger states | Authority rows, not arbitrary claim cards |
| `evidence-ingest-legal` | Quote/Bates gates | Evidence-specific, not firm-wide claim states |

**Judgment:** Do **not** rebuild a second Georgia day-count skill. Build (1) a draft-only **obligation register** skill that orchestrates existing deadline skills, and (2) a firm-wide **claim-verification-states** skill.

## Discovery (brief)

Prior 2026-11-05 discovery still holds: open calendar-writing skills (litigation-deadline-calendar, protomated court-deadline) are **reference only** — they conflict with draft-only / human-enters-Clio rules from Docket v7.2 and CL-001.

## Build decision

1. Engagement `weaver-law-office` for bot-pack / docket-ops concepts (distinct from `legal-builder-hub` and `weaver-it`).
2. Skill `georgia-obligation-register-draft` under `skills/legal/` — Identified→Proposed workflow, kinds/tiers, conflicts, coverage, protective dates; delegates arithmetic to `ga-deadlines` / `ga-criminal-deadline-sentinel`.
3. Skill `claim-verification-states` under `skills/research/` — claim states + dimensions A–E.
4. Decision 0018: office bot instruction packs stay engagement-scoped (renumbered twice on merge with `main`: first from 0014 when foundation took 0014–0016, then from 0017 when Research Standards PR #55 took owner-accepted decision 0017).

## Not verified this session

- Byte-for-byte official O.C.G.A. text (rely on existing deadline skills’ citations).
- Behavioral evaluation of the new skills (cases written only).
