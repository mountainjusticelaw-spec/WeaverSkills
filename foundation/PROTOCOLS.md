# WeaverSkills Control Protocols

Version 1.0.0. These protocols operationalize the normative rules and documentation standards.

## Protocol P-01 — Request to rule

**Owner:** task owner or designated reviewer.  
**Trigger:** a request contains a policy, safety, quality, access, reliability, or release expectation.  
**Required record:** a requirements note, decision record, or pull-request description.

1. Quote or faithfully summarize the request.
2. Classify each statement as requirement, goal, preference, rationale, example, evidence claim, question, or prohibition.
3. Identify the scope, affected systems, information class, and risk class.
4. Draft a rule using the `RULES.md` fields.
5. Identify acceptance evidence and the person responsible for collecting it.
6. Identify unresolved decisions and exceptions.
7. Ask the owner only for decisions that materially affect authorization, risk, cost, scope, or acceptance.
8. Mark the result as `Proposed` until adopted or incorporated.

## Protocol P-02 — Comment and README review

**Owner:** author and reviewer.  
**Trigger:** a governing document, README, code comment, or skill instruction is created or materially changed.

1. Locate every statement that could influence behavior or approval.
2. Replace ambiguous advisory wording with normative vocabulary or label it as guidance, rationale, example, or open question.
3. Trace reliability and security claims to source logic, tests, or authoritative external evidence.
4. Remove stale fixed counts, pass claims, and dates from evergreen README text; link to current records instead.
5. Confirm that comments do not establish controls absent from the rule home.
6. Confirm that each exception has an approver, scope, duration, and record.
7. Run repository validation and the relevant tests.
8. Record unresolved items as `Unverified` or `Open question`.

## Protocol P-03 — AI-generated change review

**Owner:** independent reviewer.  
**Trigger:** an AI system authored or materially transformed repository instructions, code comments, rules, or policy text.

The reviewer MUST compare the change with the source request and higher-precedence rules. The reviewer MUST reject or revise text that invents approval, converts a preference into a requirement, overstates evidence, or omits scope and exception handling. The reviewer MUST record the evidence used for acceptance.

## Protocol P-04 — Evidence and completion claim

**Owner:** person making the claim.  
**Trigger:** a document states that a test, review, deployment, approval, installation, or verification occurred.

The claim MUST include the exact revision, source or command, environment, date, result, and limitations. “Passed” means every required check completed successfully; skipped, blocked, or not-run checks MUST be listed. A source-reported result MUST NOT be written as an independently measured result.

## Protocol P-05 — Rule exception

**Owner:** authority named in the rule.  
**Trigger:** a required control cannot be met.

1. Record the rule ID and reason for the exception.
2. Name the affected scope and information class.
3. Define compensating controls.
4. Set an expiry or review event.
5. Obtain approval before use, except under a documented emergency path.
6. Record closure, renewal, or rejection.

## Protocol P-06 — Release and production disposition

**Owner:** owner or release authority.  
**Trigger:** a change is proposed for installation, release, or production use.

1. Verify the exact commit and critical artifact digests.
2. Confirm required checks are configured and merge enforcement is active.
3. Confirm required evaluations, security review, dependency review, and operational readiness evidence.
4. Record open evidence gaps and their risk impact.
5. Approve, reject, or conditionally approve the disposition with an expiry and explicit conditions.
6. Do not treat a green test run as proof of production readiness when governance, resilience, capacity, identity, or operational evidence is absent.
