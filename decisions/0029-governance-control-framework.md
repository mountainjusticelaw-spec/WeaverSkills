# 0029 — Institutional governance, documentation standards, and control protocols

- **Status:** proposed (incorporation into `main` establishes an `Implemented convention` only; Owner adoption of embedded policies remains separate per [decisions/0003](0003-owner-decisions-versus-incorporation.md) and [decision 0004](0004-merge-to-main-is-incorporation.md))
- **Date:** 2026-11-29
- **Decided by:** agent, Tier 1 proposal for Owner review. No clause here alters the Owner-adopted baseline in [AUTHORIZATION.md](../foundation/AUTHORIZATION.md) 2.0.0 ([decision 0015](0015-baseline-and-risk-classes.md)).
- **Engagement:** firm-wide

## Context

Informal prompts, inline code comments, README summaries, and AI-generated drafts can drift into apparent repository rules when authority sources, control structure, and evidentiary attribution are left implicit. At the same time, introducing a formal governance layer without reconciling existing decisions (`0003`, `0004`, `0014`, `0015`, `0019`, `0027`, `0028`) or enforcing its own schema in `scripts/validate.py` creates immediate contradictions:

1. Treating merge incorporation as policy adoption conflicts with [decision 0003](0003-owner-decisions-versus-incorporation.md) and [decision 0004](0004-merge-to-main-is-incorporation.md).
2. Ranking foundation files in a flat linear order without deferring to designated Rule Homes conflicts with [foundation/README.md](../foundation/README.md) ([decision 0014](0014-foundation-consolidation.md) C5; [decision 0015](0015-baseline-and-risk-classes.md) item 5).
3. Requiring control IDs, canonical sections, version bumps, and symmetric platform entry points without validator checks allows rules to violate their own metadata requirements on arrival.

## Decision

1. **Normative governance, standards, and operating protocols (`1.0.0`):**
   - [foundation/RULES.md](../foundation/RULES.md) (`GOV-RULE-001` to `GOV-RULE-006`): defines binding authority sources, designated Rule Home precedence subordinate to law, Owner Decisions, and `AUTHORIZATION.md`, strict separation of merge incorporation (`Implemented convention`) from Owner adoption (`Adopted`), the nine-attribute control specification schema, pre-codification request classification, and Tier 1 exception governance with zero waiver of Tier 2 gates.
   - [foundation/STANDARDS.md](../foundation/STANDARDS.md) (`STD-DOC-001` to `STD-AI-005`): defines the nine-section canonical layout for normative control standards and protocols, bounds on indeterminate qualifiers, source-code comment invariants and structured `TODO` annotations, elimination of unverified Shadow Claims, evidentiary attribution aligned with [EVALUATION.md](../foundation/EVALUATION.md) and [decision 0028](0028-evaluation-model-metadata-by-session-reference.md), and AI-output attribution integrity.
   - [foundation/PROTOCOLS.md](../foundation/PROTOCOLS.md) (`PRO-GOV-001` to `PRO-REL-006`): defines repeatable procedures for stakeholder request translation, documentation and comment hygiene review, AI change review, verification recording, Tier 1 exception lifecycle, and four-tier release/production readiness dispositions.
2. **Symmetric platform entry points with bounded context budgets:**
   - Both [CLAUDE.md](../CLAUDE.md) and [AGENTS.md](../AGENTS.md) load the four every-session baseline documents (`FOUNDATION.md`, `AUTHORIZATION.md`, `EVALUATION.md`, `OPERATING.md`), capped at `48 KiB` (`49,152` bytes) aggregate startup context per entry point, and require reading `RULES.md`, `STANDARDS.md`, and `PROTOCOLS.md` under identical triggers across rule work, documentation, READMEs, comments, skill instructions, verification claims, exceptions, and release dispositions (with the full seven-document governance set capped at `96 KiB` / `98,304` bytes).
3. **Mechanical enforcement in `scripts/validate.py` and CI:**
   - `scripts/validate.py` (`check_governance_controls`) verifies the nine canonical sections in `RULES.md`, `STANDARDS.md`, and `PROTOCOLS.md`, globally unique `GOV-*` / `STD-*` / `PRO-*` Control IDs with all nine required non-empty attributes, exact version parity between every `foundation/*.md` header and `foundation/CHANGELOG.md`, entry-point parity between `CLAUDE.md` and `AGENTS.md`, the `48 KiB` startup and `96 KiB` full-governance byte caps, and portable-boundary coverage (`GOVERNANCE_REFERENCE`) for `RULES.md`, `STANDARDS.md`, and `PROTOCOLS.md`.
   - `.github/workflows/validate.yml` runs the previously unwired deterministic package test suites (`ga-statute-authority-ledger`, `georgia-obligation-register-draft`, `skill-discovery-assessment`, and `security-audit`).

## Alternatives considered

- **Prose-only rules without validator checks:** rejected; unvalidated metadata and version rules drift immediately.
- **Unconditionally `@`-importing all seven files on every turn (`>80 KiB`) vs. loading the three standards only when interpreting a rule:** both rejected; unconditional `@`-imports double every-session startup context for trivial questions, while narrowing Codex's trigger to rule-interpretation omits comment, README, evidence, and AI-attribution tasks. Symmetric four-file startup (`<=48 KiB`) plus full task-triggered loading solves both.
- **Apply the nine-section control-standard layout retroactively to `FOUNDATION.md`, `AUTHORIZATION.md`, and `OPERATING.md`:** rejected; rewriting Owner-adopted [AUTHORIZATION.md](../foundation/AUTHORIZATION.md) 2.0.0 or existing section anchors cited across records adds churn without improving safety.

## Consequences

- Aggregate every-session startup context remains approximately `42–43.5 KiB` (`<=48 KiB` cap), and the complete seven-document governance set plus entry point is approximately `75–76.5 KiB` (`<=96 KiB` cap).
- Any future edit to a `foundation/*.md` version header without a matching `foundation/CHANGELOG.md` entry, or any new `GOV-*` / `STD-*` / `PRO-*` control missing a required attribute, fails `scripts/validate.py`.
- Merging PR #88 incorporates these files as `Implemented conventions`; the Owner may adopt, amend, or reject any item separately.

## Evidence

- `python3 scripts/validate.py` (`OK`) and `python3 -m unittest discover -s scripts -p "test_*.py"` (including `scripts/test_governance_controls.py` planted-defect checks).
