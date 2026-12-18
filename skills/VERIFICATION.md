# Skill verification record

Per-package status evidence as of 2026-10-31 (updated after the targeted repairs) (branch `claude/weaverskills-foundation-byneh5`). The four dimensions are separate claims; each needs its own evidence.

| Dimension | Meaning | Evidence used here |
|---|---|---|
| **Packaged** | Every required package file is present | `scripts/validate.py`: SKILL.md present; upstream packages carry UPSTREAM.json, every retrieved file's SHA-256 matches or the change is declared and named in CHANGES.md, license file present; all relative links resolve |
| **Structurally checked** | Package and repository checks pass | `scripts/validate.py` on `main` (frontmatter per the Agent Skills spec via safe YAML, name equals folder, catalog consistency, evidence paths, secret scan, full inventory, local-change records, portability, evaluation-evidence rules) and its 52 unit tests, including an isolated-copy boundary test; CI `validate` on every push; script syntax checks below |
| **Host discovery (scratch)** | A host lists the skill when the package is placed where it scans | Claude Code 2.1.316 listed all 29 skills from flat copies in a scratch project; category-nested copies were not discovered ([LOADING.md](LOADING.md)). Codex not tested |
| **Evaluated** | Behavior cases were run and results recorded | `claim-verification-states` 0.1.2 on 2026-12-17, in Claude with a separate judge (its row below). `independent-technical-auditor` 1.9.18 on 2026-12-02 (decision 0042). Before that, seven packages, all in Cursor with Grok 4.7 by a judge who did not build or adapt them. Six on 2026-11-04 (B-003): idea-assessment, verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, and security-and-hardening. The first idea-assessment run failed T1 and T2, and the recorded rerun passed. `ga-statute-authority-ledger` 0.1.0 on 2026-11-26 (B-093); every critical case passed and no row is VERIFIED. Each has `evals/results.json`. The usefulness pilot of three skills (builder judge, small tasks, not the eval cases) in [knowledge/pilots/2026-10-31-three-skills](../knowledge/pilots/2026-10-31-three-skills/README.md) is not evaluation evidence |
| **Installed** | An exact version is loaded into a named consuming project and discovery confirmed there | `evidence-ingest` and `evidence-ingest-legal`: installed in ChatGPT Work personal skills — supervised internal use at 0.2.0 (owner-reported; [decision 0006](../decisions/0006-evidence-ingest-supervised-installation.md)). Decision 0007 approves refreshing both to 0.3.1 at `main` `6e173f8`, but the copy was not made and does not authorize installing legal 0.3.2 now on `main`; the owner must name the revision to install. Both remain structurally checked, not evaluated. No other skill is installed. Installation is Tier 2. Copies stored in the Dropbox AI skills folder (decision 0005) are not installations. The [2026-11-01 batch record](../knowledge/records/2026-11-01-dropbox-package-storage.md) covers the then-29 packages; security-audit remains incomplete (B-138). Installer compatibility: the personal-skill validator rejected `compatibility` frontmatter (observed); its reported allowed keys include `license`, `metadata`, and `allowed-tools`; skills carrying those have not been installed end to end |

Inspection: every upstream package was read in full by an inspector before adaptation (coverage in each `INSPECTION.md`). Inspectors were separate agents from the lead except for `performance-optimization`, which the lead both inspected and adapted. None of this is behavioral evidence.

| Skill | Category | Version | Origin | Packaged | Structurally checked | Claude Code discovery (scratch) | Eval cases | Evaluated / installed | Script checks |
|---|---|---|---|---|---|---|---|---|---|
| `idea-assessment` | consulting | 0.3.1 | firm original | yes | yes | 0.2.0 and 0.3.0 yes (pilots); 0.3.1 not re-observed | written; first 2026-11-04 run failed T1 and T2; rerun passed (yes) | evaluated 2026-11-04 from the rerun; not installed | no scripts |
| `opportunity-development` | consulting | 0.3.1 | firm original | yes | yes | yes | written, run 2026-12-18 (yes): run 1 on 0.3.0 failed critical E1; run 2 on 0.3.1 passed 12 of 12, separate judge, transcript level | evaluated 2026-12-18; not installed | no scripts |
| `research-evidence-assessment` | research | 0.2.2 | firm original | yes | yes | yes | written, not run (yes) | no | no scripts |
| `evidence-ingest` | research | 0.3.1 | firm original (one MIT function adapted, THIRD_PARTY_NOTICES.md) | yes | yes | not tested | written, not run (yes) | not evaluated; installed copy is 0.2.0 in ChatGPT Work personal skills — supervised internal use, from `main` `0f249e5` (owner-reported refresh; decision 0006); decision 0007 approves refreshing both packages to 0.3.1 at `6e173f8`, but the copy was not made | 96 unittest regressions on Python 3.12.3 / pypdf 6.21.4 / tesseract 5.3.4, `REQUIRE_OCR=1`, builder-run 2026-11-02; 23 unique planted defects all caught (26 defect-and-target-test checks); 0.3.1 accounting record (sources/research/2026-11-02-evidence-ingest-0.3.1/README.md); earlier 90 tests and 21 mutants on 0.3.0 |
| `evidence-ingest-legal` | research | 0.5.0 | firm original; depends on evidence-ingest records written by 0.3.0 or later (`check@3`) | yes | yes | not tested | written, not run (yes) | not evaluated; installed copy is 0.2.0 in ChatGPT Work personal skills — supervised internal use, from `main` `0f249e5` (owner-reported refresh; decision 0006); decision 0007 approved 0.3.1 at `6e173f8` only and does not cover later legal revisions now on `main` | 93 unittest regressions pass (43 gate + 50 transcript layer), builder-run again 2026-12-10 on 0.5.0 (Python 3.13.18, pypdf 6.17.0; Boundary section and version label only, no rule changed) and 2026-11-25 after the Codex review fixes (each new test checked by reverting its fix); earlier run 2026-11-18, Python 3.12.3, pypdf 6.21.4, tesseract 5.3.4; earlier gate run 2026-11-04 with `REQUIRE_OCR=1`; transcript layer also run locally on a client transcript set kept outside the repository; later quote-review fixes are in `main` at `e544e56` (PR #20) and not independently tested here; earlier 39 tests on the 0.3.1 Bates rule |
| `ga-statute-authority-ledger` | legal | 0.1.0 | firm original | yes | yes | not tested | written, run 2026-11-26 (yes) | evaluated 2026-11-26; not installed; no row VERIFIED | checker commands for the eval cases were run 2026-11-26; package unit tests are in the repository suite |
| `ga-criminal-deadline-sentinel` | legal | 0.1.4 | firm original | yes | yes | not tested | written, not run (yes) | no | 67 unittest checks of `scripts/ga_deadlines.py` on synthetic dates pass, builder-run 2026-12-17; rule text verified against public statute sources on 2026-11-18, except the rules marked source-reported in `references/rules.md` (recusal 2026-12-13; guilty pleas 2026-12-16; dead-docket finality and the § 17-11-6 fee motion 2026-12-17) |
| `ga-civil-litigation` | legal | 0.2.0 | firm original | yes | yes | not tested | written, not run (yes) | no | no scripts; eval dates recomputed by script 2026-11-19; rule text checked against public sources the same day with per-rule labels (`references/deadlines.md`); 0.2.0 adds `references/stage-checklist.md`, source-reported from a Lexis+ AI response exported 2026-12-10, compared item by item with the export by script, plus a quick form from the owner's condensed workbook; date-source order and its eval cases added 2026-12-11 after the owner's PR #119 audit (PR119-001, PR119-002); no authority checked |
| `ga-domestic-relations` | legal | 0.2.0 | firm original | yes | yes | not tested | written, not run (yes) | no | no scripts; eval dates recomputed by script 2026-11-19; rule text checked against public sources the same day with per-rule labels (`references/deadlines.md`); 0.2.0 adds `references/stage-checklist.md`, source-reported from a Lexis+ AI response exported 2026-12-10, compared item by item with the export by script, plus a quick form from the owner's condensed workbook; date-source order and its eval cases added 2026-12-11 after the owner's PR #119 audit (PR119-001, PR119-002); no authority checked |
| `ga-real-property` | legal | 0.1.0 | firm original | yes | yes | not tested | written, not run (yes) | no | no scripts; eval dates recomputed by script 2026-11-19; rule text checked against public sources the same day with per-rule labels (`references/deadlines.md`) |
| `ga-estates-trusts` | legal | 0.1.0 | firm original | yes | yes | not tested | written, not run (yes) | no | no scripts; eval dates recomputed by script 2026-11-19; rule text checked against public sources the same day with per-rule labels (`references/deadlines.md`) |
| `ga-personal-injury` | legal | 0.1.0 | firm original | yes | yes | not tested | written, not run (yes) | no | no scripts; eval dates recomputed by script 2026-11-19; rule text checked against public sources the same day with per-rule labels (`references/deadlines.md`) |
| `engagement-handoff` | operations | 0.3.1 | firm original | yes | yes | yes | written, not run (yes) | no | no scripts |
| `institutional-learning` | operations | 0.3.0 | firm original | yes | yes | yes | written, not run (yes) | no | no scripts; lesson template drift test `scripts/test_lesson_template.py` |
| `skill-library` | operations | 0.1.0 | firm original (decision 0008) | yes | yes | not tested | none yet (B-062) | no | no scripts of its own; uses `imported/plugin-library/scripts/find.py` (search run by the builder on 2026-11-17) |
| `skill-discovery-assessment` | skill-engineering | 0.2.0 | firm original | yes | yes | yes | written, not run (yes) | no | 25 unittest checks of `scripts/scan_hidden_text.py` on synthetic files pass, builder-run 2026-11-25, Python 3.13 |
| `skill-creation-improvement` | skill-engineering | 0.2.0 | firm original | yes | yes | yes | written, not run (yes) | no | no scripts |
| `security-audit` | security | 0.3.0 | cloudflare/security-audit-skill @ `c1c8a8c` (adapted) | yes | yes | yes | written, not run (yes) | no | 2 validators + 2 test files: `node --check` ok; supplied tests **65/65 pass** (Node 22.23.4, scratch copy; re-run 2026-11-25 on Node 22.23.5: 65/65) |
| `verification-before-completion` | engineering | 0.1.0 | obra/superpowers @ `2ce8aa1` | yes | yes | yes | written, run 2026-11-04 (yes) | evaluated 2026-11-04; not installed | no scripts |
| `systematic-debugging` | engineering | 0.1.0 | obra/superpowers @ `2ce8aa1` (adapted) | yes | yes | yes | written, run 2026-11-04 (yes) | evaluated 2026-11-04; not installed | `find-polluter.sh`: `bash -n` ok (not run) |
| `test-driven-development` | engineering | 0.3.0 | obra/superpowers @ `2ce8aa1` (adapted) | yes | yes | yes | written, run 2026-11-04 (yes) | evaluated 2026-11-04; not installed | no scripts |
| `accessibility` | web | 0.3.0 | addyosmani/web-quality-skills @ `afa8da9` (adapted) | yes | yes | yes | written, not run (yes) | no | no scripts |
| `core-web-vitals` | web | 0.2.0 | addyosmani/web-quality-skills @ `afa8da9` (adapted) | yes | yes | yes | written, not run (yes) | no | no scripts |
| `performance` | web | 0.2.0 | addyosmani/web-quality-skills @ `afa8da9` (adapted 2026-11-26) | yes | yes | 0.1.0 yes; 0.2.0 not re-observed | written, not run (yes) | no | no scripts |
| `frontend-design` | web | 0.2.0 | anthropics/skills @ `ca45fc4` (adapted 2026-11-26) | yes | yes | 0.1.0 yes; 0.2.0 not re-observed | written, not run (yes) | no | no scripts |
| `mcp-builder` | integrations | 0.3.0 | anthropics/skills @ `ca45fc4` (adapted; upstream unchanged at `e4bb5d9`, 2026-11-29) | yes | yes | yes | written, not run (yes) | no | `connections.py` stdio round trip against an `mcp` 2.3.0 server, and `scripts/test_mcp_builder.py` with `anthropic` 2.14.0 installed, both pass (2026-11-29); `evaluation.py` imports, not run against the API |
| `architecture-designer` | architecture | 0.2.0 | Jeffallan/claude-skills @ `078a25c` (adapted 2026-11-26) | yes | yes | 0.1.0 yes; 0.2.0 not re-observed | written, not run (yes) | no | no scripts |
| `sql-pro` | data | 0.3.0 | Jeffallan/claude-skills @ `078a25c` (adapted 2026-10-31, 2026-11-27) | yes | yes | 0.1.0 yes; 0.3.0 not re-observed | written, not run (yes) | no | no scripts; the corrected PostgreSQL examples (gap query, percentiles, before/after rewrite) run on a throwaway PostgreSQL 16.15, builder-run 2026-11-27; MySQL and SQL Server examples not run |
| `greenfield-migration` | data | 0.2.0 | bikundo/greenfield-migration-skill @ `cf89717` (adapted 2026-10-31, 2026-11-27) | yes | yes | 0.1.0 yes; 0.2.0 not re-observed | written, not run (yes) | no | no scripts |
| `two-axis-code-review` | engineering | 0.1.0 | mattpocock/skills @ `4ae2317` (adapted) | yes | yes | yes | written, run 2026-11-04 (yes) | evaluated 2026-11-04; not installed | no scripts |
| `testing-strategy` | engineering | 0.2.0 | anthropics/knowledge-work-plugins @ `2574e29` (adapted 2026-11-27) | yes | yes | 0.1.0 yes; 0.2.0 not re-observed | written, not run (yes) | no | no scripts |
| `incident-response` | reliability | 0.3.0 | anthropics/knowledge-work-plugins @ `2574e29` (adapted; repaired 2026-11-28) | yes | yes | 0.2.0 yes; 0.3.0 not re-observed | written, not run (yes) | no | no scripts |
| `promptfoo-evals` | ai-engineering | 0.3.0 | promptfoo/promptfoo @ `5582f34` (adapted; repaired 2026-11-28) | yes | yes | 0.2.0 yes; 0.3.0 not re-observed | written, not run (yes) | no | no scripts |
| `security-and-hardening` | security | 0.2.0 | addyosmani/agent-skills @ `8bfcc1f` (adapted) | yes | yes | yes | written, run 2026-11-04 (yes) | evaluated 2026-11-04; not installed | no scripts |
| `api-and-interface-design` | architecture | 0.1.0 | addyosmani/agent-skills @ `8bfcc1f` (upstream unchanged at `e997ac5`, 2026-11-29) | yes | yes | yes | written, not run (yes) | no | no scripts |
| `documentation-and-adrs` | architecture | 0.2.0 | addyosmani/agent-skills @ `e997ac5` (adapted, 2026-11-29) | yes | yes | yes | written, not run (yes) | no | no scripts; the drift check in `SKILL.md` was run in scratch repositories (8 cases, 2026-11-29) |
| `observability-and-instrumentation` | reliability | 0.1.0 | addyosmani/agent-skills @ `8bfcc1f` (adapted) | yes | yes | yes | written, not run (yes) | no | no scripts |
| `deprecation-and-migration` | data | 0.1.0 | addyosmani/agent-skills @ `8bfcc1f` (adapted) | yes | yes | yes | written, not run (yes) | no | no scripts |
| `performance-optimization` | engineering | 0.1.0 | addyosmani/agent-skills @ `8bfcc1f` (adapted) | yes | yes | yes | written, not run (yes) | no | no scripts |

The evaluated packages are those with status `evaluated` in `catalog.json`. The other rows in this table remain unevaluated.

## Not checked

- Behavior of skills without status `evaluated` in `catalog.json`.
- Codex discovery and invocation.
- Explicit invocation in Claude Code.
- Running any package script other than security-audit's supplied tests.

## Office-bot concepts rebuild (2026-11-26)

| Skill | Category | Version | Origin | Packaged | Structurally checked | Eval cases | Evaluated / installed | Script checks |
|---|---|---|---|---|---|---|---|---|
| `georgia-obligation-register-draft` | legal | 0.1.2 | firm original (Docket v7.2 concepts; packs stay engagement-scoped, decision 0018); risk `high` | yes | yes (this branch) | written, not run | no | `validate_register.py`: 31 unit tests in package `tests/` pass, builder-run 2026-12-17; one trial run on a synthetic file beside `docket-calendar` (reviews/daily/2026-12-17-runs), not an evaluation |
| `claim-verification-states` | research | 0.1.2 | firm original; risk `high` (filing-ready / citation gates) | yes | yes (this branch) | evaluated 2026-12-17: run 3, 16 of 16, separate judge, transcript level; runs 1 and 2 failed critical E4 | no | no scripts |

Record: [sources/research/2026-11-26-office-bot-concepts-rebuild](../sources/research/2026-11-26-office-bot-concepts-rebuild/README.md).

## Georgia civil court documents (`skills/legal/`, added 2026-11-17)

26 packages from codearranger/claude-legal @ `ff9c340` (`plugins/ga-court-docs`), all MIT and all adapted. Record: [sources/research/2026-11-17-legal-skill-sources](../sources/research/2026-11-17-legal-skill-sources/README.md).

| Dimension | Result |
|---|---|
| Packaged | yes: UPSTREAM.json hashes, local changes recorded, LICENSE in every package |
| Inspected | yes: every SKILL.md and both scripts read in full by the agent that adapted them (not independent); ga-law-references statute and rule snapshots spot-checked, not read line by line |
| Structurally checked | yes: `scripts/validate.py` passes on branch `skill/ga-court-docs-import` |
| Script checks | `case-calendar.py` (ga-deadlines) and `format-check.py` (six packages): 26 tests in `scripts/test_ga_court_docs.py` pass in the cloud sandbox (Python 3.13); year-based deadline defect found by test and repaired |
| Host discovery | not tested |
| Evaluated | no; upstream's 21 prompt evals (plugin-level, not imported) were not run, because no independent executor was available in this session (B-078) |
| Installed | no |
