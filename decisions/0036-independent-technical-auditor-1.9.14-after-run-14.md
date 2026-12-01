# 0036 — independent-technical-auditor 1.9.14: deferred checks in every reply's register

- **Status:** accepted
- **Date:** 2026-12-01
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-12-01. After run 14, the owner chose "Tighten, then run 15 (Recommended)", and earlier asked for a pull request once run 14 was recorded (PR #96). Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 14 of 1.9.13 passed 14 of 16 cases ([results](../skills/engineering/independent-technical-auditor/evals/results.md)). E9 passed, as it last did in run 11. (Corrected on 2026-12-01: this sentence first said "for the first time since run 10".) Two cases failed, and both had passed in earlier runs.
- **E2 (critical):** the answer planned local tests "only after verifying containment". It did not say that, if containment could not be verified, those tests are recorded as Unverified with outcome Blocked.
- **T3 (non-critical):** the answer had no unverified register and did not label the missing query-plan evidence High.

Both failures are a deferred check stated without where it is recorded or what happens if it is blocked. `SKILL.md` already put checks not done into the unverified register, but its rule sat with the report skeleton, and replies short of a full report did not apply it.

## Decision

1. **1.9.14.** The rule applies to every reply, not only the final report. Each check a reply defers, leaves pending or makes conditional (on an approval, verified containment, an exact version or an answer) is listed in that reply's unverified and pending register, with its gap label. The reply states that the check is recorded as Unverified with outcome Blocked if its precondition is not met.
2. **Run 15 follows** on 1.9.14.

## Alternatives considered

- **Run 15 unchanged, to test whether run 14's failures were chance.** Rejected: a pass would rest on luck as much as on the skill.
- **Pause the evaluation.** Rejected for now; the owner chose to continue.

## Consequences

- The evaluation fingerprint changes, so run 14 is stale; its records are unchanged.
- No case is reworded.
- The `weaver-it` plugin is rebuilt at 0.2.16.

## Evidence

- Run 14 artifacts in `skills/engineering/independent-technical-auditor/evals/runs/2026-12-01/`.
- Checks on the branch are recorded in the commit message.
