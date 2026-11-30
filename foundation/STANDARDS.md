# Documentation, Evidence and Artifact Standard

| Document control | |
|---|---|
| Document ID | WS-STD-003 |
| Document type | Standard |
| Version | 1.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Implements | [FOUNDATION.md](FOUNDATION.md) "Engineering and Verification" and "Professional Approach"; [RULES.md](RULES.md) |
| Review cycle | Annual, and on any change to a requirement below |
| Next scheduled review | 2027-11-26 |
| Adoption status | Implemented convention pending owner adoption; see [decision 0030](../decisions/0030-governance-document-hierarchy.md) |
| Controls | DOC-01 to DOC-06 in [CONTROLS.md](CONTROLS.md) |

## 1. Purpose

This standard sets verifiable requirements for repository text that can influence implementation, review or approval: READMEs, governing documents, skill instructions, decision records, commit messages, pull-request descriptions, and code and test comments. It ensures that such text describes what the repository actually does, states evidence precisely, and does not create requirements or claims by accident.

## 2. Scope

The standard applies to text written or changed in this repository after the standard is incorporated on `main` ([RULES.md](RULES.md) section 5.3). Historical records (decision records, evaluation transcripts, lesson records, quoted material) are not rewritten to meet it; quoted informal language is permitted when labeled as a quotation.

## 3. README standards

1. A README MUST state the purpose of the directory or component it describes, its contents, how to run or use it, and where its governing rules live.
2. A README MUST link to the governing home of any requirement it mentions rather than restate the requirement ([RULES.md](RULES.md) section 6).
3. A README MUST NOT state that a control is enforced unless the enforcing mechanism exists and is named. In particular:
   - a workflow file in `.github/workflows/` MUST be described as configured, not as blocking merges; merge blocking requires repository settings outside the source tree;
   - a test or validator MUST be described by what it checks, not by the outcome it is meant to secure;
   - a list of checks run by CI MUST match the workflow definition exactly, or name the workflow as the authority.
4. A README MUST NOT contain counts, statuses, pass results or dates that go stale; it links to [STATUS.md](../STATUS.md), [catalog.json](../catalog.json) or the record instead.
5. A README that describes required evidence MUST name the files the validator actually requires (for example `evals/results.json` for `evaluated`, per [EVALUATION.md](EVALUATION.md)).

## 4. Code and test comment standards

1. A comment MUST state at least one of: an invariant that holds; a precondition or postcondition; the mechanism that enforces a rule (the check, lock, schema or assertion); the failure mode when the rule is violated (the exception raised, exit code or state reached); an external contract or version dependency; or the reason for a non-obvious choice.
2. A comment that describes reliability, retry, isolation, security, durability or data-preservation behavior MUST name the mechanism and the conditions it covers, and MUST state the conditions it does not cover where a reader would otherwise assume them (for example: caught in-process exceptions, but not process termination).
3. A comment MUST NOT be the only place where a security boundary, authorization rule, data contract or operational requirement is defined; the rule MUST also exist in a governing document or an executable check.
4. A test comment MUST state what the test asserts and the defect it detects, not the outcome the code is meant to achieve.
5. A comment MUST NOT attribute understanding, intent or memory to software ("the agent knows", "the tool remembers") and MUST NOT use "obviously", "simply", "just" or "magic" in place of an explanation.
6. A temporary condition MUST be marked `TODO(owner=<role>; ref=<backlog item or decision>; review=<date or event>): <change required>; <removal condition>`.

## 5. Evidence and verification requirements

### 5.1 Valid evidence

| Evidence | Valid for | Label ([OPERATING.md](OPERATING.md) section 9) |
|---|---|---|
| Output of a command run in the session, with the command, revision and environment | The result of that command at that revision | Verified |
| A test assertion that passed, with the test name and revision | The asserted property at that revision | Verified |
| A CI run log for an exact commit | The checks that run executed for that commit | Verified when read; Source-reported when only a status badge or summary is seen |
| A file or configuration hash compared against a recorded value | Content identity, not authorship or correctness | Verified |
| Inspection of source at a named revision and path | What the source says or does | Verified (checked against a primary source) |
| Platform settings read through an authoritative interface | The setting at the time read | Verified |
| A statement by a builder, vendor, prior transcript, commit message or PR description | That the statement was made | Source-reported |

### 5.2 Requirements

1. A statement that a test, review, installation, deployment, approval or verification occurred MUST name the revision or source, the command or observation, the date, the environment and data class, the result and the material limitations, and MUST carry an evidence label.
2. "Passed" MUST mean every required check completed successfully. Skipped, blocked and not-run checks MUST be listed by name; they MUST NOT be reported as passed.
3. A Source-reported result MUST NOT be written as Verified.
4. Evidence of configuration (a workflow file, a rule in a document) MUST NOT be presented as evidence of enforcement (a server-side setting, a passed run).
5. A claim without valid evidence MUST be labeled Assumption or Open question, not stated as fact.

## 6. Language requirements for repository artifacts

These requirements apply to code, comments, commit messages, pull-request descriptions and documentation, whether written by a person or an AI system.

1. Text MUST be declarative and specific. It MUST NOT contain conversational filler (greetings, acknowledgements, apologies, sign-offs), self-reference by an AI system, or promotional phrasing.
2. Uncertainty MUST be stated through an evidence label and its basis ("Estimate: 3 to 5 days, based on ..."; "Open question: ...") rather than through hedging words ("might", "should probably", "hopefully") that leave the claim's status unclear. The firm's duty to explain material uncertainty ([FOUNDATION.md](FOUNDATION.md) "Client Service and Communication") is met by labeling, not removed.
3. Text MUST NOT speculate about behavior that was not observed or traced. Expected behavior is labeled as expected, with its basis.
4. A commit message MUST state what changed and why, and MUST name any check that was not run.
5. Text drafted or materially transformed by an AI system is a draft until reviewed under [PROTOCOLS.md](PROTOCOLS.md) P-03. It MUST NOT present a translation, summary or draft as the owner's decision ([RULES.md](RULES.md) section 5.3).

## 7. Compliance

Controls under this standard are listed in [CONTROLS.md](CONTROLS.md); the review procedures are [PROTOCOLS.md](PROTOCOLS.md) P-02 to P-04. Exceptions: [RULES.md](RULES.md) section 10.
