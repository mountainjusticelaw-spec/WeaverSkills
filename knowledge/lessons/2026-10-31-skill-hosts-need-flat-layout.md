# Lesson: Install skills flat; repository categories are not discovered, and `claude plugin validate` is not evidence for skills

- **Date:** 2026-10-31
- **Scope:** technology: Claude Code skills (2.1.316); likely relevant to other hosts
- **Status:** verified (observed directly in scratch projects)
- **Source:** researched-skills import; skills/LOADING.md "Observed host behavior"

## What happened

The repository stores skills as `skills/<category>/<name>/`. Copied flat into a scratch project's `.claude/skills/<name>/`, all 29 were discovered. Copied with the category layer kept, none were discovered. `claude plugin validate` reported success while checking zero skills, and also passed a copy with deliberately broken frontmatter.

## Evidence

- Verified: two headless Claude Code runs in scratch projects (flat: 29 listed; nested: "NONE").
- Verified: `claude plugin validate --json` returned `contents: []` for skills directories, project roots, and a scratch plugin wrapper.

## What to do differently

Install by copying `skills/<category>/<name>` to `<host skills dir>/<name>`. Confirm discovery in the host itself (`/skills`) before recording an installation. Use `scripts/validate.py` for structure.

## Limits and contrary evidence

One Claude Code version; Codex not tested. The discovery listing is the model's report of the skills presented to it, from one run each.
