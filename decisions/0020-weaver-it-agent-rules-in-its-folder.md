# 0020 — Weaver IT runs as an agent, and its package folder is its rulebook

- **Status:** accepted
- **Date:** 2026-11-27
- **Decided by:** owner, in the Claude session of 2026-11-26 (evening, US Eastern; 2026-11-27 UTC). The owner wrote: "Make WeaverIT an agent, and it rules/instructions will be its repo in GitHub". While the agent was still looking for a repository of that name, the owner interrupted and sent the folder's address: "https://github.com/mountainjusticelaw-spec/WeaverSkills/tree/main/skills/engineering/weaver-it". Items 1 and 2 under Decision are the owner's. Items 3 to 8 are the agent's choices within Tier 1 and are not owner decisions.
- **Engagement:** weaver-it

## Context

Weaver IT is the catalogued skill `weaver-it` 0.4.2: structurally checked, risk class moderate, installed nowhere ([decision 0013](0013-weaver-it-skill.md)). Its own host notes say a coding host should use that host's native agent configuration ([references/hosts.md](../skills/engineering/weaver-it/references/hosts.md)). None existed. The 17 role briefs in the release record are text, not agent configurations.

What Claude Code documents, read on 2026-11-27 (sources under Evidence):

- A project's agents are Markdown files in `.claude/agents/`, found by walking up from the working directory. Cloud sessions load them from the clone. A cloud thread inside a Claude project does not.
- An agent's `tools` line is an allowlist. Connector (MCP) tools are left out unless listed.
- An agent whose `tools` line omits `Agent` cannot start agents. With it, an agent that another agent started can start agents of its own, three layers deep by default.
- `Agent(a, b)` limits which agent types an agent may start, but only when it runs as the session's own agent (`claude --agent`, or the `agent` setting). For an agent that another agent started, the list is ignored.
- `Task` is the `Agent` tool's older name and still works in an agent definition. Two other tools reach agents: `SendMessage` messages subagents and the user's other Claude Code sessions, and `Workflow` runs a script that starts many agents.
- With the `Skill` tool an agent can invoke any project, user or plugin skill the host has, and a skill can be marked to run in a new agent (`context: fork`). Leaving `Skill` out of `tools` is the documented way to stop an agent invoking skills.
- An agent that another agent started has no tool for asking the user a question.
- An agent file's body is its system prompt. The `skills` field can preload a skill's full text into an agent, but only a skill the host has registered.

## Decision

1. **Owner.** Weaver IT becomes an agent.
2. **Owner.** Its rules and instructions are the folder `skills/engineering/weaver-it` on GitHub.
3. Two Claude Code agent definitions go in `.claude/agents/`: [`weaver-it`](../.claude/agents/weaver-it.md), the lead, and [`weaver-it-reviewer`](../.claude/agents/weaver-it-reviewer.md), a separate review and audit lane.
4. Each definition is an adapter and holds no rules. It tells the agent to find the checkout (`git rev-parse --show-toplevel`, or a path it was given), to read `skills/engineering/weaver-it/SKILL.md` before any other work, to follow it, and to do no work if the folder cannot be found. The lead also reports the branch and commit it read the rules from. No rule text is copied: a test fails if an adapter shares a run of eight words with the package's `SKILL.md` or references.
5. Each definition has an explicit tool allowlist. Neither agent can start or message other agents, and neither can invoke a skill installed on the host:

   | Agent | Tools its definition lists | Left out on purpose |
   |---|---|---|
   | `weaver-it` | file reading and editing, shell, web search and fetch, the question tool, task-list tools | `Agent` (and its older name `Task`), `Workflow`, `SendMessage`, `Skill`, every connector |
   | `weaver-it-reviewer` | file reading, shell, web search and fetch, a task list | the same, and the file-editing tools |

   A definition's list is the most the host grants, with one documented exception: in auto mode the host adds a tool that hands a dispatched agent's final report back. The host may grant fewer: an agent that another agent started gets no question tool, and a task list only where the host gives subagents one. A test holds each definition to the tools reviewed for it, so adding a tool is a visible change to two files. A skill the rulebook names is read from its folder in this repository.

6. On this host the lead works alone. It has no worker lanes, which the package allows: without subagents it works inline and claims no independent review. The reviewer is started by the session or the user, never by the lead. When the package calls for a separate reviewer, the lead says that review has not happened and gives the handoff that would start it.
7. Nothing else is committed under `.claude/`. No `settings.json` makes Weaver IT the default agent of this repository's sessions, and no `.claude/skills/` folder loads a skill into every session. A test fails if anything else appears there. Each description tells a session to use that agent only when the user asks for it by name, so ordinary sessions here are not handed to either unasked. A request for Weaver IT by name goes to the lead, reviews and audits included. The reviewer is started by its own name, or on the handoff a lead result gives.
8. The package is not changed. It stays 0.4.2 and `structurally-checked`.

## Alternatives considered

- **A lead that starts its own worker and reviewer** (`Agent(weaver-it-worker, weaver-it-reviewer)` and a third definition for the worker). This was the first version on this branch. Withdrawn after Codex's review of pull request 64. Claude Code applies that list only to the session's own agent, so a lead started from an ordinary session could start any agent type, including one that inherits the session's connectors. Workers that edit would also have shared one checkout. Lead-directed lanes need their own design and a live test (engagement task E-017).
- **Giving the lead the `Skill` tool.** It was in the first two commits on this branch. Removed in the builder's own check of the finished work. With it the agent can load any project, user or plugin skill the host has, which is instructions from outside the folder the owner named, and a skill marked `context: fork` runs in a new agent. Whether the lead should have it is the owner's call (engagement task E-016).
- **A separate `WeaverIT` repository holding a pinned copy of the skill.** This is where the agent started. Dropped when the owner named the folder: a copy is a second rulebook that can drift, and no such repository exists.
- **Registering the skill with the host and preloading it** (`.claude/skills/weaver-it` plus the `skills` field). Rejected. It needs a copy or a symbolic link, and it loads the skill's description into every session of this repository, which is why [decision 0012](0012-independent-technical-auditor-session-install.md) left `.claude/skills/` out.
- **Seventeen specialist agent files.** Rejected: they would repeat the registry in [references/specialists.md](../skills/engineering/weaver-it/references/specialists.md), and the two lists could disagree.
- **A lead with no `tools` line.** Rejected: it would inherit every connector the session has, including any that reach office systems.
- **Making Weaver IT the default agent of every session here** (`agent` in `.claude/settings.json`). Rejected: most sessions in this repository do firm work that is not Weaver IT's.
- **An account-wide plugin, so the agent is available in other repositories.** Not done. That is a user-wide installation and needs its own approval ([skills/LOADING.md](../skills/LOADING.md), "Keep it selective").
- **Codex and Cursor agent files.** Not done. Codex documents custom agents as TOML files in `.codex/agents/` for its local clients; neither host could be run here.

## Consequences

- After the owner merges this, a Claude Code session that loads this repository's `.claude/agents/` can use Weaver IT three ways: ask for it by name, type `@agent-weaver-it`, or start the session as the agent with `claude --agent weaver-it`. The [engagement record](../engagements/weaver-it/README.md), "The agent", says which to choose.
- Editing the package folder changes the agent at its next start. There is no second copy to synchronize. A session on another branch or an older checkout runs that checkout's rules, which is why the lead reports its branch and commit.
- This differs from decision 0012 in one respect: a host folder is now committed. It holds agent definitions only.
- What the host enforces through the tool lists: neither agent can start or message other agents or invoke a skill installed on the host; the reviewer has no file-editing tool; neither has a connector.
- Weaver IT uses the firm's skills by reading their folders in this repository. It cannot use a skill installed on the host, such as a plugin's.
- What the host does not enforce: correction rounds, time and cost; approvals; what a shell command writes or where it connects; that a model reads and follows the rulebook.
- When another agent starts the lead, it cannot ask the user anything and sees only what that agent wrote. Under the package's approval rule it can then prepare a proposal but cannot take an action that needs approval. For that work, start the session as Weaver IT.
- Unconfirmed: Claude Code's documentation index describes sessions that read web pages through a built-in `web-fetch` agent, in which the session's own agent has no `WebFetch` tool. The pages as fetched on 2026-11-27 did not contain that text. If it holds, Weaver IT run as the session's own agent can search but not open pages there, and has to say so.
- The owner's instruction is treated as approval to enable this skill for use in this repository's Claude Code sessions (AUTHORIZATION.md Tier 2 item 3). It takes effect when the owner merges. Nothing was installed in any other project, account or host.
- The catalog status is not changed to `installed`. Whether this repository counts as a consuming project is the owner's classification (engagement task E-014).
- Risk class stays moderate: the skill's text is unchanged, the agents have no connectors, and the package excludes client-privileged material.
- Weaver IT is still not evaluated. An agent run is not an evaluation. The offline reference kernel and its open findings are untouched.

## Evidence

- Definitions: `.claude/agents/weaver-it.md` and `.claude/agents/weaver-it-reviewer.md`.
- Tests: [scripts/test_weaver_it_agent.py](../scripts/test_weaver_it_agent.py), 18 tests, builder-run on Python 3.13.18, all passing. The first two versions of the file failed before the definitions they describe existed. Later, the `Skill` check failed against the lead as it then stood, and the description check against the reviewer as it then stood; the other added checks never had a real definition to fail against and were shown to fail by deliberate defects. 44 deliberate defects (an agent given `Agent`, its older name `Task`, `Workflow`, `SendMessage` or `Skill`; a tool nobody reviewed, or a misspelled one; the reviewer given an editing tool; a connector added; a description that no longer limits the agent to requests for it by name; copied rule text; the checkout step removed; a `settings.json` under `.claude/`; and others) were each caught by the intended test; the script that applies them is not in the repository.
- `python3 scripts/validate.py` and the repository's unit tests pass on this branch.
- Review: Codex reviewed pull request 64 at `8c988bb` and reported four findings. Three were adopted: no agent may start agents, the worker definition was removed, and the adapters find the checkout before they read. The fourth asked that the lead be allowed to start the built-in `web-fetch` agent; allowing any `Agent` entry would reopen the first finding, so it is recorded above as an unconfirmed limitation instead. The builder's own check after that review found two more gaps and closed them: the lead had the `Skill` tool, and the tests did not refuse `Task`, `Workflow` or `SendMessage`. Cursor Bugbot reviewed `6e7f5d1` and reported one finding, adopted: both descriptions claimed a request for a Weaver IT review or audit, so a session could have sent it to either agent.
- **Not run:** no live agent session. `claude -p --agent weaver-it` in the building session failed twice with an authentication error before any model call, so that the host lists the agents, applies the tool lists, and that a model follows the adapter are all unconfirmed (engagement task E-014).
- Documentation read 2026-11-27: https://code.claude.com/docs/en/sub-agents, https://code.claude.com/docs/en/tools-reference, https://code.claude.com/docs/en/skills, https://code.claude.com/docs/en/cloud-environments ("What carries over from your setup"), https://learn.chatgpt.com/docs/agent-configuration/subagents.md.
