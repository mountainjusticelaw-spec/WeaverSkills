# Implementation status

Last updated: 2026-11-26. The tables below describe the current state; dated changes are in the [change log](#change-log-newest-first) at the end.

## In place

| Area | State |
|---|---|
| Foundation | `foundation/` FOUNDATION 1.1.0, AUTHORIZATION 1.0.0, EVALUATION 1.1.0, OPERATING, CAPABILITIES, INTEGRATIONS incorporated on `main`. Owner decisions versus implemented conventions, proposals, and open questions: [decisions/0003](decisions/0003-owner-decisions-versus-incorporation.md) |
| Entry points | `CLAUDE.md` (imports foundation) and `AGENTS.md` (directs Codex to the same files) |
| Tooling | On `main`: `scripts/validate.py` (catalog, frontmatter via safe YAML with duplicate-key and type checks, links, git-aware secret scan, upstream provenance hashes and local-change records, declared changes, license presence, full package inventory with caches and installs prohibited, portability rule for imported packages, machine-checkable evaluation evidence in `evals/results.json` tied to catalog version and an evaluation fingerprint covering package content and case definitions), `scripts/upstream.py` (pinned retrieval, upstream-to-local diff, `record-local`), 52 unit tests including an isolated-copy boundary test, plus 15 tests of the second pilot's runner scripts (`scripts/test_pilot_harness.py`, stand-in only; on `main` since PR #6). CI on every PR |
| Imported (branch B-059) | [imported/](imported/README.md): cold plugin library (1,084 skills from 129 plugins, duplicates removed; 1,002 copied, 9 pointing to the same firm skill, 73 listed only, 3 files omitted), snapshots of `georgia-criminal-defense-elite`, `elite-georgia-civil-litigation-strategist`, and the agent-28 design. Not catalogued, inspected, or evaluated. Link checks skip the library's verbatim copies; the credential scan does not |
| Skill catalog | **69 packages** on `main` (counted from `catalog.json` on 2026-11-26, after PR #48): 21 firm originals, 48 upstream (40 adapted, 8 unchanged); 35 of them are in the `legal` category. Risk classes (decision 0015, on branch `foundation/consolidate-rules`): 21 low, 12 moderate, 36 high. Six are evaluated as of 2026-11-04 (B-003): verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, security-and-hardening, and idea-assessment. The rest are structurally checked. Two are installed for supervised internal use without evaluation (`evidence-ingest`, `evidence-ingest-legal` in ChatGPT Work personal skills; [decision 0006](decisions/0006-evidence-ingest-supervised-installation.md)). Five have stored copies in Dropbox, which is not installation. Imported packages carry portable spending, disclosure, and authority boundaries where they run paid or outward actions. Per-package evidence: [skills/VERIFICATION.md](skills/VERIFICATION.md) |
| Loading | [skills/LOADING.md](skills/LOADING.md): Claude Code and Codex instructions verified against current docs; Claude Code discovery observed in a scratch project (flat layout discovered, category layout not) |
| Candidates | [sources/candidates.md](sources/candidates.md): 52 deduplicated skill candidates with dispositions; [sources/tools.md](sources/tools.md): 9 executable tools, none installed |
| Engagements | Two active office-system engagements: [law-office-agents](engagements/law-office-agents/README.md) (opened 2026-11-19, PR #27; [decision 0016](decisions/0016-law-office-agents-scope-and-evidence-platforms.md); B-011 done; design stage; shared rules and five draft prompts; only Discovery Intake has an owner-approved design) and [weaver-law-office](engagements/weaver-law-office/README.md) (opened 2026-11-26 on this branch; Docket/obligation-register concepts; [decision 0017](decisions/0017-office-bot-packs-engagement-scoped.md) proposed). No client material in the repository |
| Research inputs | [sources/inputs/2026-10-31-research/](sources/inputs/2026-10-31-research/README.md) with hashes and contradictions |
| Knowledge | 4 lessons in `knowledge/lessons/`; 2 pilots in `knowledge/pilots/` |
| Daily review | Scheduled daily skill review began 2026-11-19 ([reviews/daily/](reviews/daily/ROTATION.md)). First run repaired opportunity-development (0.3.0), research-evidence-assessment (0.2.0), and engagement-handoff (0.3.0); still structurally checked, new cases not run (B-110). 2026-11-20 repaired institutional-learning (0.3.0), skill-discovery-assessment (0.2.0, adds a read-only hidden-text scanner with tests), and skill-creation-improvement (0.2.0, evaluation record aligned with EVALUATION.md 1.1.0); new cases not run (B-113). 2026-11-25 repaired three upstream-adapted packages after confirming both upstreams unchanged: security-audit (0.3.0, confidential output location), accessibility (0.3.0, contrast ratios, complete AAA list), core-web-vitals (0.2.0, Vue/React/Next.js examples and browser-support facts); new cases not run (B-117) |
| Pilot | verification-before-completion, systematic-debugging, idea-assessment run on small tasks in Claude Code 2.1.316 scratch projects with and without the skills ([record](knowledge/pilots/2026-10-31-three-skills/README.md)). idea-assessment activated on its own and improved the answer, with one unlabeled-claim failure; the two process skills did not activate on easy tasks, so no effect either way. Builder judge; not evaluation evidence; statuses unchanged. Codex not tested. **Second pilot (2026-11-01):** idea-assessment 0.3.0 made no unsupported provider claim in 6 of 6 runs (0.2.0: 2 of 3 made one), but E6 failed 3 of 3 in automatic mode for a missing confidence level (B-048, guidance corrected in 0.3.1, not re-run); 27 harder coding task-runs (nine per task) all produced correct artifacts with the agent's own checks visible in every transcript, so no outcome effect is shown; the process skills activated in 0 of 9 automatic-mode runs; explicit systematic-debugging changed the process (failing test written first in 2 of 3) ([record](knowledge/pilots/2026-11-01-e6-and-harder-pilot/README.md)) |

## Skills by category

| Category | Skills |
|---|---|
| consulting | idea-assessment, opportunity-development |
| research | research-evidence-assessment, evidence-ingest, evidence-ingest-legal (`evidence-ingest` 0.3.1 on `main` at `f4d47d5`, PR #13; legal 0.3.2 on `main` at `85c1a9e`, with quote-conflict fixes merged at `e544e56` (PR #20); transcription uncertainties or word disagreements touching proposed quotes block until image confirmation, and the gate recomputes conflicts from verified page text and transcription files; supplement-only Bates numbers block until image confirmation, and disagreement between layers stays ambiguous; installed copies remain 0.2.0, decision 0006; decision 0007 approves exact 0.3.1 trees at `6e173f8` but not later legal revisions; script regressions and a builder-run baseline, not evaluated); claim-verification-states 0.1.0 (claim states and dimensions A–E; B-126; structurally checked, not evaluated; `high` risk) |
| operations | engagement-handoff, institutional-learning |
| skill-engineering | skill-discovery-assessment, skill-creation-improvement |
| engineering | verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, testing-strategy, performance-optimization, weaver-it 0.2.0 (technical-lead orchestrator; 0.1.0 via PR #48 at `7aac9d1`, 0.2.0 via PR #56), independent-technical-auditor 1.8.1 |
| security | security-and-hardening, security-audit |
| architecture | architecture-designer, api-and-interface-design, documentation-and-adrs |
| data | sql-pro, greenfield-migration, deprecation-and-migration |
| web | accessibility, core-web-vitals, performance, frontend-design |
| reliability | observability-and-instrumentation, incident-response |
| integrations | mcp-builder |
| legal | ga-criminal-deadline-sentinel 0.1.0 (Georgia criminal and DDS deadlines; PR #26, merged into `main` at `dd520c1`); ga-civil-litigation, ga-domestic-relations, ga-real-property, ga-estates-trusts, ga-personal-injury 0.1.0 (Georgia practice-area workbenches with deadlines, intake and conflicts, case workbench, client updates and authority checks; PR #29, merged into `main` at `eb6d3ae`; #26 and #29 merged on the owner's instruction of 2026-11-19); elite-georgia-civil-litigation-strategist 0.1.0 (the owner's standalone v2.8 condensed to a short `SKILL.md` plus references, with a 127-row authority pre-check of 2026-11-25 and 32 eval cases; PR #42, merged into `main` at `d0a4f26`, B-095); ga-statute-authority-ledger 0.1.0 (statute text ledger and citation checker for the DUI and arrest-to-trial slice; PR #34, merged into `main` at `3347e16`, B-090); georgia-obligation-register-draft 0.1.0 (draft-only obligation register orchestrating existing deadline skills; B-125; engagement weaver-law-office; decision 0017 proposed; `high` risk). Also 26 Georgia civil court-document skills imported from codearranger/claude-legal (`ga-cobb`, `ga-deadlines`, `ga-family-law` and others; branch `skill/ga-court-docs-import`, PR #21). All structurally checked, not evaluated |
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

## Change log (newest first)

### 2026-11-26

- Branch `cursor/obligation-register-and-claim-states-88f7` (B-125, B-126): adds `georgia-obligation-register-draft` 0.1.0 (`legal`, `high`) and `claim-verification-states` 0.1.0 (`research`, `high`) from the office-bot / Docket concepts rebuild ([research](sources/research/2026-11-26-office-bot-concepts-rebuild/README.md); [engagement](engagements/weaver-law-office/README.md); [decision 0017](decisions/0017-office-bot-packs-engagement-scoped.md) proposed). Both structurally checked, not evaluated or installed. The register orchestrates `ga-deadlines` / `ga-criminal-deadline-sentinel` and does not ship a second day-count calculator. Decision and backlog IDs were renumbered on merge with `main` (main already used 0014–0016 and B-120–B-121).
- Validator: `supervised_install` must now name a numbered record `decisions/NNNN-<topic>.md` inside `decisions/`, with exactly one Status line starting `accepted` and one Decided by line starting `owner`. It no longer accepts the template, a path outside `decisions/`, or a record the agent decided (Cursor review finding on PR #49). Six new tests.
- Audit of `weaver-it` 0.1.0 at `2c356e7` ([record](engagements/weaver-it/audits/2026-11-26-weaver-it-audit/README.md)): 0 Critical, 5 High, 14 Medium, 11 Low. Disposition unchanged: synthetic development only, not installable. Top items: approval wording in `SKILL.md` (IA-002), missing moderate-class install controls (IA-001), kernel budget and join defects (KA-001, KA-002), unprotected `main` (GA-001). Tasks E-011 and E-012 added to the engagement.
- `weaver-it` 0.2.0: Boundaries section and approval wording fixed per audit findings IA-001, IA-002, IA-005 and IA-008; 28 eval cases including 7 critical boundary cases; moderate-class install controls now present. Still `structurally-checked`: no evaluation run.
- Daily skill review (branch `research/daily-skill-review-2026-11-26`, draft PR; [review](reviews/daily/2026-11-26.md)): `performance`, `frontend-design` and `architecture-designer` repaired to 0.2.0 with change records and new eval cases; all three stay structurally checked. Discovery: `pleading-injection-guard` (MIT) recorded as a strong candidate for screening received documents before AI reads them (B-123); the Lawve skills blocked in B-112 are readable from the lawve-ai GitHub mirror.
- PR #48 (`claude/eloquent-shannon-awbv4y`, B-118) merged into `main` at `7aac9d1`: adds `weaver-it` 0.1.0, the owner's technical-lead skill ([decision 0013](decisions/0013-weaver-it-skill.md); [engagement record](engagements/weaver-it/README.md)), structurally checked, 22 builder-run tests pass, not evaluated or installed; its offline reference kernel carries 22 open findings from the 2026-11-25 adjudication (synthetic development only). It also brings in `independent-technical-auditor` 1.8.1 (decision 0012; query-plan evidence now follows the database engine). Both are classed `moderate`.

### 2026-11-25

- PR #34 (`claude/project-thread-23bnmf`, B-090) merged into `main` at `3347e16` on the owner's instruction of 2026-11-25 and added `ga-statute-authority-ledger` 0.1.0 ([decision 0010](decisions/0010-ga-statute-authority-ledger.md)): a checked ledger of 21 Georgia Code sections for DUI, implied consent and the arrest-to-trial chain (11 mirror-text rows, 10 LEAD stubs for sections 2026 Acts are reported to touch, none VERIFIED) with a standard-library checker; structurally checked, not evaluated.
- PR #21 (`skill/ga-court-docs-import`) merged into `main` at `1e269b7` (this line said "not yet merged" until 2026-11-26): it adds a `legal` category with 26 Georgia civil court-document skills from codearranger/claude-legal @ `ff9c340`, all adapted and structurally checked, not evaluated (B-076 to B-080; [record](sources/research/2026-11-17-legal-skill-sources/README.md)). It also narrows the validator's governance-path check so legal prose such as "foundation/proof" is not flagged.
- PR #22 (`foundation/consolidate-skill-repos`, B-059) merged into `main` at `a922860` (2026-11-25): it consolidates the owner's skill repositories here under `imported/` and adds the `skill-library` router ([decision 0008](decisions/0008-consolidate-skill-repositories.md)).
- Also merged, not described in this file before 2026-11-26: PR #23 (`research/georgia-answer-benchmark`, `afabb43`), PR #25 (`skill/evidence-transcript-passages`, `4f23c06`), PR #36 (Dependabot GitHub Actions update, `2e33016`), PR #45 (`claude/project-thread-pkj406`, `bb5ba98`) and PR #47 (`claude/project-thread-23bnmf`, `eae3961`).

### 2026-11-19

- PR #26 (`ga-criminal-deadline-sentinel`) and PR #29 (five Georgia practice-area skills) merged into `main` on the owner's instruction (`dd520c1`, `eb6d3ae`); all six legal packages are structurally checked, not evaluated and not installed (B-070, B-071).

### 2026-11-01 to 2026-11-05

- PR #18 merged `evidence-ingest-legal` 0.3.2 into `main` at `85c1a9e` (B-057): a transcription uncertainty or word disagreement touching a proposed quote is named on the gate row and blocks until the page image is confirmed.
- PR #20 merged quote-review fixes into `main` at `e544e56` (B-058): the gate recomputes conflicts from verified page text and transcription files; a one-character uncertain word counts when it is a whole word of the quote; `gate.md` continues to name a confirmed conflict when another reason blocks the row. `evidence-ingest` remains 0.3.1.
- PR #13 merged both packages' 0.3.1 revisions into `main` at `f4d47d5ff7b5c9e8fa2ef6b42a4d76ae8fd3dc6b` on the owner's instruction. That revision fixes unknown image counts being treated as complete coverage, Bates numbers that exist only in the OCR supplement, and mixed-input batch accounting ([record](sources/research/2026-11-02-evidence-ingest-0.3.1/README.md)). A supplement-only number blocks until the page image is confirmed, and a disagreement between the primary text and the OCR supplement stays ambiguous. `main` at `65d6211` had recorded a different legal 0.3.1 (a unique primary-layer number wins, and a supplement-only number does not block a native quotation, B-056 as first written); the merge keeps the stricter rule from `cursor/evidence-ingest-accounting-9a65`. Still structurally checked, not evaluated (B-050).
- Installed copies remain 0.2.0. Decision 0007 approved replacing both copies with the exact 0.3.1 trees at `main` `6e173f8`, but the copy is not done and that approval does not cover later legal revisions; the owner must name the revision to install (B-054).
- PR #10 merged `evidence-ingest` and `evidence-ingest-legal` 0.3.0 into `main` at `9904b6bd4eb8fc77199a49349d68a988ed86baba` (B-053; [record](sources/research/2026-11-01-evidence-ingest-0.3.0-repairs/README.md)).
- PR #5 merged into `main` on the owner's instruction (`0f249e5`): `evidence-ingest` 0.2.0 and `evidence-ingest-legal` 0.2.0, structurally checked, installed for supervised internal use in ChatGPT Work personal skills ([decision 0006](decisions/0006-evidence-ingest-supervised-installation.md)); not evaluated (B-050).
- PR #4 merged into `main` on the owner's instruction (`0ed0dbc`, regular merge commit). E6 regression and a harder debugging/verification pilot run ([record](knowledge/pilots/2026-11-01-e6-and-harder-pilot/README.md)).

### 2026-10-31

- PR #3 merged into PR #2's branch and PR #2 merged into `main` on the owner's instruction ([decision 0004](decisions/0004-merge-to-main-is-incorporation.md)); incorporation is not adoption of proposed policies ([decision 0003](decisions/0003-owner-decisions-versus-incorporation.md)).
- Three-skill pilot recorded ([knowledge/pilots/2026-10-31-three-skills](knowledge/pilots/2026-10-31-three-skills/README.md)).
- idea-assessment 0.3.0 repairs the pilot's unlabeled-assumption failure (B-042), and the Dropbox AI skills folder was verified and adopted as storage (decision 0005), holding three skill versions with records.
