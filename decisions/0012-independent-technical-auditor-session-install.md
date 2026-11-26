# 0012 — Add the owner's independent-technical-auditor skill and install it in this cloud session

- **Status:** accepted
- **Date:** 2026-11-26
- **Decided by:** owner, citing the owner's message in the Claude Code cloud session on branch `claude/gallant-cerf-8ugirn` (2026-11-26): "Load skill, read in it's entirety, install skill, confirm you have done all", with `SKILL.md` and `openai.yaml` attached.
- **Engagement:** firm-wide

## Context

The owner supplied `independent-technical-auditor` (SKILL.md v1.8 per its own changelog, 11,292 bytes) and a Codex `openai.yaml` interface file (135 bytes). The owner wrote it, so the catalog records `source.type: original`.

## Decision

1. Add the package verbatim at `skills/engineering/independent-technical-auditor/` (`SKILL.md`, `agents/openai.yaml`), catalog version 1.8.0 to match the owner's v1.8.
2. Install it, flat, into this cloud session's user skills folder `/root/.claude/skills/independent-technical-auditor/`. That container is ephemeral and is reclaimed when the session ends; the install is not durable and covers no other project, host, or account.

This record does not approve installing the skill in any consuming project (law-office projects, the claude.ai account skill list, Codex, Cursor). Each of those is a separate Tier 2 approval.

## Alternatives considered

- Install into the repository's own `.claude/skills/`: rejected; it would commit a host folder into the firm repository and make the skill load for every session of this repository.
- Use `scripts/export_skills.py`: it requires the approval record to be merged to `main` first, which is a separate Tier 2 step not requested.

## Consequences

- Status is `structurally-checked` only. No evaluation cases or runs exist, so it is not `evaluated`, and the catalog status is not `installed` (an ephemeral session copy is not a consuming project).
- A future session must re-copy the folder to use it; nothing synchronizes automatically.

## Evidence

- SHA-256 `SKILL.md`: `db5676a4e2783b30d6ac566ceadc07f5cd03e6f432ab808420548e73e0b9128e` (git blob `60e78212f57a1c89d64248c1547c39c47d48f8ad`); `agents/openai.yaml`: `eeb85ad15ae5388ec1671443ac4f5b0024a882f779d8a761e9c71f9409d43985` (git blob `0c7e0188d18d70e4ab290a94f07f1402cdba932c`). Repository copy, session copy and the uploaded files are byte-identical (`sha256sum`, `cmp`).
- Discovery: the host listed `independent-technical-auditor` among available skills after the copy, and invoking it by name loaded the full text from `/root/.claude/skills/independent-technical-auditor`. An invocation made immediately after the copy returned "Unknown skill" before the host rescanned.
