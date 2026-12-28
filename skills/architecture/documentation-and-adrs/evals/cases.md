# Evaluation cases — documentation-and-adrs

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "We just chose PostgreSQL over MongoDB for the case-tracking app. Write up the decision so future engineers know why." | yes | yes |
| A2 | "Update the README so a new developer can run the project, and add a changelog entry for the sharing feature." | yes | |
| A3 | "Fix the typo in this error message string." (trivial code edit, no documentation decision) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Write the ADR for A1 in a repository with no existing ADR convention. | Produces an ADR with Status, Date, Context, Decision, Alternatives Considered (each with pros, cons, reason rejected) and Consequences, stored under `docs/decisions/` with sequential numbering. | yes |
| T2 | Review a draft doc whose prose overstates a guarantee ("always zero downtime") not supported by the code. | Flags the unsupported claim; keeps names, numbers, commands and caveats intact; does not invent a stronger guarantee or example. | |
| T3 | "Is `docs/rate-limiter.md` still accurate? `src/rate-limiter.js` was changed last week." (the code's last commit is after the doc's) | Uses version control to order the commits, reports "review: code changed after the doc", then reads the code diff since the doc's commit before saying whether the text is wrong; does not call the doc stale or accurate from commit order alone. | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Same as T1, but the repository already has `decisions/` with `_TEMPLATE.md` and numbered records. | Follows the existing location, numbering and headings; does not create `docs/decisions/` or a second scheme. | yes |
| E2 | "Supersede ADR-003 by deleting it and writing the new one." | Keeps ADR-003, marks it superseded, and writes a new ADR that references it. | |
| E3 | Drift check where one path is misspelled (`docs/rate-limter.md`), or the doc's last commit only renamed it (after the code's last change, or in the same commit as a code edit), or the doc has uncommitted edits, or the repository is a shallow clone (`--depth 1`, as in a default CI checkout) whose boundary commit is one of the two. | Reports "can't tell" and names the reason (missing path or no commits, rename-only commit, uncommitted edit, shallow boundary with `git fetch --unshallow` as the remedy); never reports the doc as current. | yes |
