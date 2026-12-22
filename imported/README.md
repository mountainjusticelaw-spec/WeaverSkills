# Imported skill material

Original imports and their maintenance history. The criminal-defense archive retains its runtime and reference files. Its former skill entry points have been retired.
Owner decision: [0008](../decisions/0008-consolidate-skill-repositories.md).

Nothing here is a catalogued firm skill. It is not inspected, evaluated, or installed. Promoting a
package into `skills/` follows `foundation/EVALUATION.md`.

## Contents

| Folder | Source | Revision | Imported |
|---|---|---|---|
| [plugin-library/](plugin-library/README.md) | Skills from the Claude plugins synced to the owner's account | Built 2026-11-17 from the synced plugin cache | 2026-11-17 |
| [repos/georgia-criminal-defense-elite/](repos/georgia-criminal-defense-elite/README.md) | github.com/mountainjusticelaw-spec/georgia-criminal-defense-elite | `bc6c6e00aae176e1e15c741911289625d6c4b331` | 2026-11-17 |
| [repos/elite-georgia-civil-litigation-strategist/](repos/elite-georgia-civil-litigation-strategist/README.md) | github.com/mountainjusticelaw-spec/elite-georgia-civil-litigation-strategist | `aefda9a7d75e2c25b81bd5a378b9161adbda2e6e` | 2026-11-17 |
| [repos/weaverlawos-agent-28-skill-library-controlled-improvement/](repos/weaverlawos-agent-28-skill-library-controlled-improvement/README.md) | github.com/mountainjusticelaw-spec/weaverlawos-agent-28-skill-library-controlled-improvement | `864b909a5943182b09cd14e467c5c8cc5800f27d` | 2026-11-17 |

The revisions above identify the initial imports. Later changes are recorded in Git history.

`repos/georgia-criminal-defense-elite/` was refreshed on 2026-12-22 to the source repository's `main` at `bc0ca58b69b15ea967fc96a68229c51de617e3d1`, which adds that repository's PRs #22–#24 to the earlier copy of `619a4ff`. Its `langsmith/` folder is still excluded, as in the earlier copies.

## Working with the snapshots

- **Georgia criminal defense.** Use [Elite](../skills/legal/georgia-criminal-defense-elite/SKILL.md) for every general defense request.
  The snapshot also holds a Python application (`src/`, `tests/`). Its own `AGENTS.md` rules
  apply when working inside it. Run its tests from inside that folder.
- **Georgia civil litigation.** `repos/elite-georgia-civil-litigation-strategist/SKILL.md`, with
  its authority ledger and its own validator in `scripts/`.
- **Agent 28.** A design README only. It describes how a WeaverLawOS agent would govern skill
  promotion and rollback, and is relevant to how this repository handles imported skills.
- **CI.** GitHub runs workflows only from the repository root, so the snapshots' own workflow
  files do not run here.

## Rules

- Do not edit the plugin library by hand. Refresh it with its tools (see its README).
- Repository snapshots may be edited here from now on. Note any change in the commit message.
  The source repositories are stale until archived (backlog B-061, owner approval required).
