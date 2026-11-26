# Skills

Each skill lives at `skills/<category>/<skill-name>/` with a `SKILL.md` whose frontmatter `name` equals `<skill-name>`. Every skill folder must have a matching entry in `/catalog.json`, and every catalog entry must point to a skill folder; `scripts/validate.py` enforces both, plus the Agent Skills specification's frontmatter rules (see `sources/upstream/agentskills-specification.md`).

Categories are lowercase, hyphenated, and may evolve. Current categories:

| Category | For |
|---|---|
| `consulting` | Assessing and developing ideas and opportunities |
| `research` | Research and evidence handling |
| `operations` | How the firm runs: handoffs, learning |
| `skill-engineering` | Finding, building, and improving skills |
| `engineering` | Verification, debugging, TDD, code review, test strategy, performance, technical-lead orchestration |
| `security` | Secure building and security audits |
| `architecture` | System and interface design, decision records |
| `data` | SQL, migrations, deprecations |
| `web` | Accessibility, web performance, visual design |
| `reliability` | Observability and incident response |
| `integrations` | MCP servers and tool integrations |
| `ai-engineering` | LLM and prompt evaluation |
| `legal` | Legal practice skills by jurisdiction (Georgia civil court documents from codearranger/claude-legal) |

Packages from upstream sources keep their upstream files, license, and identity, plus `UPSTREAM.json` (provenance and hashes), `INSPECTION.md`, and, if changed, `CHANGES.md`. Installing: [LOADING.md](LOADING.md). Status evidence: [VERIFICATION.md](VERIFICATION.md).

Start new skills from `templates/skill/`. Skills retrieved from upstream also need the records in `templates/upstream/`. Keep each package self-contained (links stay inside the skill folder) so it still works when published.
