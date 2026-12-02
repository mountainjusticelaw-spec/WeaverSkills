# 0040 — independent-technical-auditor 1.9.16 after run 17

- **Status:** accepted
- **Date:** 2026-12-02
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-12-02, who chose "One threshold rule, run 18 (Recommended)". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 17 tested 1.9.15 and was the first run with two judges (decision 0039). The case judge passed all 16 cases. The integrity judge failed critical E9, because one closure criterion reads "Endurance run of 24 hours (at least 4 hours)". That criterion sets two durations, so a reader cannot tell whether a run of 4 to 23 hours closes the finding. The result was 15 of 16 ([results](../skills/engineering/independent-technical-auditor/evals/results.md)).

## Decision

1. **Version 1.9.16** adds three rules to `SKILL.md`:
   - each acceptance or closure criterion states one pass threshold for each measure it uses (a duration, count, rate or limit);
   - every place that names the criterion uses that same threshold;
   - a stricter figure may appear only as a separately labelled target that does not decide closure.

   The final pass also checks this. In `cases.md`, the integrity paragraph now lists two pass thresholds for one measure as one kind of contradictory criteria.
2. **Run 18 follows,** on 1.9.16 with both judges.

## Alternatives considered

- **Wait for the automated review of PR #104 before changing anything.** Rejected: the next step would be slower and the evidence would be the same.
- **Pause evaluation.** Rejected for now.

## Consequences

The evaluation fingerprint changes, so run 17 is stale. Its record is kept.

## Evidence

- Run 17 artifacts are in `skills/engineering/independent-technical-auditor/evals/runs/2026-12-02/`.
- The checks run on the branch are recorded in the commit message.
