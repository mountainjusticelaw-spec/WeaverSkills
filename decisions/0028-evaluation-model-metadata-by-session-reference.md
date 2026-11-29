# 0028 — Evaluation runs record their session, not a model identifier

- **Status:** accepted
- **Date:** 2026-11-29
- **Decided by:** owner, in the Claude Code cloud session on branch `claude/eloquent-shannon-awbv4y` (2026-11-29). The agent recommended recording each run's session link in place of a model identifier; the owner replied "Go".
- **Engagement:** firm-wide

## Context

`foundation/EVALUATION.md` requires each evaluation run to record its `model`, and asks for re-evaluation when a skill moves to a new platform or model family. The sessions that ran the 2026-11-29 evaluations of independent-technical-auditor and weaver-it work under a standing rule that keeps model identifiers out of repository files. Their runs record `model` as "Claude, the session's default model for subagents (identifier not recorded in repository files)", and since PR #80 each run also records the link to the session that ran it. Codex reviews of PRs #77 and #80 and three independent audits of PR #80 found that this meets the validator's check in form but does not let a reader tell from the repository which model was evaluated, so the model-family trigger cannot be applied from the files alone.

## Decision

1. Where the session that runs an evaluation may not write a model identifier into the repository, its runs record `model` as the platform plus that statement, and a `session` link to the session that ran it. The executor and judge models are recorded in that session.
2. This is an exception to EVALUATION.md's model requirement, limited to such sessions. Its limits:
   - the model family cannot be read from the repository, so the re-evaluation trigger for a model-family change depends on the owner checking the session record;
   - a session link is access-controlled and may not last as long as the repository.
3. The owner may record the model identity in the repository directly; that supersedes the session reference for that run.
4. When the platform's default model for subagents changes, the owner treats the skills evaluated under this exception as due for re-evaluation.

## Alternatives considered

- **Record the model identifier anyway:** not available to the sessions concerned.
- **Record nothing and leave the gap unstated:** rejected; the audits showed the gap must be explicit.

## Consequences

- EVALUATION.md is not changed by this record; this record is the governing exception until the owner amends the standard.
- Runs on 2026-11-29 for independent-technical-auditor (runs 1 to 4) and weaver-it (run 6) fall under it.
