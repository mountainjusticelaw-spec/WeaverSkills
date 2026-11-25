# 0011 — WeaverSkills is the home of the Georgia civil strategist skill; keep it beside ga-civil-litigation

- **Status:** accepted (repository and relationship to `ga-civil-litigation`). Version numbering is not decided.
- **Date:** 2026-11-25
- **Decided by:** owner, by selecting "WeaverSkills, keep both skills" on the decision card "Which repository should be the home of the Georgia civil strategist skill?" (card `cmsg_0139zAA47fFZDxVYank8UCGU2aE6tjDFCjgvaZUGrKP76S`, answered 2026-11-25 17:16 UTC in the legal-builder-hub project thread).
- **Engagement:** Georgia civil strategist skill (`skills/legal/elite-georgia-civil-litigation-strategist`)

This record answers parts (1) and (2) of backlog item B-096. It does not answer part (3).

## Context

The owner's standalone repository `elite-georgia-civil-litigation-strategist` holds the v2.8 skill (a 96 KB `SKILL.md`). PR #42 added a condensed package under `skills/legal/elite-georgia-civil-litigation-strategist/` (a 13 KB `SKILL.md` plus references, a 127-row authority register and 32 eval cases, none run). The firm also has `skills/legal/ga-civil-litigation`, a deadline-oriented Georgia civil skill, so the two overlap in subject matter.

[Decision 0008](0008-consolidate-skill-repositories.md) already made WeaverSkills the single repository for the owner's skills and copied the standalone repository, verbatim, to `imported/repos/elite-georgia-civil-litigation-strategist/`. It said edits now go to WeaverSkills and left archiving the source repositories to a separate Tier 2 approval (B-061).

The card offered three options: (A) WeaverSkills is canonical and both skills are kept, routed by task; (B) the standalone repository stays canonical and the WeaverSkills copy is dropped; (C) fold the strategist into `ga-civil-litigation`. The agent recommended A.

## Decision

1. WeaverSkills is the canonical home of the strategist skill. Future edits go to `skills/legal/elite-georgia-civil-litigation-strategist/`, which carries the validator, catalog entry and CI.
2. The strategist and `ga-civil-litigation` stay separate skills. The card's stated routing is: strategy and drafting go to the strategist, deadlines go to `ga-civil-litigation`.

## Not decided

- **Version numbering** (B-096 part 3: 0.1.0 here against v2.8 in the standalone repository). The catalog currently says 0.1.0. That is the agent's recommendation, not an owner decision.
- **Merging PR #42.** Only the owner merges (Tier 2). This record is not a merge approval, and the PR remains unmerged.
- **Archiving or deleting the standalone repository.** That stays B-061, a Tier 2 action needing its own named approval.
- **Any later consolidation of the two skills.** Option C was not chosen. Choosing A does not rule out revisiting it once the register's unresolved rows (B-097) are closed.

## Alternatives considered

- **Standalone repository stays canonical (B).** Not chosen. It would give up this repository's validator and catalog and contradict 0008.
- **Merge into `ga-civil-litigation` (C).** Not chosen. It means more rework, and the evals for both skills would need rewriting while the register still has unresolved rows.

## Consequences

- The standalone repository and `imported/repos/elite-georgia-civil-litigation-strategist/` become stale for this skill. The snapshot stays verbatim as provenance (agent's reading of 0008 and this record; the owner has not said otherwise).
- Backlog B-060 (promote the Georgia skills from `imported/repos/`) no longer needs to cover the civil skill. B-095 already did the work, and the criminal-defense skill is still open there.
- The two skills need a clear, tested routing statement. Today that routing exists only in the card text and in B-096. It is not yet in either skill's description or in an eval case, so overlapping triggers are still possible. Tracked in B-097.
- The skill is still `drafted`: the register has no VERIFIED row and the evals have not been run, so this decision gives the skill no new status.

## Evidence

- The owner's selection: card `cmsg_0139zAA47fFZDxVYank8UCGU2aE6tjDFCjgvaZUGrKP76S` and its recorded answer.
- Repository decision this builds on: [0008](0008-consolidate-skill-repositories.md).
- Package and findings: PR #42, `skills/legal/elite-georgia-civil-litigation-strategist/`, `references/register-guide.md`; backlog B-095, B-096, B-097.
- Numbering: 0009 is already used on two other branches (`claude/project-thread-83mc2e` and `engagement/law-office-agents`) and 0010 on `claude/project-thread-23bnmf`, so this record takes 0011 to avoid a further collision. The pre-existing 0009 collision is not resolved here.
