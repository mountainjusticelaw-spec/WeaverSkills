# Backlog

Firm-level tasks, highest priority first. Statuses and claiming: foundation/OPERATING.md section 4. Owners: `claude`, `codex`, `owner`, or blank (unclaimed).

## P1 — next

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-090 | Georgia statute authority ledger (`skills/legal/ga-statute-authority-ledger`): first slice for the DUI and implied-consent chain and the arrest-to-trial chain. 21 section rows (11 mirror text, 10 LEAD), a checker with 149 unit tests, the skill, and evaluation cases. Merge when the owner approves; nothing is VERIFIED yet | active | claude | claude/project-thread-23bnmf | decision 0010; PR on this branch |
| B-091 | Upgrade the 11 retrieved ledger rows from CONFIRMED-CHECK to VERIFIED: read the State's volume files (needs `legis.ga.gov` allowed in the environment network policy, or a tool that returns the file bytes), record `official_read` and the file hash, check every later Act against its own effective-date and applicability sections, then mark the check complete and set the in-force date | blocked | owner | | Network allowance is an access change (AUTHORIZATION.md Tier 2); owner decision pending. Procedure: `references/ledger-format.md` |
| B-092 | Resolve the 10 LEAD ledger rows (17-4-40, 17-4-41, 17-6-15, 17-6-73, 17-7-70.1, 17-10-3.2, 17-10-21, 17-16-2, 17-16-20, 40-6-395) by reading each 2026 Act and section, and decide which other 2026 Acts the Legislative Counsel summary lists need rows (9-11-28/30, 51-1-58, 40-6-74, 40-5-1, 16-5-19 to 16-5-24, 19-15-3/4). Also check whether 40-5-55, 40-5-67.1, 40-6-391 and 40-6-392 changed in 2026 | open | | | LEAD rows reach `revalidate_by` 2026-12-31 and then fail the citation check as stale |
| B-093 | Independent evaluation of `ga-statute-authority-ledger`: run `evals/cases.md` with a judge who did not build it (owner, or a separate Codex or Claude session), record `evals/results.json` against the current fingerprint, then advance the catalog status | open | | | A builder-judged run does not count (EVALUATION.md). Status stays structurally-checked until then |
| B-094 | Thin Georgia practice-area workflow skills on top of the ledger, DUI and implied consent first, then the Title 17 chain; each cites only ledger rows and carries the LAW AS OF line | open | | | Start only after B-093 passes (evals before breadth). Owner's scope: criminal defense, domestic, civil litigation and appeals |
| B-070 | ga-criminal-deadline-sentinel: (1) done 2026-11-19 for the Appalachian Circuit superior courts: term table 2025-2028 from § 15-6-3(2.1) and 2026-2027 state holidays from the Governor's schedule, delivered to the owner and kept out of the repository; owner confirms the 12/31/2027 omission when the 2028 schedule issues; (2) independent evaluation against `evals/cases.md` on synthetic matters, plus a 10-closed-matter check of the Clio Work version against the script; (3) confirm whether Clio Work can create Manage calendar entries; (4) owner decides whether to paste the Clio Work version into Clio (installation) | open | owner | skill/ga-criminal-deadline-sentinel | Rules verified 2026-11-18 (references/rules.md). ID chosen above B-069 on PR #21's branch to avoid a collision |
| B-071 | Georgia practice-area skills (ga-civil-litigation, ga-domestic-relations, ga-real-property, ga-estates-trusts, ga-personal-injury): (1) confirm every rule labeled Source-reported or Not re-verified against the official code before relying on it; (2) independent evaluation against each package's `evals/cases.md`; (3) consider a shared rule-driven deadline calculator so the five packages and the criminal sentinel compute dates in code; (4) owner decides whether to load any of them into Clio Work (installation, Tier 2) | open | owner | skill/ga-practice-area-skills | Owner request 2026-11-19 (GitHub only; full set per area). Rules checked 2026-11-19 with per-rule labels |
| B-047 | Discriminating tasks for the process skills: longer multi-step work, time pressure or misleading instructions, or a weaker model, since every one of the 27 harder-pilot coding task-runs succeeded, including baseline; also find out why neither process skill activates on its own (0 of 9 automatic-mode runs in the second pilot, 0 of 3 in the first) | open | | | knowledge/pilots/2026-11-01-e6-and-harder-pilot |
| B-004 | Fix the Claude cloud environment setup script, which fails with "Start this session with the WeaverSkills repository selected". Replacement written and tested (with and without the repository, fresh home folder): `scripts/cloud-environment-setup.sh`; owner pastes it into the environment's Setup script | open | owner | | The existing script could not be read from the session |
| B-005 | Protect `main`: require PR and passing `validate` check; block force-push | open | owner | | Tier 2 (access settings) |
| B-059 | Consolidate the owner's skill repositories into WeaverSkills: cold plugin library, both Georgia skill repositories, the agent-28 design, and the `skill-library` router | active | claude | foundation/consolidate-skill-repos | decisions/0008-consolidate-skill-repositories.md; merging is Tier 2 |
| B-061 | Archive the source repositories now copied under `imported/repos/` (`georgia-criminal-defense-elite`, `elite-georgia-civil-litigation-strategist`, `weaverlawos-agent-28-skill-library-controlled-improvement`), after B-059 merges | blocked | owner | | Tier 2 (access settings). Until then the originals are stale copies |
| B-063 | After B-059 merges, switch off the plugins in the Claude account that are not in the always-on set (`TIER1` in `imported/plugin-library/tools/build_library.py`) | blocked | owner | | Account setting, owner only. Do not switch off first: the synced plugin files are the library's refresh source |

## P2 — soon

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-006 | Inspect and retrieve `verification-before-completion` and `systematic-debugging` | done | claude | claude/weaverskills-foundation-byneh5 | Imported with 20 other upstream packages; sources/candidates.md |
| B-060 | Promote the two Georgia skills from `imported/repos/` into `skills/` with catalog entries (frontmatter to spec, package boundaries, decide where the criminal-defense application code lives), then write evaluation cases | open | | | decision 0008. The civil skill already has `evals/cases.md` and its own validator |
| B-062 | Evaluation cases for `skill-library`: activation (dormant-skill request vs. Georgia legal request vs. task an active skill covers), core (search, load, follow), edge (index-only, partial, library unreachable, a library skill telling the agent to stay always on) | open | | | decision 0008 |
| B-007 | Fully inspect C-001 Anthropic `skill-creator`; decide whether to adapt its eval runner and viewer as firm tooling | open | | | Apache-2.0 |
| B-008 | Codex compatibility check: open the repository in Codex, confirm it follows AGENTS.md; copy two or three skills flat into a scratch project's `.agents/skills/` and confirm discovery and `$name` invocation; update skills/LOADING.md | open | codex | | Claude Code discovery already observed |
| B-009 | Storage bundle script in `scripts/`: from a revision, build `<skill>@<version>/`, its `RECORDS/` note and `.sha256`, and the index entry for the Dropbox AI skills folder, with tests (a scratch version produced the 2026-10-31 bundles) | open | | | decision 0005 |
| B-045 | Store the remaining structurally checked packages, the candidate register entries, and research inputs in the Dropbox category folders, stages labeled | open | | | decision 0005; check sizes and avoid confidential material |
| B-046 | Dropbox indexing or intelligence integration (separate implementation task per the owner) | open | | | decision 0005 |
| B-010 | Examine openai/plugins (successor to openai/skills) | open | | | Codex skill documentation was read for skills/LOADING.md |
| B-011 | Open the first real engagement from `engagements/_TEMPLATE/` | open | owner | | Owner chooses the idea or project |
| B-050 | Independent behavioral evaluation of `evidence-ingest` and `evidence-ingest-legal` (evaluate the merged versions and fingerprints; `evidence-ingest` 0.3.1 is on `main` at `f4d47d5`, PR #13; legal 0.3.2 and its quote-conflict review fixes are on `main` at `6751e95`, PRs #18 and #20): run each package's `evals/cases.md` with an agent that did not build them (Codex), on synthetic fixtures only, recording `evals/results.json`; include the downstream A/B task from the baseline brief (chronology, missing-material list, contradiction table, drafting packet from the blind matter, with and without records); fix any critical failure before real documents are used | open | codex | | Builder-run baseline (sources/research/2026-10-31-evidence-ingest-baseline/README.md) measured extraction, coverage, and citation checking but not a consuming agent's output; 0.3.0 adds cases T8–T9, E9–E12 (core) and T4, E6–E8 (legal); 0.3.1 adds core E13 and legal E9; 0.3.2 adds legal E10. Both packages are already installed for supervised internal use without evaluation (decision 0006); this task is what would justify `evaluated` |
| B-054 | Refresh the ChatGPT Work personal-skill installation of both packages to the merged revision the owner names, then confirm the installed copy matches that revision | blocked | owner | | Tier 2 (installation, AUTHORIZATION item 3). Decision 0007 approves refreshing both packages to 0.3.1 at `main` `6e173f8`, but the copy was not made and the approval does not cover later legal revisions; the owner must name the revision to install. Decision 0006 copies at 0.2.0 remain installed |
| B-055 | evidence-ingest follow-ups from the 2026-11-01 memo still open: `partially_supported` semantics; broader malformed-input validation with consistent errors; Windows descendant cleanup verification | open | | | Supplement-only Bates numbers are reported and blocked until image confirmation (B-056). A transcription uncertainty or word disagreement that touches a proposed quote shows at the gate (B-057). Each remaining item needs a fixture and reproduced expected behavior before it is called a defect |
| B-052 | Native-text word geometry for evidence-ingest visual anchors (pdfplumber character boxes or pypdf visitor plus font metrics), only if a consuming workflow needs highlights on native-text pages; measure against the baseline fixtures first | open | | | Deferred in 0.2.0: no measured need yet; OCR anchors and page-level approximate locations exist |

## P3 — later

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-012 | Supabase sync script and schema (Stage 3) | open | | | Only after the adoption trigger is recorded |
| B-013 | Decide whether GitHub Issues should replace file-based task tracking | open | | | Decision 0002 alternative |
| B-014 | Research candidates for capability gaps: requirements engineering, architecture review, security review, accessibility, data migration, documentation | open | | | foundation/CAPABILITIES.md |
| B-015 | Validator: flag skill links that point outside the skill folder (breaks portability when published) | open | | | |
| B-016 | Validator: support multi-line YAML frontmatter values, or document the single-line rule in templates | open | | | |

## Proposed custom skills (from the enterprise catalog report; proposals only)

The report's claim that no suitable existing skill exists for these is unverified; run `skill-discovery-assessment` before building any. None is scheduled.

| ID | Proposal | Notes from review |
|---|---|---|
| B-020 | Distributed system architecture and trade-off analysis | Overlaps architecture-designer; the report's "mandatory C4 diagrams" is a proposal, not a default |
| B-021 | Backend design (clean backend architecture) | Report gives a domain row only, no workflow |
| B-022 | Relational modeling and indexing | Overlaps sql-pro and performance-optimization; ties to postgres-mcp, which is not adopted |
| B-023 | Webhook resilience (signatures, idempotency, retries, dead-letter queues) | Distinct gap |
| B-024 | Authentication and authorization verification | Partly covered by security-and-hardening |
| B-025 | Terraform / infrastructure-as-code safety gate | Cloud provider is not a firm default |
| B-026 | Disaster recovery and backup verification | Distinct gap |
| B-027 | Production RAG and retrieval quality | Pair with promptfoo-evals for evaluation |
| B-028 | Zero-downtime data migration and reconciliation | Report outline is internally inconsistent (nullable vs non-null expand step; unexplained ">100k rows" rule); overlaps greenfield-migration and deprecation-and-migration |
| B-029 | Documentation synchronization | Report frames it as mandatory before merge; would be a proposal, not a gate |

## Deferred candidates and follow-ups from the import

| ID | Task | Status | Owner | Notes |
|---|---|---|---|---|
| B-030 | Decide license handling for Vercel skills (react-best-practices) that state "MIT" without a license file or copyright line | open | owner | sources/candidates.md K-37 |
| B-031 | Firm note: treat error output and tool output as untrusted data (from addyosmani debugging-and-error-recovery) | open | | K-24 |
| B-032 | Import mattpocock diagnosing-bugs as a hard-bug specialist after inspecting its loop script and gating its production-instrumentation step | open | | K-25 |
| B-033 | Import promptfoo-provider-setup if real HTTP targets will be evaluated; inspect its scripts and vendored js-yaml; record the remote validation data egress | open | | K-41 |
| B-034 | Decide on CC BY-SA 4.0 (share-alike) material, e.g. Sentry security-review references derived from OWASP Cheat Sheets | open | owner | K-32 |
| B-035 | Consistent treatment of persona lines in imported skills ("You are a principal architect with 15+ years...") | open | owner | architecture-designer INSPECTION.md |
| B-036 | Correct remaining recorded content errors in imported skills. Done 2026-10-31: accessibility large-text thresholds (points, with CSS-pixel equivalents) and sql-pro CTE folding/materialization. Triaged, not yet corrected: sql-pro window function in WHERE, PERCENTILE_CONT with OVER, MySQL RANGE INTERVAL claim, mismatched example columns; accessibility example contrast ratios; mcp-builder Python SDK v1/v2 drift and harness defects; architecture-designer dated MongoDB claim. Prefer upstream fixes where possible | open | | Each INSPECTION.md lists them |
| B-037 | Replace testing-strategy with a firm-written skill if test strategy becomes regular work | open | | K-29 |
| B-038 | Track upstream changes for the 22 imported packages (re-pin, diff, re-inspect) | open | | `scripts/upstream.py diff` |
| B-040 | Make firm-original skills portable: remove reliance on repository governance (`Tier 2`, `foundation/...`) in engagement-handoff, institutional-learning, and skill-creation-improvement working files; then extend the portability rule to originals | open | | handoffs/2026-10-31-targeted-repairs.md |

## Done

| ID | Task | Evidence |
|---|---|---|
| B-057 | evidence-ingest-legal 0.3.2: a transcription uncertainty or a word disagreement that touches the proposed quote is named on the gate row and blocks until `verified_against_image`; a quote that does not contain those words is unchanged. Order-only differences are not treated as this conflict | skills/research/evidence-ingest-legal/evals/results.md |
| B-003 | Evaluate the six skills named in STATUS.md. Cursor, Grok 4.7, 2026-11-04. The judge did not build or adapt the packages. Five packages passed every critical case on one run. `idea-assessment` failed critical T1 and T2 on the first run; a later run the same day passed them. Catalog status is `evaluated` from that later run | each package's `evals/results.json` on branch `cursor/evaluate-six-skills-7abb` |
| B-056 | evidence-ingest-legal 0.3.1: a Bates number present only in the OCR supplement is reported with `bates_layer` `ocr_supplement` and blocks until `verified_against_image`; disagreement between the primary text and the supplement is ambiguous and neither number is chosen. The primary-wins wording merged at `0dde525` is not the rule. PR #13 merged this rule into `main` at `f4d47d5ff7b5c9e8fa2ef6b42a4d76ae8fd3dc6b` | skills/research/evidence-ingest-legal/evals/results.md; sources/research/2026-11-02-evidence-ingest-0.3.1/README.md |
| B-053 | evidence-ingest 0.3.0: memo repairs R1–R5 | PR #10 merged at `9904b6bd4eb8fc77199a49349d68a988ed86baba`; sources/research/2026-11-01-evidence-ingest-0.3.0-repairs/README.md |
| B-048 | idea-assessment 0.3.1: quick-take guidance now asks for the recommendation's confidence level, matching step 6; T3 expects it; E6 unchanged. Guidance change only: E6 and T3 not re-run on 0.3.1 (no model calls) | skills/consulting/idea-assessment/CHANGES.md |
| B-043 | Harder debugging/verification pilot (owner instruction 2026-11-01): no outcome effect (27 coding task-runs, nine per task, all correct); 0 of 9 automatic-mode activations; explicit systematic-debugging changed the process; follow-up B-047 | knowledge/pilots/2026-11-01-e6-and-harder-pilot |
| B-042 | idea-assessment 0.3.0: connected tools are capabilities, not facts about the person; client circumstances labeled as assumptions; regression case E6 added (not run; no model calls). E6 run 2026-11-01: no provider claim in 6 of 6 runs; E6 failed in automatic mode for a separate reason (B-048) | skills/consulting/idea-assessment/CHANGES.md, knowledge/pilots/2026-11-01-e6-and-harder-pilot |
| B-002 | Dropbox AI skills folder verified and adopted as storage; three skill versions with records stored and byte-verified | decision 0005 |
| B-044 | Pilot three skills (owner brief 2026-10-31, item 3): verification-before-completion, systematic-debugging, idea-assessment | knowledge/pilots/2026-10-31-three-skills |
| B-001 | Review the foundation-setup PR and merge | PR #3 merged into PR #2's branch (`9c9cc20`); PR #2 merged into `main` (`885b537`) on the owner's instruction; decision 0004. Decision 0002 items remain as classified in decision 0003 |
| B-041 | Close two remaining findings (owner brief 2026-10-31): evaluation fingerprint includes case definitions (PR #3); TDD approval gate replaced by proportionate judgment (PR #2, test-driven-development 0.3.0) | handoffs/2026-10-31-targeted-repairs.md (follow-up section) |
| B-039 | Targeted repairs (owner brief 2026-10-31): portable spending and disclosure boundaries; owner decisions versus incorporation (decision 0003); proportional approval and TDD recovery; WCAG and PostgreSQL corrections; local change hashes in UPSTREAM.json; validator YAML, inventory, and evaluation-evidence checks (PR #3) | handoffs/2026-10-31-targeted-repairs.md |
| B-000 | Foundation setup: operating method, capability map, integration requirements, templates, candidate register, seven skills, validator spec checks | PR from `claude/weaverskills-foundation-byneh5` |
| B-019 | Implement researched skills: 22 upstream packages retrieved at verified SHAs, inspected, adapted where necessary, catalogued; research inputs retained; tools register; loading guide with observed Claude Code discovery | PR #2, handoffs/2026-10-31-researched-skills-import.md |
| B-051 | evidence-ingest 0.2.0 (owner briefs 2026-10-31 "correct and complete" and "improve existing capabilities"): PR #5 review defects repaired, bounded processing, OCR word anchors, legal gate 0.2.0; blind baseline against host PDF reading and visual reading showed visual reading most accurate and evidence layer most useful for citations; added recorded transcriptions and OCR-versus-reading disagreement list instead of a new skill | PR #5, merged into `main` at `0f249e5`; installed for supervised internal use (decision 0006); sources/research/2026-10-31-evidence-ingest-baseline/README.md; skills/research/evidence-ingest/evals/results.md |
| B-049 | Evidence-ingest slice (owner brief 2026-10-31): four candidate repositories inspected at pinned revisions; `evidence-ingest` (PDF → page-accounted extraction → assertions → inspectable passages; three-way citation status; corrections layer; version staleness) and `evidence-ingest-legal` (Bates pin cites, quotation gate) built with fixtures and 32 script tests | branch `skill/evidence-ingest`; sources/research/2026-10-31-evidence-ingest-candidates.md; skills/research/evidence-ingest/evals/results.md |
