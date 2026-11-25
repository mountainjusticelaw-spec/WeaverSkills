# 01 — Complete System Inventory

Generated 2026-10-30. Repository `mountainjusticelaw-spec/georgia-criminal-defense-elite`: branches `main` @ `dbb2a20` and `audit/volume-ii-corrections-2026-10-30` @ `1cfe001` (inspected via shallow fetch; history depth limited).

## A. Findings

1. **GitHub holds a preproduction scaffold, not a complete skill.** `skill/SKILL.md` is a 9-rule placeholder; there are no `references/`, `scripts/`, executable tests, templates, CI workflows, or release archives on either branch.
2. **The complete Claude skill exists only outside GitHub**: package `georgia-criminal-defense` v1 (delivered zip) and v2 (this audit, `/v2` working copy). Its skill name differs from the repo scaffold (`georgia-criminal-defense-elite`).
3. **Installed skill**: the version installed in any assistant (Claude or ChatGPT) is **not accessible from this session** — no comparison possible. The audit-branch release gate refers to an "installed ChatGPT skill" that was never supplied here.
4. **Grok research** is present only as repository-authored intake summaries (installments 1–3, 9, 11–13). Grok's claimed schemas, YAML templates, and test files were **never delivered** (repo notes confirm). No Grok primary text exists to audit beyond the summaries.
5. **Vincent research** is present as an intake summary (Vol II-A); Vincent Vol I is not in GitHub (supplied to Claude in-session only).
6. **Audit branch** contains a provisional correction register (IMM-01..05, DISC-01..04, SELF-01, GAP-01), 18 scenario specifications marked NOT EXECUTED, and a HOLD release gate. Author is not identified in-file; treated as an independent (non-Claude) stream. Its propositions were re-verified in this audit (02).

## B. GitHub files

| Path | Purpose | Last commit | Branch | sha256[:12] | In Claude package? | Defects / required amendment |
|---|---|---|---|---|---|---|
| `.gitignore` | Ignore rules (privileged/, matters/, secrets/) | c139cfc 2026-10-30 | main | 47678c31ce0e | no | — |
| `README.md` | Repo overview (scaffold) | c139cfc 2026-10-30 | main | a2a48efef7e4 | no | States Claude research not uploaded — now uploaded on audit branch |
| `docs/governance/authority-policy.md` | Authority/confidentiality policy | c139cfc 2026-10-30 | main | 75bebe9f4952 | no | — |
| `docs/reconciliation/REGISTER.md` | Empty reconciliation table | c139cfc 2026-10-30 | main | ef6657ae6b62 | no | Empty; populated by Claude reconciliation (new file, original retained) |
| `docs/reconciliation/grok-installments-01-02-review-queue.md` | Grok verification queue | c139cfc 2026-10-30 | main | c605d288cc12 | no | — |
| `docs/reconciliation/volume-02-part-a-verification-queue.md` | Vol II-A queue (all PENDING) | c139cfc 2026-10-30 | main | 238d215df24b | no | All rows PENDING — resolved by Claude SU-1..SU-14 (see 02) |
| `docs/research/README.md` | Intake rules | c139cfc 2026-10-30 | main | 776cb2ba61d8 | no | — |
| `docs/research/grok/installment-09-completion-ledger.md` | Grok intake summary | c139cfc 2026-10-30 | main | 4a2146b8a903 | no | — |
| `docs/research/grok/volume-01/installment-01-intake.md` | Grok intake summary | c139cfc 2026-10-30 | main | 5ecbde7d7931 | no | — |
| `docs/research/grok/volume-01/installment-02-intake.md` | Grok intake summary | c139cfc 2026-10-30 | main | 4135d627d69a | no | — |
| `docs/research/grok/volume-01/installment-03-final-handoff.md` | Grok intake summary | c139cfc 2026-10-30 | main | a807c3247dad | no | — |
| `docs/research/grok/volume-01/installment-11-expansion-intake.md` | Grok intake summary | c139cfc 2026-10-30 | main | 27971f8c503e | no | — |
| `docs/research/grok/volume-02/installment-12-expansion-intake.md` | Grok intake summary | dbb2a20 2026-10-30 | main | cbe7431cb550 | no | — |
| `docs/research/grok/volume-02/installment-13-expansion-intake.md` | Grok intake summary | c139cfc 2026-10-30 | main | 642a202cff16 | no | — |
| `docs/research/vincent/volume-02-part-a-intake.md` | Vincent Vol II-A intake summary | c139cfc 2026-10-30 | main | 2a9039912508 | no | — |
| `docs/volumes/COMPLETION_LEDGER.md` | 15-deliverable ledger (scaffold) | c139cfc 2026-10-30 | main | 3dfce7f3d561 | no | Outdated — see 06 |
| `schemas/warrant-dependency.schema.json` | Warrant assertion dependency schema | c139cfc 2026-10-30 | main | 3efc8d751635 | no | — |
| `skill/SKILL.md` | Placeholder skill entrypoint (9 rules; name georgia-criminal-defense-elite) | c139cfc 2026-10-30 | main | 0d0060b93c2b | no | Placeholder; superseded by full skill — keep; add pointer (no overwrite) |
| `docs/governance/volume-ii-release-gate.md` | Provisional (non-Claude) register/spec — audit branch | 1cfe001 (branch tip) | audit/volume-ii-corrections-2026-10-30 | — | no | — |
| `docs/reconciliation/volume-ii-2026-10-30-correction-register.md` | Provisional (non-Claude) register/spec — audit branch | 1cfe001 (branch tip) | audit/volume-ii-corrections-2026-10-30 | — | no | — |
| `tests/volume-ii-scenario-acceptance.md` | Provisional (non-Claude) register/spec — audit branch | 1cfe001 (branch tip) | audit/volume-ii-corrections-2026-10-30 | — | no | — |

## C. Claude package v2 (candidate) — files, hashes, change vs v1

77 files. "v1" = package delivered earlier in this engagement.

| Path | sha256[:12] | Status |
|---|---|---|
| `README.md` | a4ccbbd60c1b | same as v1 |
| `SKILL.md` | 32b98f146e38 | changed vs v1 |
| `agents/adversarial-review.md` | d3a41f11106f | same as v1 |
| `agents/evidence-review.md` | fe1ae4ac2aa1 | same as v1 |
| `agents/forensics-experts.md` | 1c921a89bc5d | same as v1 |
| `agents/probation-revocation.md` | 3d36614ff9fe | same as v1 |
| `agents/procedure-deadlines.md` | b69e643da7ec | same as v1 |
| `agents/research-motions.md` | 685a2fa70527 | same as v1 |
| `agents/trial-appellate-preservation.md` | 6570b5e3c72f | same as v1 |
| `data/authorities.jsonl` | dcab7d7e7865 | same as v1 |
| `data/court_terms.json` | f46f19a7286a | same as v1 |
| `data/reconciliation/positions.json` | 9bbc8defcc0a | new in v2 |
| `evals/benchmarks.jsonl` | 672eeded08d5 | same as v1 |
| `evals/sample_run.json` | b09de92359d5 | same as v1 |
| `references/00-authority-ledger.md` | 517df9e8f47f | changed vs v1 |
| `references/01-issue-spotting-engine.md` | c4348b4b40e3 | same as v1 |
| `references/02-research-protocol.md` | a6a23fad3e08 | same as v1 |
| `references/03-procedure-deadlines.md` | bebabcc54ba8 | same as v1 |
| `references/04-charging-instrument.md` | e302092a86fa | same as v1 |
| `references/05-bond-speedy-trial.md` | ec4e62a66973 | changed vs v1 |
| `references/06-discovery-brady.md` | c74895d8975e | changed vs v1 |
| `references/07-suppression.md` | b2a873f9cf26 | changed vs v1 |
| `references/08-evidence-trial.md` | 568cf7135f53 | same as v1 |
| `references/09-defenses-immunity.md` | 05a58ec31d7e | changed vs v1 |
| `references/10-dui-traffic.md` | 17afe4328de1 | same as v1 |
| `references/11-sentencing-collateral.md` | 6462da0d1337 | same as v1 |
| `references/12-probation-revocation.md` | 133bc855eac5 | same as v1 |
| `references/13-juvenile.md` | 73bef8131f61 | same as v1 |
| `references/14-post-conviction.md` | 98a25b8b5bab | same as v1 |
| `references/15-agent-coordination.md` | 33d242d1dc47 | same as v1 |
| `references/16-offense-library.md` | 3d3f675a4584 | same as v1 |
| `references/17-forensics.md` | f30a018bc328 | same as v1 |
| `references/18-court-intelligence.md` | db0ba61690c1 | same as v1 |
| `references/19-statements-identification-arrest-competency.md` | c8d1d1584b0a | new in v2 |
| `references/20-immunity-discovery-speedy-preservation.md` | 01432cad4d44 | new in v2 |
| `schemas/affidavit-assertion.schema.json` | 8f3912facec6 | same as v1 |
| `schemas/authority-record.schema.json` | 74a3eb8300ff | same as v1 |
| `schemas/proposition.schema.json` | c38db49d8bf6 | same as v1 |
| `schemas/suppression-issue.schema.json` | 2fe1a0cffac9 | same as v1 |
| `scripts/affidavit_graph.py` | 524352833464 | changed vs v1 |
| `scripts/appeal_routes.py` | 8b09ee248d86 | new in v2 |
| `scripts/authority_db.py` | e1ea96a481a1 | changed vs v1 |
| `scripts/charging_rules.py` | 74fa43d220d8 | same as v1 |
| `scripts/ga_deadlines.py` | 3f129bde0d53 | changed vs v1 |
| `scripts/ledger_to_register.py` | 625f8bc678f4 | changed vs v1 |
| `scripts/privilege_guard.py` | 4860ddaa8ebf | changed vs v1 |
| `scripts/reconcile.py` | 5d8d2f4eed33 | new in v2 |
| `scripts/schema_validate.py` | 6ec474e1dd43 | new in v2 |
| `scripts/score_benchmark.py` | c368f42b2ec6 | same as v1 |
| `scripts/speedy_trial.py` | eead9354d042 | new in v2 |
| `spec/D01-executive-assessment.md` | 0db127828b94 | same as v1 |
| `spec/D02-competency-taxonomy.md` | 94e34cf3f629 | same as v1 |
| `spec/D03-issue-encyclopedia.md` | 337fc239d292 | same as v1 |
| `spec/D04-authority-library-spec.md` | 721a7a19aa76 | same as v1 |
| `spec/D05-agent-architecture.md` | 7eefc0c239f4 | same as v1 |
| `spec/D06-litigation-workflows.md` | e20afd8bc19d | same as v1 |
| `spec/D07-decision-trees.md` | 12e3c25c481d | same as v1 |
| `spec/D08-work-product-standards.md` | 33fc9f98e244 | same as v1 |
| `spec/D09-technology-blueprint.md` | 0bf545fe642a | same as v1 |
| `spec/D10-continuous-improvement-qa.md` | 152b205d2c63 | same as v1 |
| `spec/D11-gap-analysis.md` | 84c90c111ff7 | same as v1 |
| `spec/D12-roadmap.md` | cf2394648653 | same as v1 |
| `spec/D13-skill-specification.md` | b0b48af3cca5 | same as v1 |
| `spec/D15-master-specification.md` | 2a6097b80958 | same as v1 |
| `templates/attorney-decision-brief.md` | 55400405dd78 | same as v1 |
| `templates/count-matrix.md` | e0fa9076ce49 | same as v1 |
| `templates/missing-evidence-record.md` | 39944dfdc844 | same as v1 |
| `templates/motion-skeleton.md` | 82e22b483e3a | same as v1 |
| `templates/preservation-log.md` | d639473a32c5 | same as v1 |
| `templates/research-memo.md` | 2931c5c1d124 | same as v1 |
| `templates/revocation-hearing-workup.md` | 27f07553aeba | same as v1 |
| `templates/warrant-assertion-audit.md` | 8c3717c35f8d | same as v1 |
| `tests/test_authority_db.py` | 372a5f8f0c98 | same as v1 |
| `tests/test_benchmarks.py` | bec421d11422 | changed vs v1 |
| `tests/test_ga_deadlines.py` | 1f51dd182fdd | same as v1 |
| `tests/test_v2_hardening.py` | 61dba8e6e8c3 | new in v2 |
| `tests/test_vol2_tools.py` | 25faf2cb67d7 | changed vs v1 |

## D. Final update (release candidate)

- Complete release-candidate file list with sha256 for all 120 files: `MANIFEST.json` (this folder); package path on this branch: `skill/georgia-criminal-defense/`.
- Section C above lists the v2 working copy at an earlier point; MANIFEST.json supersedes it.
- GitHub `main` and `audit/volume-ii-corrections-2026-10-30` are unchanged by this branch; existing `skill/SKILL.md`, README and registers are not modified.
- Comparison against the installed/known skill structures: `FINAL_COMPARISON.md`.
