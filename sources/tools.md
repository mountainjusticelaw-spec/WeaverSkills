# Executable tools and integrations register

Executable tools (MCP servers, CLIs) named in the 2026-10-31 research inputs. **These are not skills and none is installed, connected, or configured.** Connecting one gives an agent new access to systems, which is an access change (Tier 2, AUTHORIZATION.md item 5) and may need credentials or billable accounts (item 6). Add one only when an engagement needs it, using the existing capability first where it is sufficient.

Verification method (2026-10-31): shallow, read-only clones; HEAD SHA, last commit date, license file name and first line, and README status notices read. No code run. Package names and install commands below are as reported by the research input unless marked verified.

| Tool | Reported by input | Repository checked | HEAD SHA / last commit | License: reported → verified | Status notes (verified) | Firm disposition |
|---|---|---|---|---|---|---|
| GitHub MCP server | report §4.1 | github/github-mcp-server | `f2a07cd13243ea9773a0ef42692e5b0e156f0951` / 2026-10-28 | MIT → MIT | Active | **Not needed now.** Claude Code cloud sessions here already have a GitHub MCP connection scoped to this repository. Codex has its own GitHub access. Revisit only if a host lacks GitHub access. |
| PostgreSQL MCP (Crystal DBA "postgres-mcp") | report §3.1 | crystaldba/postgres-mcp | `15c8e33353546148acc2d8bd784551cf3905d1e2` / 2026-08-15 | Apache-2.0 → **MIT** (report wrong) | Active; report itself notes slowed maintenance | Deferred until an engagement has a PostgreSQL database. If used: a read-only database role enforced by grants, never superuser, never production writes without Tier 2 approval. `sql-pro` works without it. |
| Playwright MCP | report §7.3 | microsoft/playwright-mcp | `be26c080edfae7c761db1e757c4aff9f6453b4d7` / 2026-10-31 | Apache-2.0 → Apache-2.0 | Active | Deferred. Claude Code cloud sessions already ship Chromium and Playwright (environment note); browser checks can use those directly. |
| Semgrep MCP | report §6.2 | semgrep/mcp | `cade782501e611373844696edc2ceef31eb7e1f7` / 2025-10-28 | (not stated) → MIT | **Deprecated**: README says the MCP server moved into the main `semgrep` binary (`cli/src/semgrep/mcp` in semgrep/semgrep) | Deferred. Use the `semgrep` CLI's own MCP command if ever adopted, not this repository. |
| Semgrep engine / Guardian | report §6.2 | semgrep/semgrep | `f472beb2b5dee3b8803e07d56eefae01f0ee28b8` / 2026-10-28 | LGPL-2.1 → LGPL-2.1 (root LICENSE) | Active. Guardian is described by the report from Semgrep docs; not verified here | Deferred. Running a local static-analysis CLI is reasonable Tier 1 work when an engagement needs it; Pro rules require a commercial account (Tier 2). |
| Sentry MCP | report §8.2 (links `getsentry/sentry-mcp-stdio`) | getsentry/sentry-mcp-stdio; getsentry/sentry-mcp | stdio: `d527a093261c26b01360b9ce2b5b4aeb23d673b7` / 2025-04-18; remote: `2222748ae3c1273f02586b253381fc042d916dee` / 2026-10-31 | MIT → **stdio repo has no license file**; its README says it is "largely superseded" by getsentry/sentry-mcp, which is **Functional Source License 1.1 (Apache-2.0 future)** | Report link points to a superseded, unlicensed repository | Deferred. Needs a Sentry account and token (Tier 2). Review FSL terms before any use. |
| AWS MCP servers | report §5.1 | awslabs/mcp | `c6951b9a09d0860550ebabd1a4ba66e36cb7212e` / 2026-10-30 | Apache-2.0 → Apache-2.0 | Active; a collection of many servers | Deferred. AWS is not a firm default. Any use: read-only IAM scope, Tier 2 for credentials. |
| Kubernetes MCP server | report §5.1 | containers/kubernetes-mcp-server | `425e74a28d598609d50f63fc9a1905458382ee20` / 2026-10-30 | Apache-2.0 → Apache-2.0 | Active | Deferred. Kubernetes is not a firm default. Any use: read-only ServiceAccount, Tier 2 for credentials. |
| Promptfoo CLI and MCP server | report §10.1 | promptfoo/promptfoo | `5582f347bbc5359b201ce2d48c9c7fbebd8dcbd9` / 2026-10-30 | MIT → MIT | Active | CLI and MCP server deferred: running evals needs Node.js, network, and model-provider API keys (secret store; Tier 2 if billable). Promptfoo's **agent skill package** is handled separately as a skill (`skills/ai-engineering/promptfoo-evals`). |

## Rules for adding a tool later

1. Record the need in the engagement and the narrowest access that meets it (read-only first).
2. Pin the version (release tag or full SHA) and verify the license at that revision.
3. Credentials only through the host's secret store; never in files, prompts, or the repository.
4. Get Tier 2 approval for the access change or any billable account, then record the decision.
5. Prefer an existing host capability that already does the job.

## Added 2026-11-17

| Tool | Reported by input | Repository checked | HEAD SHA / last commit | License: reported → verified | Status notes (verified) | Firm disposition |
|---|---|---|---|---|---|---|
| global-law MCP server (Lexifina) | owner link, 2026-11-17 | lexifina/global-law (`tools/mcp_server.py`; MCP.md read, code not read) | `01bd5761faa90ea0d2b3fbc81f732de8d1983e79` / 2026-11-17 | CC0-1.0 → CC0-1.0 | Read-only stdio server over git; hosted copy at global-law.lexifina.com/mcp (no key, rate-limited, logs tool and duration but not arguments, source-reported) | **Candidate (B-065).** Owner decides hosted versus self-hosted; nothing connected |
| ContextGem (Python extraction framework) | owner link, 2026-11-17 | shcherbak-ai/contextgem (README, pyproject, LICENSE, SECURITY.md, CHANGELOG read; code not run) | `49c7d81ccb18f02a5d5382422454561320da9b27` / 2026-11-09 (v1.5.1) | Apache-2.0 → Apache-2.0 | Active (four releases in October–November 2026). A library, not a skill: describe aspects and concepts, and an LLM (any provider via LiteLLM, including local Ollama or LM Studio) or a decision model returns typed items with paragraph or sentence references and optional justifications. Pins `litellm==1.105.7`; published with PyPI trusted publishing; no telemetry code found by search. Contract (NDA) fixtures in its tests | **Candidate (B-066).** Fits high-volume, repeatable extraction (discovery productions, transcripts) behind a firm tool, not ad hoc reading, which Claude already does. Needs a model API key or a local model; with a hosted model, client documents leave the office (Tier 2 items 5, 6, 9). Prototype only on synthetic or public documents |
