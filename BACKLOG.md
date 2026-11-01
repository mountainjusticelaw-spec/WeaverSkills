# Backlog

Firm-level tasks, highest priority first. Statuses and claiming: foundation/OPERATING.md section 4. Owners: `claude`, `codex`, `owner`, or blank (unclaimed).

## P1 — next

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-003 | Evaluate skills: run `evals/cases.md` on a named platform and model, judged by the owner or an agent that did not build or adapt them; record in `evals/results.json` (and optionally `evals/results.md`); update catalog status. Start with the six named in STATUS.md | open | | | Codex judging Claude-built or Claude-adapted skills satisfies independence. Pilot findings to use: knowledge/pilots/2026-10-31-three-skills |
| B-047 | Discriminating tasks for the process skills: longer multi-step work, time pressure or misleading instructions, or a weaker model, since every one of the 27 harder-pilot coding task-runs succeeded, including baseline; also find out why neither process skill activates on its own (0 of 9 automatic-mode runs in the second pilot, 0 of 3 in the first) | open | | | knowledge/pilots/2026-11-01-e6-and-harder-pilot |
| B-004 | Fix the Claude cloud environment setup script, which fails with "Start this session with the WeaverSkills repository selected". Replacement written and tested (with and without the repository, fresh home folder): `scripts/cloud-environment-setup.sh`; owner pastes it into the environment's Setup script | open | owner | | The existing script could not be read from the session |
| B-005 | Protect `main`: require PR and passing `validate` check; block force-push | open | owner | | Tier 2 (access settings) |

## P2 — soon

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-006 | Inspect and retrieve `verification-before-completion` and `systematic-debugging` | done | claude | claude/weaverskills-foundation-byneh5 | Imported with 20 other upstream packages; sources/candidates.md |
| B-007 | Fully inspect C-001 Anthropic `skill-creator`; decide whether to adapt its eval runner and viewer as firm tooling | open | | | Apache-2.0 |
| B-008 | Codex compatibility check: open the repository in Codex, confirm it follows AGENTS.md; copy two or three skills flat into a scratch project's `.agents/skills/` and confirm discovery and `$name` invocation; update skills/LOADING.md | open | codex | | Claude Code discovery already observed |
| B-009 | Storage bundle script in `scripts/`: from a revision, build `<skill>@<version>/`, its `RECORDS/` note and `.sha256`, and the index entry for the Dropbox AI skills folder, with tests (a scratch version produced the 2026-10-31 bundles) | open | | | decision 0005 |
| B-045 | Store the candidate register (`sources/candidates.md`, tools register) and research inputs in the Dropbox AI skills folder, stages labeled (the catalog packages were stored 2026-11-01: B-053) | open | | | decision 0005; check sizes, avoid confidential material, and screen for literal `\uXXXX` text before upload |
| B-054 | Complete the stored copy of security-audit 0.2.0: store `validate-coverage-ledger.cjs`, `validate-coverage-ledger.test.cjs`, `validate-findings.test.cjs` through a byte-preserving route, and replace the mismatched `validate-findings.cjs` (replacing is Tier 2: needs the owner's approval) | open | owner | | Dropbox `security/security-audit/RECORDS/security-audit@0.2.0.STORAGE-INCOMPLETE.md`; knowledge/lessons/2026-11-01-dropbox-text-upload-decodes-unicode-escapes.md |
| B-055 | Upstream LICENSE files for testing-strategy and incident-response (anthropics/knowledge-work-plugins) carry stray non-license text after the Apache-2.0 terms; record it in both INSPECTION.md files and decide whether to report upstream (reporting is an outside communication) | open | | | Found while storing 2026-11-01; files match their upstream hashes |
| B-046 | Dropbox indexing or intelligence integration (separate implementation task per the owner) | open | | | decision 0005 |
| B-010 | Examine openai/plugins (successor to openai/skills) | open | | | Codex skill documentation was read for skills/LOADING.md |
| B-011 | Open the first real engagement from `engagements/_TEMPLATE/` | open | owner | | Owner chooses the idea or project |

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
| B-053 | Store the catalog packages in Dropbox (B-045, packages part): 27 versions (26 packages plus idea-assessment 0.3.1) from `3417af0`, with records and an updated index; 276 of 280 files byte-verified; security-audit incomplete (B-054) | foundation/INTEGRATIONS.md (Dropbox current state) |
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
