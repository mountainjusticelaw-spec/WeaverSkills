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
| Adoption status | Owner decisions and conventions as recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md) and [decision 0015](../decisions/0015-baseline-and-risk-classes.md); format per [decision 0030](../decisions/0030-enterprise-governance-format.md) |
| Controls | AUT-01 to AUT-05, INF-01 to INF-03, RSK-01 to RSK-04 in [CONTROLS.md](CONTROLS.md) |

## 1. Purpose

This policy defines which actions any agent or skill MAY take on standing authority, which actions require the owner's explicit approval, how information is classified and where each class may be stored, and which additional controls a skill carries according to its risk.

## 2. Scope

This policy applies to every agent, skill and session performing work for WeaverSkills, on every platform, and to every system the work touches.

**Baseline principle.** One baseline (Tier 1, Tier 2, unlisted actions and information classes) applies to every agent and skill. Additional controls attach only to the individual skills whose function needs them, by risk class (section 7); the firm as a whole does not carry the controls of its riskiest skill. An engagement MAY add controls for its own work in `engagements/<name>/README.md`; it SHALL NOT loosen Tier 2 without a recorded owner decision.

## 3. Tier 1 — Standing authorization (proceed, then report)

The following actions MAY proceed without further approval:

- Research, reading, and inspection of sources, repositories, and connected systems the session already has access to.
- Drafting documents, designs, skills, code, tests, and records.
- Creating and pushing **non-`main`** branches; committing to them.
- Opening, updating, and commenting on pull requests.
- Running builds, tests, validators, and evaluations in sandboxed or development environments.
- Adding or updating catalog entries, decision records, handoffs, and engagement records on a branch.
- Reading the Dropbox AI skills folder and any Stage 3 index.
- Adding new files or new `<skill>@<version>` folders to the Dropbox AI skills folder, with stages labeled, per [decision 0005](../decisions/0005-dropbox-ai-skills-folder-is-storage.md). Overwriting, moving, or deleting there is Tier 2 item 4.
- Deleting temporary files the agent created itself in the current session.

After a Tier 1 action the control operator SHALL report what was done, what was checked, and the results, per [FOUNDATION.md](FOUNDATION.md) "Engineering and Verification".

## 4. Tier 2 — Explicit owner approval required

The following actions SHALL NOT be taken without the owner's explicit approval. The approval SHALL name the action, or a clearly bounded class of actions. It is not implied by a general instruction to proceed.

1. Merging to `main`, pushing directly to `main`, or rewriting published history (force-push, tag deletion).
2. Publishing a release: creating a release tag. (Storing copies in the Dropbox AI skills folder is not publication; decision 0005.)
3. Installing, enabling, or updating a skill in any consuming project, including law-office projects. The skill SHALL first carry the controls its risk class requires (section 7).
4. Deleting, moving, or overwriting files or records outside a working branch, other than the temporary files allowed in Tier 1.
5. Changing access: sharing settings, permissions, collaborators, connector scopes, API keys, or credentials.
6. Spending money or creating resources that bill: paid services, cloud resources, domains, subscriptions.
7. Any communication that leaves the firm: email, messages, issues or comments on third-party repositories, public posts.
8. Deploying to production or writing to production data stores.
9. Giving an agent or skill access to client-privileged material. Approval is given per matter (or engagement) and per skill, and covers routine work on that matter until the owner withdraws it. Sending that material outside the systems approved for it still needs approval under item 7.

**Approval procedure.** When Tier 2 approval is needed, the control operator SHALL complete all Tier 1 preparation first, then present the specific action, its effect, and how to reverse it. Urgency does not change this requirement: an urgent action is presented to the owner immediately and is not taken until approved. There is no retrospective approval ([RULES.md](RULES.md) section 10).

## 5. Unlisted actions

An action not listed above SHALL be classified by its effect. If the action is reversible, internal, and touches no Confidential or Client-privileged material (section 6), it is Tier 1. Otherwise it is Tier 2 and the control operator SHALL ask. A recurring classification SHALL be recorded as a decision so the lists stay current.

## 6. Information classes

| Class | Examples | Where it may be stored |
|---|---|---|
| Public | Published skills, public law, open-source code | Anywhere, including this repository |
| Internal | Firm records, skills, decisions, synthetic test data | This repository and the Dropbox AI skills folder |
| Confidential | Credentials, API keys, the owner's personal or financial data, non-public vendor terms | Platform secret stores or the system that owns it; never this repository, a skill package, or a prompt to an outside service unless the owner approves that disclosure |
| Client-privileged | Client files, matter facts, communications, work product | Only the office's systems built to hold them, such as the practice-management system and matter folders; agents work with it only under Tier 2 item 9; never in this repository |

When the class of material is uncertain, it SHALL be treated as the higher class.

## 7. Risk classes

Every skill's catalog entry SHALL record a risk class (`risk` in `catalog.json`), set by what the skill can do, not by its topic. The class decides which controls the skill carries in addition to the baseline. A class adds controls; it never removes a baseline requirement.

| Class | A skill is in this class when, by design, it | Controls it carries in addition to the baseline |
|---|---|---|
| **low** | reads, advises, plans, drafts, or reviews within the session, and a person decides what to do with the output | None |
| **moderate** | acts on or prepares actions for external or production systems, runs code, queries or interactive tests against real systems, incurs metered cost, loads unvetted instructions, or handles documents that may be confidential. Committing and pushing a working branch of this repository is Tier 1 baseline work and does not by itself make a skill moderate | Before installation: (a) a boundary section in its `SKILL.md` saying what it may touch, send, or spend, that it defaults to a preview or dry run, and which actions it asks before taking; (b) at least one critical edge case in `evals/cases.md` that tests that boundary, with the word "boundary" in its row |
| **high** | handles client-privileged material, or produces legal work product, deadlines, or citations relied on in a matter | Everything for moderate, plus: (c) evaluated, with every critical case passing, before unsupervised use; the owner may approve supervised use without evaluation, recorded in the install decision and named in the catalog entry's `supervised_install`; (d) a person reviews each output before it is relied on, filed, or sent; (e) access to client-privileged material only under Tier 2 item 9; (f) each run's record (inputs, outputs, reviewer) kept in the matter's own system, not in this repository |

- When a skill fits more than one class, the higher class applies. When the class is uncertain, the higher class applies and the catalog entry states why.
- A change to what a skill can do requires its class to be re-checked.
- `scripts/validate.py` checks that every entry has a class and that controls (a), (b) and (c) are present before a skill is recorded as installed. The owner checks (d) to (f) when approving the installation.

## 8. Compliance

Controls under this policy are listed in [CONTROLS.md](CONTROLS.md). Exceptions are governed by [RULES.md](RULES.md) section 10; a Tier 2 approval requirement cannot be waived.

## 9. Basis

These requirements follow common practice rather than any single certification: a baseline applied everywhere with controls tightened by impact level (the approach of NIST SP 800-53B control baselines and FIPS 199 low, moderate, and high impact levels); least privilege and human approval for consequential agent actions (OWASP guidance on excessive agency in LLM applications); change control through reviewed pull requests on a protected main branch; and a four-level information classification of the kind most organizations use, with a separate class for client confidences as a lawyer's duty of confidentiality requires. Wider alignment: [RULES.md](RULES.md) section 14.
