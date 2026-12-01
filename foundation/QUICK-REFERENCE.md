# Governance Quick Reference

| Document control | |
|---|---|
| Document ID | WS-REF-005 |
| Document type | Reference |
| Version | 1.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Next scheduled review | 2027-11-26 |
| Adoption status | Summary only; creates no requirement. Format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |

This page summarizes the rules most often needed during work. It is loaded at every session start so that the documents it points to can be read on trigger ([OPERATING.md](OPERATING.md) section 1.1). **It creates no requirement and the home governs:** before acting under a rule summarized here, read its home document.

## Authority

- **What binds work:** governing documents incorporated on `main`, owner decisions cited in decision records, engagement rules within their scope, and automated checks that implement them. Conversations, comments, examples, reports and AI drafts do not bind work. Home: [RULES.md](RULES.md) section 5.
- **Precedence:** law and professional obligations; owner decisions; governing documents (each rule's home governs its subject); engagement rules; conventions; examples and comments. A genuine conflict between homes: apply the more restrictive reading and raise it with the owner. Home: [RULES.md](RULES.md) section 6.
- **Merge is not adoption:** a merge makes text a binding convention, never an owner decision. Only the owner's explicit, recorded statement adopts a rule. Never present a draft or translation as the owner's decision. Home: [RULES.md](RULES.md) section 5.3.
- **Keywords:** SHALL/MUST mandatory; SHALL NOT/MUST NOT prohibited; SHOULD the default, with a recorded reason to deviate; MAY permitted. Plain imperatives in governing documents are mandatory. Home: [RULES.md](RULES.md) section 7.

## Approvals and exceptions

- **Tier 1 and Tier 2:** [AUTHORIZATION.md](AUTHORIZATION.md), loaded at session start.
- **Exceptions:** the owner only; recorded as a decision before use; time-bound; never for law, credentials or client-privileged material in the repository, or Tier 2 approval. Home: [RULES.md](RULES.md) section 10; procedure [PROTOCOLS.md](PROTOCOLS.md) P-05.
- **Installation, release tag, production deployment:** an owner disposition of APPROVED, CONDITIONAL or BLOCKED on a prepared evidence package, by risk class. Procedure: [PROTOCOLS.md](PROTOCOLS.md) P-06.

## Writing and evidence

- **Evidence statements:** name revision or source, command or observation, date, result and limitations, with an evidence label ([OPERATING.md](OPERATING.md) section 9). List skipped or unrun checks; never report them as passed. Configuration is not enforcement. Home: [STANDARDS.md](STANDARDS.md) section 5.
- **READMEs and comments:** describe what the code or setting actually does, link to the rule home, and state what a reliability or preservation claim does not cover. Home: [STANDARDS.md](STANDARDS.md) sections 3 and 4.
- **Repository text:** declarative and specific; uncertainty stated by evidence label, not hedging; commit messages say what changed, why, and any check not run. Home: [STANDARDS.md](STANDARDS.md) section 6.
- **AI-drafted changes:** reviewed before merge, by an independent reviewer where one is available. Procedure: [PROTOCOLS.md](PROTOCOLS.md) P-03.

## Skills

- A skill's status needs the evidence its status requires; `evaluated` needs a current run with every critical case passing. Home: [EVALUATION.md](EVALUATION.md).
- Every catalog entry records a risk class, which adds controls before installation. Home: [AUTHORIZATION.md](AUTHORIZATION.md) section 5.

## Where to look

Trigger table: [OPERATING.md](OPERATING.md) section 1.1. Every rule's home: [README.md](README.md). Rule register: [CONTROLS.md](CONTROLS.md).
