# 0013 — Add Weaver IT v0.1.0 as a skill

- **Status:** accepted
- **Date:** 2026-11-26
- **Decided by:** owner, in the Claude session of 2026-11-26: "Add to WeaverSkills as new skill", with three uploads attached (the v0.1.0 package and two review bundles). The placement choices below are the agent's, within Tier 1.
- **Engagement:** weaver-it

## Context

The owner supplied Weaver IT v0.1.0, a general-purpose technical-lead skill built for the owner by an AI builder on 2026-11-25, together with a roadmap review and a sequence adjudication of the same date. The adjudication's disposition is synthetic development only, with 22 open findings against v0.1.0 and an accepted remediation order.

## Decision

1. Add the skill as `skills/engineering/weaver-it`, catalog status `structurally-checked`, `source.type` original (the owner commissioned and supplied it, as with decision 0011's strategist). The skill files are kept byte-identical to the release; the three test files change only their import path.
2. Keep the rest of the release (README, ARCHITECTURE, AGENTS.md, 17 role briefs, intake audit, research register) and both review bundles under `engagements/weaver-it/`, verbatim, except three folders of the adjudication bundle that duplicate files already in the repository (compared byte for byte before omission).
3. Add `evals/cases.md` (18 cases) so an independent run can follow. No run is recorded.
4. Record the adjudication's remediation steps as engagement tasks, not firm backlog items.

## Alternatives considered

- Fold the 17 role briefs into the skill folder. Rejected: the release ships them outside the skill, and they are host-neutral briefs, not native agent configurations.
- Adopt the remediation candidate kernel. Rejected: the adjudication reports it fails 14 of the 22 original tests and changes routing semantics without saying so.
- A new `technical-lead` category. Rejected for now: `engineering` already holds the related firm skills; categories may evolve.

## Consequences

- Weaver IT is available in the catalog for selection. It is not installed anywhere; installing it in a consuming project is Tier 2 and needs its own approval.
- Its evidence labels and permission tiers differ from the firm's; it overlaps several firm engineering skills. Both are open questions for the owner in the engagement record.
- The reference kernel stays a demonstration with open findings; nothing here changes the adjudication's disposition.

- 2026-11-26, later the same session: on the owner's "yes" to importing the auditor methodology the skill cites, branch `claude/gallant-cerf-8ugirn` (independent-technical-auditor v1.8, decision 0012) was merged into this branch, and the catalog lists it as an optional skill dependency of `weaver-it`.

## Evidence

- engagements/weaver-it/README.md (provenance hashes, local changes, omissions, tasks)
- engagements/weaver-it/reviews/README.md
- Builder-run: `python3 -B -m unittest discover -s tests` in `skills/engineering/weaver-it` ran 22 tests, all passing, on Python 3.13.18 (2026-11-26)
