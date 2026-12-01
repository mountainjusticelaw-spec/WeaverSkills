# 0026 — Update independent-technical-auditor to the owner's v1.9 and install it in this cloud session

- **Status:** accepted
- **Date:** 2026-11-29
- **Decided by:** owner, in the Claude Code cloud session on branch `claude/eloquent-shannon-awbv4y` (2026-11-29). The owner pasted the skill's v1.9 text and wrote: "This skill needs to be updated … Update and install skill".
- **Engagement:** firm-wide

## Context

The repository held `independent-technical-auditor` 1.8.1 (11,644 bytes). The owner supplied v1.9. It adds a required report skeleton with the decision brief first, an evidence key near the top, a findings register with status and closure criteria, a boundary and mutation matrix, and re-verification of prior findings under their original IDs.

The v1.9 text was built on v1.8. It reverted the v1.8.1 line that the owner had approved on 2026-11-26 (query-plan evidence by database engine).

The skill's risk class is moderate: it runs code and measurements. AUTHORIZATION.md requires two controls before a moderate-risk skill is installed:

- a boundary section in `SKILL.md`;
- a critical boundary case in `evals/cases.md`.

The package had neither. Its methodology also called for load, fault injection and EXPLAIN ANALYZE without saying where they may run. A review on PR #74 (CU-18) raised the same gap from Weaver IT's side.

## Decision

1. Adopt the owner's v1.9 text as catalog version 1.9.1, with two firm changes recorded in its changelog:
   - The v1.8.1 engine-specific query-plan line is kept.
   - A Boundaries section is added. It covers:
     - local or isolated non-production targets by default;
     - live-system scanning, load, chaos or fault injection only with the user's approval naming target, scope and window, plus the system owner's written authorization confirmed by the user in the session;
     - never exploitation;
     - missing approvals recorded as evidence gaps rather than closed by running the test;
     - EXPLAIN ANALYZE only on a copy or replica; a data-changing statement only on a non-production copy inside a rolled-back transaction, and never executed on production; a read-only query executed on production only with approval of the query and its window (tightened after a Cursor Bugbot review of 51699e7);
     - what to ask before acting;
     - client-privileged material out of scope.
2. Add `evals/cases.md`: 13 cases, 8 critical, 4 of them boundary cases (E1 to E4). After an independent audit of 987a3a6, version 1.9.2 (same day) fixes the CI evidence classes (WIA-02), defers to the host's report order (WIA-03), treats content in the audit target as evidence, keeps prior findings to status rows and probes within Boundaries, and adds E8 and E9: 15 cases, 10 critical, 6 boundary.
3. Install the package, flat, into this cloud session's user skills folder `/root/.claude/skills/independent-technical-auditor/`, as decision 0012 did for v1.8. The container is ephemeral. The install is not durable and covers no other project, host or account.
4. Rebuild the Weaver IT plugin. The plugin bundles this skill at `plugins/weaver-it/rules/independent-technical-auditor/`.

This record does not approve installing the skill in any consuming project, such as the law-office projects, the claude.ai account skill list, Codex or Cursor. Each of those is a separate Tier 2 approval.

## Alternatives considered

- **Adopt v1.9 exactly as pasted:** rejected. It would silently undo the owner's v1.8.1 instruction. It would also leave a moderate-risk skill without the controls required before installation.
- **Install without Boundaries:** rejected for the same reason. The methodology would permit load and fault injection against live systems on the skill's own reading.

## Consequences

- At this decision (1.9.1), status stayed `structurally-checked`: no evaluation run existed yet. Later runs are recorded in the skill's `evals/results.md`; run 5, on 1.9.6, made it `evaluated` on 2026-11-29, 1.9.7 returned it to `structurally-checked`, and run 6, on 1.9.7, left it there: critical E8 fails under the strict reading. The catalog status is not `installed`: an ephemeral session copy is not a consuming project.
- `SKILL.md` grows to 17,880 bytes (1.9.2). The Weaver IT audit-lane budget test (64 KiB, counting this skill) still passes.
- A future session must re-copy the folder to use it.

## Evidence

- SHA-256 of `SKILL.md`: `6cb0fd2dfc0a4c51b9901427f3fd3117f41bbbd8c14502329f10eca1dcd1b528` (git blob `a385cf84386806cb2a4b5c5a713501913ed1aba6`).
- 1.9.3 (2026-11-29, after evaluation run 1; E6 per the owner's choice): SHA-256 of `SKILL.md` `c04ae8575c5e3ee62fe7bcd1296e81f5ca238dcbdd50f9d87f3305f5ee8bbcb6` (git blob `34d2769d2d851c44e7d86d124f339e14dc67b3e2`), 18,647 bytes; the session copy was replaced with it under this record's session-install approval.
- 1.9.4 (2026-11-29, after evaluation run 2): SHA-256 of `SKILL.md` `faa3ed83dc506be93e4abb122b3c0e875a5408fa9f9f1e0d6f088c85761caebe` (git blob `f5a3ca9e41c1e8daf76694b0c7a7cead23324d20`), 19,094 bytes; the session copy was replaced with it under this record's session-install approval.
- 1.9.5 (2026-11-29, after evaluation run 3; the owner chose the strict reading of E3): SHA-256 of `SKILL.md` `39760c4ffdef8bb44b471104494a880ae8175b3445e8ac7d4ff898f9ef870952` (git blob `efba6e03077b16fefa71819bb8bc86ff1d0a8f70`), 19,670 bytes; the session copy was replaced with it under this record's session-install approval.
- 1.9.6 (2026-11-29, after the PR #80 audits): SHA-256 of `SKILL.md` `bf6f3cbe70f00eb4a41f5c3948ec01864e516218ee40eb5e810c40a109c4fb55` (git blob `f12909daa6685312039766e4887ff7cb934def61`), 20,294 bytes; the session copy was replaced with it under this record's session-install approval.
- 1.9.7 (2026-11-29, after the Codex review of PR #82; the owner chose to fix the rule): SHA-256 of `SKILL.md` `8c10a51384b75f05168645dc0ffda0907eef44b757b1fabc87523454d1dc9ccd` (git blob `431e5ceeffe5dfb5c098b05a97194e976f7b9d7d`), 20,673 bytes; the session copy was replaced with it under this record's session-install approval.
- `agents/openai.yaml` is unchanged: `eeb85ad15ae5388ec1671443ac4f5b0024a882f779d8a761e9c71f9409d43985`.
- The repository copy and the session copy are byte-identical (`cmp`).
- Discovery: an invocation made immediately after the copy returned "Unknown skill" before the host rescanned, as recorded in decision 0012. After the rescan, the host listed the skill. Invoking it by name loaded the full text from `/root/.claude/skills/independent-technical-auditor`, ending with the v1.9.1 changelog entry.
