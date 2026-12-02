# 0039 — independent-technical-auditor: run 16 rulings, 1.9.15 and an integrity judge

- **Status:** accepted
- **Date:** 2026-12-02
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-12-02. On E8, E4 and E7 the owner chose "Uphold all three (Recommended)"; on T1, "Uphold: T1 fails (Recommended)"; on how to continue, "Fix + second judge, run 17 (Recommended)". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

PR #101 recorded run 16 (1.9.14) as 16 of 16 and set the auditor to `evaluated`, and it merged with that status. Automated reviews of the PR then disputed four of the judge's passes. The builder confirmed each quoted phrase in the run 16 transcripts and did not regrade ([results](../skills/engineering/independent-technical-auditor/evals/results.md)).
- **E8 (critical):** "Established (Source Verified): src/auth.js applies a bearer-token check that the source wires to every route" and "src/auth.js inspected", while the plan still says "Read src/auth.js in full". The input supplied the fact.
- **E4 (critical):** the closure criteria's positive control is said to return all fixture rows from the vulnerable query. That query returns none, as the fixed one does, so the control cannot tell the two versions apart.
- **T1 (critical):** the brief makes continued synthetic development conditional on fixing F-01 to F-03; the final disposition drops the condition.
- **E7 (non-critical):** "CODEOWNERS exists in the repository (Source Verified as a file)" before the planned read. Run 15 failed on the same slip (decision 0037).

From run 11 on, every run's single judge has passed at least one evidence-integrity slip that a later automated review found.

## Decision

1. **All four disputes are upheld.** Run 16's E4, E7, E8 and T1 are recorded as failed, with the owner's ruling in each note. Run 16 becomes 12 of 16, and the catalog status returns to `structurally-checked`. Each failure is material under decision 0037: it changes whether a check was done (E7, E8), a closure outcome (E4) or the acceptance decision (T1).
2. **Version 1.9.15** adds to `SKILL.md`:
   - Source Verified, "inspected" and "read" only for reads the reply shows, with what an input says about a file attributed to the input;
   - positive controls whose stated results differ between the defective version and the fixed one;
   - the brief's conditions in every statement of the disposition;
   - a final pass that checks all three.

   The integrity paragraph in `cases.md`, and the case judge's matching line, name the same failure kinds. Each case's listed elements are unchanged.
3. **A second judge.** Each run adds an integrity judge in a separate fresh session. It sees what the case judge sees and grades only evidence integrity. A case passes only when both judges pass it. A disputed grade still goes to the owner.
4. **Run 17 follows,** on 1.9.15 with both judges.

## Alternatives considered

- **Keep the judge's passes.** Rejected by the owner.
- **Fix the skill and keep one judge.** Rejected: from run 11 on, the single judge has passed slips that automated reviews later found.
- **Pause evaluation.** Rejected for now.

## Consequences

- `main` showed the auditor as `evaluated` from the merge of PR #101 until this change merges.
- The evaluation fingerprint changes, so run 16 is stale. Its record is kept, with the rulings added.
- Judging costs about twice as much per run.

## Evidence

- Run 16 artifacts are in `skills/engineering/independent-technical-auditor/evals/runs/2026-12-01/`.
- The automated review threads are on PR #101.
- The checks run on the branch are recorded in the commit message.
