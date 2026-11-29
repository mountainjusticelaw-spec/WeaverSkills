# Engagement: law-office-agents

**No confidential client material.** This folder holds agent prompts and work records only. Client files stay in the firm's Dropbox and Clio.

- **Status:** active
- **Type:** office system
- **Opened:** 2026-11-19
- **Lead platform(s):** Claude (prompts are written to paste into Claude, ChatGPT and Grok)
- **Current stage:** design

## Objective

Five agents for the Law Office of George W. Weaver, each usable in Claude, ChatGPT and Grok from one master prompt kept here. It worked when each agent runs on real firm data on every platform approved for that data, its output has been checked against the source, and the owner uses it. A platform that is not approved to receive client evidence runs the Discovery Intake agent on synthetic material only.

## Scope

- In: the shared rules and five agent prompts in [`prompts/`](prompts/), and later the build records for each agent.
- Out: client facts, evidence, credentials, and any platform's connection settings.

## The prompts

Build order set by the owner: 4, 5, 3, 1, 2.

| Agent | File | State |
|---|---|---|
| Shared rules (top of every prompt) | [prompts/00-shared-rules.md](prompts/00-shared-rules.md) | Draft |
| 4. Discovery Intake | [prompts/04-discovery-intake.md](prompts/04-discovery-intake.md) | Draft. Design approved 2026-11-19; format tried once by hand on one matter |
| 5. Staff Task Prompter | [prompts/05-staff-task-prompter.md](prompts/05-staff-task-prompter.md) | Draft. No design yet |
| 3. Citation Checker | [prompts/03-citation-checker.md](prompts/03-citation-checker.md) | Draft. No design yet |
| 1. Deadline and Notice Watcher | [prompts/01-deadline-and-notice-watcher.md](prompts/01-deadline-and-notice-watcher.md) | Draft. No design yet |
| 2. Matter Status Briefer | [prompts/02-matter-status-briefer.md](prompts/02-matter-status-briefer.md) | Draft. No design yet |

None of the five has been tested as a running agent. These are prompts, not catalogued skills: they have no `catalog.json` entry and no status on the EVALUATION.md ladder. An agent that becomes a skill package moves to `skills/` with its own entry.

## Users and stakeholders

The attorney (owner, final authority), firm staff who receive task lists and verify dates, and the AI platforms that run the prompts.

## Established decisions

For this engagement only.

| Date | Decision | By | Record |
|---|---|---|---|
| 2026-11-19 | Five agents, in Claude, ChatGPT and Grok, built in the order 4, 5, 3, 1, 2 | owner | [decision 0016](../../decisions/0016-law-office-agents-scope-and-evidence-platforms.md) |
| 2026-11-19 | Discovery Intake design approved (two layers: a mechanical record of each item and a short AI-written card) | owner | [decision 0016](../../decisions/0016-law-office-agents-scope-and-evidence-platforms.md); design document kept in the owner's Claude Project, `specs/2026-11-19-discovery-intake-design.md` |
| 2026-11-19 | Evidence text goes to an AI platform only upon the owner's approval. Approved: Claude and ChatGPT. No other platform is approved; Grok is in scope for the agents but not approved for evidence | owner | [decision 0016](../../decisions/0016-law-office-agents-scope-and-evidence-platforms.md) |
| 2026-11-26 | Fix the two gaps left open when PR #27 merged, as recommended: the Discovery Intake prompt writes the card only (item IDs, duplicate matching and the index belong to the intake service), and the evidence limit is enforced by access with the prompt line as a backstop. Owner's words: "Yes fix", in reply to those two recommendations | owner instructed; options proposed by the agent | [decision 0021](../../decisions/0021-law-office-agents-card-only-and-evidence-by-access.md) (status proposed until the owner confirms the options) |

## Constraints and requirements

- Clio is the authoritative matter and calendar system. A date from anywhere else is marked VERIFY IN CLIO.
- The agents draft and report. They do not send, file, sign, delete, move, rename, or write to Clio.
- Each platform needs its own connection to email, calendar and Dropbox. A prompt alone gives an agent nothing to read.
- The Deadline and Notice Watcher and the Staff Task Prompter read calendars, not Clio itself, until Clio access is solved.

## Authorization (stricter than the firm standard, if any)

This engagement follows ../../foundation/AUTHORIZATION.md. Additional restrictions:

- Evidence text may be given only to the platforms listed as approved above. **The required control is access, not prompt wording:** evidence sources are to be connected only to approved platforms. Evidence sources are the matter discovery and evidence folders and any mailbox that receives productions, which includes the firm mailbox the Deadline and Notice Watcher reads. **This control is not yet verified:** which sources each platform is actually connected to has not been inspected (task E-007). Until it is, do not rely on it. The line about evidence in the shared rules is a backstop only.
- On a platform that is not approved, an agent is run and tested on synthetic material only, and the Discovery Intake prompt is not used with real items.
- No agent changes client records, calendars or deadlines.

## Confidential material

Client files live in the firm's Dropbox matter folders and in Clio, controlled by the owner. Nothing from them is copied into this repository: no client names, facts, documents, cards or indexes.

## Tasks

Statuses per ../../foundation/OPERATING.md section 4.

| ID | Task | Status | Owner | Branch | Evidence |
|---|---|---|---|---|---|
| E-001 | Place the shared rules and five draft prompts in the repository | done | claude | engagement/law-office-agents | PR #27 |
| E-002 | Discovery Intake: owner confirms the card and index format and the rule for zip archives; then write the build plan | blocked | owner | | Waiting on three format answers |
| E-003 | Change the evidence rule wording in `skills/research/evidence-ingest/SKILL.md` to "upon my approval", by pull request | open | | | Owner decision of 2026-11-19 |
| E-004 | Design each remaining agent (5, 3, 1, 2) and get the owner's approval before building | open | | | |
| E-006 | Cut the Discovery Intake prompt back to the card and record access as the required control for the evidence limit | done | claude | fix/law-office-agents-prompt-scope | PR #66 |
| E-007 | Inspect each platform's actual connections and confirm that no evidence source (discovery and evidence folders, any mailbox receiving productions) is connected to a platform not approved for evidence; record what was checked | open | owner | | Connector settings are the owner's to change (Tier 2 item 5) |
| E-005 | Test each prompt as a running agent on each platform and record the results. Discovery Intake uses real evidence only on platforms approved for it (decision 0016) and synthetic material elsewhere | open | | | |

## Open questions

- How the agents will read Clio matter and calendar data.
- Which connections each platform has, verified per platform rather than assumed.
