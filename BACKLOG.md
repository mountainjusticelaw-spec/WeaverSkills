# Backlog

Firm-level tasks, highest priority first. Statuses and claiming: foundation/OPERATING.md section 4. Owners: `claude`, `codex`, `owner`, or blank (unclaimed).

## P1 — next

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-001 | Review the foundation-setup PR; accept, change, or reject decision 0002 items; merge | open | owner | claude/weaverskills-foundation-byneh5 | Tier 2 (merge) |
| B-002 | Name the existing Dropbox AI skills folder under `00_WeaverLawOS` (re-checked 2026-10-31: none exists, including in the owner's `04_Projects`); record in a decision; then approve a first release and its publication (Tier 2) | blocked | owner | | Needed before Stage 2 |
| B-003 | Evaluate skills: run `evals/cases.md` on a named platform and model, judged by the owner or an agent that did not build or adapt them; record in `evals/results.md`; update catalog status. Start with the six named in STATUS.md | open | | | Codex judging Claude-built or Claude-adapted skills satisfies independence |
| B-004 | Fix the Claude cloud environment setup script, which fails with "Start this session with the WeaverSkills repository selected" | open | owner | | Environment settings, Setup script |
| B-005 | Protect `main`: require PR and passing `validate` check; block force-push | open | owner | | Tier 2 (access settings) |

## P2 — soon

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-006 | Inspect and retrieve `verification-before-completion` and `systematic-debugging` | done | claude | claude/weaverskills-foundation-byneh5 | Imported with 20 other upstream packages; sources/candidates.md |
| B-007 | Fully inspect C-001 Anthropic `skill-creator`; decide whether to adapt its eval runner and viewer as firm tooling | open | | | Apache-2.0 |
| B-008 | Codex compatibility check: open the repository in Codex, confirm it follows AGENTS.md; copy two or three skills flat into a scratch project's `.agents/skills/` and confirm discovery and `$name` invocation; update skills/LOADING.md | open | codex | | Claude Code discovery already observed |
| B-009 | Release packaging script: from a tag, build the package folder and `CATALOG.md` for the Dropbox mirror | open | | | Depends on B-002 |
| B-010 | Examine openai/plugins (successor to openai/skills) | open | | | Codex skill documentation was read for skills/LOADING.md |
| B-011 | Open the first real engagement from `engagements/_TEMPLATE/` | open | owner | | Owner chooses the idea or project |
| B-048 | Independent behavioral evaluation of `evidence-ingest` and `evidence-ingest-legal`: run each package's `evals/cases.md` with an agent that did not build them (Codex), on the synthetic fixtures only, recording `evals/results.json`; fix any critical failure before real documents are used | open | codex | | Script regressions already pass (builder-run); what is unproven is whether an agent following SKILL.md keeps citation existence, passage match, and support separate. sources/research/2026-10-31-evidence-ingest-candidates.md |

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
| B-041 | Close two remaining findings (owner brief 2026-10-31): evaluation fingerprint includes case definitions (PR #3); TDD approval gate replaced by proportionate judgment (PR #2, test-driven-development 0.3.0) | handoffs/2026-10-31-targeted-repairs.md (follow-up section) |
| B-039 | Targeted repairs (owner brief 2026-10-31): portable spending and disclosure boundaries; owner decisions versus incorporation (decision 0003); proportional approval and TDD recovery; WCAG and PostgreSQL corrections; local change hashes in UPSTREAM.json; validator YAML, inventory, and evaluation-evidence checks (PR #3) | handoffs/2026-10-31-targeted-repairs.md |
| B-000 | Foundation setup: operating method, capability map, integration requirements, templates, candidate register, seven skills, validator spec checks | PR from `claude/weaverskills-foundation-byneh5` |
| B-019 | Implement researched skills: 22 upstream packages retrieved at verified SHAs, inspected, adapted where necessary, catalogued; research inputs retained; tools register; loading guide with observed Claude Code discovery | PR #2, handoffs/2026-10-31-researched-skills-import.md |
| B-047 | Evidence-ingest slice (owner brief 2026-10-31): four candidate repositories inspected at pinned revisions; `evidence-ingest` (PDF → page-accounted extraction → assertions → inspectable passages; three-way citation status; corrections layer; version staleness) and `evidence-ingest-legal` (Bates pin cites, quotation gate) built with fixtures and 32 script tests | branch `skill/evidence-ingest`; sources/research/2026-10-31-evidence-ingest-candidates.md; skills/research/evidence-ingest/evals/results.md |
