# Operating Protocols

Version 1.0.0. History: [CHANGELOG.md](CHANGELOG.md). Adoption status of what this file contains: [decision 0029](../decisions/0029-rules-standards-protocols.md).

These protocols operationalize the normative rules ([RULES.md](RULES.md)) and documentation standards ([STANDARDS.md](STANDARDS.md)). Approval tiers are in [AUTHORIZATION.md](AUTHORIZATION.md); day-to-day method is in [OPERATING.md](OPERATING.md). Where a protocol and those documents differ, [RULES.md](RULES.md) section 2 decides.

## Protocol P-01 — Request to rule

**Owner:** task owner or designated reviewer.
**Trigger:** a request contains a policy, safety, quality, access, reliability, or release expectation.
**Required record:** a requirements note, decision record, or pull-request description.

1. Quote or faithfully summarize the request.
2. Classify each statement as requirement, goal, preference, rationale, example, evidence claim, question, or prohibition ([RULES.md](RULES.md) section 5).
3. Identify the scope, affected systems, information class, and risk class ([AUTHORIZATION.md](AUTHORIZATION.md) "Information classes" and "Risk classes").
4. Draft a rule using the [RULES.md](RULES.md) section 4 fields.
5. Identify acceptance evidence and the person responsible for collecting it.
6. Identify unresolved decisions and exceptions.
7. Ask the owner only for decisions that materially affect authorization, risk, cost, scope, or acceptance.
8. Mark the result as Proposed until adopted or incorporated.

## Protocol P-02 — Comment and README review

**Owner:** author and reviewer.
**Trigger:** a governing document, README, code comment, or skill instruction is created or materially changed.

1. Locate every statement that could influence behavior or approval.
2. Replace ambiguous advisory wording with normative vocabulary or label it as guidance, rationale, example, or open question.
3. Trace reliability and security claims to source logic, tests, or authoritative external evidence.
4. Remove stale fixed counts, pass claims, and dates from evergreen README text; link to current records instead.
5. Confirm that comments do not establish controls absent from the rule home.
6. Confirm that each exception has an approver, scope, duration, and record.
7. Run repository validation and the relevant tests: the two checks in [OPERATING.md](OPERATING.md) section 5, plus a skill's own package tests when its files changed.
8. Record unresolved items as Unverified or Open question.

## Protocol P-03 — AI-generated change review

**Owner:** independent reviewer.
**Trigger:** an AI system authored or materially transformed repository instructions, code comments, rules, or policy text.

The reviewer MUST compare the change with the source request and higher-precedence rules. The reviewer MUST reject or revise text that invents approval, converts a preference into a requirement, overstates evidence, or omits scope and exception handling. The reviewer MUST record the evidence used for acceptance.

"Independent" has the meaning in [OPERATING.md](OPERATING.md) section 8: the reviewer did not build the change and does not inherit the builder's context. A role prompt given to the authoring agent does not make it independent.

## Protocol P-04 — Evidence and completion claim

**Owner:** person making the claim.
**Trigger:** a document states that a test, review, deployment, approval, installation, or verification occurred.

The claim MUST include the exact revision, source or command, environment, date, result, and limitations. "Passed" means every required check completed successfully; skipped, blocked, or not-run checks MUST be listed. A source-reported result MUST NOT be written as an independently measured result.

## Protocol P-05 — Rule exception

**Owner:** authority named in the rule.
**Trigger:** a required control cannot be met.

1. Record the rule ID and reason for the exception.
2. Name the affected scope and information class.
3. Define compensating controls.
4. Set an expiry or review event.
5. Obtain approval before use, except under a documented emergency path.
6. Record closure, renewal, or rejection.

Record the exception as a decision record ([OPERATING.md](OPERATING.md) section 2) using the "Exception record" template below.

## Protocol P-06 — Release and production disposition

**Owner:** owner or release authority.
**Trigger:** a change is proposed for installation, release, or production use.

1. Verify the exact commit and critical artifact digests.
2. Confirm required checks are configured and merge enforcement is active.
3. Confirm required evaluations, security review, dependency review, and operational readiness evidence.
4. Record open evidence gaps and their risk impact.
5. Approve, reject, or conditionally approve the disposition with an expiry and explicit conditions.
6. Do not treat a green test run as proof of production readiness when governance, resilience, capacity, identity, or operational evidence is absent.

Installing a skill and creating a release tag are Tier 2 ([AUTHORIZATION.md](AUTHORIZATION.md) items 2 and 3); the evaluation evidence a skill needs before installation is in [EVALUATION.md](EVALUATION.md). Record the disposition with the "Release disposition record" template below, in the install decision or the release record ([INTEGRATIONS.md](INTEGRATIONS.md) "Releases").

## Record templates

These templates are an implemented convention adapted from the owner-supplied WeaverLawOS rules package of 2026-11-29 ([decision 0029](../decisions/0029-rules-standards-protocols.md)). Fill every field; write `Not applicable` with a reason rather than omitting one ([RULES.md](RULES.md) section 4).

### Exception record

```yaml
exception_id: EXC-YYYY-NNN
rule_id:
title:
status: proposed # proposed | approved | expired | rejected | closed
requestor:
approver:            # the authority the rule names; the owner unless the rule says otherwise
scope:
  repositories: []
  engagements: []
  information_classes: []
  capabilities: []
reason:
missing_control:
risk_assessment:
compensating_controls: []
blocked_actions: []
required_evidence: []
start_at:
expires_at:          # or review_event
revocation_trigger:
exit_plan:
related_decisions: []
related_issue_or_pr:
approval_evidence:   # cite the owner's statement (decision 0003)
```

### Release disposition record

```yaml
disposition_id: REL-YYYY-NNN
subject:             # skill@version, release tag, or deployment
status: proposed     # proposed | approved | conditionally-approved | rejected | revoked
decided_by:          # the owner, citing the statement (decision 0003)
commit:              # full SHA
artifact_digests: []
merge_enforcement:   # what is configured, and how it was checked (P-04)
risk_class:          # AUTHORIZATION.md "Risk classes"
evaluation_evidence: []
security_review:
dependency_review:
operational_evidence: []
open_gaps:           # each with its risk impact
conditions: []
expires_at:
rollback:
review_event:
```
