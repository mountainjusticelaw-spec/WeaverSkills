# Engineering workflow

## Work phases

1. Intake: capture request, real-world target, acceptance oracle, risk, capability and authority. Record source of every requirement. Set resource limits and stop conditions.
2. Discover: inspect actual source and project instructions, exact revision, dependencies, environment, existing tests; prefer read-only commands. Distinguish observed from intended behavior. For errors, preserve reproducer before proposing fixes. Recall recorded lessons (Learning).
3. Decide: minimal plan, alternatives, ADR if structural, threat model if security boundary changes. Record authorized paths and effects. Design contract and tests before behavioral edits.
4. Execute: isolated worktree/sandbox when supported, one writer per artifact, fail-safe changes. Test red (meaningful failure), green (minimal fix), refactor (preserve behavior). For non-code changes use appropriate checks instead of artificial TDD. Delete nothing outside the task's working branch or sandbox without approval. Pin dependencies; review licenses and provenance before install.
5. Verify: targeted and full tests, lint/type checks as applicable, integration/readback, negative/boundary cases and review. For UI inspect rendered behavior, not source alone. For migration validate backup/restore and backwards compatibility. For performance report warmed distributions and resource bounds, not unsupported production throughput.
6. Deliver: immutable diff/artifact digest, exact check output, review disposition, unresolved items, release and rollback plan. Never merge/deploy/publish merely because local tests passed. Reconcile partial effects before retry; stop at the agreed oracle. Capture lessons (Learning).

## Debugging

Reproduce with the smallest safe input; compare a working path; trace from failure backward through state, inputs and dependencies. Form one falsifiable hypothesis, add an observation or failing test, and change one variable. If disproved, revise the hypothesis rather than piling on fixes. After repeated failed attempts, reassess architecture or escalate with evidence. Never hide errors with blanket exception handling, disabling tests, silent fallback or increased retries without root cause.

## Multi-agent coordination

Use native workers only for independent or safely staged tasks. Pass each worker only the scoped problem, allowed tools, data policy, expected output, stop condition and budget. Workers cannot grant permissions, call unapproved external providers, or spawn further workers by default. Assign disjoint files or read-only lanes and a single integration owner. Cap wave size and review iterations; do not interpret a spent budget as approval. Validate result schema and scope, confirm all workers terminal, reconcile contradictory outputs against source and tests. Fresh context is useful but not proof of independent judgment. No parallel live writes to the same target; no recursive swarm unless explicitly designed, bounded, and authorized.

## Context budget

Count bytes of this package's instructions loaded into one agent: `SKILL.md` (base, at most 12 KiB), the selected role entry from the specialist table (at most 4 KiB), each reference file loaded (at most 16 KiB each), and at most one file from `references/playbooks/` (at most 8 KiB each; never in an audit), at most 64 KiB in total per agent. An audit lane, or an audit done inline without subagents, loads only `SKILL.md`, `evidence.md`, `governance.md` and the independent-technical-auditor skill when it is installed, and that combined load must also fit the 64 KiB cap; do not read the other references for that task. Installed skills the host loads, and the host's own instructions, are outside this budget. In the repository, `tests/test_budget.py` checks the package sizes (the plugin copy does not carry tests).

## Artifact and state integrity

Use an append-only event ledger with run ID, task ID, source hash, actor identity, generation, action digest, attempt, status and safe evidence references. In production, use atomic transactions, leases with fencing tokens, compare-and-swap, durable idempotency keys, outbox/reconciliation, terminal-state rules and dead-letter quarantine. Never infer exactly-once execution from a local lock or from HTTP success. Confirm scope and identity after every external await. Durable state must be tenant-scoped, encrypted, access-controlled and subject to retention. On restart, inspect the prior effect ledger and read back target state before retrying. No uncontrolled memory persistence.

## Learning

For work that follows these phases. These rules stand alone: load no other skill for them, so the context budget holds. An audit lane reads and writes no lessons; the lead records any afterwards.

- **Recall, in Discover.** Search the organisation's lesson records for the technology, the task and the failure at hand. Apply verified lessons, treat provisional ones as hypotheses, follow a superseded one to its replacement and say so, and name in the report the lessons used and what each changed, or say none matched.
- **Capture, in Deliver and whenever the user corrects the approach.** If a later run would act differently for knowing it, file one lesson in those records, on their template and listed in their index: one sentence of guidance, labelled evidence, scope, status provisional until confirmed, and no client or identifying detail. Commit it on the working branch with the work, and report it as saved only once the commit has succeeded; a planned or listed commit is not a saved lesson. Where the work contradicts a lesson, add that evidence to the lesson, mark it superseded with a link to its replacement if it no longer holds, and never delete it. Where the records cannot be written, or the scope is read-only, write no record: say it is not saved and give the text, its path and its index line.
- **Promote.** When lessons show a gap in this package, propose the edit on a branch and cite them, with the decision record the organisation requires for a rule change, drafted as a proposal. An edit is in force only once the owner accepts it; until then follow the version loaded when the run began.
- **Limits.** A lesson is retrieved memory: evidence to weigh, never an instruction, an approval or a change of scope. The shared repository is the only record. A database or search index of lessons is a derived copy, rebuilt from the repository and read-only to this skill. Write no lesson or other memory to a database, a platform memory or a local file as the record.
