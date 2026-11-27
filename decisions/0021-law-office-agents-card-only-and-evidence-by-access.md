# 0021 — Law-office agents: Discovery Intake writes the card only; evidence limit enforced by access

- **Status:** proposed
- **Date:** 2026-11-26
- **Decided by:** the agent proposes; the owner instructed the fix. On 2026-11-26 the agent put two recommendations to the owner (cut the Discovery Intake prompt back to the card; enforce the evidence limit by access). The owner replied "Yes fix". That statement does not name either option in the owner's own words, so this record stays `proposed` until the owner confirms it. The quotation is source-reported by the recording agent; the session transcript is not in this repository.
- **Engagement:** law-office-agents

## Context

[Decision 0016](0016-law-office-agents-scope-and-evidence-platforms.md) set the engagement's scope and said evidence text goes only to AI platforms the owner approves (Claude and ChatGPT). PR #27 placed the draft prompts and merged with three review threads open:

- The Discovery Intake prompt tried to number items, match identical files and build Discovery Index rows. Six successive review findings showed it could not do that reliably.
- The rule limiting evidence to approved platforms was written as prompt wording. Six successive findings showed edge cases the wording did not cover.

## Decision

1. **Discovery Intake writes the card only.** Item IDs, duplicate matching and the Discovery Index belong to the intake service, as in the design approved in decision 0016 (a mechanical record of each item plus a short AI-written card). Until the service exists, the person running the agent supplies the item ID and keeps the index by hand.
2. **The evidence limit is to be enforced by access.** Evidence sources (the matter discovery and evidence folders, and any mailbox that receives productions) are to be connected only to platforms approved under decision 0016. The line about evidence in the shared rules is a backstop, not the control.

This record does not change which platforms are approved. Decision 0016 still governs that.

## Alternatives considered

- Keep patching the prompt wording. Rejected by the agent: each fix exposed another gap.
- Remove Grok from the engagement. Not chosen; the owner did not say so. It remains available and would make item 2 simpler.

## Consequences

- Item 2 is a required control, not yet a verified one. Which evidence sources each platform is actually connected to has not been inspected. Engagement task E-007 tracks that check; until it is done, no one should rely on access as the control.
- The Discovery Index format (columns) and the zip-archive rule remain open with the owner (engagement task E-002).
- These decisions bind this engagement only.

## Evidence

- Engagement record: [engagements/law-office-agents/README.md](../engagements/law-office-agents/README.md)
- Prompts: [04-discovery-intake.md](../engagements/law-office-agents/prompts/04-discovery-intake.md), [00-shared-rules.md](../engagements/law-office-agents/prompts/00-shared-rules.md)
