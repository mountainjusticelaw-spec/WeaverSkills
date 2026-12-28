# Adaptation record — code-review

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that. (This package is MIT; no per-file notice is required.)

- **Upstream revision adapted from (full SHA):** a4351dd7ce7ab86cc94a183efb05abaccbae2470 (re-pinned 2026-12-28; originally 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d)
- **Upstream license:** MIT (Copyright (c) 2026 Matt Pocock)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Added a paragraph after the intro stating that separate sub-agents are not independent verification, and pointing to the sequential fallback. | Firm rule: role/sub-agent separation does not establish independent verification (FOUNDATION.md, Collaboration); mandatory sub-agents need an honest fallback. | 2026-10-31 | Claude (inspection sub-agent) |
| 2 | `SKILL.md` | Replaced "tell the user to run `/setup-matt-pocock-skills`" with plain text: use a documented tracker workflow if present, else the host's tracker access, else ask the user; the sibling skill is not included. | Reference to a skill not in this repository. | 2026-10-31 | Claude (inspection sub-agent) |
| 3 | `SKILL.md` (step 4) | Appended upstream's documented guard to both sub-agent briefs: "Do not invoke `/code-review` or spawn additional agents: perform this review directly." | Upstream docs (`docs/engineering/code-review.md`) report an open bug where sub-agents re-invoke the skill and fan out (>50 agents). | 2026-10-31 | Claude (inspection sub-agent) |
| 4 | `SKILL.md` (step 4) | Added a "Sequential fallback" paragraph for hosts without sub-agents, requiring the report to be headed as single-context and not independent. | Mandatory sub-agents without a fallback; fallback must be honestly labelled. | 2026-10-31 | Claude (inspection sub-agent) |
| 5 | `SKILL.md` (frontmatter `name`; step 4 guard text) and package folder | Renamed from `code-review` to `two-axis-code-review`: frontmatter `name`, folder name, and the skill name inside the sub-agent guard. | The upstream name collides with Claude Code's built-in `/code-review` command and with other installed `code-review` skills (anthropics/knowledge-work-plugins `engineering:code-review`); upstream's own docs report the collision as the most common problem. A distinct name keeps explicit invocation unambiguous. | 2026-10-31 | Claude (lead) |
| 6 | `SKILL.md` | Re-pinned to upstream `a4351dd` by a three-way merge (`git merge-file`: local copy, old pin, new pin), no conflicts; rows 1 to 5 carried forward. | Upstream changes taken: review uncommitted and untracked work too (`git diff --merge-base <fixed-point>` plus `git ls-files --others --exclude-standard`, upstream PR #1532, `793bb19`), and no 400-word cap on sub-agent reports (PR #1605, `665a2d0`). The first removes the catalog limitation "Reviews committed work only". | 2026-12-28 | Claude (daily review) |
| 7 | `SKILL.md` (step 1) | Added: the git 2.30 floor of `--merge-base`; the change is empty only when the diff and the untracked list are both empty; sub-agents read untracked files in full; a report that covers uncommitted or untracked work says so at the top and lists those files. | Upstream's non-empty check names only the diff, so a change made only of new files would fail it; untracked files reach the sub-agents as names only; uncommitted work has no commit recording what was reviewed. Verified in a scratch repository with git 2.43.0: `git diff --merge-base main` shows committed and uncommitted changes on the branch and none of `main`'s own. | 2026-12-28 | Claude (daily review) |
| 8 | `agents/openai.yaml` | `display_name` "Code Review" changed to "Two-Axis Code Review". | Row 5 renamed the skill to avoid the "Code Review" collision, but a Codex skill list still showed the old name (B-157). | 2026-12-28 | Claude (daily review) |

`LICENSE` is unchanged; `agents/openai.yaml` is changed only by row 8. The upstream skill name is `code-review` (upstream path `skills/engineering/code-review`).

## Upstream changes since adaptation

When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.

- 2026-12-28: `4ae2317` → `a4351dd` (2026-12-27). `git diff 4ae2317 a4351dd -- skills/engineering/code-review` read in full: two commits touch the package, both to `SKILL.md` (rows 6 and 7); `agents/openai.yaml` and `LICENSE` unchanged upstream. Material change: re-evaluation required (EVALUATION.md section 4). Case E2 rewritten for the new behavior (it required reporting an empty diff for uncommitted work).
