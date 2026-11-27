# 0020 — Weaver IT runs as an agent, and its package folder is its rulebook

- **Status:** accepted
- **Date:** 2026-11-27
- **Decided by:** owner, in the Claude session of 2026-11-26 (evening, US Eastern; 2026-11-27 UTC). The owner wrote: "Make WeaverIT an agent, and it rules/instructions will be its repo in GitHub". While the agent was still looking for a repository of that name, the owner interrupted and sent the folder's address: "https://github.com/mountainjusticelaw-spec/WeaverSkills/tree/main/skills/engineering/weaver-it". Items 1 and 2 under Decision are the owner's. Items 3 to 8 are the agent's choices within Tier 1 and are not owner decisions.
- **Engagement:** weaver-it

## Context

Weaver IT is the catalogued skill `weaver-it` 0.4.2: structurally checked, risk class moderate, installed nowhere ([decision 0013](0013-weaver-it-skill.md)). Its own host notes say a coding host should use that host's native agent configuration ([references/hosts.md](../skills/engineering/weaver-it/references/hosts.md)). None existed. The 17 role briefs in the release record are text, not agent configurations.

What Claude Code documents, read on 2026-11-27 (sources under Evidence):

- A project's agents are Markdown files in `.claude/agents/`. Cloud sessions load them from the clone. A cloud thread inside a Claude project does not.
- An agent's `tools` line is an allowlist. Connector (MCP) tools are left out unless listed.
- An agent whose `tools` line omits `Agent` cannot start agents. Without that, an agent started by another agent can start its own, three layers deep by default.
- `Agent(a, b)` limits which agent types an agent may start, but only when it runs as the session's own agent (`claude --agent`, or the `agent` setting). For an agent that another agent started, the list is ignored.
- An agent started by another agent has no tool for asking the user a question.
- An agent file's body is its system prompt. The `skills` field can preload a skill's full text into an agent, but only a skill the host has registered.

## Decision

1. **Owner.** Weaver IT becomes an agent.
2. **Owner.** Its rules and instructions are the folder `skills/engineering/weaver-it` on GitHub.
3. Three Claude Code agent definitions go in `.claude/agents/`: [`weaver-it`](../.claude/agents/weaver-it.md) (the lead), [`weaver-it-worker`](../.claude/agents/weaver-it-worker.md) and [`weaver-it-reviewer`](../.claude/agents/weaver-it-reviewer.md).
4. Each definition is an adapter and holds no rules. It tells the agent to read `skills/engineering/weaver-it/SKILL.md` before any other work, to follow it, and to do no work if the folder cannot be read. The lead also reports the branch and commit it read the rules from. No rule text is copied: a test fails if an adapter shares a run of eight words with the package's `SKILL.md` or references.
5. Each definition has an explicit tool allowlist:

   | Agent | Tools the host grants | Left out on purpose |
   |---|---|---|
   | `weaver-it` | `Agent` for its two helpers only, file reading and editing, shell, web search and fetch, the question tool, task-list tools, `Skill` | every connector |
   | `weaver-it-worker` | file reading and editing, shell, web search and fetch, a task list | `Agent`, every connector |
   | `weaver-it-reviewer` | file reading, shell, web search and fetch, a task list | file-editing tools, `Agent`, every connector |

6. There is one worker definition, not seventeen. The lead names the specialist role in its handoff and the worker reads that role's row in [references/specialists.md](../skills/engineering/weaver-it/references/specialists.md), so the registry stays the only list of roles.
7. Nothing else is committed under `.claude/`. No `settings.json` makes Weaver IT the default agent of this repository's sessions, and no `.claude/skills/` folder loads a skill into every session. A test fails if anything else appears there. The lead's description tells a session to use it only when the user asks for Weaver IT by name, so ordinary sessions here are not handed to it unasked.
8. The package is not changed. It stays 0.4.2 and `structurally-checked`.

## Alternatives considered

- **A separate `WeaverIT` repository holding a pinned copy of the skill.** This is where the agent started. Dropped when the owner named the folder: a copy is a second rulebook that can drift, and no such repository exists.
- **Registering the skill with the host and preloading it** (`.claude/skills/weaver-it` plus the `skills` field). Rejected. It needs a copy or a symbolic link, and it loads the skill's description into every session of this repository, which is why [decision 0012](0012-independent-technical-auditor-session-install.md) left `.claude/skills/` out.
- **Seventeen specialist agent files.** Rejected: they would repeat the registry, and the two lists could disagree.
- **A lead with no `tools` line.** Rejected: it would inherit every connector the session has, including any that reach office systems.
- **Making Weaver IT the default agent of every session here** (`agent` in `.claude/settings.json`). Rejected: most sessions in this repository do firm work that is not Weaver IT's.
- **An account-wide plugin, so the agent is available in other repositories.** Not done. That is a user-wide installation and needs its own approval ([skills/LOADING.md](../skills/LOADING.md), "Keep it selective").
- **Codex and Cursor agent files.** Not done. Codex documents custom agents as TOML files in `.codex/agents/` for its local clients; neither host could be run here.

## Consequences

- After the owner merges this, a Claude Code session on a checkout that contains `.claude/agents/` can use Weaver IT three ways: ask for it by name in a session, type `@agent-weaver-it`, or start the session as the agent with `claude --agent weaver-it`. How to choose is in the [engagement record](../engagements/weaver-it/README.md), "The agent".
- Editing the package folder changes the agent at its next start. There is no second copy to synchronize. A session on another branch or an older checkout runs that checkout's rules, which is why the lead reports its branch and commit.
- This differs from decision 0012 in one respect: a host folder is now committed. It holds agent definitions only.
- What the host enforces through the tool lists: the helpers cannot start agents; the reviewer has no file-editing tool; no agent has a connector; the lead, as the session's own agent, can start only its two helpers.
- What the host does not enforce: lane counts, the dispatch cap, correction rounds, time and cost; approvals; what a shell command writes or where it connects; that a model reads and follows the rulebook. When another agent starts the lead, the limit on which agent types it may start is not applied.
- When another agent starts the lead, it cannot ask the user anything and sees only what that agent wrote. Under the package's approval rule it can then prepare a proposal but cannot take an action that needs approval. For that work, start the session as Weaver IT.
- The owner's instruction is treated as approval to enable this skill for use in this repository's Claude Code sessions (AUTHORIZATION.md Tier 2 item 3). It takes effect when the owner merges. Nothing was installed in any other project, account or host.
- The catalog status is not changed to `installed`. Whether this repository counts as a consuming project is the owner's classification (engagement task E-014).
- Risk class stays moderate: the skill's text is unchanged, the agents have no connectors, and the package excludes client-privileged material.
- Weaver IT is still not evaluated. An agent run is not an evaluation. The offline reference kernel and its open findings are untouched.

## Evidence

- Definitions: `.claude/agents/weaver-it.md`, `weaver-it-worker.md`, `weaver-it-reviewer.md`.
- Tests: [scripts/test_weaver_it_agent.py](../scripts/test_weaver_it_agent.py), 14 tests, builder-run on Python 3.13.18, all passing. Before the definitions existed the same file failed. 23 deliberate defects (a helper given the `Agent` tool, the reviewer given an editing tool, a connector added, copied rule text, a `settings.json` under `.claude/`, and others) were each caught by the intended test.
- `python3 scripts/validate.py` and the repository's unit tests pass on this branch.
- **Not run:** no live agent session. `claude -p --agent weaver-it` in the building session failed twice with an authentication error before any model call, so that the host lists the agents, applies the tool lists, and that a model follows the adapter are all unconfirmed (engagement task E-014).
- Documentation read 2026-11-27: https://code.claude.com/docs/en/sub-agents (first 100,000 of 116,349 characters), https://code.claude.com/docs/en/cloud-environments ("What carries over from your setup"), https://learn.chatgpt.com/docs/agent-configuration/subagents.md.
