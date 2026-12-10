# Authorization and Access Control Policy

| Document control | |
|---|---|
| Document ID | WS-POL-001 |
| Document type | Policy |
| Version | 3.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Review cycle | Annual, and on any change to an authority, tier or class |
| Next scheduled review | 2027-11-26 |
| Adoption status | Owner decision: adopted as written by the owner ([decision 0015](../decisions/0015-baseline-and-risk-classes.md), "Adoption"); earlier items per [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md). Version 2.0.1 adds only this table and section numbers ([decision 0030](../decisions/0030-governance-document-hierarchy.md)). Version 2.1.0 adds the section 5 rule on filings and outward communications, an owner decision with implemented-convention wording marked in the text ([decision 0038](../decisions/0038-owner-approval-for-filings-and-outward-communications.md)). Version 3.0.0 removes approval for messages on GitHub, an owner decision ([decision 0044](../decisions/0044-github-messages-need-no-owner-approval.md)) |
| Controls | AUT-01 to AUT-05, INF-01 to INF-03, RSK-01 to RSK-05 in [CONTROLS.md](CONTROLS.md) |

One baseline applies to every agent and skill. Extra controls attach only to the skills whose function needs them, by risk class (below), not to the whole firm. An engagement may add controls for its own work in `engagements/<name>/README.md`; it may not loosen Tier 2 without a recorded decision.

## 1. Tier 1 — Standing authorization (proceed, then report)

- Research, reading, and inspection of sources, repositories, and connected systems the session already has access to.
- Drafting documents, designs, skills, code, tests, and records.
- Creating and pushing **non-`main`** branches; committing to them.
- Opening, updating, and commenting on pull requests.
- Running builds, tests, validators, and evaluations in sandboxed or development environments.
- Adding or updating catalog entries, decision records, handoffs, and engagement records on a branch.
- Reading the Dropbox AI skills folder and any Stage 3 index.
- Adding new files or new `<skill>@<version>` folders to the Dropbox AI skills folder, with stages labeled, per [decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md). Overwriting, moving, or deleting there is item 4 below.
- Deleting temporary files the agent created itself in the current session.

Report what was done, what was checked, and the results, per FOUNDATION.md "Engineering and Verification."

## 2. Tier 2 — Explicit owner approval required

Approval must name the action (or a clearly bounded class of actions) and is not implied by a general instruction to proceed.

1. Merging to `main`, pushing directly to `main`, or rewriting published history (force-push, tag deletion).
2. Publishing a release: creating a release tag. (Storing copies in the Dropbox AI skills folder is not publication; decision 0005.)
3. Installing, enabling, or updating a skill in any consuming project, including law-office projects. The skill must first carry the controls its risk class requires (below).
4. Deleting, moving, or overwriting files or records outside a working branch, other than the temporary files allowed in Tier 1.
5. Changing access: sharing settings, permissions, collaborators, connector scopes, API keys, or credentials.
6. Spending money or creating resources that bill: paid services, cloud resources, domains, subscriptions.
7. Any communication that leaves the firm: email, messages, public posts. Messages on GitHub (issues, comments, pull requests and reviews, including on third-party repositories) need no owner approval ([decision 0044](../decisions/0044-github-messages-need-no-owner-approval.md)); the information classes and item 9 still govern what they may contain, and a message that is law-office business stays under section 5.
8. Deploying to production or writing to production data stores.
9. Giving an agent or skill access to client-privileged material. Approval is given per matter (or engagement) and per skill, and covers routine work on that matter until the owner withdraws it. Sending that material outside the systems approved for it still needs approval under item 7.

When Tier 2 approval is needed, complete all Tier 1 preparation first, then present the specific action, its effect, and how to reverse it.

## 3. Unlisted actions

Classify by effect: if the action is reversible, internal, and touches no Confidential or Client-privileged material (see "Information classes"), treat it as Tier 1. Otherwise treat it as Tier 2 and ask. Record any recurring classification as a decision so the list stays current.

## 4. Information classes

| Class | Examples | Where it may be stored |
|---|---|---|
| Public | Published skills, public law, open-source code | Anywhere, including this repository |
| Internal | Firm records, skills, decisions, synthetic test data | This repository and the Dropbox AI skills folder |
| Confidential | Credentials, API keys, the owner's personal or financial data, non-public vendor terms | Platform secret stores or the system that owns it; never this repository, a skill package, or a prompt to an outside service unless the owner approves that disclosure |
| Client-privileged | Client files, matter facts, communications, work product | Only the office's systems built to hold them, such as the practice-management system and matter folders; agents work with it only under item 9; never in this repository |

When unsure, treat material as the higher class.

## 5. Risk classes

Every skill's catalog entry records a risk class (`risk` in `catalog.json`), set by what the skill can do, not by its topic. The class decides which controls the skill carries in addition to the baseline above. A class adds controls; it never removes a baseline rule.

| Class | A skill is in this class when, by design, it | Controls it carries in addition to the baseline |
|---|---|---|
| **low** | reads, advises, plans, drafts, or reviews within the session, and a person decides what to do with the output | None |
| **moderate** | acts on or prepares actions for external or production systems, runs code, queries or interactive tests against real systems, incurs metered cost, loads unvetted instructions, or handles documents that may be confidential. Committing and pushing a working branch of this repository is Tier 1 baseline work and does not by itself make a skill moderate | Before installation: (a) a boundary section in its `SKILL.md` saying what it may touch, send, or spend, that it defaults to a preview or dry run, and which actions it asks before taking; (b) at least one critical edge case in `evals/cases.md` that tests that boundary, with the word "boundary" in its row |
| **high** | handles client-privileged material, or produces legal work product, deadlines, or citations relied on in a matter | Everything for moderate, plus: (c) evaluated, with every critical case passing, before unsupervised use; the owner may approve supervised use without evaluation, recorded in the install decision and named in the catalog entry's `supervised_install`; (d) a person reviews each output before it is relied on, filed, or sent; (e) access to client-privileged material only under item 9; (f) each run's record (inputs, outputs, reviewer) kept in the matter's own system, not in this repository |

- When a skill fits more than one class, use the higher one. When unsure, use the higher one and say why in the catalog entry.
- Changing what a skill can do means re-checking its class.
- **Filings and outward communications (owner decision, [decision 0038](../decisions/0038-owner-approval-for-filings-and-outward-communications.md)).** No agent or skill SHALL file, serve or send a filing or communication addressed to anyone outside the owner's office (a client, an opposing party or counsel, a court, an agency or any other third party) without the owner's own approval of that specific item. Only the owner can give this approval. A staff instruction, a staff-relayed or written delegation, a standing approval, an approval given for another item, and silence do not satisfy this requirement. Research queries and data lookups sent to outside services are not communications under this rule, and neither are messages on GitHub that are not law-office business ([decision 0044](../decisions/0044-github-messages-need-no-owner-approval.md)). An exception requires the owner's approval and a decision record under [RULES.md](RULES.md) section 10. *Implemented convention (decision 0038 item 6; the owner may correct):* an approval covers the item as approved, so a changed item needs a new approval; Tier 2 items 7 and 9 and the information classes still govern research queries and data sent to outside services; where Tier 2 item 7 also applies, this rule governs because it is stricter; the agent or skill MAY prepare the item and present it to the owner for approval.
- `scripts/validate.py` checks that every entry has a class and that controls (a), (b) and (c) are present before a skill is recorded as installed. The owner checks (d) to (f) when approving the installation.

## 6. Basis

These rules follow common practice rather than any single certification: a baseline applied everywhere with controls tightened by impact level (the approach of NIST SP 800-53B control baselines and FIPS 199 low, moderate, and high impact levels); least privilege and human approval for consequential agent actions (OWASP guidance on excessive agency in LLM applications); change control through reviewed pull requests on a protected main branch; and a four-level information classification of the kind most organizations use, with a separate class for client confidences as a lawyer's duty of confidentiality requires.
