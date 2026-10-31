# Backlog

Firm-level tasks, highest priority first. Statuses and claiming: foundation/OPERATING.md section 4. Owners: `claude`, `codex`, `owner`, or blank (unclaimed).

## P1 — next

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-001 | Review the foundation-setup PR; accept, change, or reject decision 0002 items; merge | open | owner | claude/weaverskills-foundation-byneh5 | Tier 2 (merge) |
| B-002 | Name the existing Dropbox AI skills folder under `00_WeaverLawOS` (none found by search; candidates in foundation/INTEGRATIONS.md); record in a decision | blocked | owner | | Needed before Stage 2 |
| B-003 | Evaluate the seven skills: run `evals/cases.md` on a named platform and model, judged by the owner or an agent that did not build them; record in `evals/results.md`; update catalog status | open | | | Codex judging Claude-built skills satisfies independence |
| B-004 | Fix the Claude cloud environment setup script, which fails with "Start this session with the WeaverSkills repository selected" | open | owner | | Environment settings, Setup script |
| B-005 | Protect `main`: require PR and passing `validate` check; block force-push | open | owner | | Tier 2 (access settings) |

## P2 — soon

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-006 | Inspect and retrieve C-005 `verification-before-completion` and C-006 `systematic-debugging` (MIT); adapt wording; add INSPECTION.md and CHANGES.md | open | | | sources/candidates.md |
| B-007 | Fully inspect C-001 Anthropic `skill-creator`; decide whether to adapt its eval runner and viewer as firm tooling | open | | | Apache-2.0 |
| B-008 | Codex compatibility check: open the repository in Codex, confirm it follows AGENTS.md and can load the seven skills; record results | open | codex | | |
| B-009 | Release packaging script: from a tag, build the package folder and `CATALOG.md` for the Dropbox mirror | open | | | Depends on B-002 |
| B-010 | Examine openai/plugins (successor to openai/skills) and current Codex skill documentation | open | | | |
| B-011 | Open the first real engagement from `engagements/_TEMPLATE/` | open | owner | | Owner chooses the idea or project |

## P3 — later

| ID | Task | Status | Owner | Branch | Evidence / notes |
|---|---|---|---|---|---|
| B-012 | Supabase sync script and schema (Stage 3) | open | | | Only after the adoption trigger is recorded |
| B-013 | Decide whether GitHub Issues should replace file-based task tracking | open | | | Decision 0002 alternative |
| B-014 | Research candidates for capability gaps: requirements engineering, architecture review, security review, accessibility, data migration, documentation | open | | | foundation/CAPABILITIES.md |
| B-015 | Validator: flag skill links that point outside the skill folder (breaks portability when published) | open | | | |
| B-016 | Validator: support multi-line YAML frontmatter values, or document the single-line rule in templates | open | | | |

## Done

| ID | Task | Evidence |
|---|---|---|
| B-000 | Foundation setup: operating method, capability map, integration requirements, templates, candidate register, seven skills, validator spec checks | PR from `claude/weaverskills-foundation-byneh5` |
