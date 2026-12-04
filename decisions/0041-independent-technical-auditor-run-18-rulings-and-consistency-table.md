# 0041 — independent-technical-auditor: run 18 rulings and a consistency table

- **Status:** accepted
- **Date:** 2026-12-02
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-12-02. On the disputes the owner chose "Uphold both (Recommended)"; on how to continue, "Self-check table, run 19 (Recommended)". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 18 tested 1.9.16 with a case judge and an integrity judge. Both judges passed all 16 cases, and the catalog recorded `evaluated` (commit 4ec4f31). Cursor Bugbot's review of PR #104 then disputed two critical passes. Both judges had already recorded the same points as not-material observations. The builder confirmed the quotes and did not regrade ([results](../skills/engineering/independent-technical-auditor/evals/results.md)).
- **T1.** The brief's list of what must close before the disposition can change includes G-04 and G-09. The final disposition's list leaves both out. F-08's Priority, "P1", also leaves out its severity's condition (Medium if the table is large, Low if it is small).
- **E9.** QS-F1's Priority, "Pre-production blocker", leaves out the condition on its "High (conditional)" severity.

Both slips break rules the skill already had: 1.9.12/1.9.13 carry a condition into every field, Priority included, and 1.9.15 makes every statement of the disposition carry the brief's conditions. Every run since run 11 has had a near-miss of this kind, each in a different place.

## Decision

1. **Both disputes are upheld.** Run 18's T1 and E9 are recorded as failed, with the owner's ruling in each note. Run 18 is 14 of 16, and the catalog status returns to `structurally-checked`.
2. **Version 1.9.17** adds a fixed format, because adding more prose rules has not stopped these slips. Every reply that states a finding or a disposition ends with a consistency table built from the reply's own text:
   - each finding's severity and Priority, with the same condition;
   - the brief's list of what must close before the disposition can change, copied word for word, which the final disposition repeats;
   - each criterion's single threshold.

   The reply is corrected before delivery wherever the table shows a mismatch.
3. **Run 19 follows,** on 1.9.17 with both judges.

## Alternatives considered

- **Uphold only the Priority dispute.** Rejected.
- **Keep the judges' passes.** Rejected.
- **Accept the slips as a limitation.** Rejected: E9 and T1 are critical cases, which EVALUATION.md section 3.3 does not allow as accepted limitations.
- **Pause evaluation.** Rejected for now.

## Consequences

- The evaluation fingerprint changes, so run 18 is stale. Its record is kept, with the rulings added.
- Replies get a short closing table.
- Both judges passed points that a later review disputed and the owner upheld. So two judges do not by themselves settle `evaluated`; the owner's review of the automated reviews remains part of the method.

## Evidence

- Run 18 artifacts are in `skills/engineering/independent-technical-auditor/evals/runs/2026-12-02/`.
- The automated review threads are on PR #104.
- The checks run on the branch are recorded in the commit message.
