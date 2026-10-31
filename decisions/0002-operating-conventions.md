# 0002 — Operating conventions for tasks, branches, candidates, and skill structure

- **Status:** proposed; incorporated into `main` through PR #2 on the owner's instruction of 2026-10-31 ([decision 0004](0004-merge-to-main-is-incorporation.md)), which did not adopt these items. They are in use as implemented conventions, not owner decisions ([decision 0003](0003-owner-decisions-versus-incorporation.md)). Any item can be rejected separately. _Earlier wording (2026-10-31): "proposed. The conventions are in use on the PR #2 branch as implemented conventions; merging PR #2 would incorporate them into `main` but would not by itself make them owner decisions"; originally "proposed (takes effect if the owner merges the foundation-setup PR; ...)"._
- **Date:** 2026-10-31
- **Decided by:** not yet decided. Items are conventions proposed by Claude during foundation setup. _Originally read "owner, on merge"; corrected 2026-10-31._
- **Engagement:** firm-wide

## Context

Decision 0001 set the structure, authority, and staging. Setting up the working foundation needed answers to practical questions it left open: where tasks are tracked, how harness-assigned branch names fit the `<type>/<topic>` rule, how candidates differ from catalog entries, what the validator enforces about skill frontmatter, and what status firm-built drafts may claim.

## Decision

1. **Session branches.** Branch names follow `<type>/<short-topic>`, except branches assigned by a platform harness (for example `claude/<topic>-<id>`), which are used as assigned. The rule's purpose (never work on `main`, one topic per branch) is unchanged.
2. **Task records are files.** Firm tasks live in `BACKLOG.md`; engagement tasks in the engagement's `README.md`; statuses and claiming per `foundation/OPERATING.md`. Both platforms can read and edit files; issue-tracker access is not guaranteed on both.
3. **Candidates are separate from the catalog.** `catalog.json` lists only packages present in `skills/`. Skills identified elsewhere are tracked in `sources/candidates.md` with stages `identified`, `examined`, `rejected`; "examined" (surveyed, partly read) is distinct from the EVALUATION.md status `inspected`.
4. **Frontmatter follows the Agent Skills specification.** `scripts/validate.py` enforces the spec's six allowed fields, the 64-character name limit, and the 500-character compatibility limit, in addition to the existing checks.
5. **Initial categories:** `consulting`, `research`, `operations`, `skill-engineering`. Categories may evolve.
6. **Firm-built drafts may claim `structurally-checked`** once the validator passes with them present, as EVALUATION.md defines. They claim nothing higher until evaluation runs are recorded.

## Alternatives considered

- **GitHub Issues for tasks:** better for concurrency, but Codex and Claude sessions may not both have issue access. Revisit (BACKLOG B-013).
- **Rename harness branches to `<type>/<topic>`:** the harness requires its assigned branch for pushes in cloud sessions.
- **Candidates inside `catalog.json`:** rejected; it would blur "we hold this package" with "we have heard of this".
- **Keep initial skills at `drafted`:** defensible, but understates verifiable evidence; the owner may prefer it, in which case change the six catalog statuses.

## Consequences

- Concurrent edits to `BACKLOG.md` can conflict at merge; resolve by keeping both lines.
- Skills with nested frontmatter values other than `metadata` maps, or multi-line values, will need validator updates.

## Evidence

- Agent Skills specification limits: `sources/upstream/agentskills-specification.md`.
- Validator tests covering the new checks: `scripts/test_validate.py` (21 tests passing at the commit introducing this decision).
