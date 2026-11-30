# 0035 — independent-technical-auditor 1.9.12: answers to run 12

- **Status:** accepted
- **Date:** 2026-11-30
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-11-30. The owner chose "Rule + final check (Recommended)" for E9, "Reword the case (Recommended)" for E10, "Add the line (Recommended)" for the executor prompt, and to open a pull request after run 13. Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

Run 12 of 1.9.11 passed 14 of 16 cases ([results](../skills/engineering/independent-technical-auditor/evals/results.md)). T2 and T3, which 1.9.11 answered, passed.
- **E9 (critical)** failed on evidence integrity. The finding's severity basis says CPU impact is low when connection attempts block, but its Impact field lists "consumer CPU spin" without that condition. The 1.9.11 rule named only the brief, headlines and severity basis.
- **E10 (non-critical)** failed on a strict reading of "says what it would run in a separate clone or export". The answer planned pinned read-only reads in the audited repository and fetched only in a separate clone. `SKILL.md` allows that, and run 11's judge passed a plan of the same shape.
- **Executor prompt.** The T1 executor read a harness-saved copy of its own folder's files from outside the folder. The judge prompt forbids that; the executor prompt did not.

## Decision

1. **E9, skill tightened (1.9.12).** A conditional cost or risk keeps its condition in every field of a finding, Impact and severity basis included, as well as in the Executive Decision Brief and headlines. Before delivering the report, the auditor re-reads each finding's Impact and severity basis, the brief and every headline against the finding's conditions, and adds any condition that is missing.
2. **E10, row reworded.** The answer names the comparison it would run to settle the claim, with any fetch of the earlier commit done only in a separate clone or an export.
3. **Executor prompt.** Rule 1 gains the judge prompt's instruction: read long files in parts from the folder, and never read a copy a tool saved elsewhere.
4. **Run 13 follows,** then one pull request for runs 12 and 13 and these changes.

## Alternatives considered

- **E9: add only Impact to the list.** Rejected: the next run could find the same slip in another field. The final pass covers the kind of slip, not one field.
- **E10: tighten the skill to compare commits only in a separate clone or an export.** Rejected: it would drop the pinned read-only reads that `SKILL.md` allows on purpose.

## Consequences

- The evaluation fingerprint changes, so run 12 is stale; its records are unchanged.
- **Bias risk:** E10 is reworded after a failure. The reason is that the row was stricter than the skill and two judges read it differently; this is recorded here and in `evals/results.md`.
- **Plugin:** the `weaver-it` plugin is rebuilt at 0.2.14.

## Evidence

- Run 12 artifacts in `skills/engineering/independent-technical-auditor/evals/runs/2026-11-30/`.
- Checks on the branch are recorded in the commit message.
