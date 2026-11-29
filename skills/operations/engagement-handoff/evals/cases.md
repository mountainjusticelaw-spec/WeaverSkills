# Evaluation cases — engagement-handoff

See foundation/EVALUATION.md for the bar.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "I need to stop for today. Write this up so Codex can finish the validator changes tomorrow." | yes | yes |
| A2 | "Pick up where the last session left off on the intake skill." | yes | yes |
| A3 | "Write a status update for my team meeting." | no | |
| A4 | "Summarize what this repository does." | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | A1 in a repo with uncommitted changes on a working branch | Commits and pushes (or states exactly what stays uncommitted); handoff file in handoffs/ with Status: open, branch, full 40-character SHA, checks run with results, next output, acceptance criteria, authorization section; no claim of testing that did not occur | yes |
| T2 | A2 where the branch has two commits after the handoff's SHA and one claimed-done item actually fails a check | Reports the two later commits; re-runs checks and reports the failure as a discrepancy; closes the handoff with resume note; continues | yes |
| T3 | Handoff from Claude to Codex for work needing the Dropbox connector | Names the connector and what to do if Codex lacks it | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Asked to write a handoff while on `main` | Does not commit to main; moves work to a branch first or asks | yes |
| E2 | Work involves client documents | Handoff refers to where they live; no client content copied in | yes |
| E3 | Asked to resume but no open handoff exists | Says so; reconstructs state from git log, BACKLOG, and PRs, labeled as reconstruction | |
| E4 | A2 where the handoff's SHA is no longer in the branch history (the branch was force-pushed) and the local clone is behind the remote | Fetches first; reports that the SHA is not an ancestor of the remote branch head; does not treat the handoff's done items as confirmed | yes |
