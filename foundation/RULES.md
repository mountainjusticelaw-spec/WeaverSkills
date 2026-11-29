# Normative Rule Standard

Version 1.0.0. History: [CHANGELOG.md](CHANGELOG.md). Adoption status of what this file contains: [decision 0029](../decisions/0029-rules-standards-protocols.md). Procedures that carry these rules out: [PROTOCOLS.md](PROTOCOLS.md). Writing controls for rule-bearing text: [STANDARDS.md](STANDARDS.md).

This document defines how a statement becomes a binding repository rule and how conflicting instructions are resolved.

## 1. Scope and authority

This standard applies to all repository instructions, foundation documents, decision records, skill instructions, README files, comments that describe required behavior, and AI-generated change proposals.

A statement is binding only when it is either:

1. a rule in a governing document listed in [`foundation/README.md`](README.md);
2. an owner decision that names the rule or action;
3. an engagement rule explicitly scoped to that engagement; or
4. an executable control whose behavior is documented by its owning rule.

A conversation, comment, example, issue, commit message, evaluation transcript, or generated draft is not binding by itself.

## 2. Precedence

When statements conflict, apply this order from highest to lowest authority:

1. applicable law, court order, or professional obligation;
2. an explicit owner decision that is in force;
3. [`AUTHORIZATION.md`](AUTHORIZATION.md) for approval and access controls;
4. `RULES.md` for rule interpretation and precedence;
5. the other governing foundation standards;
6. an engagement-specific rule within its stated scope;
7. an approved decision record and repository implementation;
8. examples, comments, README summaries, task notes, and conversational instructions.

A lower-level document MUST link to the higher-level rule instead of silently restating or weakening it. If a conflict is discovered, work MUST stop at the conflict boundary, the conflict MUST be recorded as an open question, and the owner or designated authority MUST resolve it before the affected action proceeds.

## 3. Normative vocabulary

The following terms have fixed meanings:

| Term | Meaning |
|---|---|
| **MUST** / **REQUIRED** | The action is mandatory. A compliant implementation must perform it. |
| **MUST NOT** / **PROHIBITED** | The action is forbidden. |
| **SHOULD** / **RECOMMENDED** | The action is the default. A deviation requires a recorded reason and must not violate a MUST rule. |
| **SHOULD NOT** | The action is discouraged. A deviation requires a recorded reason. |
| **MAY** / **OPTIONAL** | The action is permitted but not required. |
| **UNVERIFIED** | Required evidence is absent or insufficient. The statement must not be presented as a verified result. |
| **OWNER** | The person authorized to approve Tier 2 actions under `AUTHORIZATION.md`. |

Words such as "normally," "usually," "as needed," "where practical," "reasonable," "best," "safe," "secure," "reliable," "quick," and "industry standard" MUST NOT establish a requirement without a measurable condition, defined owner, or linked acceptance criterion.

## 4. Rule record requirements

Every new or materially changed rule MUST identify:

- **Rule ID:** stable identifier such as `DOC-RULE-001`;
- **Owner:** role or person accountable for interpretation and exceptions;
- **Scope:** repositories, systems, engagements, files, or actions covered;
- **Trigger:** event that activates the rule;
- **Required action:** what must happen;
- **Prohibited action:** what must not happen, when relevant;
- **Evidence:** record, test, log, or approval that demonstrates compliance;
- **Exception path:** who may approve an exception, for how long, and where it is recorded;
- **Review date or event:** when the rule must be revisited.

If a field does not apply, write `Not applicable` and state why. Do not omit the field.

## 5. Request and instruction classification

Before implementing a plain-language request, classify each material statement as one of the following:

| Class | Treatment |
|---|---|
| Requirement | Convert to a rule only after scope, owner, trigger, evidence, and exception path are defined. |
| Goal | Preserve as an objective; do not invent implementation requirements. |
| Preference | Record as a preference; do not present it as a control. |
| Rationale | Preserve as explanatory context; verify factual claims separately. |
| Example | Keep clearly labeled as non-normative. |
| Evidence claim | Attach an evidence class and source or execution record. |
| Question | Keep open until answered or explicitly accepted as an assumption. |
| Prohibition | Convert to a MUST NOT rule with scope and exception path. |

A request such as "make it enterprise-grade," "keep it safe," "use common sense," or "do what is necessary" is a goal or preference, not a complete acceptance criterion. The agent MUST translate it into proposed controls and identify unresolved decisions rather than silently treating it as permission.

The step-by-step procedure is [PROTOCOLS.md](PROTOCOLS.md) P-01.

## 6. Rule changes

A rule change MUST be made on a non-`main` branch, reviewed through a pull request, and recorded in the applicable changelog and decision record when [`OPERATING.md`](OPERATING.md) requires one. The change description MUST state whether the text is an owner decision, an implemented convention, or an unadopted proposal.

A rule is not effective merely because an agent drafted it. It becomes effective only when incorporated through the repository's approved merge process or when the owner explicitly adopts it in a decision record.

"Effective" here means in force as the repository's current record. Whether the owner has adopted a rule as an owner decision is a separate fact, recorded as [decision 0003](../decisions/0003-owner-decisions-versus-incorporation.md) and [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md) describe.

## 7. Exceptions

An exception MUST be:

1. approved by the authority named by the rule;
2. limited to a named scope and duration;
3. accompanied by compensating controls when risk remains;
4. recorded before the exception is used, unless an emergency procedure explicitly permits retrospective recording; and
5. reviewed for closure or renewal at expiry.

An exception MUST NOT be used to convert a missing decision into standing authority.

The procedure and the record format are [PROTOCOLS.md](PROTOCOLS.md) P-05 and its "Exception record" template.
