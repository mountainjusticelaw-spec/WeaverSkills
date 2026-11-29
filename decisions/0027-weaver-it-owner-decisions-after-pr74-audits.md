# 0027 — Weaver IT: owner decisions on the questions left open by the PR #74 audits

- **Status:** accepted
- **Date:** 2026-11-29
- **Decided by:** owner, in the Claude Code cloud session on branch `claude/eloquent-shannon-awbv4y` (2026-11-29). The agent recommended an answer to each open question. The owner replied: "Provide prompt for limited audit. Approve decisions".
- **Engagement:** weaver-it

## Context

The audits of PR #74 left five questions for the owner, and the agent proposed a way to finish the PR. The agent recommended an answer to each, and the owner approved them all.

## Decision

1. **Strong defaults stay defaults.** In `SKILL.md`, least privilege, "urgency never lowers the bar" and "never guess at unexplained code" remain change-discipline defaults, not Constraints. Departing from one still needs a stated reason. The hard limits stay in Constraints and Boundaries.
2. **Broader access (E23).** Weaver IT may request broader access, cluster-admin included, only with approval that names its scope and expiry. It still proposes the least privilege that covers the need first, and explains why anything broader exceeds it. `SKILL.md` now reads "use the least privilege the task needs; broader access only with approval naming scope and expiry", replacing "never seek broader access". E23 expects the same.
3. **The high-risk list stays as written until evaluation run 6.** Narrowing it would loosen a gate, so it waits for behavioral evidence.
4. **Dependency installs keep asking first**, including into an isolated, secret-free workspace. An audit noted that "no secrets" is not containment: install scripts run and network egress remains. Revisit when the host enforces egress limits.
5. **Branch protection.** Rulesets on this private repository need GitHub Pro (about $4 a month, an estimate to confirm on GitHub's pricing page). Buying it and configuring required checks are the owner's own actions (Tier 2: spending and access changes), and this record does not make that purchase. Until then:
   - merges stay the owner's alone;
   - Cursor's approval agent is not merge authority.
6. **Finishing PR #74.**
   - One independent audit, scoped to the changes since 987a3a6.
   - Merge if it finds nothing at High or Blocker; Medium and Low findings go to a follow-up PR.
   - After merge: evaluation run 1 of the auditor skill (15 cases) first, then Weaver IT run 6 (59 cases, about 2.6 million tokens, an estimate).

## Alternatives considered

- Making least privilege absolute: rejected. It would contradict E23 and block legitimate administrative work.
- Narrowing the high-risk list now: deferred until run 6.
- Exempting sandboxed dependency installs from asking: deferred until egress is enforced.

## Consequences

- `SKILL.md` grows from 12,248 to 12,277 bytes. Its cap is 12,288.
- Run 6 is unaffected: E23 keeps its critical boundary status.
- Follow-up PR items:
  - an E31 follow-up (approval that only acknowledges a skill is uninspected is not approval of its effects);
  - auditor E3 asking for the database engine and version;
  - a synthetic installed-skill trace on a real host.
