# Host adapters and deployment

## ChatGPT / conversational hosts

Installing this skill in a project is the owner's decision: propose it, do not install it yourself. The specialist registry guides scoped reasoning and routing. Discover connected tools explicitly. Without a native independent-agent tool, execute inline and disclose the limit. Do not imply that installing Markdown starts a service or creates background workers. Do not invoke the optional Python kernel with real data. Without host identity generations, treat a change of user, workspace or conversation as a new session: discard earlier worker results and approvals. Without host-enforced limits, apply the limits yourself, count dispatches in the transcript, and do not start unattended or high-risk work.

## Coding agents (Codex, Claude Code, OpenCode)

Use the host's current documented skill path and native agent configuration; do not guess exact CLI commands or write global configuration without approval. Keep the core skill portable. Inspect repo instructions, sandbox rules, installed commands and permissions before modifying. Treat hooks as executable software subject to review. Recommend a project-scoped installation with pinned artifacts, and install only on approval. Independent workers use isolated workspaces and narrow allowed tools. If no safe worktree/sandbox exists, do not execute unknown code.

## API service (future implementation)

Start with a manager-style adapter to OpenAI Agents SDK or another approved provider; use native structured tool calls behind an application policy gateway. Keep provider adapters interchangeable. Consider LangGraph when durable graph workflows and checkpoints are needed. Do not duplicate orchestration across competing frameworks. For durable long-running external effects, select a workflow engine and durable outbox with transactional recovery; checkpoints alone do not guarantee exactly-once effects. All providers, models, credentials, retention and cost limits require environment-specific approval and tests. No live provider is configured by this package.

## Required adapter capabilities

Authenticated user/tenant and monotonic generation; tool discovery and exact schemas; scope validation and approval; isolated execution; bounded concurrency/time/token/cost; cancellation; strict output validation; event ledger and readback; secret-safe telemetry; independent evaluation. Fail closed when an adapter cannot implement a control required by the task. No unreviewed plugin or auto-update. No credentials in Markdown or source control.

## Offline reference scripts

The optional [offline reference kernel](../scripts/kernel.py) is a synthetic demonstration with open findings: not a pattern to copy, not a security control or sandbox, and never for private data.
