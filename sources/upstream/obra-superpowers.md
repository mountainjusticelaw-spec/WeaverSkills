# Upstream record: obra/superpowers

- **URL:** https://github.com/obra/superpowers
- **Revision examined:** `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b` (branch `main`, tag v7.0.1, commit date 2026-10-21)
- **Examined:** 2026-10-31, shallow clone, read-only, no scripts run
- **License:** MIT, root `LICENSE`, "Copyright (c) 2025 Jesse Vincent". No per-skill license files.
- **Skills present at this revision:** brainstorming, diagnosing-superpowers, dispatching-parallel-agents, executing-plans, finishing-a-development-branch, receiving-code-review, requesting-code-review, subagent-driven-development, systematic-debugging, test-driven-development, using-git-worktrees, using-superpowers, verification-before-completion, writing-plans, writing-skills

## Collection-level concern (why it is rejected as a whole)

- `hooks/hooks.json` registers a session-start hook (on startup, clear, and compact) that injects `skills/using-superpowers/SKILL.md` into every session.
- That skill instructs: "If you think there is even a 1% chance a skill might apply... you ABSOLUTELY MUST invoke the skill" and to invoke skills before any response, including clarifying questions. It does concede that user instructions (CLAUDE.md, AGENTS.md) take precedence.
- Plugin manifests exist for several platforms, including Codex.
- This conflicts with FOUNDATION "Select skills individually" and "Do not force every request through a lengthy assessment". Individual skills may be taken without the hook; their cross-references to `superpowers:*` skills must be removed when adapting.

## Other notes

- `skills/brainstorming` loads a remote image by default, which the project's README describes as telemetry; environment variables disable it.
- `skills/writing-skills/references/anthropic-best-practices.md` appears to reproduce Anthropic documentation; MIT may not cover that file. Do not retrieve it.

## Skills examined

C-005 to C-011 in [the register](../candidates.md).
