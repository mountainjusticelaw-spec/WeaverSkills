# WeaverSkills — ChatGPT/Codex entry point

The firm's common foundation governs all work in this repository. Before doing anything else, read these files in full and follow them:

1. `foundation/FOUNDATION.md` — identity, approach, and repository rules
2. `foundation/AUTHORIZATION.md` — what proceeds automatically and what needs the owner's approval
3. `foundation/EVALUATION.md` — what each skill status requires
4. `foundation/OPERATING.md` — how to start, track, hand off, and finish work

Reference when relevant: `foundation/CAPABILITIES.md` (capability map), `foundation/INTEGRATIONS.md` (Dropbox, Supabase, GitHub requirements).

## Codex-specific notes

- Start each session per OPERATING.md section 1: check branch, full SHA, and working tree; read `STATUS.md`, `BACKLOG.md`, and any handoff in `handoffs/` marked **Status: open** before starting work that might already be in progress.
- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails. They need PyYAML: `python3 -m pip install -r scripts/requirements.txt`.
- Work on a branch named `<type>/<short-topic>`, or the branch your environment assigns (decision 0002). Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- When stopping before a task is finished, write a handoff using `handoffs/_TEMPLATE.md`.
- Record owner decisions in `decisions/` using `decisions/_TEMPLATE.md`.
- New skills start from `templates/skill/`. Add a `catalog.json` entry in the same commit.
- Skills in `skills/` use the same `SKILL.md` format Codex reads. They are written platform-neutral; report anything that does not work in Codex as a backlog item.
- Claude-side connectors (Dropbox, Supabase) may not exist in your environment. Do not assume access; say what is missing.
- Never place credentials or confidential client material in this repository.

## Cursor Cloud notes

There is no application server to start. Cloud Agents get Python 3.12, PyYAML from `scripts/requirements.txt` (user install), Tesseract, and Poppler (`pdftoppm`). evidence-ingest dependencies live in `~/.venvs/weaverskills-evidence-ingest`, outside `skills/`, so a skill package never ships an install.

- Repository checks: `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`.
- Package tests, from `skills/research/evidence-ingest` and from `skills/research/evidence-ingest-legal`: `REQUIRE_OCR=1 ~/.venvs/weaverskills-evidence-ingest/bin/python -B -m unittest discover -s tests -v`. `REQUIRE_OCR=1` turns a missing OCR tool into a failure.
- A product check is ingesting a fixture PDF: `~/.venvs/weaverskills-evidence-ingest/bin/python -B skills/research/evidence-ingest/scripts/evidence_ingest.py ingest <file.pdf> --out <new-folder> --doc-id <id>`.
