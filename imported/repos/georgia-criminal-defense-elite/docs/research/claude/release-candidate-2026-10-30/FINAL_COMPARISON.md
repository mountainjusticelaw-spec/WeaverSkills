# Final Comparison — GitHub Candidate vs Installed/Known Skill Structures

## 1. Release candidate (`skill.zip`, also committed at `skill/georgia-criminal-defense/`) vs v1 Claude skill zip delivered Oct 29, 2026
Both archives were opened and hashed (sha256). v1 files: 69 · RC files: 122 · unchanged: 34 · changed: 35 · added: 53 · removed: 0.

**Whether v1 is what is actually installed in your Claude account cannot be verified from this session** (installed skills are not readable here). If v1 was installed, it is the baseline below.

### Changed

- `SKILL.md`
- `agents/adversarial-review.md`
- `agents/evidence-review.md`
- `agents/forensics-experts.md`
- `agents/probation-revocation.md`
- `agents/procedure-deadlines.md`
- `agents/research-motions.md`
- `agents/trial-appellate-preservation.md`
- `evals/benchmarks.jsonl`
- `references/00-authority-ledger.md`
- `references/03-procedure-deadlines.md`
- `references/04-charging-instrument.md`
- `references/05-bond-speedy-trial.md`
- `references/06-discovery-brady.md`
- `references/07-suppression.md`
- `references/08-evidence-trial.md`
- `references/09-defenses-immunity.md`
- `references/10-dui-traffic.md`
- `references/12-probation-revocation.md`
- `references/14-post-conviction.md`
- `schemas/proposition.schema.json`
- `scripts/affidavit_graph.py`
- `scripts/authority_db.py`
- `scripts/charging_rules.py`
- `scripts/ga_deadlines.py`
- `scripts/ledger_to_register.py`
- `scripts/privilege_guard.py`
- `spec/D01-executive-assessment.md`
- `spec/D03-issue-encyclopedia.md`
- `templates/motion-skeleton.md`
- `templates/preservation-log.md`
- `templates/revocation-hearing-workup.md`
- `tests/test_benchmarks.py`
- `tests/test_ga_deadlines.py`
- `tests/test_vol2_tools.py`

### Added

- `MANIFEST.json`
- `RELEASE_CANDIDATE_NOT_CERTIFIED.txt`
- `data/holidays/GA-2024.txt`
- `data/holidays/GA-2025.txt`
- `data/holidays/GA-2026.txt`
- `data/quarantine.json`
- `data/reconciliation/positions.json`
- `references/19-statements-identification-arrest-competency.md`
- `references/20-immunity-discovery-speedy-preservation.md`
- `references/21-revocation-defense-playbook.md`
- `references/22-trial-strategy-advocacy.md`
- `references/23-appeal-preservation-state-appeals.md`
- `references/24-evidence-mastery.md`
- `scripts/appeal_routes.py`
- `scripts/build_release.py`
- `scripts/discovery_rules.py`
- `scripts/filing_lint.py`
- `scripts/immunity_rules.py`
- `scripts/reconcile.py`
- `scripts/revocation_rules.py`
- `scripts/scenario_harness.py`
- `scripts/schema_validate.py`
- `scripts/self_incrimination.py`
- `scripts/speedy_trial.py`
- `spec/D14-adversarial-critique.md`
- `templates/apl-favorable-order-findings-request.md`
- `templates/apl-post-verdict-decision-tree.md`
- `templates/apl-preservation-ledger.md`
- `templates/apl-state-appeal-response-checklist.md`
- `templates/evd-admissibility-matrix.md`
- `templates/evd-authentication-foundation-scripts.md`
- `templates/evd-confrontation-analysis-tree.md`
- `templates/evd-daubert-motion.md`
- `templates/evd-expert-challenge-checklist.md`
- `templates/evd-hearsay-decision-tree.md`
- `templates/evd-impeachment-protocol.md`
- `templates/evd-objection-response-card.md`
- `templates/evd-rape-shield-motion.md`
- `templates/rev-court-request-for-findings-and-credit.md`
- `templates/rev-evidentiary-objection-card.md`
- `templates/rev-po-cross-examination-protocol.md`
- `templates/rev-revocation-hearing-script.md`
- `templates/rev-revocation-order-audit-checklist.md`
- `templates/rev-sentencing-alternatives-worksheet.md`
- `templates/trl-cause-challenge-record-script.md`
- `templates/trl-closing-argument-objection-card.md`
- `templates/trl-cross-chapter-planner.md`
- `templates/trl-directed-verdict-motion-script.md`
- `templates/trl-element-proof-audit.md`
- `templates/trl-jury-charge-request-checklist.md`
- `templates/trl-voir-dire-question-bank.md`
- `tests/test_redteam_calc.py`
- `tests/test_v2_hardening.py`

### Removed

- none

## 2. Installed ChatGPT skill (per audit branch `docs/governance/volume-ii-release-gate.md` and correction register)
Known structure (from that register only): root `SKILL.md`, `references/`, `scripts/deadlines.py`. **Not inspected — no access.**

| Known path | In RC? | Parity |
|---|---|---|
| `SKILL.md` (root) | Yes — different skill (name `georgia-criminal-defense`) | Unknown — cannot compare |
| `references/` | Yes — 25 reference modules | Unknown — contents not inspected |
| `scripts/deadlines.py` | **No** — RC engine is `scripts/ga_deadlines.py` (single deadline engine) | Not comparable |

**No parity claim is made.** Files that could not be inspected: every file of the installed ChatGPT skill; any installed copy of the Claude skill.

## 3. GitHub repository scaffold skill (`skill/SKILL.md`, name `georgia-criminal-defense-elite`)
Inspected (9-rule placeholder). Left unchanged on the candidate branch; the complete candidate is added alongside at `skill/georgia-criminal-defense/`.
