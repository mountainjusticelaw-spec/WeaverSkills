# Operating Method

Version 1.2.0. History: [CHANGELOG.md](CHANGELOG.md). Which items the owner has adopted: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md).

How work moves through WeaverSkills on either platform. [FOUNDATION.md](FOUNDATION.md) defines firm identity and judgment principles; [AUTHORIZATION.md](AUTHORIZATION.md) defines Tier 1/Tier 2 authority, information classes, and skill risk classes; [RULES.md](RULES.md) defines policy precedence, incorporation-versus-adoption rules, and exception governance; [STANDARDS.md](STANDARDS.md) governs documentation, comments, evidentiary hygiene, and AI-authored text; [PROTOCOLS.md](PROTOCOLS.md) defines standard operating procedures; this file governs session startup, work sizing, task tracking, branches, handoffs, and reporting. Record-keeping scales to task scope and risk, provided no applicable authorization, attribution, or evidentiary control is bypassed.

## 1. Starting a session

Every session reads the platform entry file (`CLAUDE.md` or `AGENTS.md`) and the foundation it points to. A Quick request (section 2) needs nothing more, because it changes nothing. Before Task or Engagement work, also do steps 2 to 4; they take a few minutes and prevent most duplicated or conflicting work.

1. Read the platform entry file and the foundation.
2. Establish the actual state: `git fetch`, current branch, full commit SHA, `git status`. Do not rely on memory of earlier sessions.
3. Read [`STATUS.md`](../STATUS.md), the top of [`BACKLOG.md`](../BACKLOG.md), and any handoff in [`handoffs/`](../handoffs/) marked **Status: open**.
4. Note which tools and connections this session really has (GitHub, Dropbox, Supabase, web access, subagents). Never assume another session's access carries over.

## 2. Sizing the work

Pick the lightest path that fits. Escalate only when the work grows.

| Size | Examples | Records |
|---|---|---|
| **Quick** | Answer a question, give an opinion, review a short file | None. Answer in the conversation. |
| **Task** | Draft a skill, fix the validator, research one candidate | A branch, a `BACKLOG.md` line if it spans sessions, a PR |
| **Engagement** | An idea to assess and build, a client project, an office system | `engagements/<name>/` from [the template](../engagements/_TEMPLATE/README.md), tasks tracked there |

Not every request needs an idea assessment, a handoff, or a decision record. Use them when they carry information someone will need later.

**Decision records.** Write one in `decisions/` when the owner changes a rule, approves a Tier 2 action, chooses between alternatives that later work depends on, or sets an engagement's direction. Record other owner choices in the commit message or PR description.

## 3. Engagements

- Open one when work has its own objective, stakeholders, or decisions that should not leak into firm defaults.
- Name it `engagements/<short-name>/` (lowercase, hyphenated). Copy [`engagements/_TEMPLATE/README.md`](../engagements/_TEMPLATE/README.md).
- An engagement's choices bind only that engagement. Promoting a lesson firm-wide needs its own decision record.
- Confidential client material never enters the repository. Record where it lives and who controls it, not what it says.

## 4. Tasks

Task records are plain files so both platforms can read and update them without special access.

- **Firm-level work:** [`BACKLOG.md`](../BACKLOG.md), prioritized P1 (next), P2 (soon), P3 (later).
- **Engagement work:** the task table in that engagement's `README.md`.

Each task line carries: ID, title, status, owner, branch, and a link to evidence when done.

| Status | Meaning |
|---|---|
| `open` | Not started; anyone may claim it |
| `active` | Claimed; owner and branch filled in |
| `blocked` | Waiting on something named in the line (usually an owner decision) |
| `done` | Finished; links to the PR, commit, or record that shows it |
| `dropped` | Deliberately not done; one-line reason |

**Claiming:** set status `active`, owner (`claude`, `codex`, or `owner`), and branch in the first commit on the working branch. If two branches claim the same task, the one merged first keeps it; the other reconciles.

**Numbering.** Before giving a new BACKLOG item or decision record its number, run `git fetch origin` and take the next number not used on `main` or on any remote branch (`git ls-tree -r --name-only` over `git branch -r` lists the files). If two branches still collide, the one merged second renumbers its record.

GitHub Issues may replace this later if both platforms can reliably reach them (see BACKLOG).

## 5. Branches, commits, and pull requests

- Branch name: `<type>/<short-topic>` where type is `skill`, `fix`, `docs`, `research`, `engagement`, or `foundation`. Harness-assigned session branches (for example `claude/<topic>-<id>`) are accepted as-is; see [decision 0002](../decisions/0002-operating-conventions.md).
- Before every commit run both checks; do not commit if either fails:
  ```
  python3 scripts/validate.py
  python3 -m unittest discover -s scripts -p "test_*.py"
  ```
- Commit messages say what changed and why in plain language.
- Open a **draft** PR when work is reviewable but unfinished; mark it ready when it is. Merging is Tier 2: only the owner merges.
- One concern per PR where practical. Foundation changes and skill changes may share a PR during setup; after that, keep them apart.

## 6. Handoffs and resumption

**Write a handoff** (from [`handoffs/_TEMPLATE.md`](../handoffs/_TEMPLATE.md)) when stopping before a task is finished, when passing work between Claude and Codex, or when the next step needs the owner. Skip it when the PR description and BACKLOG already say everything a successor needs.

A good handoff lets someone with only the repository resume without asking. Before writing it:

1. Commit and push, or state exactly what is uncommitted and why.
2. Record the branch and full SHA the handoff describes.
3. List what was actually run and the results, not what was intended.

**Resume from a handoff:**

1. Read it fully, then compare its recorded SHA with the branch head (`git log <sha>..HEAD`). Anything after the SHA happened after the handoff was written.
2. Re-run the checks. Treat the handoff's claims as source-reported until you confirm them.
3. Reconcile differences; if the handoff and the repository disagree, the repository wins and you note the discrepancy.
4. Set the handoff to **Status: closed** with a one-line note of who resumed and at what SHA, then continue the work.

The `engagement-handoff` skill ([skills/operations/engagement-handoff](../skills/operations/engagement-handoff/SKILL.md)) walks through both directions.

## 7. Working across Claude and ChatGPT/Codex

**What synchronizes:** only what is committed and pushed to GitHub.

**What does not:** conversations, platform memories, connector authorizations, local files, environment secrets, installed tools, and scheduled tasks. If the other platform needs it, it goes in a repository file (without credentials).

**Platform differences to expect:**

- Claude reads `CLAUDE.md`, which imports the foundation with `@` lines. Codex reads `AGENTS.md`, which tells it to open the same files. Keep platform-specific notes in those two files only.
- Both platforms support `SKILL.md` packages. Write skills platform-neutral: no platform-specific tool names in the method; put anything platform-specific in a short "Platform notes" section.
- Connectors differ by platform and by session. Name the connector a step needs and say what to do if it is missing.

**Concurrency:** one active owner per task, separate branches, and no simultaneous edits to the same file on two branches without saying so in BACKLOG.

## 8. Using multiple agents

Optional. Use subagents or a second platform when they add depth (specialist research), parallelism (independent candidates), context separation (a reviewer who has not seen the build), or independent verification.

- A role prompt does not make a reviewer independent. Independence requires that the judge did not build the thing and does not inherit the builder's context.
- Record who judged what in evaluation results, per [EVALUATION.md](EVALUATION.md).
- Synthesize agent outputs into one result. Investigate disagreements with evidence; surface the ones that need the owner.

## 9. Evidence labels

Use these labels in research notes, assessments, inspection records, and lessons, so readers know how much weight each statement bears. The firm's audit skills use five evidence classes of their own; [GLOSSARY.md](GLOSSARY.md) shows how they correspond to these:

| Label | Use when |
|---|---|
| **Verified** | We checked it directly against a primary source, or ran it, and say how |
| **Source-reported** | A source says so; we have not confirmed it |
| **Assumption** | We are proceeding as if true; state what would change if false |
| **Estimate** | A quantity we derived; show the basis and range |
| **Judgment** | Professional opinion; give the reasoning |
| **Open question** | Unresolved; say who or what could resolve it |

## 10. Finishing and reporting

Lead with the outcome. Then, per FOUNDATION "Engineering and Verification": what changed, why, what was actually checked or run, the results, and the material limitations and remaining work. Name the branch, commit, and PR. Update `STATUS.md` when the firm's state changes and `BACKLOG.md` when tasks move.

## 11. Learning as we go

Capture lessons during work, not only at the end, in [`knowledge/`](../knowledge/README.md). Label them provisional until verified. The `institutional-learning` skill ([skills/operations/institutional-learning](../skills/operations/institutional-learning/SKILL.md)) covers capture and retrieval.
