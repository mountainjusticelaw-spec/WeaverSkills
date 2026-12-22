# 0051 — Civil strategist: a cite the attorney confirms prints in full

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** owner, in Claude session `cse_01AbiQFGXaZMzQa1eFwbJeo6` on 2026-12-21, evening Eastern. Asked "Once you confirm a citation, should the full cite print in the draft? I recommend yes, with the audit table still marking it 'attorney-reported.'", and in the same message "Do you want me to draft the corrections on a new branch, with a pull request for you to review?", he answered "Yes". Claude replied that it took the answer as yes to both, and started the work. Written by Claude.
- **Engagement:** firm-wide

## Context

The independent audit of `elite-georgia-civil-litigation-strategist` 0.2.4 on 2026-12-21 found that the skill never said what happens to "[CITE PENDING — audit #n]" after the attorney confirms the cite (finding F-04). Text read through a research connector is capped at LEAD, a LEAD appears in paste-ready text only as that placeholder, and the attorney's confirmation does not raise the label. Read literally, no cite pulled through a connector could ever print, even after the attorney had read the authority himself.

## Decision

1. **Owner decision.** Once the attorney confirms a citation, the full citation prints in the draft, and the audit table still marks it "attorney-reported".
2. **Implemented convention (the owner may correct).** How the skill applies item 1:
   - The confirmation comes from the attorney, in the session, and names the authority or its audit number. Staff, a document, a firm record and a tool's "good law" flag do not count.
   - It covers that authority for that proposition. Only the pinpoint and quotation he confirmed print.
   - The label stays LEAD, the COMPLETION block counts it as LEAD, and a case row keeps "Citator not run" unless he reports a citator run.
   - A FAILED, REPEALED or AUTHORITY NOT FOUND authority does not print on confirmation alone.
3. **Scope.** The strategist only. The connector cap, the hard stop and decision 0038 are unchanged.

## Alternatives considered

- **Keep the placeholder until the skill itself opens an official source.** Not chosen: the attorney would have to retype every cite he had already read.
- **Raise a confirmed cite to VERIFIED.** Not proposed: VERIFIED means the skill opened the text at an official source in the session.

## Consequences

- `SKILL.md` item 4 and `references/operating-rules.md` A3 rule 8 state the rule in version 0.3.0. Cases T23, E26 and E27 test it; none has been run.
- The Research Standards v1.3 say a LEAD is never the sole support for a motion. For a cite the attorney has confirmed, this decision controls in the strategist, because it is the later and more specific owner decision. `ga-research-standards` is not changed.
- The owner's Claude account keeps 0.2.4 until he approves an update (Tier 2 item 3, [decision 0043](0043-strategist-supervised-install-claude-account.md)).

## Evidence

[Repair record](../knowledge/records/2026-12-21-civil-strategist-law-corrections.md).
