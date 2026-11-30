# Governing Document Register

| Document control | |
|---|---|
| Document ID | WS-REF-003 |
| Document type | Reference |
| Version | 2.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Review cycle | With each change to a governing document |
| Next scheduled review | 2027-11-26 |
| Adoption status | Index of documents whose adoption status is stated in each; format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |

This register lists the firm's governing documents, their precedence, and the home of each rule. Everything here applies to every engagement and both platforms (Claude and ChatGPT/Codex).

**How the rules are built:** one baseline applies to every agent and skill. Additional controls attach only to the individual skills whose function needs them, through risk classes in [AUTHORIZATION.md](AUTHORIZATION.md); the firm as a whole does not carry the controls of its riskiest skill.

## 1. Register

Precedence runs from tier 1 down; a lower tier implements a higher one and does not weaken it ([RULES.md](RULES.md) sections 4 and 6). Law and owner decisions rank above every document.

| Tier | ID | Document | Type | Governs | Load |
|---|---|---|---|---|---|
| 1 | WS-CHR-001 | [FOUNDATION.md](FOUNDATION.md) | Charter | What the firm is; principles for research, review, engineering, collaboration, skills and records | Every session |
| 2 | WS-GOV-001 | [RULES.md](RULES.md) | Framework | Rule authority, precedence, keywords, request classification, rule records, adoption, exceptions | On trigger |
| 3 | WS-POL-001 | [AUTHORIZATION.md](AUTHORIZATION.md) | Policy | Tier 1 and Tier 2 authority; information classes; skill risk classes | Every session |
| 4 | WS-STD-001 | [EVALUATION.md](EVALUATION.md) | Standard | Skill statuses and the evidence each requires | On trigger |
| 4 | WS-STD-003 | [STANDARDS.md](STANDARDS.md) | Standard | READMEs, comments, evidence, language of repository artifacts | On trigger |
| 4 | WS-STD-002 | [INTEGRATIONS.md](INTEGRATIONS.md) | Standard | GitHub, Dropbox, Supabase and credentials | On trigger |
| 5 | WS-PRC-001 | [OPERATING.md](OPERATING.md) | Procedure | Session start, sizing, tasks, branches, handoffs, evidence labels, reporting | Every session |
| 5 | WS-PRC-002 | [PROTOCOLS.md](PROTOCOLS.md) | Procedure | Review gates: request-to-rule, documentation review, AI-generated change review, evidence claims, exceptions, release disposition | On trigger |
| 6 | WS-CAT-001 | [CONTROLS.md](CONTROLS.md) | Rule register | Every firm-wide control: home, operator, trigger, evidence, enforcement | On trigger |
| 7 | WS-REF-001 | [CAPABILITIES.md](CAPABILITIES.md) | Reference | What the firm offers and which skills support it | On trigger |
| 7 | WS-REF-002 | [GLOSSARY.md](GLOSSARY.md) | Reference | Terms and how the evidence-label sets correspond | On trigger |
| 7 | WS-REF-003 | README.md (this register) | Reference | Document index and rule homes | On trigger |
| 7 | WS-REF-005 | [QUICK-REFERENCE.md](QUICK-REFERENCE.md) | Reference | One-page summary of the rules most often needed; creates no requirement | Every session |
| 7 | WS-REF-004 | [CHANGELOG.md](CHANGELOG.md) | Reference | Version history of these documents | When tracing a change |

Every document binds work at all times; "Load" says when it is read. Session-start documents are read at the start of every session; the others are read before the work that triggers them ([OPERATING.md](OPERATING.md) section 1.1). Platform entry points: [CLAUDE.md](../CLAUDE.md) imports the session-start documents; [AGENTS.md](../AGENTS.md) directs Codex to read the same set. `scripts/test_governance_documents.py` checks that both name the same session-start and trigger documents.

## 2. Where each rule lives

Each rule has one home. Other files link to it rather than restate it. When a restatement elsewhere disagrees with the home, the home governs and the restatement is corrected ([RULES.md](RULES.md) section 6).

| Rule | Home |
|---|---|
| Which documents bind work; precedence; keywords; request classification; rule records; adoption; exceptions | RULES.md |
| What needs owner approval; unlisted actions | AUTHORIZATION.md |
| Risk classes and the additional controls each skill carries | AUTHORIZATION.md "Risk classes"; checked by `scripts/validate.py` |
| Information classes and where each may be stored | AUTHORIZATION.md "Information classes" |
| Skill statuses, evaluation bar, re-evaluation | EVALUATION.md |
| README, comment, evidence and artifact-language requirements | STANDARDS.md |
| Review gates for rule changes, documentation, AI-generated changes, evidence claims, exceptions and releases | PROTOCOLS.md |
| Control inventory and rule records | CONTROLS.md |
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

## 3. Current state is not kept here

These documents hold requirements, not status. Current state lives in [STATUS.md](../STATUS.md), [BACKLOG.md](../BACKLOG.md), [catalog.json](../catalog.json) and the decision records ([RULES.md](RULES.md) section 9.3).

## 4. Changing a governing document

Changes follow [RULES.md](RULES.md) section 11 and [PROTOCOLS.md](PROTOCOLS.md) P-01 and P-03: a working branch and pull request; merging is Tier 2. Which items the owner has adopted, as opposed to agent-written conventions incorporated by merge, is recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md) and later decisions.

## 5. Review

The owner reviews these documents at least annually, or sooner when a decision changes a rule ([RULES.md](RULES.md) section 13). Next review due: 2027-11-26.
