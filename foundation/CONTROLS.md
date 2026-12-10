# Control Catalog

| Document control | |
|---|---|
| Document ID | WS-CAT-001 |
| Document type | Control catalog |
| Version | 2.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Review cycle | Annual, and in the same change as any requirement it lists |
| Next scheduled review | 2027-11-26 |
| Adoption status | Inventory of requirements whose adoption status is set in their home documents; format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |

## 1. Purpose and use

This catalog lists every firm-wide control in the framework, policy, standards and procedures, and the charter rules that operate as controls: what it requires, where the requirement lives, who operates it, what triggers it, what evidence shows it operated, and whether it is enforced automatically or performed manually. It is the rule register required by [RULES.md](RULES.md) section 9; each row, with the fields inherited under section 9.2, is that rule's record.

Charter principles not listed here (for example FOUNDATION.md sections 1 to 5 and 14 to 17) are governed by the charter directly; an exception request or report cites them by charter section in place of a rule ID. The catalog summarizes; it does not restate requirements in full. **The home governs.** When a summary here and its home disagree, the home controls and this catalog is corrected.

Read this catalog when changing a governing document, preparing an exception, approving an installation or release, or auditing the firm's controls.

## 2. Conventions

- **Control owner:** the Owner, for every control. Exceptions: [RULES.md](RULES.md) section 10.
- **Operator:** *Agent* is the control operator (the working Claude or Codex session); *Owner* is the owner; *Reviewer* is the independent reviewer ([RULES.md](RULES.md) section 3).
- **Enforcement:** *Automated* means `scripts/validate.py`, a repository unit test, or the CI workflow fails when the control is not met; *Manual* means a person or agent performs it and records the evidence. A control marked Automated is enforced at merge only if the repository settings require the CI check ([INTEGRATIONS.md](INTEGRATIONS.md) "GitHub").
- **Review date:** every control is reviewed with its home document, on that document's review cycle.

## 3. Governance and documentation (GOV, DOC)

| ID | Control | Home | Operator | Trigger | Evidence | Enforcement |
|---|---|---|---|---|---|---|
| GOV-01 | Each governing document carries the required document control fields | RULES.md §9.3 | Agent | Any governing-document change | Document control table | Automated (`test_governance_documents.py`) |
| GOV-02 | Content is classified as owner decision, implemented convention, proposal or open question; incorporation is never presented as owner adoption | RULES.md §5 | Agent | Any change to a requirement; any statement of authority | PR description; decision record citing the owner's statement | Manual |
| GOV-03 | Conflicts are resolved by precedence; a genuine conflict between homes is applied restrictively and escalated | RULES.md §6 | Agent | A conflict is found | Open question in BACKLOG or decision record | Manual |
| GOV-04 | Exceptions are approved by the owner, bounded, and recorded before use; non-waivable requirements are never waived | RULES.md §10; PROTOCOLS.md P-05 | Owner | A required control cannot be met | Exception decision record | Manual |
| GOV-05 | Governing documents change only through the change procedure | RULES.md §11; PROTOCOLS.md P-01, P-03 | Agent, Reviewer | Any governing-document change | Branch, PR, change history, review record | Manual; checks Automated |
| GOV-06 | Every control in this catalog points to an existing home | RULES.md §9 | Agent | Any change to this catalog | This table | Automated (`test_governance_documents.py`) |
| GOV-07 | Section names and numbers cited elsewhere in the repository are preserved | RULES.md §9.3 | Agent | Any governing-document change | Anchor test | Automated (`test_governance_documents.py`) |
| GOV-08 | Governing documents are reviewed annually and when a decision changes a rule | RULES.md §13 | Owner, Agent | Annual; rule change | Review summary from the change history | Manual |
| GOV-09 | Control failures are reported to the owner in the session they are found | RULES.md §12 | Agent | A control fails | Session report; BACKLOG entry | Manual |
| DOC-01 | READMEs state purpose, contents and use, link to rule homes, and describe configured controls as configured, not enforced | STANDARDS.md §3; PROTOCOLS.md P-02 | Agent, Reviewer | README or summary change | Link to the home; P-02 record | Manual |
| DOC-02 | Informal requests turned into rules keep the request, proposed rule, scope, evidence and open decisions, labeled proposed until adopted | RULES.md §8; PROTOCOLS.md P-01 | Agent | A request is classified as a rule change | PR description; rule record | Manual |
| DOC-03 | Evidence statements name revision, command or source, date, environment, result, limitations and an evidence label; unrun checks are listed, not reported as passed | STANDARDS.md §5; OPERATING.md §9; PROTOCOLS.md P-04 | Agent | Any report of a test, review, install, deployment or verification | Report text | Manual |
| DOC-04 | Code and test comments state invariants, mechanisms and failure modes, including uncovered conditions, and never alone define a boundary or contract | STANDARDS.md §4; PROTOCOLS.md P-02 | Agent, Reviewer | Code change | Diff review | Manual |
| DOC-05 | AI-generated code, instructions or policy text is reviewed before merge, independently where a reviewer is available, and the review records its independence | STANDARDS.md §6; PROTOCOLS.md P-03 | Reviewer | AI-drafted change proposed for merge | Review disposition and evidence | Manual |
| DOC-06 | Repository artifacts are declarative and specific; uncertainty is stated by evidence label, not hedging or speculation | STANDARDS.md §6 | Agent | Any code, commit, PR or document | Diff review | Manual |

## 4. Authorization and information (AUT, INF, RSK)

| ID | Control | Home | Operator | Trigger | Evidence | Enforcement |
|---|---|---|---|---|---|---|
| AUT-01 | Tier 1 actions are reported: what was done, checked and found | AUTHORIZATION.md §1 | Agent | Any Tier 1 action | Session report; commit or PR | Manual |
| AUT-02 | Tier 2 actions require the owner's explicit approval naming the action or a bounded class | AUTHORIZATION.md §2 | Owner | Any Tier 2 action | Owner statement cited in a decision record, PR or commit | Manual |
| AUT-03 | Tier 2 requests are presented after Tier 1 preparation, with action, effect and reversal | AUTHORIZATION.md §2 | Agent | Tier 2 approval needed | The request as presented | Manual |
| AUT-04 | Unlisted actions are classified by effect; recurring classifications become decisions | AUTHORIZATION.md §3 | Agent | An unlisted action | Decision record for recurring cases | Manual |
| AUT-05 | Engagement rules add controls but do not loosen Tier 2 without an owner decision | AUTHORIZATION.md (opening paragraph) | Agent | Engagement rule change | Engagement README; decision record | Manual |
| INF-01 | Material is stored only where its information class permits | AUTHORIZATION.md §4 | Agent | Storing or sending material | Storage location | Manual |
| INF-02 | No credentials or client-privileged material in the repository or skill packages | AUTHORIZATION.md §4; FOUNDATION.md §13.5; INTEGRATIONS.md §6 | Agent | Every commit | Validator secret scan; review | Automated (key formats) and Manual |
| INF-03 | Material of uncertain class is treated as the higher class | AUTHORIZATION.md §4 | Agent | Uncertain classification | Handling record | Manual |
| RSK-01 | Every catalog entry records a risk class | AUTHORIZATION.md §5 | Agent | Catalog entry added or changed | `catalog.json` | Automated (`validate.py`) |
| RSK-02 | Moderate- and high-risk skills carry a boundary section and a critical boundary case before installation | AUTHORIZATION.md §5 (a), (b) | Agent | Recording a skill as installed | `SKILL.md`; `evals/cases.md` | Automated (`validate.py`) |
| RSK-03 | High-risk skills are evaluated, or approved for supervised use, before installation; outputs reviewed; privileged access only under Tier 2 item 9; run records kept in the matter's system | AUTHORIZATION.md §5 (c) to (f) | Owner, Agent | Installing a high-risk skill | `evals/results.json` or `supervised_install`; install decision | Automated (c); Manual (d) to (f) |
| RSK-04 | The class is re-checked when a skill's capabilities change, and the higher class applies when uncertain | AUTHORIZATION.md §5 | Agent | Capability change | Catalog entry and its stated reason | Manual |
| RSK-05 | No agent or skill files, serves or sends a filing or communication to anyone outside the owner's office without the owner's own approval of that specific item; staff, delegated, standing and other-item approvals do not count. Research queries, data lookups and messages on GitHub that are not law-office business are outside this control (decision 0044) | AUTHORIZATION.md §5 | Agent, Owner | A filing, service or outward communication that is law-office business is requested or prepared | Owner's approval of the item, recorded in the session or matter system; skill boundary cases | Manual |

## 5. Skill quality (EVL)

| ID | Control | Home | Operator | Trigger | Evidence | Enforcement |
|---|---|---|---|---|---|---|
| EVL-01 | A skill's status is supported by the evidence its status requires | EVALUATION.md §2 | Agent | Status change | Package files; catalog | Automated (`validate.py`) |
| EVL-02 | Cases cover activation, core tasks and edge cases, with critical markers and A/T/E IDs | EVALUATION.md §3.1 | Agent | Case file change | `evals/cases.md` | Automated (`validate.py`) |
| EVL-03 | Each evaluation run records date, platform, model, version, fingerprint, judge and a result for every case | EVALUATION.md §3.2 | Agent, Reviewer | Evaluation run | `evals/results.json` | Automated (`validate.py`) |
| EVL-04 | `evaluated` requires a current run with every critical case passing and accepted limitations recorded in `SKILL.md` | EVALUATION.md §3.3 | Reviewer, or Agent recorded as `builder` | Claim of `evaluated` | `evals/results.json`; `SKILL.md` | Automated (`validate.py`) |
| EVL-05 | Independence of the judge is recorded; pass-rate percentages are not the bar | EVALUATION.md §3.3; OPERATING.md §8 | Reviewer | Evaluation run | `judge_relationship` | Manual; field Automated |
| EVL-06 | A change to package content or cases makes earlier runs stale; material changes trigger re-evaluation | EVALUATION.md §4 | Agent | Package or case change | Evaluation fingerprint | Automated (`validate.py`) |

## 6. Operations and change (OPS, CHG, QA)

| ID | Control | Home | Operator | Trigger | Evidence | Enforcement |
|---|---|---|---|---|---|---|
| OPS-01 | Task and engagement sessions establish actual repository state and open work before changing anything | OPERATING.md §1 | Agent | Session start | Session report | Manual |
| OPS-02 | Work is sized; decision records are written when required | OPERATING.md §2 | Agent | New work; owner decision | Decision record | Manual |
| OPS-03 | Engagement choices stay in the engagement; confidential client material never enters the repository | OPERATING.md §3 | Agent | Engagement work | Engagement README | Manual |
| OPS-04 | Task lines carry ID, title, status, owner, branch and evidence | OPERATING.md §4 | Agent | Task created or moved | BACKLOG or engagement table | Manual |
| OPS-05 | New record numbers are the next unused across `main` and remote branches | OPERATING.md §4 | Agent | New BACKLOG item or decision record | Record number | Automated in part (`validate.py` numbering check) |
| OPS-06 | Handoffs contain the contract contents; resumption verifies the recorded SHA and re-runs checks | OPERATING.md §6; FOUNDATION.md §11 | Agent | Stopping or resuming unfinished work | Handoff file | Manual |
| OPS-07 | Both platform entry files name the same session-start and trigger documents; governing documents are read on their triggers; the session-start load stays within its budget | OPERATING.md §1.1, §7 | Agent | Entry file change | `CLAUDE.md`, `AGENTS.md` | Automated (`test_governance_documents.py`) |
| OPS-08 | Reviewer independence is not claimed from a role prompt; who judged what is recorded | OPERATING.md §8 | Agent | Multi-agent review | Evaluation or review record | Manual |
| OPS-09 | Lessons are captured during work and labeled provisional until verified | OPERATING.md §11 | Agent | Lesson identified | `knowledge/` record | Manual |
| CHG-01 | Work is committed only to working branches, never to `main` | OPERATING.md §5; AUTHORIZATION.md §2 item 1 | Agent | Every commit | Branch history | Manual; technically enforced only when branch protection is enabled (owner action) |
| CHG-02 | The validator and repository tests pass before every commit | OPERATING.md §5 | Agent | Every commit | Command output; CI run | Manual before commit; CI Automated on PR |
| CHG-03 | Changes reach `main` through a pull request; unfinished work is a draft | OPERATING.md §5 | Agent | Reviewable work | Pull request | Manual |
| CHG-04 | Only the owner merges to `main` | OPERATING.md §5; AUTHORIZATION.md §2 item 1 | Owner | Merge | Merge record; owner statement | Manual; technically enforced only when branch protection is enabled (owner action) |
| CHG-05 | One concern per pull request where practical | OPERATING.md §5 | Agent | Pull request | Pull request scope | Manual |
| QA-01 | Reports state what changed, why, what was run, results and limitations | FOUNDATION.md §9; OPERATING.md §10 | Agent | Completing work | Report | Manual |
| QA-02 | No claim that code ran, a connection worked, a deployment completed or a skill was installed unless it occurred | FOUNDATION.md §9 | Agent | Any completion claim | Command output or record | Manual |
| QA-03 | Notes and assessments carry evidence labels | OPERATING.md §9 | Agent | Research, assessment, inspection or lesson | Labels in the record | Manual |
| QA-04 | Primary sources are preferred, and changing technical information is verified with its version and applicability | FOUNDATION.md §7 | Agent | Research or a technical claim | Sources cited in the record | Manual |
| QA-05 | Source material is inspected before it is claimed as reviewed; availability is not inspection and inspection is not execution | FOUNDATION.md §7 | Agent | Any claim of review | Paths or commands in the record | Manual |
| QA-06 | Review findings carry one finding class, evidence, practical impact and acceptance criteria | FOUNDATION.md §8 | Agent, Reviewer | Review of existing work | Findings record | Manual |

## 7. Integrations and releases (INT, REL)

| ID | Control | Home | Operator | Trigger | Evidence | Enforcement |
|---|---|---|---|---|---|---|
| INT-01 | GitHub `main` is authoritative; agents hold only read/write access to this repository | INTEGRATIONS.md §3; FOUNDATION.md §13.1 | Owner, Agent | Access request; record conflict | Access configuration | Manual |
| INT-02 | The CI workflow is configured to run the validator and tests on pull requests and pushes to `main`; execution for a commit is claimed only from that commit's workflow run record | INTEGRATIONS.md §3; STANDARDS.md §5 | Agent | Pull request; push to `main`; any claim that CI passed | Workflow file; workflow run record for the commit | Configured in the workflow file; merge enforcement depends on repository settings |
| INT-03 | Dropbox writes go only to the AI skills folder, never overwrite a stored version, and are verified by name, size and hash | INTEGRATIONS.md §4 | Agent | Dropbox write | Verification comparison | Manual |
| INT-04 | Edits made in Dropbox are not recognized until brought back through a PR | INTEGRATIONS.md §4; FOUNDATION.md §13.1 | Agent | Edit found in Dropbox | Pull request | Manual |
| INT-05 | Supabase is not connected until a recorded trigger; it is derived only, with row-level security and keys in a secret store | INTEGRATIONS.md §5 | Owner, Agent | Stage 3 adoption | Adoption decision; sync log | Manual |
| INT-06 | Credentials use the narrowest scope a task needs; connector access is verified per session | INTEGRATIONS.md §6 | Agent | Connector use | Session report | Manual |
| REL-01 | Release tags use `<skill>/v<semver>` and record source revision, status and evaluation relied on | INTEGRATIONS.md §3.1 | Owner | Release | Release record | Manual |
| REL-02 | Storage, release and installation are distinct; none implies another | FOUNDATION.md §13.3, §13.4; EVALUATION.md §2 | Agent | Storing, releasing or installing | Records for each | Manual |
| REL-03 | Installation, release tags and production deployment receive an owner disposition of APPROVED, CONDITIONAL or BLOCKED on a prepared evidence package | PROTOCOLS.md P-06; AUTHORIZATION.md §2 items 2, 3, 8 | Owner, Agent | Proposed installation, release or deployment | Disposition decision record | Manual |
