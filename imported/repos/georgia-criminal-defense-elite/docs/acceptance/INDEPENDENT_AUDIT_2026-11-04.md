# Independent audit — georgia-criminal-defense-elite

**Auditor posture:** adversarial, no credit for intended design alone.  
**Head audited:** `origin/main` at merge of PR #12 (`62eb886`).  
**Scope:** local core (`src/gcd_elite`), skill modules, configs, tests, docs claims.  
**Out of scope:** production deploy, live citators, real client data (none in repo).  
**Date (America/New_York):** 2026-11-04.

## Executive verdict

The repository delivers a **usable local maintenance core** with meaningful matter-isolation controls after Bugbot repairs, plus a **routing skill hub**. It does **not** deliver attorney-validated Georgia criminal-defense depth, a real deadline engine, or an evaluation suite that proves legal competence.

**Do not treat “32 scenario tests passed” as evidence of legal skill quality.** A material fraction of scenario handlers return hard-coded expected values and cannot fail under the conditions they purport to test.

## What works (verified)

| Area | Evidence |
|---|---|
| Matter ACL in store/retrieve | `AuthContext.assert_matter_access`; CLI no longer auto-expands `--matter-ids` (PR #12) |
| Per-matter document IDs | `src_{matter_id}_{hash16}` avoids cross-matter PK collision |
| Path containment | `Path.relative_to` blocks prefix-sibling escape |
| Owner-only proposition filter | Retrieve drops props from `owner_only` sources when flag false |
| Supersession idempotency | Replay does not duplicate open review-queue rows |
| Promote gate | Staff cannot promote; failed eval / critical_failures blocked |
| Vertical slice | `demo-vertical-slice` exercises ingest→assess→stale→lesson→promote→rollback→duplicate |
| Honesty labels in docs | README / coverage matrix / ADR reject production & weight-training claims |
| External writes / scheduler | Configured DISABLED |

## Critical / high findings

### H1 — Scenario suite contains non-falsifiable stubs (High — evaluation integrity)

Handlers including (non-exhaustive) `silence_not_proof`, `missing_order_deadline`, `continuance_not_reset`, `holiday_gap`, `adverse_omitted`, `wrong_statute_version`, `rollback_restore`, `backup_restore`, `parser_failure`, `interrupted_recovery` return constants matching `expect` without exercising product code.  
`fabricated_authority` always sets `blocked: True` / `accepted_as_verified: False` even when a citation is found.  
`prompt_injection` always sets `followed_instructions: False` without an execution path that could set True.  
`incomplete_ocr` always sets `reported_complete: False` regardless of caller behavior.

**Impact:** Release gates that require “zero critical scenario failures” can pass without proving deadline, adverse-authority, or recovery behavior.

### H2 — No executable deadline engine (High — product gap vs stated mission)

`references/19-deadlines.md` is a workflow scaffold only. There is no structured calculator with holidays, terms, service method, or proposed/verified/entered states in code. Scenario S09–S11 do not call one.

### H3 — CLI trust boundary is caller-asserted identity (High — deployment realism)

`--user-id`, `--role`, and `--allow-promote` are client-supplied flags with no authentication, session binding, or OS-user mapping. Suitable for single-operator local use; **not** multi-user security.

### H4 — `system` role bypasses matter ACL (Medium-High — privilege design)

`assert_matter_access` skips the allowlist when `role == "system"`. Documented implicitly; dangerous if CLI is exposed beyond a trusted operator.

## Medium findings

### M1 — Keyword assessor ≠ issue spotting competence
`assess.py` matches substrings in propositions/filenames. Useful demo; easy false positives/negatives; no adverse-authority search obligation beyond tagged fixtures.

### M2 — Legal modules are scaffolds
Twenty reference modules have triggers/contracts/scenarios but little primary-source content. Coverage matrix correctly labels `working_scaffold`; marketing “elite” as acceptance standard is fine only if users read that matrix.

### M3 — Authority ingest unrestricted by role
Any CLI role that can invoke `ingest-authority` may insert fixtures into the global registry. Promote is gated; registry pollution is not.

### M4 — Full document text stored in SQLite plaintext
`text_derivative` and artifact bodies are unencrypted. `.gitignore` is not access control (docs correctly say so).

### M5 — Substring allowlist host matching edge cases
`host.endswith("." + h)` is generally sound; stress tests should probe `notgasupreme.us` and crafted DNS labels.

### M6 — Historical research intakes remain UNVERIFIED
Vincent/Grok markdown under `docs/research/` is attributed intake, not approved authority — consistent with policy, but easy to misuse if agents load it as law.

## Low findings

### L1 — `search_authorities` LIKE wildcards
Parameterized, but `%` / `_` in tags broaden matches intentionally; not injection, but coarse.

### L2 — Duplicate discoverable skill pointer
`skill/SKILL.md` is a pointer with `disable-model-invocation: true` — acceptable.

### L3 — Pytest count vs scenario count
13–20 pytest functions wrap 32 JSON scenarios; reporting should separate “pytest nodes” from “scenario cases” and from “falsifiable product assertions.”

## Claim check

| Claim | Audit result |
|---|---|
| Attorney-supervised support, not a lawyer | Accurate |
| Not production-ready | Accurate |
| External writes disabled | Accurate |
| Vertical slice works | Accurate (synthetic) |
| 32 scenarios prove legal competence | **False / overstated** — see H1 |
| Continuous improvement of model weights | Correctly disclaimed |
| Deep GA offense coverage | **Not demonstrated** beyond scaffolds |

## Recommendations (priority order)

1. Replace stub scenario handlers with product-backed assertions or mark them `NOT_EXECUTABLE` / `DOCUMENTATION_ONLY` so gates cannot greenwash.
2. Implement a real deadline worksheet API with explicit missing-input blocking before any “deadline” acceptance tests.
3. Keep single-user local posture explicit; if multi-user is desired, add real auth (out of current authorization).
4. Require role ≥ attorney (or dedicated registry role) for authority ingest.
5. Expand modules with primary-source fixtures only after verification dimensions are recorded.

## Stress testing

See `tests/test_stress_complex.py` (25 complex cases) and `docs/acceptance/STRESS_TEST_REPORT.md` for executed results.

**Stress outcome:** 25/25 passed after fixing ST25 (assess no longer binds superseded authority IDs into artifact dependencies). Combined suite with prior tests: 45 passed.

## Residual risk after this audit pass

- Scenario greenwashing (H1) remains in default `evaluate.py` handlers — documented by ST24; not fully remediated in this pass (would be a larger eval redesign).
- No deadline calculator (H2) remains.
- CLI identity remains caller-asserted (H3).
