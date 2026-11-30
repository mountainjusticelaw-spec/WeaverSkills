# WeaverSkills — Claude entry point

The firm's governing documents bind all work in this repository. The following documents are loaded at session start and SHALL be applied before any action is taken; they are listed in precedence order ([foundation/README.md](foundation/README.md)):

@foundation/FOUNDATION.md
@foundation/RULES.md
@foundation/AUTHORIZATION.md
@foundation/EVALUATION.md
@foundation/STANDARDS.md
@foundation/OPERATING.md
@foundation/PROTOCOLS.md

Read when the trigger applies: `foundation/CONTROLS.md` (rule register; when changing a rule, preparing an exception, approving a release, or auditing), `foundation/INTEGRATIONS.md` (when a step touches GitHub settings, Dropbox, Supabase or secrets), `foundation/CAPABILITIES.md` (when scoping work), `foundation/GLOSSARY.md` (when a term is unclear), `foundation/README.md` (register and rule homes).

## Claude-specific notes

- Start each session per OPERATING.md section 1: check branch, full SHA, and working tree; read `STATUS.md`, `BACKLOG.md`, and open handoffs.
- Before committing, run `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"`. Do not commit if either fails. They need PyYAML: `python3 -m pip install -r scripts/requirements.txt`.
- Work on a branch named `<type>/<short-topic>` (for example `skill/contract-review`, `fix/catalog-paths`), or the branch a cloud session assigns (decision 0002). Never commit to `main`; merging is Tier 2 in AUTHORIZATION.md.
- When stopping before a task is finished, write a handoff in `handoffs/` from `handoffs/_TEMPLATE.md` when OPERATING.md section 6 calls for one, so ChatGPT/Codex or a later Claude session can resume.
- Record owner decisions in `decisions/` using `decisions/_TEMPLATE.md` when OPERATING.md section 2 calls for one; number them per section 4.
- New skills start from `templates/skill/`. Add a `catalog.json` entry, with its risk class (AUTHORIZATION.md "Risk classes"), in the same commit.
- Connectors (Dropbox, Supabase, others) are per session. Verify one works before relying on it; never assume Codex has the same access.
- Never place credentials or confidential client material in this repository. Use cloud-environment network secrets for API keys.
