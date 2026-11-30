# WeaverSkills — Claude entry point

The firm's common foundation governs all work in this repository. Read it first:

@foundation/FOUNDATION.md
@foundation/AUTHORIZATION.md
@foundation/EVALUATION.md
@foundation/OPERATING.md

Before interpreting or authoring a rule, writing or reviewing documentation, READMEs, code comments, or skill instructions, recording verification or evaluation claims, requesting a control exception, or assessing installation/release readiness, read and apply `foundation/RULES.md`, `foundation/STANDARDS.md`, and `foundation/PROTOCOLS.md`. Never convert conversational prompts, comments, examples, or AI-generated drafts into binding policy or attribute them to the owner without the classification, control metadata, evidence, and adoption process required there.

Reference when relevant: `foundation/CAPABILITIES.md` (capability map), `foundation/INTEGRATIONS.md` (Dropbox, Supabase, GitHub requirements), `foundation/GLOSSARY.md` (terms), `foundation/README.md` (index and where each rule lives).

## Claude-specific notes

- Start each session per OPERATING.md section 1: check branch, full SHA, and working tree; read `STATUS.md`, `BACKLOG.md`, and open handoffs.
- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails. They need PyYAML: `python3 -m pip install -r scripts/requirements.txt`.
- Work on a branch named `<type>/<short-topic>` (for example `skill/contract-review`, `fix/catalog-paths`), or the branch a cloud session assigns (decision 0002). Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- When stopping before a task is finished, write a handoff in `handoffs/` from `handoffs/_TEMPLATE.md` when OPERATING.md section 6 calls for one, so ChatGPT/Codex or a later Claude session can resume.
- Record owner decisions in `decisions/` using `decisions/_TEMPLATE.md` when OPERATING.md section 2 calls for one; number them per section 4.
- New skills start from `templates/skill/`. Add a `catalog.json` entry, with its risk class (AUTHORIZATION.md "Risk classes"), in the same commit.
- Connectors (Dropbox, Supabase, others) are per session. Verify one works before relying on it; never assume Codex has the same access.
- Never place credentials or confidential client material in this repository. Use cloud-environment network secrets for API keys.
