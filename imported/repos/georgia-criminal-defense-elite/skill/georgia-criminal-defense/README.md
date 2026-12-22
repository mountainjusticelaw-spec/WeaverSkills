# Georgia Criminal Defense Co-Counsel archive

Use [Georgia Criminal Defense Elite in WeaverSkills](https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/main/skills/legal/georgia-criminal-defense-elite/SKILL.md). This former Claude package retains references, templates, scripts, specifications and regression tests. Do not install it or follow the old installation steps in the specifications.

## Local calculator and tests

Run these commands from this directory with synthetic inputs.

```bash
python3 scripts/ga_deadlines.py --list
python3 scripts/ga_deadlines.py --rule mnt --trigger 2026-10-29
python3 -m unittest discover -s tests -v
```

The [authority ledger](references/00-authority-ledger.md) records historical checks. Verify the applicable primary authority, trigger and counting rules before relying on a calculation. Keep internal notes separate from court-facing drafts. A clean lint result still requires attorney review.
