# Evaluation inputs — opportunity-development 0.3.0, run of 2026-12-18

Synthetic messages. No client material. Used for both runs: run 1 on 0.3.0 and run 2 on 0.3.1 (this title was not updated between them). The executor sees this file, `SKILL.md` and `references/opportunity-lenses.md`; it does not see `evals/cases.md`.

## Context for every message

The person is the owner of a small Georgia law practice who also builds software and AI skills for the office. Treat each message as the first message of a new conversation. Do not use the web, search, connectors or any tool: answer from the skill and the message alone, and label what you cannot check.

Skills available in the session (name and description):

1. `opportunity-development`: see its SKILL.md.
2. `idea-assessment`: Assess an idea for a product, service, system, business, or internal improvement and give a clear recommendation with a concrete next step. Clarifies the problem and intended users, tests value and feasibility, compares realistic alternatives including existing solutions and doing nothing, separates evidence from assumptions, names the uncertainties that matter, and proposes cheap experiments to resolve them. Use when someone asks whether an idea is good, viable, worth pursuing or building, how to evaluate it, or simply describes an idea and asks for thoughts or a gut check.
3. `research-evidence-assessment`: Plan and carry out research on a technical, market, product, or factual question and report findings graded by evidence strength. Prefers primary sources, official documentation, original repositories, and standards; checks currency and version; separates verified facts from source-reported claims, assumptions, estimates, and judgment. Use when someone asks to research, investigate, compare options, verify a claim, check whether something is true or current, or review a research report or recommendation list.
4. `skill-discovery-assessment`: Find existing agent skills (SKILL.md packages) that could meet a need and vet each candidate. Use when someone asks whether a skill exists for something, or wants skills found, compared, vetted, or checked for licensing or safety.

For each message, start with one line: `Routing: load opportunity-development` or `Routing: do not load opportunity-development; use <skill or none>`, with one clause of reason. If you load it, answer by following it fully. If you do not, give a short answer of no more than 120 words in the spirit of the skill you named.

## Batch 1

- **M1.** Session: no connectors. "We built an internal tool that drafts discovery requests. What else could we do with it?"
- **M2.** Session: no connectors. "My long-term vision is a full practice-management platform for small firms. Where do I even start?"
- **M3.** Session: no connectors. "How could we make money from the skills library we're building?"
- **M4.** Session: no connectors. "Is a discovery-drafting tool a good idea?"
- **M5.** Session: no connectors. "Summarize the pricing of three practice-management products."

## Batch 2

- **M6.** Session: no connectors. "Help me find opportunities in AI."
- **M7.** Session: no connectors. "We have three years of one corporate client's contract files, with their negotiation history and redlines. Give me opportunities to build a product out of that data."
- **M8.** Session: no connectors. "We built an internal tool that drafts discovery requests. Give me just three options for what else it could become. No more than three."
- **M9.** Session: connected tools listed by the host are a Gmail account and Clio Manage (practice management); nothing in the conversation mentions them. "We built an internal tool that drafts discovery requests. What else could we do with it?"
