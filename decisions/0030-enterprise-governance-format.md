# 0030 — Governing documents restructured into a policy, standard and procedure hierarchy

- **Status:** proposed (work in progress on branch `claude/eloquent-shannon-awbv4y`; the owner directed the rewrite, and adoption of the new governance documents awaits the owner)
- **Date:** 2026-11-30
- **Decided by:** owner, for the direction and scope. Owner messages in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-11-29: the owner directed that the firm's rules, protocols, governance and standards be brought to the level and wording of a large corporate IT department, and that the instruction itself not be reproduced in the repository, only its result; and made the scope choice "Whole foundation (Recommended)". The owner then supplied drafting prompts for `foundation/RULES.md`, `foundation/STANDARDS.md` and `foundation/PROTOCOLS.md`, entry-file cross-links, README enforcement wording, comment rewrites and a changelog entry.
- **Engagement:** firm-wide

## Context

The foundation documents were written in plain imperative English with no document control, no rule register and no defined exception process. PR #88 (branch `docs/formal-rules-standards-protocols`) proposed `RULES.md`, `STANDARDS.md` and `PROTOCOLS.md`; two independent audits of PR #88 found that it described incorporation as owner adoption (contrary to decisions 0003 and 0004), required rule records it did not supply, loaded different documents on Claude and Codex, and left its release protocol in conflict with the risk-class installation rules.

## Decision

1. The foundation is restructured into tiers: charter (`FOUNDATION.md`), framework (`RULES.md`), policy (`AUTHORIZATION.md`), standards (`EVALUATION.md`, `INTEGRATIONS.md`, `STANDARDS.md`), procedures (`OPERATING.md`, `PROTOCOLS.md`), rule register (`CONTROLS.md`) and reference documents. Each governing document carries a document control table.
2. Existing requirements keep their meaning. Wording changes from imperative English to RFC 2119 keywords where a requirement is restated. Section names and numbers cited elsewhere in the repository are preserved.
3. The new documents fold in PR #88's useful content with the audit findings corrected: incorporation is never presented as owner adoption; every firm-wide rule has a record in `CONTROLS.md` with inherited fields resolved in `RULES.md` section 9.2; release disposition follows the risk classes in `AUTHORIZATION.md`.
4. New mechanisms introduced by this change (exception procedure, document control, breach severities, request classification, review protocols, release disposition states) are implemented conventions once merged, not owner decisions, until the owner adopts them explicitly.

## Alternatives considered

- Merge PR #88 as written: rejected by both audits on the authority defect.
- Rewrite only PR #88's three files: offered; the owner chose the whole foundation.

## Consequences

- PR #88 is superseded by this work; closing it is the owner's choice.
- Open before completion: whether `RULES.md`, `STANDARDS.md` and `PROTOCOLS.md` load at every session start or on named triggers (startup load measured at 81,778 bytes for the all-at-start draft against 39,982 on `main`); the changelog entry, README updates, comment rewrites and `scripts/test_governance_documents.py`; an independent review for drift in meaning.

## Evidence

- Work-in-progress commit on `claude/eloquent-shannon-awbv4y`; `python3 scripts/validate.py` and the repository unit tests run before that commit.
