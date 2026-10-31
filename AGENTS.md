# WeaverSkills — ChatGPT/Codex entry point

The firm's common foundation governs all work in this repository. Before doing anything else, read these files in full and follow them:

1. `foundation/FOUNDATION.md` — identity, approach, and repository rules
2. `foundation/AUTHORIZATION.md` — what proceeds automatically and what needs the owner's approval
3. `foundation/EVALUATION.md` — what each skill status requires

## Codex-specific notes

- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails.
- Work on a branch named `<type>/<short-topic>`. Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- Check `handoffs/` for an open handoff before starting work that might already be in progress. When stopping before a task is finished, write a handoff using `handoffs/_TEMPLATE.md`.
- Record owner decisions in `decisions/` using `decisions/_TEMPLATE.md`.
- New skills start from `templates/skill/`. Add a `catalog.json` entry in the same commit.
- Never place credentials or confidential client material in this repository.
