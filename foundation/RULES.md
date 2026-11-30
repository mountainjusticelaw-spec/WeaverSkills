# Rule Authority and Governance Framework

| Document control | |
|---|---|
| Document ID | WS-GOV-001 |
| Document type | Framework |
| Version | 1.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Custodian | Agent assigned to the change (Claude or Codex) |
| Review cycle | Annual, and on any change to a governing document |
| Next scheduled review | 2027-11-26 |
| Adoption status | Implemented convention pending owner adoption; see section 5 and [decision 0030](../decisions/0030-governance-document-hierarchy.md) |
| Related documents | [STANDARDS.md](STANDARDS.md), [PROTOCOLS.md](PROTOCOLS.md), [CONTROLS.md](CONTROLS.md), [Document register](README.md), [Change history](CHANGELOG.md) |

## 1. Purpose

This framework is the rule authority for the repository. It establishes which documents bind work, how conflicts are resolved, how requirement keywords are read and enforced, how incoming requests are classified, what record every rule carries, and how rules are adopted, excepted, monitored and changed.

## 2. Scope

This framework applies to every document in `foundation/`, to the platform entry files (`CLAUDE.md`, `AGENTS.md`), to decision records in `decisions/`, to engagement rules in `engagements/`, and to every agent, skill or person performing work in this repository on any platform.

It does not govern the contents of skill packages, which are deliverables governed by [EVALUATION.md](EVALUATION.md), or material under `imported/`, which is reference content and does not bind work.

## 3. Roles and responsibilities

WeaverSkills has one human principal and no employees ([FOUNDATION.md](FOUNDATION.md) "Identity and Purpose"). The roles below are functions, not staff positions. Assigning a role to an agent grants no authority beyond [AUTHORIZATION.md](AUTHORIZATION.md).

| Role | Filled by | Responsibilities |
|---|---|---|
| **Owner** (accountable executive, approver) | The owner of WeaverSkills | Approves governing documents, Tier 2 actions, exceptions and merges to `main`; makes owner decisions; resolves escalated conflicts |
| **Control operator** | The agent session performing the work (Claude or Codex) | Operates the controls in [CONTROLS.md](CONTROLS.md); records evidence; reports nonconformities |
| **Document custodian** | The agent assigned to a document change | Drafts the change on a working branch; maintains document control, change history and cross-references |
| **Independent reviewer** | The owner, or an agent that did not build the work and does not inherit the builder's context | Reviews work products, evaluations and governance changes; records the evidence relied on |

R = responsible, A = accountable, C = consulted, I = informed.

| Activity | Owner | Control operator | Document custodian | Independent reviewer |
|---|---|---|---|---|
| Adopt a governing document or rule | A/R | I | C | C |
| Draft or revise a governing document | A | C | R | C |
| Approve a Tier 2 action | A/R | C | I | I |
| Perform Tier 1 work and record evidence | I | A/R | I | I |
| Approve an exception | A/R | C | C | I |
| Evaluate a skill | A | R (records the run; judges only when no independent judge is available, recorded as `builder`) | I | R (judges, where available) |
| Merge to `main` | A/R | I | I | C |
| Issue a release disposition ([PROTOCOLS.md](PROTOCOLS.md) P-06) | A/R | C | I | C |

## 4. Document hierarchy

Governing documents are organized in tiers. A lower tier implements a higher tier and SHALL NOT weaken it.

| Tier | Type | Documents |
|---|---|---|
| 1 | Charter | [FOUNDATION.md](FOUNDATION.md) |
| 2 | Framework | RULES.md (this document) |
| 3 | Policy | [AUTHORIZATION.md](AUTHORIZATION.md) |
| 4 | Standard | [EVALUATION.md](EVALUATION.md), [INTEGRATIONS.md](INTEGRATIONS.md), [STANDARDS.md](STANDARDS.md) |
| 5 | Procedure | [OPERATING.md](OPERATING.md), [PROTOCOLS.md](PROTOCOLS.md) |
| 6 | Rule register | [CONTROLS.md](CONTROLS.md) |
| 7 | Reference | [CAPABILITIES.md](CAPABILITIES.md), [GLOSSARY.md](GLOSSARY.md), [QUICK-REFERENCE.md](QUICK-REFERENCE.md), [README.md](README.md), [CHANGELOG.md](CHANGELOG.md) |

Guidance, examples, rationale, templates, comments and README summaries outside `foundation/` do not bind work unless a governing document expressly incorporates them.

## 5. Authority and adoption

### 5.1 Sources of binding requirements

A statement binds work only if it is one of the following:

1. a requirement in a governing document listed in the [document register](README.md), incorporated on `main`;
2. an owner decision: a statement the owner made explicitly, cited in a decision record;
3. an engagement rule, within the scope stated in that engagement's `README.md`;
4. the documented behavior of an automated control (for example `scripts/validate.py`) that implements a requirement in items 1 to 3.

Conversations, comments, examples, issues, commit messages, evaluation transcripts, review reports and AI-generated drafts do not bind work by themselves.

### 5.2 Classification of governing content

Every statement in a governing document belongs to one of four categories ([decision 0003](../decisions/0003-owner-decisions-versus-incorporation.md)):

| Category | Definition | Effect |
|---|---|---|
| **Owner decision** | The owner stated it explicitly; the record cites the statement | Binds work; ranks above other governing content (section 6) |
| **Implemented convention** | Agent-written practice incorporated on `main` | Binds work in this repository until changed; is not an owner decision |
| **Unadopted proposal** | Written down but not in force | Does not bind |
| **Open question** | Requires the owner's decision | Does not bind; dependent work waits |

### 5.3 Incorporation is not adoption

A merge to `main` incorporates text and makes it the repository's current record ([decision 0004](../decisions/0004-merge-to-main-is-incorporation.md)). Incorporation can make agent-written text an implemented convention. Incorporation SHALL NOT be represented as an owner decision. A statement becomes an owner decision only when a decision record cites the owner's explicit statement adopting it. An agent SHALL NOT describe its own translation, summary or draft of a request as the owner's decision unless the owner explicitly adopted that wording.

## 6. Precedence and conflict resolution

When requirements conflict, the following order applies, highest first:

1. applicable law, court order or professional obligation;
2. an owner decision in force;
3. governing documents in `foundation/`. Within this tier, the rule's designated home in the [document register](README.md) governs its subject; a restatement elsewhere that disagrees is corrected to match the home;
4. an engagement rule within its stated scope. An engagement MAY add controls for its own work; it SHALL NOT loosen Tier 2 without a recorded owner decision;
5. implemented conventions in templates, scripts and decision records that are not owner decisions;
6. examples, comments, README summaries, task notes and conversational instructions.

**Override.** A higher item overrides a lower one only to the extent of the conflict. Where two homes in item 3 genuinely conflict on substance, the control operator SHALL apply the more restrictive reading to the affected action, record the conflict as an open question, and raise it with the owner. Work that does not depend on the conflict continues.

## 7. Normative vocabulary and enforcement severity

Requirement keywords are interpreted as described in RFC 2119, as clarified by RFC 8174: they carry these meanings only when written in capitals.

| Keyword | Meaning | Severity of a breach | Consequence |
|---|---|---|---|
| **MUST**, **SHALL**, **REQUIRED** | Mandatory | Major nonconformity | The affected action stops until the breach is corrected or an exception is approved (section 10) |
| **MUST NOT**, **SHALL NOT** | Prohibited | Major nonconformity | As above |
| **SHOULD**, **RECOMMENDED** | The default; a deviation requires a recorded reason and SHALL NOT breach a mandatory requirement | Minor nonconformity when the reason is not recorded | The reason is recorded or the deviation corrected before merge |
| **SHOULD NOT** | Discouraged; a deviation requires a recorded reason | Minor nonconformity when the reason is not recorded | As above |
| **MAY**, **OPTIONAL** | Permitted, not required | None | None |

Documents adopted before this framework state many requirements as plain imperatives ("Do not commit credentials"). An imperative instruction in a governing document is mandatory unless the text marks it as guidance, an example or a default.

A subjective quality term ("safe", "secure", "reliable", "quick", "as needed", "where practical") SHALL NOT establish a requirement by itself. A requirement that uses one SHALL also state a measurable condition, a decision owner or a linked acceptance criterion.

## 8. Request classification

Every incoming request, directive or prompt is triaged before work begins.

### 8.1 Work type

| Request | Classification | Handling |
|---|---|---|
| Change what binds work (add, remove or alter a requirement) | Rule change | [PROTOCOLS.md](PROTOCOLS.md) P-01, then section 11 |
| Perform work within existing rules | Operational task | Sized under [OPERATING.md](OPERATING.md) section 2 (Quick, Task, Engagement) |
| Perform a Tier 2 action | Approval request | [AUTHORIZATION.md](AUTHORIZATION.md) section 2 |
| Deviate from a requirement | Exception request | Section 10 |
| Ask for information or judgment | Question | Answered; no record unless OPERATING.md section 2 requires one |

### 8.2 Content of a rule request

Each material statement in a request that would change a rule is classified as one of:

| Class | Treatment |
|---|---|
| Requirement | Becomes a rule only after scope, owner, trigger, evidence and exception path are defined (section 9) |
| Prohibition | Becomes a SHALL NOT rule with scope and exception path |
| Goal | Kept as an objective; implementation requirements are not invented from it |
| Preference | Recorded as a preference; not presented as a control |
| Rationale | Kept as context; factual claims verified separately |
| Example | Labeled as an example; does not bind work |
| Evidence claim | Carries an evidence label and its source or execution record |
| Question | Kept open until answered or recorded as an assumption |

A request phrased as a general quality goal ("make it safe", "do what is necessary") is a goal, not an acceptance criterion. The control operator SHALL translate it into proposed requirements and name the decisions it leaves open, rather than treating it as permission.

## 9. Rule-record requirements

### 9.1 Required fields

Every firm-wide rule SHALL have a record with these fields:

| Field | Content |
|---|---|
| Rule ID | Stable control identifier in [CONTROLS.md](CONTROLS.md) (for example `AUT-02`); never reused |
| Statement | The requirement, in its home document |
| Home | The governing document and section that state it |
| Owner | Role accountable for interpretation and exceptions |
| Scope | Systems, files, actions or work covered |
| Trigger | Event that activates the rule |
| Required and prohibited actions | What SHALL and SHALL NOT happen |
| Evidence | Record, test, log or approval that shows compliance |
| Enforcement | Automated (named check) or Manual |
| Exception path | Who may approve a deviation, for how long, where recorded |
| Review | When the rule is revisited |
| Version and adoption | Version of the home document; category under section 5.2 |
| Rationale | Why the rule exists, where not evident from the home |

### 9.2 Inherited fields

To keep the register maintainable, the following fields are resolved once here and inherited by every record unless the record states otherwise:

| Field | Inherited value | Justification |
|---|---|---|
| Owner | The Owner | The firm has one accountable principal (section 3) |
| Scope | The scope section of the rule's home document | The home defines scope for every rule it states |
| Exception path | Section 10 of this framework | One exception process for all rules |
| Review | The review cycle in the home document's control table | Rules are reviewed with their home |
| Version and adoption | The home document's control table and the decision records it cites | Adoption is recorded per document and per decision |
| Rationale | The home document's purpose section and cited decisions | Avoids restating reasons in two places |
| Required and prohibited actions | The statement in the home | The home governs (section 6) |

[CONTROLS.md](CONTROLS.md) records the remaining fields (ID, summary, home, operator, trigger, evidence, enforcement) for every rule.

### 9.3 Document control

- **Control table:** each governing document SHALL carry document ID, document type, version, classification, policy owner, approver, review cycle, next scheduled review and adoption status. Reference documents MAY omit the review cycle.
- **Identifiers:** `WS-<TYPE>-<NNN>`, where TYPE is CHR (charter), GOV (framework), POL (policy), STD (standard), PRC (procedure), CAT (register) or REF (reference). Identifiers are never reused.
- **Versions:** semantic versioning. Major for a change of meaning or authority, or a reorganization that moves requirements between sections or documents; minor for an added requirement or section; patch for a change that alters no requirement (corrections, wording, document control, titles, section numbering). A version moves by at least the level its largest change requires. Every version change is recorded in [CHANGELOG.md](CHANGELOG.md).
- **Stable references:** section names and numbers cited elsewhere in the repository (for example "Tier 2 item 3", "Risk classes", "OPERATING.md section 4") SHALL be preserved across revisions or redirected in the same change. `scripts/test_governance_documents.py` checks them.
- **No current state:** governing documents hold requirements, not status. Counts, statuses and dated observations belong in [STATUS.md](../STATUS.md), [BACKLOG.md](../BACKLOG.md), [catalog.json](../catalog.json) or `knowledge/records/`.

## 10. Exceptions

An exception permits a named deviation from a requirement for a limited scope and time.

1. **Approval:** the owner only.
2. **Not subject to exception:** applicable law, court orders and professional obligations; the prohibition on credentials or client-privileged material in this repository; and the requirement for explicit owner approval of a Tier 2 action. A Tier 2 approval is the mechanism for a Tier 2 action and is not an exception.
3. **Request contents:** rule ID and requirement; reason; affected scope and information class; compensating controls for any remaining risk; expiry date or event; how the deviation is reversed.
4. **Record:** an approved exception is recorded as a decision record before it is used ([PROTOCOLS.md](PROTOCOLS.md) P-05). An exception is never inferred from silence, from a general instruction to proceed, or from an approval given for another purpose.
5. **Expiry and revocation:** an exception lapses at its expiry. The owner MAY revoke it earlier. At expiry or revocation it is closed, renewed by a new owner approval, or replaced by a change to the rule.
6. An exception SHALL NOT be used to turn a missing decision into standing authority.

## 11. Adoption and change workflow

1. A rule change is drafted by the document custodian on a working branch, never on `main` ([PROTOCOLS.md](PROTOCOLS.md) P-01).
2. The change updates the document control table, the [change history](CHANGELOG.md), [CONTROLS.md](CONTROLS.md) and every affected cross-reference in the same commit.
3. The pull request states, for each changed rule, its category under section 5.2 and whether it changes meaning.
4. `python3 scripts/validate.py` and the repository unit tests pass before commit.
5. A reviewer applies [PROTOCOLS.md](PROTOCOLS.md) P-03 and records the evidence used. The reviewer is independent ([OPERATING.md](OPERATING.md) section 8) where one is available; otherwise the builder reviews and records that the review is not independent.
6. The owner decides whether to merge (Tier 2 item 1). Merging incorporates the change (section 5.3). The owner adopts a rule as an owner decision by explicit statement, recorded in a decision record. A decision record is also written when [OPERATING.md](OPERATING.md) section 2 requires one.

## 12. Compliance monitoring

- **Automated controls:** `scripts/validate.py`, the repository unit tests and the CI workflow (`.github/workflows/validate.yml`) enforce the controls marked Automated in [CONTROLS.md](CONTROLS.md). A configured workflow blocks merges only when the repository settings require it ([INTEGRATIONS.md](INTEGRATIONS.md) "GitHub").
- **Manual controls:** the control operator performs manual controls during the work and records their evidence where [CONTROLS.md](CONTROLS.md) names.
- **Nonconformity:** a breach is reported to the owner in the session it is found, with its severity (section 7), effect and proposed correction, and is recorded in [BACKLOG.md](../BACKLOG.md) if not corrected in that session. A breach is not concealed or reclassified.
- **Assurance:** this framework aligns with published frameworks (section 14). It does not claim certification or attestation against any of them.

## 13. Review

The owner reviews the governing documents at least annually and whenever a decision changes a rule. Before each review the document custodian prepares a one-page summary of changes since the previous review from the [change history](CHANGELOG.md), with open exceptions and recurring nonconformities.

## 14. Framework alignment (informative)

This section shows where governance follows published frameworks. It does not claim compliance or certification.

| Area | NIST CSF 2.0 | NIST SP 800-53 Rev. 5 | ISO/IEC 27001:2022 Annex A | COBIT 2019 | ITIL 4 practice |
|---|---|---|---|---|---|
| Rule authority, policy, roles | GV.PO, GV.RR, GV.OV | PL-1, PM family | 5.1, 5.2, 5.4 | EDM01, APO01 | Strategy management |
| Authorization tiers, least privilege, separation of duties | PR.AA | AC-5, AC-6 | 5.3, 5.15, 5.18, 8.2 | DSS05 | Information security management |
| Information classification and handling | ID.AM, PR.DS | RA-2 | 5.12, 5.13, 5.33 | APO13 | Information security management |
| Credentials and secrets | PR.AA | IA-5 | 5.17 | DSS05 | Information security management |
| Skill risk classes and evaluation | GV.RM, ID.RA | RA family, SA-11 | 8.25, 8.29 | APO12, BAI03 | Service validation and testing |
| Change control, review, merge | PR.PS | CM-3, CM-4 | 8.32, 8.4 | BAI06, BAI07 | Change enablement |
| Releases and stored copies | PR.PS | CM-2, CM-8 | 8.9, 8.13 | BAI10 | Release management |
| Upstream skills and suppliers | GV.SC | SR-3 | 5.19, 5.32 | APO10 | Supplier management |
| Procedures, handoffs, knowledge | ID.IM | PL family | 5.37 | BAI08 | Knowledge management |
| Compliance monitoring and improvement | GV.OV, ID.IM | CA-2, CA-7 | 5.36 | MEA01, MEA03 | Continual improvement |
