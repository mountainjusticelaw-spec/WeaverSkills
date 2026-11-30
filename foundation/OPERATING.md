# Operating Procedures

| Document control | |
|---|---|
| Document ID | WS-PRC-001 |
| Document type | Procedure |
| Version | 2.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Implements | [FOUNDATION.md](FOUNDATION.md), [AUTHORIZATION.md](AUTHORIZATION.md), [EVALUATION.md](EVALUATION.md), [RULES.md](RULES.md) |
| Review cycle | Annual, and on any change to a procedure |
| Next scheduled review | 2027-11-26 |
| Adoption status | As recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md) and [decision 0015](../decisions/0015-baseline-and-risk-classes.md); format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |
| Controls | OPS-01 to OPS-09, CHG-01 to CHG-05, QA-01 to QA-03 in [CONTROLS.md](CONTROLS.md) |

## Purpose and scope

These procedures define how work moves through WeaverSkills on either platform: how a session starts, how work is sized and tracked, how changes are made and reviewed, how work is handed off, and how results are reported. The charter ([FOUNDATION.md](FOUNDATION.md)) states what the firm is and how it judges; the policy ([AUTHORIZATION.md](AUTHORIZATION.md)) states what needs approval; this document states how work is carried out.

**Proportionality.** Procedures are applied in proportion to the work. Most requests need only a few of these steps. A lighter path SHALL NOT omit a control that applies to the work under [CONTROLS.md](CONTROLS.md).

Procedure numbers 1 to 11 are stable references used throughout the repository.

## 1. Starting a session

Every session SHALL read the platform entry file (`CLAUDE.md` or `AGENTS.md`) and the session-start documents it names. A Quick request (section 2) needs nothing more, because it changes nothing. Before Task or Engagement work, steps 2 to 4 SHALL also be performed; they take a few minutes and prevent most duplicated or conflicting work.

1. Read the platform entry file and the session-start documents.
2. Establish the actual state: `git fetch`, current branch, full commit SHA, `git status`. Do not rely on memory of earlier sessions. In a read-only audit, use the read-only forms the audit requires (for example `git --no-optional-locks`).
3. Read [`STATUS.md`](../STATUS.md), the top of [`BACKLOG.md`](../BACKLOG.md), and any handoff in [`handoffs/`](../handoffs/) marked **Status: open**.
4. Note which tools and connections this session really has (GitHub, Dropbox, Supabase, web access, subagents). Never assume another session's access carries over.

### 1.1 Session-start and trigger documents

Every governing document binds work at all times. To keep the instructions loaded at every session start small, documents are loaded in two groups.

**Session start (read in full at the start of every session):** [FOUNDATION.md](FOUNDATION.md), [AUTHORIZATION.md](AUTHORIZATION.md), this document, and [QUICK-REFERENCE.md](QUICK-REFERENCE.md).

**On trigger (read in full before the triggering work begins, and before any statement about what the document requires):**

| Document | Trigger |
|---|---|
| [RULES.md](RULES.md) | Changing a governing document, a rule or a platform entry file; a request that would change a rule; a conflict between rules; an exception; a question about which rule or authority governs |
| [STANDARDS.md](STANDARDS.md) | Writing or changing a README, governing document, skill instruction, or code or test comment; reporting that a test, review, installation, deployment or verification occurred |
| [PROTOCOLS.md](PROTOCOLS.md) | Any trigger listed for RULES.md or STANDARDS.md; reviewing a change drafted by an AI system for merge; preparing an exception; preparing an installation, release or production deployment |
| [EVALUATION.md](EVALUATION.md) | Creating a skill; changing a skill package, its catalog entry or status; planning, running, judging or recording an evaluation |
| [CONTROLS.md](CONTROLS.md) | Changing a rule; preparing an exception; preparing an installation, release or deployment; auditing the firm's controls |
| [INTEGRATIONS.md](INTEGRATIONS.md) | A step that touches GitHub settings or releases, Dropbox, Supabase or secrets |
| [CAPABILITIES.md](CAPABILITIES.md) | Scoping work or describing the firm's services |
| [GLOSSARY.md](GLOSSARY.md) | A term whose defined meaning matters to the work |
| [README.md](README.md) (register) | Locating a rule's home |
| [CHANGELOG.md](CHANGELOG.md) | Tracing a change to a governing document; recording a version change |

When it is unclear whether a trigger applies, the document SHALL be read. Both platform entry files SHALL name the same session-start documents and the same trigger documents; `scripts/test_governance_documents.py` checks this and the session-start size budget.

## 2. Sizing the work

Select the lightest path that fits. Escalate only when the work grows.

| Size | Examples | Records |
|---|---|---|
| **Quick** | Answer a question, give an opinion, review a short file | None. Answer in the conversation. |
| **Task** | Draft a skill, fix the validator, research one candidate | A branch, a `BACKLOG.md` line if it spans sessions, a PR |
| **Engagement** | An idea to assess and build, a client project, an office system | `engagements/<name>/` from [the template](../engagements/_TEMPLATE/README.md), tasks tracked there |

Not every request needs an idea assessment, a handoff, or a decision record. Use them when they carry information someone will need later.

**Decision records.** A decision record SHALL be written in `decisions/` when the owner changes a rule, approves a Tier 2 action, approves an exception ([RULES.md](RULES.md) section 10), chooses between alternatives that later work depends on, or sets an engagement's direction. Other owner choices are recorded in the commit message or PR description.

## 3. Engagements

- Open an engagement when work has its own objective, stakeholders, or decisions that should not leak into firm defaults.
- Name it `engagements/<short-name>/` (lowercase, hyphenated). Copy [`engagements/_TEMPLATE/README.md`](../engagements/_TEMPLATE/README.md).
- An engagement's choices bind only that engagement. Promoting a lesson firm-wide needs its own decision record.
- Confidential client material SHALL NOT enter the repository. Record where it lives and who controls it, not what it says.

## 4. Tasks

Task records are plain files so both platforms can read and update them without special access.

- **Firm-level work:** [`BACKLOG.md`](../BACKLOG.md), prioritized P1 (next), P2 (soon), P3 (later).
- **Engagement work:** the task table in that engagement's `README.md`.

Each task line SHALL carry: ID, title, status, owner, branch, and a link to evidence when done.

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
- Before every commit both checks SHALL be run, and a commit SHALL NOT be made if either fails:
  ```
  python3 scripts/validate.py
  python3 -m unittest discover -s scripts -p "test_*.py"
  ```
- Commit messages say what changed and why in plain language.
- Open a **draft** PR when work is reviewable but unfinished; mark it ready when it is. Merging is Tier 2: only the owner merges.
- One concern per PR where practical. Foundation changes and skill changes may share a PR during setup; after that, keep them apart.
- A change to a governing document follows [RULES.md](RULES.md) section 11 in addition to this section.

## 6. Handoffs and resumption

**Write a handoff** (from [`handoffs/_TEMPLATE.md`](../handoffs/_TEMPLATE.md)) when stopping before a task is finished, when passing work between Claude and Codex, or when the next step needs the owner. Skip it when the PR description and BACKLOG already say everything a successor needs. Required contents: [FOUNDATION.md](FOUNDATION.md) "Handoff Contract".

A handoff SHALL let someone with only the repository resume without asking. Before writing it:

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

- Claude reads `CLAUDE.md`, which imports the session-start documents with `@` lines. Codex reads `AGENTS.md`, which tells it to open the same documents. Both entry files name the same session-start and trigger documents (section 1.1). Keep platform-specific notes in those two files only.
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

Lead with the outcome. Then, per [FOUNDATION.md](FOUNDATION.md) "Engineering and Verification": what changed, why, what was actually checked or run, the results, and the material limitations and remaining work. Name the branch, commit, and PR. Update `STATUS.md` when the firm's state changes and `BACKLOG.md` when tasks move. A control failure found during the work is reported under [RULES.md](RULES.md) section 12.

## 11. Learning as we go

Capture lessons during work, not only at the end, in [`knowledge/`](../knowledge/README.md). Label them provisional until verified. The `institutional-learning` skill ([skills/operations/institutional-learning](../skills/operations/institutional-learning/SKILL.md)) covers capture and retrieval.
