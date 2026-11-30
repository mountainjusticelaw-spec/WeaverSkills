# WeaverSkills — Claude entry point

The firm's governing documents bind all work in this repository. The following documents are loaded at every session start and SHALL be applied before any action is taken:

@foundation/FOUNDATION.md
@foundation/AUTHORIZATION.md
@foundation/OPERATING.md
@foundation/QUICK-REFERENCE.md

Every governing document binds work at all times. Read each of the following in full before the work that triggers it, as set out in the trigger table in `foundation/OPERATING.md` section 1.1; when it is unclear whether a trigger applies, read the document:

- `foundation/RULES.md` — rule authority, precedence, keywords, request classification, exceptions
- `foundation/STANDARDS.md` — README, comment, evidence and artifact-language requirements
- `foundation/PROTOCOLS.md` — review gates for rule changes, documentation, AI-drafted changes, evidence claims, exceptions and releases
- `foundation/EVALUATION.md` — skill statuses and evaluation evidence
- `foundation/CONTROLS.md` — rule register
- `foundation/INTEGRATIONS.md` — GitHub, Dropbox, Supabase and secrets
- `foundation/CAPABILITIES.md` — service catalog
- `foundation/GLOSSARY.md` — defined terms
- `foundation/README.md` — document register and rule homes
- `foundation/CHANGELOG.md` — version history

## Claude-specific notes

- Start each session per OPERATING.md section 1: check branch, full SHA, and working tree; read `STATUS.md`, `BACKLOG.md`, and open handoffs.
- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails. They need PyYAML: `python3 -m pip install -r scripts/requirements.txt`.
- Work on a branch named `<type>/<short-topic>` (for example `skill/contract-review`, `fix/catalog-paths`), or the branch a cloud session assigns (decision 0002). Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- When stopping before a task is finished, write a handoff in `handoffs/` from `handoffs/_TEMPLATE.md` when OPERATING.md section 6 calls for one, so ChatGPT/Codex or a later Claude session can resume.
- Record owner decisions in `decisions/` using `decisions/_TEMPLATE.md` when OPERATING.md section 2 calls for one; number them per section 4.
- New skills start from `templates/skill/`. Add a `catalog.json` entry, with its risk class (AUTHORIZATION.md "Risk classes"), in the same commit.
- Connectors (Dropbox, Supabase, others) are per session. Verify one works before relying on it; never assume Codex has the same access.
- Never place credentials or confidential client material in this repository. Use cloud-environment network secrets for API keys.
