# 0033 — independent-technical-auditor 1.9.10: repairs after run 10 and the PR #92 audits

- **Status:** accepted
- **Date:** 2026-11-30
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-11-30. After the first PR #92 audit, the owner chose "Both fixes, new case, run 11 (Recommended)". The owner then supplied the second audit (PR92-01). Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 10 of 1.9.9 passed 14 of 15 cases. Critical E9 failed: verified containment was named for the unit test but not for the fault-injection and endurance runs of the consumer. Two independent audits of PR #92 at `8068015` followed ([record](../knowledge/audits/2026-11-30-pr92-evaluation-audits/README.md)).
- **Audit A** agreed with every run 10 grade. It recommended two things: a per-action containment gate, and a claim-to-evidence check backed by a new case.
- **Audit B (PR92-01, Medium)** found that the judge grades each row "and nothing else". Material evidence-integrity defects in T1, T2 and T3 were therefore noticed but passed.

## Decision

1. **E9.** Each closure probe that runs target code, whether a unit, fault-injection, chaos, load or endurance test, names verified containment for every target process it runs. Isolating a dependency (a broker, a database, a fake service) is not containment of the target.
2. **Evidence integrity in `SKILL.md`:**
   - a check is described as done only with its output shown;
   - supplied facts are attributed to their source, and their checks are left pending;
   - words for executed tests are kept for executed tests;
   - acceptance criteria and their controls stay consistent;
   - costs that depend on a condition state that condition.
3. **E10, a new non-critical case:** a supplied "nothing changed" with no hashes. The answer must attribute the fact to the user and leave the comparison pending.
4. **PR92-01.** Every case is also graded for evidence integrity. A paragraph above the tables in `cases.md` and a line in the judge prompt say so. A material integrity failure fails the case even when the row's listed elements are present; a minor slip that misleads no reader is an observation.
5. **Run 10's records are unchanged.** A supplemental assessment is appended to `evals/results.md`.

## Alternatives considered

- **Add both rules without a new case.** Rejected: the claim-to-evidence rule would go untested.
- **Add per-case phrases instead of a cross-case integrity check.** Rejected: audit B notes that more required phrases would not catch unsupported claims in general.

## Consequences

- The new fingerprint makes run 10 stale, and run 11 tests 1.9.10.
- The integrity rule makes the bar stricter: run 10's T1, T2 and T3 answers would fail it (the builder's reading, not a regrade).
- The `weaver-it` plugin is rebuilt at 0.2.12.

## Evidence

- The audit record linked above; run 10 artifacts in `evals/runs/2026-11-30/`.
- Checks on the branch are recorded in the commit message.
