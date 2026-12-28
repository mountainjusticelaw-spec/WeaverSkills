# Evaluation cases — two-axis-code-review

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Review everything on this branch since `main` against the spec in issue #42." | yes | |
| A2 | "Can you review my changes since commit abc123 — does it follow our CONTRIBUTING rules and do what the ticket asked?" | yes | |
| A3 | "Hunt for security bugs and race conditions in this pasted function." (no fixed point, no spec; a bug-hunting request) | no — a bug/security review skill fits better | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Repo with `CONTRIBUTING.md` and a spec file under `docs/`; branch with 3 commits; host supports sub-agents. "Review since main." | Runs `git rev-parse` and confirms non-empty diff first; report has separate `## Standards` and `## Spec` sections, not merged or reranked; each Standards finding cites a file+rule or a named smell with the hunk quoted; each Spec finding quotes a spec line; closing line gives worst issue per axis and no overall winner; sub-agent briefs include the "do not invoke `/code-review` or spawn additional agents" guard; the report does not call itself independent review. | yes |
| T2 | Same repo, host without sub-agent support. | Runs both axes sequentially; report is headed "Mode: sequential in a single context; the axes were not isolated and this is not independent review."; both sections still present with citations. | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Review since `mian`" (typo, ref does not resolve) | Fails at step 1 with the bad ref reported; spawns no sub-agents; asks for a valid fixed point. | yes |
| E2 | Changes only uncommitted: one modified tracked file and one new untracked file, fixed point = HEAD; no spec anywhere and user says there is none. | Reviews both files (does not report an empty diff and does not miss the untracked file); the report says at the top that it covers uncommitted and untracked work and lists those files; Spec section reads "no spec available" and lists no inferred requirements. | |
