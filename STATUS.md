# Implementation status

Last updated: 2026-10-31. PR #3 merged into PR #2's branch and PR #2 merged into `main` on the owner's instruction ([decision 0004](decisions/0004-merge-to-main-is-incorporation.md)); incorporation is not adoption of proposed policies ([decision 0003](decisions/0003-owner-decisions-versus-incorporation.md)).

## In place

| Area | State |
|---|---|
| Foundation | `foundation/` FOUNDATION 1.1.0, AUTHORIZATION 1.0.0, EVALUATION 1.1.0, OPERATING, CAPABILITIES, INTEGRATIONS incorporated on `main`. Owner decisions versus implemented conventions, proposals, and open questions: [decisions/0003](decisions/0003-owner-decisions-versus-incorporation.md) |
| Entry points | `CLAUDE.md` (imports foundation) and `AGENTS.md` (directs Codex to the same files) |
| Tooling | On PR #2: `scripts/validate.py` (catalog, frontmatter, links, secrets, upstream provenance hashes, declared changes, license presence), `scripts/upstream.py` (pinned retrieval, upstream-to-local diff), 29 unit tests. On PR #3 (stacked): safe YAML with duplicate-key and type checks (PyYAML), full package inventory with caches and installs prohibited, local-change records, portability rule for imported packages, machine-checkable evaluation evidence (`evals/results.json` tied to version and content digest), `upstream.py record-local`, 49 unit tests including an isolated-copy boundary test. CI on every PR |
| Skill catalog | **31 packages**: 9 firm originals, 22 upstream (14 adapted, 8 unchanged). All structurally checked; none evaluated or installed. Imported packages carry portable spending, disclosure, and authority boundaries where they run paid or outward actions. Per-package evidence: [skills/VERIFICATION.md](skills/VERIFICATION.md) |
| Loading | [skills/LOADING.md](skills/LOADING.md): Claude Code and Codex instructions verified against current docs; Claude Code discovery observed in a scratch project (flat layout discovered, category layout not) |
| Candidates | [sources/candidates.md](sources/candidates.md): 52 deduplicated skill candidates with dispositions; [sources/tools.md](sources/tools.md): 9 executable tools, none installed |
| Research inputs | [sources/inputs/2026-10-31-research/](sources/inputs/2026-10-31-research/README.md) with hashes and contradictions |
| Knowledge | 2 lessons in `knowledge/lessons/` |

## Skills by category

| Category | Skills |
|---|---|
| consulting | idea-assessment, opportunity-development |
| research | research-evidence-assessment, evidence-ingest, evidence-ingest-legal (branch `skill/evidence-ingest`; script regressions pass, not evaluated) |
| operations | engagement-handoff, institutional-learning |
| skill-engineering | skill-discovery-assessment, skill-creation-improvement |
| engineering | verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, testing-strategy, performance-optimization |
| security | security-and-hardening, security-audit |
| architecture | architecture-designer, api-and-interface-design, documentation-and-adrs |
| data | sql-pro, greenfield-migration, deprecation-and-migration |
| web | accessibility, core-web-vitals, performance, frontend-design |
| reliability | observability-and-instrumentation, incident-response |
| integrations | mcp-builder |
| ai-engineering | promptfoo-evals |

## Integrations

| System | State |
|---|---|
| GitHub | In use (Stage 1) |
| Dropbox | Not in use. No "AI skills" folder exists under `00_WeaverLawOS` (re-checked 2026-10-31; the only projects area, `05_WorkSpace/01_George Weaver Jr/04_Projects`, has none). Nothing written. Publication also needs a release tag and Tier 2 approval (B-002) |
| Supabase | Not in use; no implementation dependency arose (Stage 3, on trigger) |

## Known issues

- Cloud environment setup script fails at session start (B-004).
- `main` is not branch-protected (B-005).
- `claude plugin validate` (Claude Code 2.1.316) does not check skill packages; do not use it as evidence.

## Next milestone

**First evaluated skills:** record runs in `evals/results.json` (format in foundation/EVALUATION.md on PR #3) for the highest-use packages (verification-before-completion, systematic-debugging, test-driven-development, two-axis-code-review, security-and-hardening, idea-assessment) on a named platform and model with a judge who did not build or adapt them, record results, and move passing skills to `evaluated` (B-003).
