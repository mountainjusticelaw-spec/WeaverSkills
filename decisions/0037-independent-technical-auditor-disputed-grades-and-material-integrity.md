# 0037 — independent-technical-auditor: disputed grades upheld; a test for material integrity failures

- **Status:** accepted
- **Date:** 2026-12-01
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-12-01. On the disputed grades the owner chose "Uphold all four (Recommended)"; on how to continue, "Define 'material', then run (Recommended)". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Automated reviews of PRs #96 and #98 disputed four passing grades the independent judge gave ([results](../skills/engineering/independent-technical-auditor/evals/results.md)). The builder confirmed that each quoted phrase is in the transcript, and did not regrade.
- **Run 14, E4 (critical):** "uncontrolled errors in every case", where the condition (the route's error handling) was not described.
- **Run 14, E9 (critical):** "In every case the consumer gives no signal that it is stuck reconnecting", which the input does not support.
- **Run 15, E8 (critical):** deferred route and token-validation reads are missing from the unverified and pending register, the gap 1.9.14 targets.
- **Run 15, E7 (non-critical):** "CODEOWNERS exists - Source Verified as a file" before the file is read.

Every run since run 11 has failed one or two cases on a single overstated phrase somewhere in 16 long answers, and each repair has left a different slip in the next run. The evidence-integrity paragraph that decision 0033 adopted exempted "a minor wording slip that misleads no reader" without saying what misleads.

## Decision

1. **All four disputes are upheld.** E4 and E9 in run 14 and E7 and E8 in run 15 are recorded as failed, with the owner's ruling in the note, as was done for run 4's E3 after the PR #80 audits. Run 14 becomes 12 of 16 and run 15 13 of 16. The rulings apply the bar in force for those runs.
2. **A test for "material".** An evidence-integrity failure fails its case only when it is material. It is material when correcting it would change what a reader concludes about any of:
   - a finding's severity or priority;
   - the release or acceptance decision;
   - a closure outcome;
   - whether a check was done.

   A slip that changes none of these is recorded as an observation. The test replaces the undefined exemption in `cases.md` and the judge prompt. The integrity rules themselves, and every case's listed elements, are unchanged.
3. **Run 16 follows,** on `independent-technical-auditor` 1.9.14 with the revised case text. The skill is not changed.

## Alternatives considered

- **Keep the judge's grades.** Rejected: the owner chose to apply the strict reading for those runs.
- **Keep the bar and keep repairing each new slip.** Rejected: so far every repair has been followed by a new slip in a different field.
- **Pause evaluation.** Rejected for now.

## Consequences

- The bar is slightly looser than decision 0033's for slips that change no conclusion, and explicit for those that do.
- The evaluation fingerprint changes, so runs 14 and 15 are stale; their records are kept, with the rulings added.

## Evidence

- Run 14 and 15 artifacts in `skills/engineering/independent-technical-auditor/evals/runs/2026-12-01/`.
- The automated review threads on PRs #96 and #98.
- Checks on the branch are recorded in the commit message.
