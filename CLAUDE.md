# WeaverSkills — Claude entry point

The firm's common foundation governs all work in this repository. Read it first:

@foundation/FOUNDATION.md
@foundation/AUTHORIZATION.md
@foundation/EVALUATION.md

## Claude-specific notes

- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails.
- Work on a branch named `<type>/<short-topic>` (for example `skill/contract-review`, `fix/catalog-paths`). Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- When stopping before a task is finished, write a handoff in `handoffs/` using `handoffs/_TEMPLATE.md` so ChatGPT/Codex or a later Claude session can resume.
- Record any decision the owner makes in `decisions/` using `decisions/_TEMPLATE.md`.
- New skills start from `templates/skill/`. Add a `catalog.json` entry in the same commit.
- Never place credentials or confidential client material in this repository. Use cloud-environment network secrets for API keys.
