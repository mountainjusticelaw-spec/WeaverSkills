# Phase 2A — attorney-authorized safety remediation record

Date: 2026-10-30. Branch: `remediation/acceptance-2026-10-30` (base `6d314e8`). Status: **remediation only — NOT CERTIFIED, release HOLD.**
No merge, deployment, installation, release build, release certification, or deletion of evidence. Draft PR #1 and `claude/release-candidate-2026-10-30` (`3455b7b`) untouched.

## Acceptance documents
The attorney's acceptance archive (A1–A10, checklist 08 acceptance version, 35-requirement matrix) exists outside this Claude Code session and was **not available locally**. Nothing here reconciles or replaces it; the repository's older `06_RELEASE_READINESS_MATRIX.md` is **not** a substitute for A9. These controls were implemented under the attorney's independent Phase 2A authorization.

## Controls implemented
| Priority | Control | Where |
|---|---|---|
| 1 | HB 535 effective date and applicability **quarantined** (`Q-HB535-EFFECTIVE-DATE` → PR-6, RV-7; `Q-HB535-APPLICABILITY` → RV-8). July 1, 2026 not treated as verified; source history preserved. Authority lookups STOP on any quarantine-linked record, before version selection. | `data/quarantine.json`; `data/authorities.jsonl`; `scripts/authority_db.py`; ledger PR-6, RV-7, RV-8, RV-10; modules 12 § 8, 21 § 11; revocation templates; RV-B01 traps |
| 2 | Module 13 **operationally disabled** (temporary; juvenile defense stays in scope). Banner at top of module; non-negotiable rule 14; router sends juvenile requests to primary-source research; cross-references in modules 01 and 23 carry the restriction. | `references/13-juvenile.md`; `SKILL.md`; `references/01`, `references/23` |
| 3 | Deadline output separates arithmetic, source status, caller-attested inputs, attorney approval (always NOT_APPROVED) and release certification (always NOT_CERTIFIED). Top tier renamed `PRIMARY_SOURCE_CHECKED`; rule status `VERIFIED` → `PRIMARY_TEXT_READ`. `--attorney-approved` / `--certified` STOP. Backward counts always PROVISIONAL. Quarantine-linked rules STOP. Existing STOPs preserved. | `scripts/ga_deadlines.py`; `references/03`; `agents/procedure-deadlines.md` |
| 4 | v1 ZIP disposition recorded (RETIRED / DO NOT USE / DO NOT REDISTRIBUTE; preserved outside GitHub; no deletion). Release-candidate `skill.zip` marked superseded. CI runs on `remediation/**`. Manifest hashes reconciled — no package built. | `V1_EXPORT_EXPOSURE_REPORT.md`; `08_ATTORNEY_APPROVAL_CHECKLIST.md` (notes only — no box checked); `.github/workflows/claude-skill-ci.yml`; `MANIFEST.json` |
| 5 | Module 11 "failed merger = void sentence" corrected to the existing D14-M1 position (Nazario, 293 Ga. 480 (2013) [A — reviewer read]); regression check now covers every reference, template, and agent file. | `references/11-sentencing-collateral.md` § 6; `tests/test_acceptance_controls.py` |

## Verification
Executed from `skill/georgia-criminal-defense/`:
- `python -W error::ResourceWarning -m unittest discover -s tests -v` → 253 run, 253 passed (222 pre-existing + 31 new; 4 pre-existing tests updated only for the renamed tier/status labels, with their gating intent kept).
- `python scripts/scenario_harness.py` → 87 scenarios, 0 FAIL, 34 require an LLM skill run (not executed).
- `python scripts/privilege_guard.py . --allow-no-denylist` (repository root) → 0 findings, **pattern-only — not client-screened** (the attorney's local denylist is not in this session).
- Schema validation: authorities 19/0 errors; regenerated ledger register (scratch only) 324/0 errors.

## Remaining blockers
A1–A10 reconciliation; enacted HB 535 Act and transitional provisions; Module 13 rebuild and approval; client-denylist privilege scan; citator review; 34 LLM-run scenarios; attorney sign-off. Release remains **HOLD**.
