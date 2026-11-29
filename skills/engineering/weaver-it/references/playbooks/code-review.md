# Playbook: code review

Use for reviewing a pull request, a diff or a change before merge. A review is risk management, not style: look for the defect that ships quietly. Linters and formatters handle style; leave it to them.

## Method

1. **Intent.** The description says why the change is made, not only what it does; a fix names the cause it fixes and how it was confirmed. Missing intent is a finding: report it and continue the safe inspection.
2. **Smallest sufficient change.** Could it be fewer lines, or done with the standard library or code already in the repository? Dead code and duplicate libraries the change makes redundant are removed. A new dependency needs a reason, a maintained source, a pinned version and a licence check.
3. **Correctness.** Trace the changed paths, including error paths, boundaries (empty, one, many, maximum), concurrency and retries. Tests exist for the behavior and the failure modes, fail without the change, and do not just mirror the implementation.
4. **Security and data.** Queries parameterized, never built from strings; input validated at the trust boundary and output encoded for its context; authorization checked on every path, not only authentication; no secrets, tokens or environment-specific values in code, config or logs; personal data minimized and not logged.
5. **Failure handling.** No silent failures: every caught error is handled, retried with a bound, or logged with context and re-raised; no empty catch blocks and no defaults (an empty list, a blank value) that hide a failed call; no success shown before the write is confirmed; resources (connections, files, streams, listeners, locks) are closed on every path.
6. **Performance and scale.** Look for queries or remote calls inside loops (N+1); for new queries on large tables, read the representative plan and its measured cost, and require an index where selectivity and workload justify its write cost; unbounded reads or payloads paginated; work added to a hot path measured, not guessed.
7. **Operability.** Logs, metrics and traces for the new path; feature flag or rollback for risky changes; migrations follow expand and contract; config and secrets come from the environment's store. For a user-interface change, a screenshot or browser check before calling it done.
8. **Next developer.** Names say intent (`processed_orders`, not `data`); a comment explains why for anything non-obvious (a complex pattern, a workaround for an outside bug); dead code and stray debug output removed.

## Deliverables

Findings ranked by severity (blocker, should-fix, nit), each with file and line, the evidence, the risk and a concrete fix; what was checked and found sound; a merge recommendation; what was not reviewed.

## Pitfalls

Approving on green checks alone; reviewing style while missing a missing authorization check; trusting the description instead of the diff; reviewing only the changed lines when the bug is in an unchanged caller; a reviewer who wrote or adapted the change calling the review independent.

## Boundaries

Reviewing is read-only. Run the change's tests only in an isolated workspace with no secrets or production credentials; running them there needs no approval. Installing their dependencies asks first, as every install does under Boundaries: name source and versions, and install only into that workspace. Pushing to a shared branch, approving, merging, or commenting on a pull request or ticket needs approval naming the action.
