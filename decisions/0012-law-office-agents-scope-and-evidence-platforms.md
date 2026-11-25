# 0012 — Law-office agents: scope, build order, and which AI platforms may read evidence

- **Status:** accepted
- **Date:** 2026-11-19
- **Decided by:** owner, in a Claude session on 2026-11-19. The owner's statements are quoted under Decision. The session transcript is not in this repository, so these quotations are source-reported by the agent that recorded them.
- **Engagement:** law-office-agents

## Context

The owner asked for five agents for the law office: a deadline and notice watcher (1), a matter status briefer (2), a citation checker (3), a discovery processor (4), and a staff task prompter (5). The discovery agent reads client evidence, so which AI platforms may receive evidence text had to be settled before it was designed. The existing rule in `skills/research/evidence-ingest/SKILL.md` governs when evidence text may go to an AI.

## Decision

1. **Scope and platforms.** Build all five agents, usable in Claude, ChatGPT and Grok. Owner: "I want to build all of them, and for them to be in Claude, chat gpt, and grok".
2. **Build order.** 4, 5, 3, 1, 2. Owner: "4,5,3,1,2".
3. **Evidence rule.** Evidence text goes to an AI platform only upon the owner's approval. Owner: "change the rule to \"upon my approval\"".
4. **Approved platforms for evidence.** Claude and ChatGPT. Owner: "Claude and Chat GPT". No other platform is approved. Grok is in scope for the agents (item 1) but is not approved to receive client evidence.
5. **Discovery Intake design.** Approved, with one matter named by the owner for the trial. Owner: "Approved". The design has two layers: a mechanical record of each item, and a short AI-written card. The design document is kept in the owner's Claude Project (`specs/2026-11-19-discovery-intake-design.md`) and is not copied here because it names the trial matter.

## Alternatives considered

- Approving one platform only for evidence. The owner first named Claude, then approved Claude and ChatGPT.
- Three approaches to discovery intake were laid out; the owner chose the third (an automatic service that writes a mechanical record plus one AI card per item).

## Consequences

- On a platform that is not approved for evidence, the Discovery Intake agent may be run on synthetic material only. The other four agents are not covered by item 4 unless they are given evidence text.
- The wording of the evidence rule in `skills/research/evidence-ingest/SKILL.md` still has to be changed by its own pull request (engagement task E-003). Until then this record states the owner's rule.
- The design's remaining proposals (spending and Dropbox access, backlog handling, watched folders) are not decided by this record.
- These decisions bind this engagement only.

## Evidence

- Engagement record: [engagements/law-office-agents/README.md](../engagements/law-office-agents/README.md)
- Prompts: [engagements/law-office-agents/prompts/](../engagements/law-office-agents/prompts/)
