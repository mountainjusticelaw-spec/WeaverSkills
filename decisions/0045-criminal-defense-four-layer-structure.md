# 0045 — Four-layer structure for the Georgia criminal-defense skills

- **Status:** accepted
- **Date:** 2026-12-10
- **Decided by:** owner, in the session of 2026-12-10. The owner corrected the direction: "This was not intended to create a new skill, but to improve the ones we have or used to create a new structure of how our skills are conformed and interconnected". Asked whether to build the proposed four-layer structure on a branch with a draft pull request, the owner answered: "yes, build it on a branch".
- **Engagement:** firm-wide

## Context

The owner's Claude account holds several overlapping Georgia criminal-defense skills: the hub `georgia-criminal-defense-elite`, `ga-criminal-defense-apex` and a set of narrow analyzers. The repository held the firm gates (`ga-research-standards`, `ga-criminal-deadline-sentinel`, `ga-statute-authority-ledger`, `ga-proposed-order-candor-gate`) but not the hub. The owner also supplied a LexisNexis Protégé workflow notebook for Titles 15, 16, 17 and 40, in four responses.

## Decision

Organize the criminal-defense skills in four layers, and bring the hub into this repository as the place they meet:

1. **Standards:** the firm gates and the hub's authority and deadline rules.
2. **Hub:** `georgia-criminal-defense-elite`, with Apex's attack matrix folded in as leads only.
3. **Stage workflows:** the corrected notebook under `references/workflows/`.
4. **Tools and gates:** named in `catalog.json` `dependencies.skills`; `scripts/validate.py` now fails when such a name has no catalog entry.

The owner's statement approves building this structure on a branch with a draft pull request. It does not approve merging, installing the hub in any consuming project, or archiving the account skills it supersedes; each is a separate Tier 2 action.

## Alternatives considered

- A new standalone notebook skill. Rejected by the owner's correction above.
- Keeping Apex as a separate skill. Rejected: it duplicates the hub's routing, and its authority map claims "VERIFIED" rows with no recorded check.

## Consequences

- The hub is `structurally-checked`, risk class high, with evaluation cases and no run. It needs an evaluated run with every critical case passing, or the owner's supervised-install approval, before installation.
- The notebook's legal content is source-reported. Its deadlines route through `ga-criminal-deadline-sentinel`; its citations route through the authority ledger.
- Follow-ups: B-179 to B-183.

## Evidence

- `skills/legal/georgia-criminal-defense-elite/CHANGES.md` (provenance, adaptations and file hashes).
- `skills/legal/georgia-criminal-defense-elite/references/workflows/README.md` (corrections table).
- `scripts/validate.py` item 10 and its tests in `scripts/test_validate.py`.
