# Governance Protocols

| Document control | |
|---|---|
| Document ID | WS-PRC-002 |
| Document type | Procedure |
| Version | 1.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Implements | [RULES.md](RULES.md), [STANDARDS.md](STANDARDS.md), [AUTHORIZATION.md](AUTHORIZATION.md) |
| Review cycle | Annual, and on any change to a protocol |
| Next scheduled review | 2027-11-26 |
| Adoption status | Implemented convention pending owner adoption; see [decision 0030](../decisions/0030-governance-document-hierarchy.md) |
| Controls | GOV-02, GOV-04, GOV-05, DOC-01 to DOC-05, AUT-02, RSK-02, RSK-03, REL-03 in [CONTROLS.md](CONTROLS.md) |

## Purpose and use

These protocols are the mandatory review gates for repository changes and for the decisions that release work into use. Each protocol states who performs it, when it starts, the steps in order, and the condition that ends it. Day-to-day procedures (session start, tasks, branches, handoffs) are in [OPERATING.md](OPERATING.md); these protocols add the gates for rules, documentation, AI-generated changes, evidence, exceptions and release.

A protocol is complete only when its exit criteria are met. A step that cannot be completed is recorded as an open question in the pull request or [BACKLOG.md](../BACKLOG.md), and the protocol remains open.

## P-01 — Request-to-rule translation

| | |
|---|---|
| Performed by | Document custodian |
| Entry criteria | A request is classified as a rule change ([RULES.md](RULES.md) section 8.1) |
| Exit criteria | A rule record exists in [CONTROLS.md](CONTROLS.md), the requirement is in its home document on a working branch, and the pull request lists the request, the proposed rule and its open decisions |

1. Record the request, quoted or faithfully summarized, in the pull-request description.
2. Classify each material statement under [RULES.md](RULES.md) section 8.2.
3. Identify the rule's home document, scope, affected systems, information class ([AUTHORIZATION.md](AUTHORIZATION.md) section 4) and any skill risk class (section 5).
4. Draft the requirement in the home document using the keywords in [RULES.md](RULES.md) section 7.
5. Define its trigger, evidence, enforcement method and any field that differs from the inherited values in [RULES.md](RULES.md) section 9.2.
6. Assign the next unused rule ID and add the record to [CONTROLS.md](CONTROLS.md).
7. Identify an acceptance check: an automated test where the rule is mechanically checkable, otherwise the manual evidence required.
8. List each decision the request leaves open. Ask the owner only for decisions that materially affect authorization, risk, cost, scope or acceptance.
9. Label the result as an unadopted proposal until the owner adopts it or it is incorporated as a convention ([RULES.md](RULES.md) section 5).
10. Continue with [RULES.md](RULES.md) section 11.

## P-02 — Comment and README review

| | |
|---|---|
| Performed by | Author, then reviewer |
| Entry criteria | A README, governing document, skill instruction, or code or test comment is created or materially changed |
| Exit criteria | Every behavioral statement in the change is traced to a mechanism, test or governing rule, or is labeled; checks pass |

1. List every statement in the change that could influence behavior, approval or a reader's belief about what the system enforces.
2. For each, locate the mechanism (source path and line, test name, workflow job or setting) that makes it true.
3. Rewrite any statement with no mechanism as a labeled expectation, an Assumption or an Open question, or remove it ([STANDARDS.md](STANDARDS.md) section 5.2).
4. Confirm that configured controls are not described as enforced controls ([STANDARDS.md](STANDARDS.md) section 3).
5. Confirm that comments meet [STANDARDS.md](STANDARDS.md) section 4, including the conditions a reliability or preservation claim does not cover.
6. Remove stale counts, results and dates; link to the current record.
7. Confirm that no comment is the only definition of a boundary, rule or contract.
8. Run `python3 scripts/validate.py` and the repository unit tests.
9. Record unresolved items in the pull request.

## P-03 — AI-generated change review

| | |
|---|---|
| Performed by | An independent reviewer ([RULES.md](RULES.md) section 3) where one is available; otherwise the builder, recording that the review is not independent |
| Entry criteria | An AI system authored or materially transformed code, instructions, rules or policy text proposed for merge |
| Exit criteria | The reviewer has recorded a disposition (accept, revise, reject) with the evidence used; the owner decides on merge |

1. Read the full diff, not a summary of it.
2. Compare the change with the originating request and with every higher-precedence rule it touches ([RULES.md](RULES.md) section 6).
3. Check for drift and fabrication:
   - authority or approval that no record supports;
   - a preference or example turned into a mandatory rule;
   - a requirement whose meaning changed without being listed as a change;
   - a cited file, section, command, standard or source that does not exist or does not say what is claimed;
   - a claim of completion, enforcement, test coverage or readiness without evidence ([STANDARDS.md](STANDARDS.md) section 5);
   - scope beyond the request;
   - stale counts, dates, versions or results.
4. Run the deterministic checks: `python3 scripts/validate.py`, the repository unit tests, and the package tests the change affects.
5. Verify each cited reference by opening it.
6. Record the disposition and evidence in the pull request or review record, and whether the reviewer was independent ([OPERATING.md](OPERATING.md) section 8).

## P-04 — Evidence claim verification

| | |
|---|---|
| Performed by | Reviewer, or the control operator before publishing a claim |
| Entry criteria | A document, report or pull request states that a control is enforced, a system is secure, a test passed or coverage exists |
| Exit criteria | Each claim is confirmed against valid evidence, relabeled, or withdrawn |

1. Extract each claim and its stated scope.
2. Identify the evidence required for that claim type ([STANDARDS.md](STANDARDS.md) section 5.1).
3. Obtain the evidence at the stated revision: run the command, read the test assertion, read the CI log for the exact commit, compare the hash, or read the setting.
4. Compare what the evidence shows with what the claim asserts, including scope and conditions.
5. Confirm, narrow, relabel (Source-reported, Assumption, Open question) or withdraw the claim.
6. Record the evidence location and date beside the confirmed claim.

## P-05 — Exception request

| | |
|---|---|
| Performed by | Control operator prepares; owner decides |
| Entry criteria | A requirement cannot be met for a stated reason |
| Exit criteria | The exception is approved and recorded, or rejected; on expiry or revocation it is closed, renewed or replaced |

1. Confirm the requirement is subject to exception ([RULES.md](RULES.md) section 10, item 2). If it is not, stop: the action cannot proceed.
2. Prepare the request: rule ID, requirement, reason, affected scope and information class, compensating controls, expiry date or event, and how the deviation is reversed.
3. Present the request to the owner.
4. On approval, record a decision record citing the owner's statement before the exception is used ([OPERATING.md](OPERATING.md) section 2), and reference it from the affected work.
5. On rejection, record the rejection in the pull request or BACKLOG and do not proceed with the deviation.
6. At expiry or revocation, close the exception, obtain a renewal, or change the rule under P-01.

## P-06 — Release disposition

| | |
|---|---|
| Performed by | Control operator prepares; owner issues the disposition |
| Entry criteria | A skill or change is proposed for installation in a consuming project (Tier 2 item 3), a release tag (Tier 2 item 2), or production deployment (Tier 2 item 8) |
| Exit criteria | The owner has issued a disposition of APPROVED, CONDITIONAL or BLOCKED, recorded with its conditions and expiry |

1. Identify the exact commit and the artifacts concerned, with their digests (the evaluation fingerprint for a skill).
2. For a skill: confirm the controls required by its risk class ([AUTHORIZATION.md](AUTHORIZATION.md) section 5) are present, and that `scripts/validate.py` passes at that commit. For any other change (an application, infrastructure or configuration change): record the tests and checks run at that commit and their results ([STANDARDS.md](STANDARDS.md) section 5).
3. For a skill: collect the evaluation evidence its status and risk class require ([EVALUATION.md](EVALUATION.md)), including any `supervised_install` approval. For any other change: record how the change is reversed and the risks known to remain. Steps that apply only to skills do not hold the protocol open for other changes.
4. Record the state of repository governance that bears on the decision: whether CI passed at the commit, and whether merge enforcement is active on `main` ([INTEGRATIONS.md](INTEGRATIONS.md) "GitHub").
5. List each open evidence gap and its risk to the consuming project or production system.
6. Present the package (steps 1 to 5), the action, its effect and how to reverse it ([AUTHORIZATION.md](AUTHORIZATION.md) section 2).
7. The owner issues one disposition:
   - **APPROVED:** for a skill, all controls required for its risk class are met; for any other change, the recorded tests and checks passed and the owner accepts the reversal path and remaining risks. The action may proceed as stated.
   - **CONDITIONAL:** the action may proceed only under the stated conditions (for example supervised use) until the stated expiry.
   - **BLOCKED:** a required control is missing or a gap is unacceptable; the action does not proceed.
8. Record the disposition in a decision record, with the conditions and expiry, and update `catalog.json` (`installed_in`, `supervised_install`) or the release record as applicable.

A passing test run is not, by itself, grounds for APPROVED where the risk class requires evaluation or where governance, identity or operational evidence is missing.
