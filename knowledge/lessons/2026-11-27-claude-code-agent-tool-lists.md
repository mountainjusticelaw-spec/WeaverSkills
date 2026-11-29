# Lesson: In a Claude Code agent definition the `tools` line is the boundary, so list every tool on purpose

- **Date:** 2026-11-27
- **Scope:** technology: Claude Code (agent definitions in `.claude/agents/`)
- **Status:** provisional (documentation and review only; no live session has confirmed the host's behavior)
- **Source:** engagement weaver-it, pull request 64 and [decision 0020](../../decisions/0020-weaver-it-agent-rules-in-its-folder.md)

## What happened

The first version of the Weaver IT agent gave the lead `Agent(weaver-it-worker, weaver-it-reviewer)` and trusted the type list to limit what it could start. Codex's review pointed out that Claude Code ignores that list for an agent that another agent started. The builder's own check then found two more gaps of the same kind: the lead had the `Skill` tool, and the tests refused only the name `Agent`.

## Evidence

- **Verified** (Claude Code documentation, sub-agents page, read 2026-11-27): a type list such as `Agent(a, b)` in `tools` applies only to an agent running as the session's own agent. For an agent that another agent started, the list is ignored.
- **Verified** (same page): `Task` is the older name of `Agent` and still works in an agent definition. With the `Skill` tool an agent can invoke project, user and plugin skills; leaving `Skill` out of `tools` is the documented way to stop that.
- **Verified** (tools reference, read 2026-11-27): `SendMessage` messages subagents and the user's other sessions, and `Workflow` runs a script that starts many agents.
- **Open question:** none of this was observed in a live session. Engagement task E-014 would settle it.
- **Judgment:** a test that names forbidden tools goes stale as the host adds tools. A test that holds each definition to a reviewed list does not.

## What to do differently

When writing or reviewing an agent definition for Claude Code:

- Give it an explicit `tools` line. Without one it inherits every tool of the session, connectors included.
- Leave out `Agent`, `Task`, `Workflow`, `SendMessage` and `Skill` unless reaching other agents or host skills is the point.
- Do not rely on a type list in parentheses to limit an agent that may be started by another agent.
- Hold the list in a test, so adding a tool is a visible change.

## Limits and contrary evidence

This applies to Claude Code as documented in November 2026; tool names and rules change between versions. Codex and Cursor define agents differently and were not examined. Codex's review also cited a built-in `web-fetch` agent that the documentation pages as fetched did not describe; that point is unresolved (decision 0020, Consequences).
