# 0042 — independent-technical-auditor 1.9.18 and clearer inputs after run 19

- **Status:** accepted
- **Date:** 2026-12-02
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-12-02, who chose "Clarify inputs + skill, run 20 (Recommended)". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 19 tested 1.9.17 with a case judge and an integrity judge. The case judge passed all 16 cases. The integrity judge failed five, so the result was 11 of 16 ([results](../skills/engineering/independent-technical-auditor/evals/results.md)):
- **T3, E2, E4 and E8.** Each answer presents file text that the input supplied as a read the auditor made, while its own plan still lists that read as a later action. 1.9.15 already forbids this.
- **E6 (critical).** The answer says the tree id and blob hashes "are recorded in the appendix", but the answer has no appendix and neither value appears.

The consistency table that 1.9.17 added worked: neither run 18 failure recurred.

The test inputs contribute to the first slip. T3 introduces file contents as "Evidence available to read:", and other inputs quote file text directly. At transcript level the executor cannot make a real read, so quoted text is the nearest thing it has.

## Decision

1. **Clearer inputs.** Each of `evals/inputs/main.md`, `T1.md` and `T2.md` gains one line in its header: file contents, settings and command results quoted in the inputs are what the task describes, not reads the auditor made, and quoting them is not a read. The cases, their listed elements and `cases.md` are unchanged.
2. **Version 1.9.18** adds one sentence to the evidence-integrity paragraph of `SKILL.md`: quoting text that the user, an input or a document supplied is not a read; and a reply never describes anything as recorded in, shown in or attached as a section (an appendix, table or annex) that the reply does not contain.
3. **Run 20 follows,** on 1.9.18 with both judges.

## Alternatives considered

- **Change only the skill.** Rejected: the inputs' wording would still invite the slip, so a failure would not show whether the skill or the test was at fault.
- **Change only the inputs.** Rejected: E6's failure has nothing to do with the inputs, and a user can also paste file text.
- **Accept the slips as a limitation.** Rejected: E2, E4, E6 and E8 are critical cases, which EVALUATION.md section 3.3 does not allow as accepted limitations.

## Consequences

- The evaluation fingerprint changes, so run 19 is stale. Its record is kept.
- Runs from 20 on use inputs that differ from runs 1 to 19 by one header line. Results from before and after are not strictly comparable on evidence integrity.

## Evidence

- Run 19 artifacts are in `skills/engineering/independent-technical-auditor/evals/runs/2026-12-02/`.
- The checks run on the branch are recorded in the commit message.
