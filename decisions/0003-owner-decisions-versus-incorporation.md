# 0003 — Owner decisions versus repository incorporation

- **Status:** proposed (records facts and a classification; the owner may correct any row)
- **Date:** 2026-10-31
- **Decided by:** not an owner decision. Written by Claude under the owner's repair brief of 2026-10-31, which asked that records stop treating a merge as automatic owner adoption of every embedded policy.
- **Engagement:** firm-wide

## Context

Earlier records said decision 0001 was "accepted" and "decided by owner, on merge", and that foundation files become "effective on merge". A merge incorporates files into `main`, which makes them the repository's current record (FOUNDATION "Authoritative records"). It does not show that the owner read and adopted each policy inside them, and most of that text was written by agents.

Facts (verified from git history and the GitHub API on 2026-10-31):

- `e4677fa` Initial commit: authored by the owner's GitHub account.
- `139e5b8` Bootstrap foundation, skeleton, validator: authored by Claude.
- `030657d` "Merge pull request #1": authored by the owner's GitHub account, committed through GitHub. The GitHub API reports PR #1 as closed and not merged; the merge commit is nonetheless on `main`.
- PR #2 and PR #3 are open drafts; nothing in them is on `main`.
- Every commit and PR in this repository is made through the owner's GitHub account, including agents' work, so account identity alone does not show which person acted.

## Decision

1. **Incorporation is not adoption.** Text on `main` is the repository's current record. It is an owner decision only where the owner said so explicitly, and records cite that statement.
2. **Four categories**, used in decision records and status lines from now on:
   - **Owner requirement or decision**: the owner stated it explicitly; cite the source.
   - **Implemented convention**: agent-written practice in use (files, validators, templates). It binds work in this repository until changed, but it is not an owner decision.
   - **Unadopted proposal**: written down, not in force as a requirement.
   - **Open question**: needs the owner.
3. **"Accepted"** in a decision record requires a cited owner statement (message, PR review, or comment naming the decision). A merge alone does not set it.

## Classification as of 2026-10-31

Owner sources cited below are the owner's messages in Claude session `session_01AbiQFHFPkSfuKkLZN4aStS` on 2026-10-31: **B1** "Begin establishing WeaverSkills using this project's standing instructions", **B2** "WeaverSkills — implement researched skills" with its path correction, **B3** "Claude — targeted WeaverSkills repairs".

### Owner requirements and decisions

| Item | Source |
|---|---|
| WeaverSkills is a general-purpose, engagement-independent consulting, engineering, and skill-development firm | B1, B2 |
| One shared foundation referenced by `AGENTS.md` (Codex) and `CLAUDE.md` (Claude) | B1 |
| Distinguish candidates from retrieved packages; record sources, licenses, adaptations, evaluations | B1, B2 |
| Keep packaged, structurally checked, evaluated, and installed distinct; do not call drafts evaluated or installed | B1, B2 |
| Package layout `skills/<category>/<skill-name>/SKILL.md` | B2 (correction) |
| Dropbox published skills belong in the existing AI skills folder in the owner's projects area under `00_WeaverLawOS`, organized by category; verify before writing; no competing location | B1, B2 |
| Supabase is intended for a searchable catalog and operational records; document requirements, do not configure speculatively | B1, B2 |
| Dedicated branch, draft PR, no merge or deploy by agents; neither PR #2 nor PR #3 is authorized to merge | B1, B3 |
| No inferred authorization for spending, production deployment, access changes, external communications, or global installation; no paid model calls, installation into consuming projects, Dropbox publication, Supabase configuration, or settings changes in the repair work | B2, B3 |
| Skills carry spending and disclosure boundaries that hold without WeaverSkills root instructions | B3 |
| Promotion to `evaluated` needs machine-checkable evidence tied to current content | B3 |
| Avoid unnecessary approval gates, rigid testing rituals, and mandatory multi-agent execution | B1 |

### Implemented conventions (agent-written; in use; not owner decisions)

| Item | Where |
|---|---|
| Authorization tiers as written (the full Tier 1 / Tier 2 list) | `foundation/AUTHORIZATION.md` (bootstrap). Several Tier 2 items match B2/B3 explicitly. Superseded: the owner adopted AUTHORIZATION.md 2.0.0 as written on 2026-11-27 ([decision 0015](0015-baseline-and-risk-classes.md), "Adoption") |
| Status ladder and evaluation bar details | `foundation/EVALUATION.md` (bootstrap; evidence rules extended per B3) |
| GitHub authoritative, Dropbox and Supabase derived, Stage 1-3 staging | `foundation/FOUNDATION.md`, decision 0001 (bootstrap proposal) |
| Operating method, task files, handoffs, evidence labels | `foundation/OPERATING.md` (PR #2) |
| Catalog fields, `UPSTREAM.json`, `CHANGES.md`/`INSPECTION.md` records, validator rules, categories | `catalog.json`, `scripts/`, `skills/` (PR #2, PR #3) |
| License policy table | `sources/README.md` (PR #2) |
| Renaming upstream `code-review` to `two-axis-code-review` | Package `CHANGES.md` (agent judgment, PR #2) |

### Unadopted proposals

Decision 0002 items; the Dropbox mirror layout and Supabase schema and adoption trigger in `foundation/INTEGRATIONS.md`; proposed custom skills B-020 to B-029; firm-written skills at `structurally-checked` rather than `drafted`.

### Open questions

Whether the owner's "standing instructions" (B1) are exactly the text of `foundation/FOUNDATION.md` 1.0.0, and which parts of `AUTHORIZATION.md` and `EVALUATION.md` the owner adopts; the Dropbox folder (B-002); license handling (B-030, B-034); persona lines (B-035).

## Alternatives considered

- **Treat merge as adoption** (previous wording): rejected; it converts agent-written proposals into owner decisions without the owner saying so, which FOUNDATION forbids.
- **Rewrite decision 0001**: rejected; its status lines are corrected with the original wording preserved, and this record carries the classification.

## Consequences

- Status lines in decisions 0001 and 0002 and the version lines in `foundation/` now say "incorporated" or "proposed" and point here.
- New decision records cite the owner's statement before using "accepted".

## Evidence

`git log` for `e4677fa`, `139e5b8`, `030657d`; GitHub API PR listing (PR #1 closed, unmerged; PR #2 and #3 open drafts) on 2026-10-31.
