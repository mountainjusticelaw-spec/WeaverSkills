# WeaverSkills

General-purpose technology consulting, engineering, and AI skill research, building, and improvement.

This repository is the authoritative record for the firm: its foundation, skill source, catalog, decisions, and handoffs. Start with [`foundation/FOUNDATION.md`](foundation/FOUNDATION.md), then [`STATUS.md`](STATUS.md) and [`BACKLOG.md`](BACKLOG.md).

## Layout

```
foundation/          Firm foundation and standards
  FOUNDATION.md        identity, approach, repository rules
  AUTHORIZATION.md     what needs owner approval
  EVALUATION.md        skill status ladder and evaluation bar
  OPERATING.md         day-to-day method: sessions, tasks, handoffs, cross-platform work
  CAPABILITIES.md      purpose and capability map
  INTEGRATIONS.md      GitHub, Dropbox, Supabase requirements and observed state
CLAUDE.md            Entry point for Claude (imports the foundation)
AGENTS.md            Entry point for ChatGPT/Codex (points to the foundation)
STATUS.md            Concise implementation status
BACKLOG.md           Prioritized firm task list
catalog.json         Skill catalog — one entry per skill package in skills/
skills/<category>/<skill>/
  SKILL.md           The skill
  references/        Supporting reference material (optional)
  scripts/           Executable helpers (optional)
  evals/             cases.md and results.md (required for "evaluated")
sources/             Skill candidates (not yet retrieved), upstream records, license policy
templates/skill/     Starting point for a new skill
templates/upstream/  Inspection and adaptation records for retrieved skills
engagements/         Per-engagement records; start from engagements/_TEMPLATE/
decisions/           Numbered decision records
handoffs/            Handoff records between agents and sessions
knowledge/           Lessons learned, labeled by scope and status
scripts/             Repository tooling (validator and its tests)
```

## Checks

```bash
python3 scripts/validate.py
python3 -m unittest discover -s scripts -p "test_*.py"
```

Both run automatically on every pull request.

## Start a new skill

```bash
mkdir -p skills/<category>
cp -r templates/skill skills/<category>/<skill-name>
# edit skills/<category>/<skill-name>/SKILL.md (name must equal <skill-name>)
# add the catalog.json entry, then:
python3 scripts/validate.py
```

The `skill-creation-improvement` skill describes the full method, and `skill-discovery-assessment` covers checking for an existing skill first.
