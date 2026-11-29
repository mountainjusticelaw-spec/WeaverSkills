# WeaverSkills — ChatGPT/Codex entry point

The firm's common foundation governs all work in this repository. Before doing anything else, read these files in full and follow them:

1. `foundation/FOUNDATION.md` — identity, approach, and repository rules
2. `foundation/AUTHORIZATION.md` — what proceeds automatically and what needs the owner's approval
3. `foundation/EVALUATION.md` — what each skill status requires
4. `foundation/OPERATING.md` — how to start, track, hand off, and finish work

Before interpreting a request as a repository rule, also read `foundation/RULES.md`, `foundation/STANDARDS.md`, and `foundation/PROTOCOLS.md`. Informal requests, comments, examples, and AI-generated drafts are not binding policy unless they satisfy those documents and are adopted through the approved process.

Reference when relevant: `foundation/CAPABILITIES.md` (capability map), `foundation/INTEGRATIONS.md` (Dropbox, Supabase, GitHub requirements), `foundation/GLOSSARY.md` (terms), `foundation/README.md` (index and where each rule lives).

## Codex-specific notes

- Start each session per OPERATING.md section 1: check branch, full SHA, and working tree; read `STATUS.md`, `BACKLOG.md`, and any handoff in `handoffs/` marked **Status: open** before starting work that might already be in progress.
- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails. They need PyYAML: `python3 -m pip install -r scripts/requirements.txt`.
- Work on a branch named `<type>/<short-topic>`, or the branch your environment assigns (decision 0002). Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- When stopping before a task is finished, write a handoff from `handoffs/_TEMPLATE.md` when OPERATING.md section 6 calls for one.
- Record owner decisions in `decisions/` using `decisions/_TEMPLATE.md` when OPERATING.md section 2 calls for one; number them per section 4.
- New skills start from `templates/skill/`. Add a `catalog.json` entry, with its risk class (AUTHORIZATION.md "Risk classes"), in the same commit.
- Skills in `skills/` use the same `SKILL.md` format Codex reads. They are written platform-neutral; report anything that does not work in Codex as a backlog item.
- Claude-side connectors (Dropbox, Supabase) may not exist in your environment. Do not assume access; say what is missing.
- Never place credentials or confidential client material in this repository.

## Cursor Cloud specific instructions

There is no dev server. The environment install script (run from the checkout root) installs PyYAML for the default `python3`, creates a gitignored repo-root `.venv` with PyYAML and `pypdf`, and installs `tesseract` (English) and `pdftoppm` when they are missing. Do not commit `.venv`.

- Repository checks, using the default `python3`: `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`.
- Package tests, from `skills/research/evidence-ingest` or `skills/research/evidence-ingest-legal`: `REQUIRE_OCR=1 ../../../.venv/bin/python -B -m unittest discover -s tests -v`. `REQUIRE_OCR=1` turns an OCR skip into a failure.
- A product run stays outside the repository: `.venv/bin/python skills/research/evidence-ingest/scripts/evidence_ingest.py ingest <pdf> --out <new-folder> --doc-id <id>`, then `passage` or `check`, then `skills/research/evidence-ingest-legal/scripts/legal_gate.py bates` or `gate` on those records. `check` and `gate` exit 4 when the report has open issues; that is a completed run, not a startup failure.
