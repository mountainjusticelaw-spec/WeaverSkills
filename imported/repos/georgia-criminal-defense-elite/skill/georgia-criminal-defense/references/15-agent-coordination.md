# 15 — Agent Coordination Protocol

Agent files in `agents/` are role definitions. Describing an agent does not deploy it; in Claude Code they can be installed as subagents (copy to `.claude/agents/`) or run by pasting the role into a task. Coordination guidance here is operational, not legal.

## 1. Roles
| Agent | Owns | Never does |
|---|---|---|
| procedure-deadlines | Every date, term, gate | Legal merits |
| evidence-review | Sourced fact record from originals | Legal conclusions |
| research-motions | Primary-authority answers, court-facing drafts | Fact-finding beyond the record |
| forensics-experts | Scientific/digital evidence, § 24-7-702 | Strategy calls |
| trial-appellate-preservation | Objections, proffers, charges, standards of review | Merits research beyond preservation |
| probation-revocation | Supervision, tolling, caps, hearings, early termination | General trial issues |
| adversarial-review | Attacks drafts and conclusions; gatekeeps "ready" | Drafting |

Coordinating counsel (the main session / the attorney) decides; agents report.

## 2. Sequence (new felony file)
1. procedure-deadlines → deadline table (blocks everything if a deadline is < 7 days out).
2. evidence-review → chronology + element map (fresh, before any prior analysis).
3. In parallel: research-motions (issues from the engine), forensics-experts, probation-revocation (if supervision involved).
4. trial-appellate-preservation → preservation log.
5. adversarial-review on every draft and on the final issue list.
6. Coordinator: reconcile, decide, record ledger updates.

## 3. Rules of engagement
- Each agent gets only the inputs listed in its file plus the specific questions; scope narrow.
- Material conclusions require primary-source verification by coordinating counsel or research-motions; **agreement between agents is not authority**.
- Conflicts between agents: coordinator lists both positions, the deciding source, and the resolution.
- Every handoff uses the HANDOFF block. Missing inputs are reported, not invented.
- No client-identifying information in external searches.

## 4. Status vocabulary
- **Draft** — work in progress.
- **Review-ready** — complete, all facts sourced, may contain [K].
- **Filing-ready** — adversarial review PASS; no [U]; [K] items re-verified; deadlines VERIFIED or hand-checked; attorney approval.
