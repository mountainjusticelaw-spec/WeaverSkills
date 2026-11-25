# georgia-criminal-defense — install & run

Claude.ai: Settings → Capabilities → Skills → upload `georgia-criminal-defense.zip`.
Claude Code: unzip into `~/.claude/skills/georgia-criminal-defense/`; optionally copy `agents/*.md` into `~/.claude/agents/`.

Calculator (Python 3.9+, stdlib only):
    python3 scripts/ga_deadlines.py --list
    python3 scripts/ga_deadlines.py --rule mnt --trigger 2026-10-29
    python3 -m unittest discover -s tests -v

Before relying on any rule, check its tag in references/00-authority-ledger.md.
