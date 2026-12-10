---
name: engagement-handoff
description: Write a handoff that lets another agent, platform, or later session resume unfinished work from the repository alone, or resume work from an existing handoff by verifying its claims against the actual repository state and reconciling differences. Covers objective, scope, decisions, exact branch and commit, work done with evidence, open questions, next output, acceptance criteria, and applicable authorization. Use when pausing or stopping before work is finished, passing work between Claude and ChatGPT or Codex, ending a long session, or when asked to pick up, continue, or resume earlier work.
---

# Engagement Handoff

## Purpose

Work moves between Claude, ChatGPT/Codex, and later sessions. Their conversations, memories, and environments do not synchronize; only what is committed to the shared repository does. A handoff closes that gap so the next agent can continue without repeating work or guessing.

## When to use

- **Write**: stopping before a task is done; passing work to the other platform; the next step needs the owner; a long session is ending.
- **Resume**: asked to continue, pick up, or finish earlier work; an open handoff exists for the area you are about to touch.

## When not to use

- The work is finished and its PR description says everything a reader needs.
- A one-line status update would do: update the task line instead.

## Write mode

### 1. Make the state real

Run the repository's checks first and note the results (in WeaverSkills: `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`). If they pass, commit and push work in progress to the working branch (never to `main` or another default or protected branch; if you are on one, create a working branch first). If they fail and the repository forbids committing on failing checks (WeaverSkills does), do not commit: state exactly what stays uncommitted, why, and the failing output. If something else must stay uncommitted, say exactly what and why. Then record:

- repository, branch, and **full** commit SHA (`git rev-parse HEAD`);
- `git status` summary (clean, or what is uncommitted).

### 2. Fill the handoff

Use the repository's handoff template if it has one (in WeaverSkills, `handoffs/_TEMPLATE.md`); otherwise [references/handoff-template.md](references/handoff-template.md). File it as `handoffs/YYYY-MM-DD-<topic>.md` with **Status: open**.

Address every template field or mark it **N/A** with a reason; a blank field is ambiguous. Write for a reader who has only the repository:

- **Work completed and evidence**: what was actually run or checked, and the results. Distinguish done, drafted, and attempted. Never write "tested" for something not executed.
- **Decisions**: link decision records; mark which are owner decisions and which are proposals.
- **Open questions and blockers**: who can answer each.
- **Expected next output** and **acceptance criteria**: concrete and checkable.
- **Applicable authorization**: which consequential actions the owner has approved for this work, such as merging, releasing, installing, spending, contacting anyone outside, or changing access (usually none), so the next agent does not assume any. If the repository defines approval tiers (in WeaverSkills, Tier 2 in `foundation/AUTHORIZATION.md`), use its terms.
- **Dependencies and responsibility** (include platform needs): tools or connectors the next agent will need, and what to do if they are missing.

### 3. Self-check

Read the handoff as the receiver. Could you start within five minutes, without asking anything? Are all paths and links valid? Is any credential or confidential client material in it? (There must be none.)

### 4. Commit the handoff

If the checks in step 1 passed, commit it on the working branch with the work it describes, and mention it in the PR description. If they failed, do not commit it either: leave the handoff file in place, list it with the other uncommitted files in the handoff and the summary, and tell the person. If the work belongs to an engagement, note the transfer in that engagement's task table.

## Resume mode

1. **Find it**: look in `handoffs/` for **Status: open** records relevant to the work. If none exists, say so, then reconstruct the state from the git log, the task list, and open pull requests, and label the result as a reconstruction rather than a handoff.
2. **Verify, do not trust**: fetch first (`git fetch`), because a local clone can lag the shared repository. An ancestry check needs the full history between the handoff's commit and the branch head, so first: if the clone is shallow (`git rev-parse --is-shallow-repository` prints `true`), run `git fetch --unshallow origin`; fetching only the handoff's commit is not enough, because the walk back from the branch head stops at the shallow boundary. Then, if `git cat-file -e <sha>^{commit}` still fails, try `git fetch origin <sha>`; a commit that is still missing is itself a finding to report. Then check ancestry before reading any log: `git merge-base --is-ancestor <sha> origin/<branch>`. If it fails, the branch was rewritten or the handoff names the wrong branch; `<sha>..origin/<branch>` is then not "later work", so report the mismatch, treat every done item in the handoff as unconfirmed, and re-establish the state from the current branch before continuing. Only when the SHA is an ancestor, list later work with `git log --oneline <sha>..origin/<branch>` (and compare with your local head); those commits happened after the handoff. Re-run the checks. Treat the handoff's claims as source-reported until confirmed.
3. **Reconcile**: when the handoff and the repository disagree, the repository wins. Note each discrepancy.
4. **Close it**: set **Status: closed**, add a line with who resumed, on which platform, at which SHA, and any discrepancies.
5. **Confirm understanding**: restate the objective and next output in a sentence or two and list any gaps; ask only about gaps that block the work, and never assume authorization the handoff does not state.
6. **Continue** the work from the expected next output, without redoing completed work unless verification showed it was wrong.

## Output

Write mode: a committed handoff file and a one-paragraph summary for the person. Resume mode: a short reconciliation note (what was confirmed, what differed) followed by the continued work.

## Quality bar

- Full SHA and branch recorded; every link resolves.
- "Done" claims are backed by named checks or commands with results.
- Open questions name who can answer them.
- No credentials or confidential client material.

## Platform notes

Claude reads `CLAUDE.md`; ChatGPT/Codex reads `AGENTS.md`. Both point to the same foundation. Connector access (Dropbox, Supabase, others) differs by platform and session; name the connector a step needs instead of assuming the receiver has it.

## Known limitations

- Cannot capture context that was never written down; encourage committing notes during work, not only at the end.
