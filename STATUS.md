# Implementation status

Last updated: 2026-10-31 (foundation-setup branch `claude/weaverskills-foundation-byneh5`; not yet merged)

## In place

| Area | State |
|---|---|
| Foundation | `foundation/` FOUNDATION 1.1.0, AUTHORIZATION, EVALUATION (effective on `main`); OPERATING, CAPABILITIES, INTEGRATIONS (proposed in this PR) |
| Entry points | `CLAUDE.md` (imports foundation) and `AGENTS.md` (directs Codex to the same files) |
| Validator and CI | `scripts/validate.py` with 21 unit tests; GitHub Actions runs both on every PR |
| Records | Templates for skills, upstream inspection and adaptation, engagements, handoffs, decisions, lessons |
| Skill catalog | 7 firm-built skills, all **structurally-checked**; none evaluated or installed |
| Candidates | 14 upstream candidates in `sources/candidates.md`, at most "examined"; none retrieved |
| Knowledge | 2 lessons in `knowledge/lessons/` |

## Skills

| Skill | Category | Status | Eval cases written | Eval runs |
|---|---|---|---|---|
| idea-assessment | consulting | structurally-checked | yes | none |
| opportunity-development | consulting | structurally-checked | yes | none |
| research-evidence-assessment | research | structurally-checked | yes | none |
| engagement-handoff | operations | structurally-checked | yes | none |
| institutional-learning | operations | structurally-checked | yes | none |
| skill-discovery-assessment | skill-engineering | structurally-checked | yes | none |
| skill-creation-improvement | skill-engineering | structurally-checked | yes | none |

## Integrations

| System | State |
|---|---|
| GitHub | In use (Stage 1) |
| Dropbox | Not in use. Target "AI skills folder" not found; owner to confirm path (BACKLOG B-002) |
| Supabase | Not in use. No WeaverSkills project exists (Stage 3, on trigger) |

## Known issues

- The cloud environment setup script for Claude sessions exits with an error ("Start this session with the WeaverSkills repository selected") even when the repository is present; owner to fix in environment settings (B-004).
- `main` is not branch-protected (B-005).

## Next milestone

**First evaluated skills:** run the evaluation cases for the seven skills on at least one named platform and model with a judge who did not build them, record results, and move passing skills to `evaluated` (B-003).
