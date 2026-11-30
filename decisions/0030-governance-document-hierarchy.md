# 0030 — Governing documents restructured into a policy hierarchy, loaded on triggers

- **Status:** accepted (owner direction, scope and choices cited below). The new governance documents are implemented conventions once merged, not owner decisions, until the owner adopts them explicitly (decision 0003).
- **Date:** 2026-11-30
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-11-29 to 30: direction to restructure the firm's governing documents into a formal policy hierarchy; scope choice "Whole foundation (Recommended)"; "Go with triggers"; "get the independent comparison first"; "Go with your recommendations, which includes the useful pieces from antigravity". Drafting by the agent (Claude).
- **Engagement:** firm-wide

## Context

The foundation documents had no document control, rule register or defined exception process. PR #88 (branch `docs/formal-rules-standards-protocols`) proposed `RULES.md`, `STANDARDS.md` and `PROTOCOLS.md`. Two audits of its first version, pasted into the session by the owner, found that it described incorporation as owner adoption, contrary to decisions 0003 and 0004. Its second version (`d8ac747`) and this branch then took different approaches. An independent reviewer that built neither compared them and recommended this branch, with pieces of PR #88 ported.

## Decision

1. **Hierarchy.** Charter `FOUNDATION.md`; framework `RULES.md`; policy `AUTHORIZATION.md`; standards `EVALUATION.md`, `STANDARDS.md`, `INTEGRATIONS.md`; procedures `OPERATING.md`, `PROTOCOLS.md`; rule register `CONTROLS.md`; reference `CAPABILITIES.md`, `GLOSSARY.md`, `QUICK-REFERENCE.md`, `README.md`, `CHANGELOG.md`. Each governing document carries a document control table.
2. **Loading.** Every governing document binds at all times. Session start loads FOUNDATION, AUTHORIZATION, OPERATING and QUICK-REFERENCE; the others are read before the work that triggers them (`OPERATING.md` section 1.1). `CLAUDE.md` and `AGENTS.md` name the same documents; a test enforces this and a 48,000-byte session-start budget.
3. **AUTHORIZATION.md keeps the owner-adopted text.** Version 2.0.1 adds only the control table, a title and section numbers; the 2.0.0 text adopted as written (decision 0015) is unchanged.
4. **PR #88 is superseded.** Ported from it: CI steps for four package suites, changelog discipline with a version-parity check, README corrections, and the STATUS update. Not ported: its fixed nine-section validator, byte caps and production-oriented release protocol.

## Changes of meaning, listed for the owner

Restatements of existing rules keep their meaning. These are new or changed:

- **New conventions** (implemented conventions once merged; not owner decisions):
  - exceptions approved by the owner only, recorded before use, time-bound, never for law, credentials or client-privileged material in the repository, or Tier 2 approval (`RULES.md` section 10);
  - breach severities for the requirement keywords (`RULES.md` section 7);
  - request classification (`RULES.md` section 8);
  - rule records with inherited fields (`RULES.md` section 9);
  - documentation, comment, evidence and artifact-language requirements (`STANDARDS.md`);
  - review gates P-01 to P-06, including release disposition (APPROVED, CONDITIONAL, BLOCKED) by risk class, without requiring branch protection (`PROTOCOLS.md`).
- **Review of AI-drafted changes** is done by an independent reviewer where one is available; otherwise the builder reviews and records that the review is not independent. It is not mandatory multi-agent work (owner source B1 in decision 0003).
- **EVALUATION.md** moves from session start to triggers. On `main` it loads at every session start. The owner's trigger choice was made for the new documents; this extension is listed here for the owner to confirm or reverse.
- **OPERATING.md:**
  - a decision record is required when the owner approves an exception;
  - read-only audits use read-only git forms;
  - both entry files name the same documents.
- **Version rule** (`RULES.md` section 9.3): major for a change of meaning or authority or a reorganization that moves requirements; patch for changes that alter no requirement, including document control and numbering; a version moves by at least the level its largest change requires.
- **Release disposition for changes that are not skills** records the tests run, the reversal path and the remaining risks (`PROTOCOLS.md` P-06).
- **Not adopted:** a firm-wide rule that urgency never permits action without approval. Decision 0019 keeps that rule for `weaver-it` only.

## Alternatives considered

- Merge PR #88 as revised: not recommended by the independent comparison (scope limited to three new files, exception approval by non-owner roles, a release protocol requiring branch protection for every installation).
- Load every governing document at session start: measured at 81,778 bytes per session against 44,399 with triggers (the four session-start documents plus `CLAUDE.md`, measured 2026-11-30); the owner chose triggers.

## Consequences

- Closing PR #88 is the owner's choice.
- Merging this branch incorporates the changes (decision 0004). Adopting any new convention as an owner decision needs the owner's explicit statement.

## Evidence

- Branch `claude/eloquent-shannon-awbv4y`; `python3 scripts/validate.py` and the repository unit tests run before each commit, results in the commit messages and pull request.
- The independent comparison's report is summarized in the pull request description.
