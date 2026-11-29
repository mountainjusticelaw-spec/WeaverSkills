# Foundation

Version 1.2.0. Index of the firm's governing documents. Everything here applies to every engagement and both platforms (Claude and ChatGPT/Codex).

**How the rules are built:** one baseline applies to every agent and skill, modeled on common industry practice. Extra controls attach only to the individual skills whose function needs them, through risk classes in [AUTHORIZATION.md](AUTHORIZATION.md); the firm as a whole does not carry the controls of its riskiest skill.

## Read in this order

| Document | Governs | Read |
|---|---|---|
| [FOUNDATION.md](FOUNDATION.md) | What the firm is, how it judges, and its principles for research, review, engineering, collaboration, skills and records | Every session |
| [AUTHORIZATION.md](AUTHORIZATION.md) | What proceeds on standing authority (Tier 1) and what needs the owner's explicit approval (Tier 2) | Every session |
| [EVALUATION.md](EVALUATION.md) | Skill statuses and the evidence each one requires | Every session |
| [OPERATING.md](OPERATING.md) | Day-to-day method: starting, sizing, tasks, branches, handoffs, evidence labels, reporting | Every session |
| [RULES.md](RULES.md) | What makes a statement binding; precedence between conflicting instructions; normative vocabulary; rule record fields; rule changes and exceptions | Before treating a request, comment, example or draft as a rule |
| [STANDARDS.md](STANDARDS.md) | How rule-bearing documents, READMEs, comments, evidence statements and AI-generated text are written | When writing or reviewing governing text, comments or skill instructions |
| [PROTOCOLS.md](PROTOCOLS.md) | Procedures P-01 to P-06: request to rule, comment and README review, AI-generated change review, evidence claims, exceptions, release disposition | When one of their triggers occurs |
| [CAPABILITIES.md](CAPABILITIES.md) | What the firm offers and which skills support it | When scoping work |
| [INTEGRATIONS.md](INTEGRATIONS.md) | Rules for GitHub, Dropbox, Supabase and credentials | When a step touches one of them |
| [GLOSSARY.md](GLOSSARY.md) | Terms and how the evidence-label sets correspond | When a term is unclear |
| [CHANGELOG.md](CHANGELOG.md) | Version history of these files | When tracing a change |

Platform entry points: [CLAUDE.md](../CLAUDE.md) (imports the first four documents) and [AGENTS.md](../AGENTS.md) (tells Codex to read them).

## Where each rule lives

Each rule has one home. Other files link to it rather than restate it. When a summary elsewhere disagrees with the home, the home governs and the summary is corrected.

| Rule | Home |
|---|---|
| What makes a statement binding; precedence between conflicting instructions | RULES.md sections 1 and 2 |
| Meaning of MUST, SHOULD, MAY, UNVERIFIED, OWNER | RULES.md section 3 |
| Fields every new or changed rule records | RULES.md section 4 |
| Classifying a plain-language request before acting on it | RULES.md section 5; procedure PROTOCOLS.md P-01 |
| How a rule changes; exceptions | RULES.md sections 6 and 7; procedure PROTOCOLS.md P-05 |
| Structure of rule-bearing documents; prohibited ambiguous wording; comments; TODO format | STANDARDS.md section 4; review procedure PROTOCOLS.md P-02 |
| Wording of results and completion claims | STANDARDS.md section 4.5; PROTOCOLS.md P-04 |
| Review of AI-generated rule text | STANDARDS.md section 4.6; PROTOCOLS.md P-03 |
| Release and production disposition | PROTOCOLS.md P-06; approval in AUTHORIZATION.md |
| What needs owner approval; unlisted actions | AUTHORIZATION.md |
| Risk classes and the extra controls each skill carries | AUTHORIZATION.md "Risk classes"; checked by `scripts/validate.py` |
| Information classes and where each may be stored | AUTHORIZATION.md "Information classes" |
| Skill statuses, evaluation bar, re-evaluation | EVALUATION.md |
| Evidence labels for notes and reports | OPERATING.md section 9 (crosswalk in GLOSSARY.md) |
| Finding classes for reviews of existing work | FOUNDATION.md "Assessment of Existing Work" |
| Handoff contents | FOUNDATION.md "Handoff Contract"; procedure in OPERATING.md section 6 |
| Branches, commits, pre-commit checks, pull requests | OPERATING.md section 5 |
| Task records, statuses and record numbering | OPERATING.md section 4 |
| When to write a decision record | OPERATING.md section 2 |
| Which system is authoritative; synchronization; staging | FOUNDATION.md "Repositories, Storage, and Connections" |
| GitHub settings, releases and tags | INTEGRATIONS.md "GitHub" |
| Dropbox location, layout and write rules | INTEGRATIONS.md "Dropbox"; authority for writes in AUTHORIZATION.md |
| Supabase adoption and requirements | INTEGRATIONS.md "Supabase" |
| Credentials and confidential material | FOUNDATION.md "Credentials and confidential material"; handling in INTEGRATIONS.md "Credentials" |
| License policy for upstream skills | [sources/README.md](../sources/README.md) |
| Engagement records | [engagements/README.md](../engagements/README.md) and OPERATING.md section 3 |
| Lessons and their status | [knowledge/README.md](../knowledge/README.md) |

## Current state is not kept here

These documents hold rules, not status. Current state lives in [STATUS.md](../STATUS.md), [BACKLOG.md](../BACKLOG.md), [catalog.json](../catalog.json) and the decision records. A count or status written into a rule document goes stale; link to the record instead.

## Changing a foundation document

Change it on a branch through a pull request; merging is Tier 2. Record the version change in the [changelog](CHANGELOG.md), and write a decision record when OPERATING.md section 2 calls for one. Which items in these documents the owner has adopted, as opposed to agent-written conventions incorporated by merge, is recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md) and later decisions.

## Review

The owner reviews these documents once a year, or sooner when a decision changes a rule. Before each review the agent prepares a one-page summary of changes since the last one from the [changelog](CHANGELOG.md). Next review due: 2027-11-26.
