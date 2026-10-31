# WeaverSkills

General-purpose technology consulting, engineering, and AI skill research, building, and improvement.

This repository is the authoritative record for the firm: its foundation, skill source, catalog, decisions, and handoffs. See [`foundation/FOUNDATION.md`](foundation/FOUNDATION.md).

## Layout

```
foundation/          Firm foundation and standards (authorization, evaluation)
CLAUDE.md            Entry point for Claude (imports the foundation)
AGENTS.md            Entry point for ChatGPT/Codex (points to the foundation)
catalog.json         Skill catalog — one entry per skill in skills/
skills/<category>/<skill>/
  SKILL.md           The skill
  references/        Supporting reference material (optional)
  scripts/           Executable helpers (optional)
  evals/             cases.md and results.md (required for "evaluated")
templates/skill/     Starting point for a new skill
decisions/           Dated decision records
handoffs/            Handoff records between agents and sessions
engagements/<name>/  Per-engagement records (never firm defaults; no client material)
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
