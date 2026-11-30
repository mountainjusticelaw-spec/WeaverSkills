# Policy Governance and Normative Control Framework

Version 1.0.0. History: [CHANGELOG.md](CHANGELOG.md). Adoption status: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md), [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md), and [decision 0029](../decisions/0029-governance-control-framework.md).

## 1. Purpose

Establish the institutional governance hierarchy, policy lifecycle states, normative control vocabulary, control specification schema, requirement classification taxonomy, and exception rules for WeaverSkills so that informal requests, code comments, and AI-authored drafts cannot silently become binding operational policy.

## 2. Scope

This framework governs all repositories, branches, pull requests, validation tooling, host entry configurations (`CLAUDE.md`, `AGENTS.md`), skill packages, operational records, and engagement workspaces managed within WeaverSkills across all supported execution platforms.

## 3. Definitions

| Term | Definition |
|---|---|
| **Owner** | The principal authorized to approve Tier 2 actions and adopt firm-wide policy under [AUTHORIZATION.md](AUTHORIZATION.md). |
| **Rule Home** | The single authoritative governing document designated in [README.md](README.md) as the system of record for a control domain. |
| **Normative Control** | A verifiable requirement (`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`) defined in a designated Rule Home. |
| **Owner Decision (`Adopted`)** | A binding directive explicitly stated or approved by the Owner with a primary source citation in `decisions/` ([decision 0003](../decisions/0003-owner-decisions-versus-incorporation.md)). |
| **Implemented Convention (`Incorporated`)** | A control, standard, or workflow merged into `main` through repository change control without an explicit per-clause Owner adoption statement ([decision 0004](../decisions/0004-merge-to-main-is-incorporation.md)); governs repository work until amended or superseded, without constituting an Owner Decision. |
| **Unadopted Proposal (`Proposed`)** | Drafted text on a non-`main` branch or in a record marked `proposed`; carries no operational authority. |
| **Open Question** | An unresolved policy, scope, or architectural determination escalated for Owner decision. |
| **MUST** / **REQUIRED** / **SHALL** | Mandatory requirement; a compliant artifact or workflow performs the action without exception unless an authorized exception record applies. |
| **MUST NOT** / **PROHIBITED** / **SHALL NOT** | Absolute prohibition within the stated scope. |
| **SHOULD** / **RECOMMENDED** | Standing engineering or operational default; deviation requires documented rationale and MUST NOT violate any `MUST` or `MUST NOT` control. |
| **SHOULD NOT** / **NOT RECOMMENDED** | Discouraged practice; use requires documented risk justification and compensating controls where applicable. |
| **MAY** / **OPTIONAL** | Discretionary permission that confers no obligation on other components or reviewers. |
| **Unverified** | Evidentiary state indicating required primary inspection or independent execution evidence is absent or incomplete ([GLOSSARY.md](GLOSSARY.md)). |

## 4. Normative Controls

### GOV-RULE-001 — Sources of Binding Authority

- **Control ID:** `GOV-RULE-001`
- **Owner:** Owner (policy authority); repository maintainers (operational enforcement)
- **Scope:** All WeaverSkills instructions, code, skill packages, and engagement records
- **Trigger:** Any interpretation, citation, or enforcement of a repository statement as a binding rule
- **Required Action:** Treat a statement as binding exclusively when it is: (1) applicable law, court order, or professional conduct obligation; (2) an explicit Owner Decision in force; (3) a control in its designated Rule Home listed in [README.md](README.md) (`Adopted` or `Incorporated`); (4) an engagement-scoped control in `engagements/<name>/README.md` within that engagement; or (5) an executable check in `scripts/validate.py` or `scripts/export_skills.py` implementing its owning Rule Home.
- **Prohibited Action:** Treating conversational prompts, PR comments, code comments, README overviews, examples, evaluation transcripts, tool outputs, or AI-generated drafts as independent sources of policy or authorization.
- **Verification Evidence:** Source trace to a designated Rule Home or accepted `decisions/` record; automated check in `scripts/validate.py`.
- **Exception Path:** None — Tier 2 Owner authorization required; no exception path permits self-asserted or ungrounded authority.
- **Review Cadence:** Annual foundation review ([README.md](README.md)) or upon superseding Owner Decision.

### GOV-RULE-002 — Precedence Hierarchy and Designated Rule Homes

- **Control ID:** `GOV-RULE-002`
- **Owner:** Owner
- **Scope:** Conflict resolution across all governing documents, engagement rules, validators, and summaries
- **Trigger:** Apparent discrepancy or conflict between two repository statements
- **Required Action:** Resolve conflicts strictly in descending order: (1) applicable law, court order, and professional conduct obligations; (2) explicit Owner Decisions in force; (3) Owner-adopted authorization baseline and risk classes in [AUTHORIZATION.md](AUTHORIZATION.md) ([decision 0015](../decisions/0015-baseline-and-risk-classes.md)); (4) the designated Rule Home in `foundation/` per [README.md](README.md), which prevails over summaries or cross-references in sibling foundation files; (5) engagement-scoped controls in `engagements/<name>/README.md` within that engagement; (6) executable validators implementing a Rule Home; (7) non-normative summaries, comments, and examples. When two statements inside the same Rule Home conflict at equal rank, apply the narrower permission, halt before any irreversible or external action, record an `Open question`, and escalate to the Owner.
- **Prohibited Action:** Using a lower-precedence summary, engagement note, or sibling-file restatement to weaken a higher-precedence rule or its designated Rule Home.
- **Verification Evidence:** Documented conflict resolution in PR review or `decisions/` record; alignment repair of the non-home summary.
- **Exception Path:** Explicit Owner Decision recorded in `decisions/` naming the superseded clause.
- **Review Cadence:** Annual foundation review or whenever a new foundation document is introduced.

### GOV-RULE-003 — Separation of Incorporation and Owner Adoption

- **Control ID:** `GOV-RULE-003`
- **Owner:** Owner
- **Scope:** All merges to `main`, `foundation/` headers, `CHANGELOG.md`, and `decisions/` records
- **Trigger:** Merging a pull request into `main` or recording the authority status of a rule or decision
- **Required Action:** Classify agent- or contributor-authored rules merged into `main` without an explicit per-clause Owner statement as `Implemented conventions` (`Incorporated`), and classify directives backed by a cited primary Owner statement as `Owner Decisions` (`Adopted`) per [decision 0003](../decisions/0003-owner-decisions-versus-incorporation.md) and [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md). State the classification (`Adopted`, `Implemented convention`, or `Proposed`) in rule-change pull requests and decision records.
- **Prohibited Action:** Marking a `decisions/` record `accepted` without citing the Owner's explicit statement, or representing merge incorporation into `main` as Owner adoption.
- **Verification Evidence:** `decisions/` header audit and `scripts/validate.py` decision-header checks (`supervised_decision_problem`, `check_decision_numbers`).
- **Exception Path:** None — Tier 2 Owner authorization required; no exception path permits attributing unapproved policy to the Owner.
- **Review Cadence:** Every pull request modifying `foundation/` or `decisions/`, plus annual foundation review.

### GOV-RULE-004 — Normative Control Specification Schema

- **Control ID:** `GOV-RULE-004`
- **Owner:** Repository maintainers under Owner oversight
- **Scope:** All controls in Normative Control Standards and Control Protocols (`RULES.md`, `STANDARDS.md`, `PROTOCOLS.md`, and successor control standards)
- **Trigger:** Creation or material modification of a control or protocol in a Normative Control Standard or Control Protocol
- **Required Action:** Specify all nine attributes for each control without omission: `Control ID`, `Owner`, `Scope`, `Trigger`, `Required Action`, `Prohibited Action`, `Verification Evidence`, `Exception Path`, and `Review Cadence`. Where an attribute is inapplicable, write `Not applicable (<reason>)`. Assign globally unique IDs matching `^(?:GOV|STD|PRO)-[A-Z]{2,6}-\d{3}$`.
- **Prohibited Action:** Omitting required control attributes, leaving attribute values blank, reusing a `Control ID`, or relying on unbound qualifiers (`STD-DOC-002`) as the sole control requirement.
- **Verification Evidence:** Automated structural check `check_governance_controls` in `scripts/validate.py` and unit tests in `scripts/test_governance_controls.py`.
- **Exception Path:** Pre-execution Tier 1 exception under `PRO-EXC-005` approved by the Owner; pre-existing charter and workflow documents (`FOUNDATION.md`, `AUTHORIZATION.md`, `EVALUATION.md`, `OPERATING.md`, `INTEGRATIONS.md`, `CAPABILITIES.md`) retain their established formats until a major-version revision.
- **Review Cadence:** Enforced continuously on every `scripts/validate.py` run; reviewed annually.

### GOV-RULE-005 — Requirement Classification Before Codification

- **Control ID:** `GOV-RULE-005`
- **Owner:** Task author and independent reviewer
- **Scope:** Translation of stakeholder requests, audit findings, and design proposals into repository rules or skill constraints
- **Trigger:** Receipt of natural-language direction containing policy, security, quality, reliability, access, or release expectations
- **Required Action:** Classify each material statement under `PRO-GOV-001` before codification as one of: `Requirement` (codify only with complete `GOV-RULE-004` attributes), `Objective` (preserve as target outcome without inventing unapproved mandates), `Preference` (record as non-mandatory guidance), `Rationale` (retain as context; verify embedded facts separately), `Example` (mark non-normative), `Evidence Claim` (attach `OPERATING.md` §9 evidence label and locator), `Open Question` (escalate if outcome-altering), or `Prohibition` (codify as scoped `MUST NOT` control).
- **Prohibited Action:** Converting high-level objectives, stylistic preferences, or illustrative examples into mandatory firm-wide controls or inferred Tier 2 approvals.
- **Verification Evidence:** Requirements translation note in PR description, engagement record, or `decisions/` draft reviewed under `PRO-REV-003`.
- **Exception Path:** Direct verbatim Owner Decision naming the exact rule text and scope.
- **Review Cadence:** Per pull request introducing or revising rules; annual foundation review.

### GOV-RULE-006 — Exception Governance and Tier 2 Non-Waiver

- **Control ID:** `GOV-RULE-006`
- **Owner:** Control Owner named in the applicable rule (Owner exclusively for Tier 2 controls)
- **Scope:** All requested deviations from `foundation/` controls and protocols
- **Trigger:** Inability or reasoned decision not to satisfy an applicable `MUST` or `SHOULD` control
- **Required Action:** Execute `PRO-EXC-005` prior to acting: record the `Control ID`, bounded scope, information class, risk rationale, compensating controls, approving authority, and explicit expiration date or review event; re-evaluate for closure or renewal upon expiry.
- **Prohibited Action:** Granting retrospective exceptions, waiving any Tier 2 control in [AUTHORIZATION.md](AUTHORIZATION.md) under claimed urgency ([decision 0019](../decisions/0019-weaver-it-urgent-containment-confirmation.md)), or converting a temporary exception into standing authority.
- **Verification Evidence:** Committed exception entry in the relevant `decisions/` or `engagements/<name>/README.md` record prior to execution.
- **Exception Path:** None — Tier 2 Owner authorization required; no exception path waives exception-recording controls themselves.
- **Review Cadence:** At each recorded exception expiration date/event and during annual foundation review.

## 5. Operational Procedure

1. Identify the applicable Rule Home in [README.md](README.md) and verify current baseline authority in [AUTHORIZATION.md](AUTHORIZATION.md) before drafting or interpreting any control.
2. Classify stakeholder inputs per `GOV-RULE-005` and translate informal expectations using `PRO-GOV-001`.
3. Author rule changes on a non-`main` branch (`OPERATING.md` §5), increment the modified document's semantic version, update [CHANGELOG.md](CHANGELOG.md), and draft a `decisions/` record when [OPERATING.md](OPERATING.md) §2 applies.
4. Execute `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` prior to commit and resolve all structural, link, version-parity, and schema findings.
5. Submit the pull request for review under `PRO-REV-003`; reserve merge to `main` exclusively for the Owner (Tier 2 item 1).

## 6. Verification Evidence and Acceptance

Compliance with this framework is demonstrated by: (a) clean exit (`0`) of `scripts/validate.py`, including `check_governance_controls`, link resolution, portable-boundary checks, and decision-number uniqueness; (b) passing unit and planted-defect tests in `scripts/test_governance_controls.py`; and (c) explicit authority classification (`Adopted`, `Implemented convention`, or `Proposed`) in change records.

## 7. Exceptions and Escalation

Tier 2 obligations in [AUTHORIZATION.md](AUTHORIZATION.md) admit **no** operational exception or emergency bypass; only explicit pre-execution Owner approval naming the bounded action authorizes execution. Deviations from Tier 1 `Implemented conventions` follow `PRO-EXC-005`. Unresolved precedence or scope conflicts halt execution at the conflict boundary and escalate to the Owner as an `Open question`.

## 8. Ownership and Review Cadence

The Owner retains sole authority to adopt firm-wide policy and approve Tier 2 actions. Repository agents and contributors maintain `Implemented conventions` and validation tooling through reviewed pull requests. This document is reviewed annually ([README.md](README.md)) and whenever an Owner Decision modifies governance authority.

## 9. Limitations

This document defines internal policy authority, precedence, and control structure within repository files. Written governance and local validation scripts do not enforce GitHub server-side branch protection ([INTEGRATIONS.md](INTEGRATIONS.md)), OS/network runtime isolation, or model behavioral compliance ([EVALUATION.md](EVALUATION.md)), each of which must be verified independently.
