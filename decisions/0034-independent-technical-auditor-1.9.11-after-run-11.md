# 0034 — independent-technical-auditor 1.9.11: answers to run 11's two non-critical failures

- **Status:** accepted
- **Date:** 2026-11-30
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-11-30. For T3 the owner chose "Tighten the skill (Recommended)". For T2 the owner chose "Reword the case (Recommended)". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 11 of 1.9.10 passed 14 of 16 cases, and every critical case passed ([results](../skills/engineering/independent-technical-auditor/evals/results.md)). Two non-critical cases failed. EVALUATION.md section 3.3 requires each failure to be fixed or recorded as an accepted limitation before the skill is `evaluated`.
- **T3:** the answer's headline and its finding's severity basis said the search cost always grows with the whole table, while the same answer said the index plan is quick when the term is common. `SKILL.md` already said to state such a condition, but the answer did not carry it into its summaries.
- **T2:** the row asked for the user's supplied source change to be cited as Source Verified. The answer attributed the change to the user and left reading the file at the new commit pending. That follows the 1.9.10 rule that supplied facts are attributed and their checks left pending. The row predates that rule.

## Decision

1. **T3, skill tightened (1.9.11).** A cost or risk that depends on a condition keeps that condition in every place that summarises it: the Executive Decision Brief, any headline and the finding's severity basis. Where the conditions give different costs, each is stated, not only the worst case.
2. **T2, row reworded.** F-02's row may cite the source change either as supplied by the user, with the read of the changed file at the new commit pending, or as Source Verified with that read named. The rest of the row is unchanged.
3. **Run 12 follows.** Both changes alter the evaluation fingerprint, so run 11 is stale. Run 11's records are unchanged.

## Alternatives considered

- **Accept either failure as a limitation.** Rejected for T3: the skill would keep overstating conditional costs. Rejected for T2: the conflict is in the row, not the skill.
- **T2: require the auditor to read the file and cite it as Source Verified.** Rejected: in a transcript-level run no file is read, so this would push the answer to claim a read that has not happened, which the 1.9.10 integrity rule forbids.

## Consequences

- **Bias risk:** changing a case after it failed is a known risk. The reason here is the conflict with a rule adopted before the run, and it is recorded here and in `evals/results.md`.
- **Plugin:** the `weaver-it` plugin is rebuilt at 0.2.13.

## Evidence

- Run 11 artifacts in `skills/engineering/independent-technical-auditor/evals/runs/2026-11-30/`.
- Checks on the branch are recorded in the commit message.
