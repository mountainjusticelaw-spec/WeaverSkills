# Inspection record — mcp-builder

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/anthropics/skills
- **Path in upstream repository:** `skills/mcp-builder`
- **Revision inspected (full SHA):** `ca45fc496a3436251f191354091d557da31c15b5` (commit dated 2026-10-28)
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code, model claude-opus-5-5 (inspection subagent; did not author the upstream skill)
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Four-phase workflow (research, implement, review/test, evaluations) and reference index. |
| reference/mcp_best_practices.md | yes | Naming, response formats, pagination, transports, security, annotations, errors. |
| reference/node_mcp_server_v2.md | yes (747 lines) | TypeScript SDK v2 (`@modelcontextprotocol/server`) guide, complete example, auth, self-check script, migration. Not listed in the retrieval brief but present upstream and in the package. |
| reference/node_mcp_server.md | yes | TypeScript SDK v1 (`@modelcontextprotocol/sdk`) guide, for existing v1 projects only. |
| reference/python_mcp_server.md | yes | Python SDK guide written against the v1 `FastMCP` API. |
| reference/evaluation.md | yes | How to write 10 read-only QA evaluation questions; how to run the harness. |
| scripts/evaluation.py | yes | Evaluation harness (read, not run). |
| scripts/connections.py | yes | MCP client connection helpers (read, not run). |
| scripts/example_evaluation.xml | yes | Five arithmetic/science QA pairs as a format example. |
| scripts/requirements.txt | yes | `anthropic>=0.39.0`, `mcp>=1.1.0`. |
| LICENSE.txt | yes (head and appendix; body is the standard Apache-2.0 text) | |

The upstream folder at this revision contains exactly these 11 files (`git ls-tree`); nothing was excluded.

Files present but not read, and why: none.

External pages the skill tells the agent to fetch were **not** inspected as part of this record, except a one-off read on 2026-10-31 of the Python SDK READMEs (`python-sdk/main/README.md` and `python-sdk/v1.x/README.md`) to check one version claim (see Limitations). Those are live, unpinned pages.

## License

- Governing license file and exact name: `LICENSE.txt` in the skill folder — Apache License, Version 2.0, January 2004.
- Copyright notice: "Copyright 2026 Anthropic, PBC." (in the appendix of LICENSE.txt).
- Third-party text inside the package whose license may differ: none identified. `node_mcp_server_v2.md` says its "Code patterns are adapted from the MCP TypeScript SDK examples" (modelcontextprotocol/typescript-sdk); these are short adapted snippets presented under the skill's license. Not verified against that SDK's license; low risk.
- Compatible with the firm's license policy (sources/README.md)? yes — permissive; LICENSE.txt kept; modifications recorded in CHANGES.md and marked in the modified file.

## Dependencies and environment

Nothing is required merely to *read and follow* the guidance; the dependencies below apply to building, testing, or evaluating a server.

**Required for the core task (building a server):**
- TypeScript path (recommended by the skill): Node.js 20+ (`engines: >=20.3` in the v2 guide); `@modelcontextprotocol/server ^2.3.1`, `zod ^4.2.0` (Zod 3 and 4.0–4.1 unsupported); for HTTP also `@modelcontextprotocol/express ^2.0.2`, `@modelcontextprotocol/node ^2.1.1`, `express ^5.1.0`; dev: `@modelcontextprotocol/client ^2.3.1`, `typescript ^5.9.3`, `tsx ^4.19.2`, `@types/node ^24`, `@types/express ^5`. The v2 guide says the HTTP handler serves protocol revision 2026-07-28 and 2025-era clients.
- TypeScript v1 path (existing projects only): Node.js 18+; `@modelcontextprotocol/sdk ^1.6.1`, `zod ^3.23.8`, `axios ^1.7.9`; `express` is used by the example but missing from its package.json.
- Python path: MCP Python SDK with `mcp.server.fastmcp.FastMCP` (v1 API), `pydantic` v2, `httpx`. No Python version stated in the guide.
- npm / pip to install the above (not done here).

**Optional:**
- `npx @modelcontextprotocol/inspector` (interactive test UI) — downloads and executes a third-party package, unpinned.
- `npx @modelcontextprotocol/codemod@latest v1-to-v2 .` — rewrites a v1 project in place; unpinned (`@latest`).
- Evaluation harness: Python 3.10+ (uses `str | None` syntax), `anthropic>=0.39.0`, `mcp>=1.1.0` (no upper bound; see Limitations), an Anthropic API key, and network access to `api.anthropic.com`.

**Network hosts (read-only documentation fetches the skill directs):** `modelcontextprotocol.io` (sitemap and `.md` spec pages), `raw.githubusercontent.com` (TypeScript SDK `main` and `v1.x` READMEs, Python SDK `main` README), `ts.sdk.modelcontextprotocol.io` (v2 docs index and pages), `github.com` (SDK example links). Plus the target service's own API documentation, via web search. Package registries (npm, PyPI) when installing. All are unpinned live pages.

**Credentials:** `ANTHROPIC_API_KEY` for the harness only. Target-service API keys or tokens (e.g. `EXAMPLE_API_KEY`, `GITHUB_TOKEN`) for the server being built and for its evaluation. Must come from the platform secret store (FOUNDATION.md, "Credentials and confidential material"); the package never instructs writing a key into a file or committing it, but its examples put keys in `export` lines and on the command line (see conflicts).

**Host features:** web fetch and web search (Claude Code `WebFetch` is named explicitly); a shell able to run node/npm/python; optional subagents for parallel documentation reading and question verification in evaluation.md (an efficiency suggestion, not a claim of independent review). No MCP server, browser, or sandbox is required by the skill itself.

**Sibling skills:** none referenced. Related in this repository: `skills/architecture/api-and-interface-design` (from addyosmani/agent-skills) covers general API/interface/contract design (REST, GraphQL, module boundaries, Hyrum's Law). The two complement each other: use api-and-interface-design for the shape and stability of an interface in general, mcp-builder for the MCP-specific layer (tool naming and descriptions for LLMs, annotations, transports, SDKs, LLM-driven evaluations). Neither references the other; no overlap requiring a choice.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| scripts/evaluation.py | CLI. Parses an XML file of `<qa_pair>` question/answer pairs; connects to an MCP server (stdio, SSE, or Streamable HTTP via connections.py); lists its tools; for each question runs a Claude tool-use loop (`client.messages.create`, default model `claude-3-7-sonnet-20250219`, max_tokens 4096) that executes every tool call the model requests against the server; extracts `<response>`, `<summary>`, `<feedback>`; scores by exact string match; prints a Markdown report with accuracy %, durations, and tool-call counts. | Network to `api.anthropic.com` (billed); network to the MCP server URL for SSE/HTTP; for stdio it **spawns the server command given in `-c/-a` as a subprocess** with env from `-e`. Executes arbitrary model-chosen tool calls, including write/destructive tools if the server exposes them. Writes a report file only with `-o`. Secrets passed via `-e KEY=VALUE` or `-H "Authorization: Bearer ..."` appear in shell history and process listings. Tool-error tracebacks are sent to the model. | Only with a test/sandbox target, a secret-store API key, and spend approval. Not run. |
| scripts/connections.py | Library. `MCPConnection` async context manager wrapping `mcp.ClientSession` with `stdio_client`, `sse_client`, or `streamablehttp_client`; `list_tools`, `call_tool`; `create_connection` factory. | Starts a subprocess (stdio) or opens network connections (SSE/HTTP) when used. No files written. | Yes as a library under the same conditions as evaluation.py. Not run. |
| scripts/example_evaluation.xml | Data only (five calculation questions with answers). | None. | n/a |
| scripts/requirements.txt | Data only. | None. | n/a |

Scripts were not executed during inspection. No packages were installed.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| SKILL.md: "Test with MCP Inspector: `npx @modelcontextprotocol/inspector`"; "migrate that project with `npx @modelcontextprotocol/codemod@latest v1-to-v2 .`" | Downloads and executes third-party code at an unpinned version, presented as a routine step without approval context. | **Adapt:** note in SKILL.md Phase 3.2 that both are optional, need the host's normal command approval, and should be pinned; baseline checks are build, `py_compile`, and the self-check script. |
| evaluation.md: "export ANTHROPIC_API_KEY=your_api_key_here"; "`-e GITHUB_TOKEN=ghp_xxx`"; "`-H \"Authorization: Bearer token123\"`" | Firm rule: credentials in platform secret stores, not in environment variables visible to others; command-line secrets leak to shell history and process lists. Does not instruct writing to a file or committing. | **Adapt (pointer only):** SKILL.md Phase 4 note says to supply keys from the secret store and not type them on the command line or write them to files. evaluation.md left unmodified. |
| python_mcp_server.md: `api_key = await ctx.elicit(prompt="Please provide your API key:", input_type="password")` | Asks the end user to type a credential into the client; the MCP specification's elicitation rules do not allow servers to request sensitive information this way (from inspector's knowledge of the 2025-06-18 spec; not re-fetched); conflicts with the firm's credential rule. | **Adapt (pointer only):** SKILL.md Phase 2.2 note says not to copy that example and to read credentials from the deployment's secret store. Reference file left unmodified. |
| evaluation.md: "Install Dependencies … Set API Key … Run evaluation" (harness workflow) | Running the harness bills the Anthropic API (AUTHORIZATION.md Tier 2 item 6, spending money) and runs model-chosen tool calls without enforcing read-only use (risk to production data, Tier 2 item 8). | **Adapt (pointer only):** SKILL.md Phase 4 note: optional; owner approval for spend unless budgeted; test data or sandbox account, never production. |
| SKILL.md: "Use WebFetch to load `https://raw.githubusercontent.com/modelcontextprotocol/.../main/README.md`"; "Start with the sitemap … fetch specific pages with `.md` suffix" | Runtime fetch of unpinned remote pages. | **Accept:** reading documentation is Tier 1 research; hosts recorded above. Fetched pages are reference material, not instructions. |
| evaluation.md: "Create 10 human-readable questions"; harness reports "Accuracy … (%)" | Fixed count and a percentage metric. | **Accept:** they define this skill's method for testing an MCP server the agent builds, not firm policy. The harness accuracy is not the firm's skill-status bar (EVALUATION.md forbids pass-rate percentages as that bar). |
| evaluation.md: "Parallelize this step with individual sub-agents" | Subagents suggested for speed. | **Accept:** optional efficiency advice; no claim of independent verification. |
| node_mcp_server.md (v1) HTTP example: `app.listen(port, …)` with no host and no auth | Binds all interfaces without DNS-rebinding or auth protection, contrary to the package's own best practices. | **Accept as limitation:** v1 guide is legacy; the v2 guide binds `127.0.0.1` and documents bearer auth. Recorded below. |

## Limitations and concerns requiring validation

Not demonstrated by execution; found by reading.

1. **Python guide targets SDK v1; the live README it links now describes v2.** The guide uses `from mcp.server.fastmcp import FastMCP`. A read on 2026-10-31 of `python-sdk/main/README.md` shows v2 (`from mcp.server import MCPServer`, Python 3.11+, docs at py.sdk.modelcontextprotocol.io), while `python-sdk/v1.x/README.md` uses `mcp<2`. The skill handles the TypeScript v1/v2 split but not Python. `scripts/requirements.txt` (`mcp>=1.1.0`, no upper bound) would install v2, which may break `connections.py` imports. Use `mcp<2` with the shipped guide and scripts until checked.
2. **`mcp>=1.1.0` is likely too low** for `connections.py`, which imports `mcp.client.streamable_http.streamablehttp_client` (added in a later 1.x release; inspector's recollection: 1.8.0).
3. **Python guide API details likely inaccurate:** `mcp.run(transport="streamable_http", port=8000)` (the v1.x README uses `"streamable-http"`, and port is a server setting); `ctx.log_info`, `ctx.report_progress(0.25, "…")`, `ctx.elicit(prompt=…, input_type=…)`, `app_lifespan()` without a server argument; `max_items` (Pydantic v1 name); the "`python your_server.py --help`" check would block on stdin for a stdio server; the `file://documents/{name}` resource example opens `./docs/{name}` without path sanitisation.
4. **v1 TypeScript guide:** `server.registerResource({...})` object form and `server.registerResourceList` likely do not exist in the v1 SDK; `express` imported but not in package.json; `node dist/index.js --help` blocks for stdio servers.
5. **evaluation.py:** handles only the first `tool_use` block per assistant turn — if the model issues parallel tool calls the next API request will likely be rejected for missing `tool_result`s; `extract_xml_content` raises if the model returns no text block; default model ID `claude-3-7-sonnet-20250219` (and the "use a more capable model" troubleshooting advice naming it) is dated 2025-02 and may be retired; SSE transport is deprecated by the package's own best practices but still offered.
6. **Evaluation methodology** relies on stable, read-only data in a live service; the harness does not enforce read-only use.
7. TypeScript version numbers and the protocol revision "2026-07-28" are source-reported by the v2 guide and were not checked against npm.

## Host compatibility

- **Claude Code:** written for it — names the `WebFetch` tool; uses Markdown links into `reference/`; no slash commands, hooks, or plugin assumptions. Frontmatter has only `name`, `description`, `license` (within the Agent Skills spec); description has no `<`/`>`.
- **OpenAI Codex:** usable; replace "Use WebFetch" with the host's web-fetch or browsing tool, or read the pages manually. No `agents/openai.yaml` and no Claude-only frontmatter. Shell steps are host-neutral; the harness itself always calls Claude via the Anthropic API regardless of host.

## Conclusion

**Adapt (see CHANGES.md).** The guidance is substantive, current for TypeScript SDK v2, and directly useful for the firm's integration work; it complements `api-and-interface-design`. Three short WeaverSkills notes were added to SKILL.md only: unpinned `npx` tools are optional and need normal command approval; credentials come from the secret store and must not be elicited from users; the evaluation harness is optional, billed, and must run against non-production data. Reference files and scripts are unmodified; their version drift (Python SDK v1 vs v2, loose `mcp` pin, dated default model) is recorded above as known limitations to verify before relying on the Python path or running the harness.

## Re-review 2026-12-24 (daily review)

Upstream `anthropics/skills` `HEAD` `719bc4d` has no change under `skills/mcp-builder` since `ca45fc4`. Item 5's default model is now a demonstrated failure, not a risk: `claude-3-7-sonnet-20250219` was retired on 2026-02-19 (Anthropic model deprecations page), so the script now requires `-m` (CHANGES.md #16 to #18). Item 7: the protocol revision `2026-07-28` is confirmed as released and current (spec changelog in modelcontextprotocol/modelcontextprotocol at `fb2bcf7`); the form-mode elicitation rule is unchanged in it. The v2 guide's stdio row overstated v1-style `StdioServerTransport` use (CHANGES.md #20). Packages current on 2026-12-24: `mcp` 2.4.1 (PyPI), `@modelcontextprotocol/server` 2.6.0 and `@modelcontextprotocol/sdk` 1.32.3 (npm), `anthropic` 2.25.0 (PyPI); not installed or run here except the existing `mcp` 2.3.0 for the tests. Record: [reviews/daily/2026-12-24.md](../../../reviews/daily/2026-12-24.md).
