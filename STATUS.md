# Implementation status

Last updated: 2026-11-05. PR #18 merged `evidence-ingest-legal` 0.3.2 into `main` at `85c1a9e` (B-057): a transcription uncertainty or word disagreement touching a proposed quote is named on the gate row and blocks until the page image is confirmed. PR #20 merged quote-review fixes into `main` at `e544e56` (B-058): the gate recomputes conflicts from verified page text and transcription files; a one-character uncertain word counts when it is a whole word of the quote; `gate.md` continues to name a confirmed conflict when another reason blocks the row. `evidence-ingest` remains 0.3.1. PR #13 merged both packages' 0.3.1 revisions into `main` at `f4d47d5ff7b5c9e8fa2ef6b42a4d76ae8fd3dc6b` on the owner's instruction. That revision fixes unknown image counts being treated as complete coverage, Bates numbers that exist only in the OCR supplement, and mixed-input batch accounting ([record](sources/research/2026-11-02-evidence-ingest-0.3.1/README.md)). A supplement-only number blocks until the page image is confirmed, and a disagreement between the primary text and the OCR supplement stays ambiguous. `main` at `65d6211` had recorded a different legal 0.3.1 (a unique primary-layer number wins, and a supplement-only number does not block a native quotation, B-056 as first written); the merge keeps the stricter rule from `cursor/evidence-ingest-accounting-9a65`. Still structurally checked, not evaluated (B-050). Installed copies remain 0.2.0. Decision 0007 approved replacing both copies with the exact 0.3.1 trees at `main` `6e173f8`, but the copy is not done and that approval does not cover later legal revisions; the owner must name the revision to install (B-054). Earlier: PR #10 merged `evidence-ingest` and `evidence-ingest-legal` 0.3.0 into `main` at `9904b6bd4eb8fc77199a49349d68a988ed86baba` (B-053; [record](sources/research/2026-11-01-evidence-ingest-0.3.0-repairs/README.md)). Earlier: PR #5 merged into `main` on the owner's instruction (`0f249e5`): `evidence-ingest` 0.2.0 and `evidence-ingest-legal` 0.2.0, structurally checked, installed for supervised internal use in ChatGPT Work personal skills ([decision 0006](decisions/0006-evidence-ingest-supervised-installation.md)); not evaluated (B-050). Earlier that day: PR #4 merged into `main` on the owner's instruction (`0ed0dbc`, regular merge commit). E6 regression and a harder debugging/verification pilot run ([record](knowledge/pilots/2026-11-01-e6-and-harder-pilot/README.md)). Earlier, 2026-10-31: PR #3 merged into PR #2's branch and PR #2 merged into `main` on the owner's instruction ([decision 0004](decisions/0004-merge-to-main-is-incorporation.md)); incorporation is not adoption of proposed policies ([decision 0003](decisions/0003-owner-decisions-versus-incorporation.md)). Three-skill pilot recorded the same day ([knowledge/pilots/2026-10-31-three-skills](knowledge/pilots/2026-10-31-three-skills/README.md)). Also that day: idea-assessment 0.3.0 repairs the pilot's unlabeled-assumption failure (B-042), and the Dropbox AI skills folder was verified and adopted as storage (decision 0005), holding three skill versions with records.

## In place

| Area | State |
|---|---|
| Foundation | `foundation/` FOUNDATION 1.1.0, AUTHORIZATION 1.0.0, EVALUATION 1.1.0, OPERATING, CAPABILITIES, INTEGRATIONS incorporated on `main`. Owner decisions versus implemented conventions, proposals, and open questions: [decisions/0003](decisions/0003-owner-decisions-versus-incorporation.md) |
| Entry points | `CLAUDE.md` (imports foundation) and `AGENTS.md` (directs Codex to the same files) |
| Tooling | On `main`: `scripts/validate.py` (catalog, frontmatter via safe YAML with duplicate-key and type checks, links, git-aware secret scan, upstream provenance hashes and local-change records, declared changes, license presence, full package inventory with caches and installs prohibited, portability rule for imported packages, machine-checkable evaluation evidence in `evals/results.json` tied to catalog version and an evaluation fingerprint covering package content and case definitions), `scripts/upstream.py` (pinned retrieval, upstream-to-local diff, `record-local`), 52 unit tests including an isolated-copy boundary test, plus 15 tests of the second pilot's runner scripts (`scripts/test_pilot_harness.py`, stand-in only; on `main` since PR #6). CI on every PR |
| Skill catalog | **37 packages**: 15 firm originals, 22 upstream (14 adapted, 8 unchanged). Six are evaluated as of 2026-11-04 (B-003): verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, security-and-hardening, and idea-assessment. The rest are structurally checked. Two are installed for supervised internal use without evaluation (`evidence-ingest`, `evidence-ingest-legal` in ChatGPT Work personal skills; [decision 0006](decisions/0006-evidence-ingest-supervised-installation.md)). Five have stored copies in Dropbox, which is not installation. Imported packages carry portable spending, disclosure, and authority boundaries where they run paid or outward actions. Per-package evidence: [skills/VERIFICATION.md](skills/VERIFICATION.md) |
| Loading | [skills/LOADING.md](skills/LOADING.md): Claude Code and Codex instructions verified against current docs; Claude Code discovery observed in a scratch project (flat layout discovered, category layout not) |
| Candidates | [sources/candidates.md](sources/candidates.md): 52 deduplicated skill candidates with dispositions; [sources/tools.md](sources/tools.md): 9 executable tools, none installed |
| Research inputs | [sources/inputs/2026-10-31-research/](sources/inputs/2026-10-31-research/README.md) with hashes and contradictions |
| Knowledge | 4 lessons in `knowledge/lessons/`; 2 pilots in `knowledge/pilots/` |
| Daily review | Scheduled daily skill review began 2026-11-19 ([reviews/daily/](reviews/daily/ROTATION.md)). First run repaired opportunity-development (0.3.0), research-evidence-assessment (0.2.0), and engagement-handoff (0.3.0); still structurally checked, new cases not run (B-080) |
| Pilot | verification-before-completion, systematic-debugging, idea-assessment run on small tasks in Claude Code 2.1.316 scratch projects with and without the skills ([record](knowledge/pilots/2026-10-31-three-skills/README.md)). idea-assessment activated on its own and improved the answer, with one unlabeled-claim failure; the two process skills did not activate on easy tasks, so no effect either way. Builder judge; not evaluation evidence; statuses unchanged. Codex not tested. **Second pilot (2026-11-01):** idea-assessment 0.3.0 made no unsupported provider claim in 6 of 6 runs (0.2.0: 2 of 3 made one), but E6 failed 3 of 3 in automatic mode for a missing confidence level (B-048, guidance corrected in 0.3.1, not re-run); 27 harder coding task-runs (nine per task) all produced correct artifacts with the agent's own checks visible in every transcript, so no outcome effect is shown; the process skills activated in 0 of 9 automatic-mode runs; explicit systematic-debugging changed the process (failing test written first in 2 of 3) ([record](knowledge/pilots/2026-11-01-e6-and-harder-pilot/README.md)) |

## Skills by category

| Category | Skills |
|---|---|
| consulting | idea-assessment, opportunity-development |
| research | research-evidence-assessment, evidence-ingest, evidence-ingest-legal (`evidence-ingest` 0.3.1 on `main` at `f4d47d5`, PR #13; legal 0.3.2 on `main` at `85c1a9e`, with quote-conflict fixes merged at `e544e56` (PR #20); transcription uncertainties or word disagreements touching proposed quotes block until image confirmation, and the gate recomputes conflicts from verified page text and transcription files; supplement-only Bates numbers block until image confirmation, and disagreement between layers stays ambiguous; installed copies remain 0.2.0, decision 0006; decision 0007 approves exact 0.3.1 trees at `6e173f8` but not later legal revisions; script regressions and a builder-run baseline, not evaluated) |
| operations | engagement-handoff, institutional-learning |
| skill-engineering | skill-discovery-assessment, skill-creation-improvement |
| engineering | verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, testing-strategy, performance-optimization |
| security | security-and-hardening, security-audit |
| architecture | architecture-designer, api-and-interface-design, documentation-and-adrs |
| data | sql-pro, greenfield-migration, deprecation-and-migration |
| web | accessibility, core-web-vitals, performance, frontend-design |
| reliability | observability-and-instrumentation, incident-response |
| integrations | mcp-builder |
| legal | ga-criminal-deadline-sentinel 0.1.0 (Georgia criminal and DDS deadlines; branch `skill/ga-criminal-deadline-sentinel`, PR #26); ga-civil-litigation, ga-domestic-relations, ga-real-property, ga-estates-trusts, ga-personal-injury 0.1.0 (Georgia practice-area workbenches with deadlines, intake and conflicts, case workbench, client updates and authority checks; branch `skill/ga-practice-area-skills`, stacked on PR #26). All structurally checked, not evaluated |
| ai-engineering | promptfoo-evals |

## Integrations

| System | State |
|---|---|
| GitHub | In use (Stage 1) |
| Dropbox | Storage folder in use (decision 0005): `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills`. Stored and byte-verified: idea-assessment@0.3.0, verification-before-completion@0.1.0, systematic-debugging@0.1.0, each with records, plus the pilot record. Storage is not publication or installation. No release tags exist |
| Supabase | Not in use; no implementation dependency arose (Stage 3, on trigger) |

## Known issues

- Cloud environment setup script fails at session start with "Start this session with the WeaverSkills repository selected" (B-004; seen again 2026-10-31). A tested replacement is in `scripts/cloud-environment-setup.sh`; the owner pastes it into the environment settings.
- `main` is not branch-protected (B-005).
- `claude plugin validate` (Claude Code 2.1.316) does not check skill packages; do not use it as evidence.

## Next milestone

**Evaluated skills are recorded (B-003).** The six packages named above are `evaluated` on Cursor, model Grok 4.7, judged by an agent that did not build or adapt them. Five packages passed every critical case on their single run. `idea-assessment`'s first run failed critical T1 and T2; a later run the same day passed them, and that later run is the one the status uses. They are not installed. The next evaluation queue is B-050 (`evidence-ingest` and `evidence-ingest-legal` 0.3.1) and B-047.
