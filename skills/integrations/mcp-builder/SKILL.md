---
name: mcp-builder
description: Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when building MCP servers to integrate external APIs or services, whether in Python (FastMCP) or Node/TypeScript (MCP SDK).
license: Complete terms in LICENSE.txt
---
<!-- Modified by WeaverSkills on 2026-10-31, 2026-11-29, 2026-12-10 and 2026-12-24; see CHANGES.md. -->

# MCP Server Development Guide

## Overview

Create MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. The quality of an MCP server is measured by how well it enables LLMs to accomplish real-world tasks.

---

# Process

## 🚀 High-Level Workflow

Creating a high-quality MCP server involves four main phases:

### Phase 1: Deep Research and Planning

#### 1.1 Understand Modern MCP Design

**API Coverage vs. Workflow Tools:**
Balance comprehensive API endpoint coverage with specialized workflow tools. Workflow tools can be more convenient for specific tasks, while comprehensive coverage gives agents flexibility to compose operations. Performance varies by client—some clients benefit from code execution that combines basic tools, while others work better with higher-level workflows. When uncertain, prioritize comprehensive API coverage.

**Tool Naming and Discoverability:**
Clear, descriptive tool names help agents find the right tools quickly. Use consistent prefixes (e.g., `github_create_issue`, `github_list_repos`) and action-oriented naming.

**Context Management:**
Agents benefit from concise tool descriptions and the ability to filter/paginate results. Design tools that return focused, relevant data. Some clients support code execution which can help agents filter and process data efficiently.

**Actionable Error Messages:**
Error messages should guide agents toward solutions with specific suggestions and next steps.

#### 1.2 Study MCP Protocol Documentation

**Navigate the MCP specification:**

Start with the sitemap to find relevant pages: `https://modelcontextprotocol.io/sitemap.xml`

Then fetch specific pages with `.md` suffix for markdown format (e.g., `https://modelcontextprotocol.io/specification/draft.md`).

Key pages to review:
- Specification overview and architecture
- Transport mechanisms (streamable HTTP, stdio)
- Tool, resource, and prompt definitions

> **WeaverSkills note (protocol revision; added 2026-12-24):** The current revision is `2026-07-28` (released 2026-07-28). It removes protocol-level sessions, the `Mcp-Session-Id` header and the `initialize` handshake, adds a required `server/discover` method, and delivers elicitation and sampling inside an `InputRequiredResult` instead of server-initiated requests (spec changelog, `docs/specification/2026-07-28/changelog.mdx` in modelcontextprotocol/modelcontextprotocol). The v2 TypeScript guide serves it; the v1 TypeScript guide and the Python guide predate it. Read the changelog before hand-writing protocol messages.

#### 1.3 Study Framework Documentation

**Recommended stack:**
- **Language**: TypeScript (high-quality SDK support and good compatibility in many execution environments e.g. MCPB. Plus AI models are good at generating TypeScript code, benefiting from its broad usage, static typing and good linting tools)
- **Transport**: Streamable HTTP for remote servers, using stateless JSON (simpler to scale and maintain, as opposed to stateful sessions and streaming responses). stdio for local servers.

**Load framework documentation:**

- **MCP Best Practices**: [📋 View Best Practices](./reference/mcp_best_practices.md) - Core guidelines

**For TypeScript (recommended):**

The TypeScript SDK has two major versions. Pick one before writing code:
- **v2** (`@modelcontextprotocol/server`): the current stable release. Use it for new servers.
- **v1** (`@modelcontextprotocol/sdk`): receives bug and security fixes only. Use it only when the project's `package.json` already depends on `@modelcontextprotocol/sdk`, or migrate that project with `npx @modelcontextprotocol/codemod@latest v1-to-v2 .`

If the project already uses v1, tell the user once, in a sentence or two, that v2 (`@modelcontextprotocol/server`) is the current stable release, that v1 receives only bug and security fixes, and that `npx @modelcontextprotocol/codemod@latest v1-to-v2 .` migrates the project. Then continue with v1 unless the user asks to migrate.

Don't mix the two in one project: v1 code samples (imports from `@modelcontextprotocol/sdk/...`) don't apply to v2.

When the user does ask to migrate, the SDK's own upgrade guide is the reference for what the codemod cannot rewrite: `https://github.com/modelcontextprotocol/typescript-sdk/tree/main/skills/mcp-typescript-sdk-upgrade-to-v2` (read it; it is not part of this package). Moving to v2 alone still serves only 2025-era clients until the entry point uses `serveStdio(...)` or `createMcpHandler(...)`, as the [v2 guide](./reference/node_mcp_server_v2.md) does.

- **TypeScript SDK (v2)**: Fetch `https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/main/README.md`; the full docs index is `https://ts.sdk.modelcontextprotocol.io/v2/llms.txt`
- [⚡ TypeScript Guide (v2)](./reference/node_mcp_server_v2.md) - TypeScript patterns and examples
- For v1 projects only: `https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/v1.x/README.md` and the [TypeScript Guide (v1)](./reference/node_mcp_server.md)

**For Python:**

> **WeaverSkills note (Python SDK v1 and v2; added 2026-11-29):** The Python SDK also has two major versions. `pip install mcp` now installs **v2** (Python 3.11+), where `FastMCP` is renamed `MCPServer`; importing `mcp.server.fastmcp` raises `ModuleNotFoundError`. The [Python Guide](./reference/python_mcp_server.md) below is written for **v1**. Pick one before writing code:
> - **New servers:** use v2 (`mcp>=2` in the dependency file). Follow the guide's design advice, but translate its code with the table below and check anything else against the v2 README and the migration guide (`https://py.sdk.modelcontextprotocol.io/migration/`).
> - **Existing v1 projects** (the project imports `mcp.server.fastmcp`): keep v1 and pin `mcp<2`, so a fresh install does not pull v2. Mention once that v2 is current; migrate only if the user asks.
>
> | Guide (v1) | v2 |
> |---|---|
> | `from mcp.server.fastmcp import FastMCP, Context` | `from mcp.server.mcpserver import MCPServer, Context` |
> | `FastMCP("example_mcp", lifespan=app_lifespan)` | `MCPServer("example_mcp", lifespan=app_lifespan)`; keep the name positional and pass everything else by keyword (the positional order changed) |
> | `ctx.fastmcp.name` | `ctx.mcp_server.name` |
> | `async def app_lifespan():` | `async def app_lifespan(server):` (the server is passed in; also in v1) |
> | `ctx.request_context.lifespan_state["db"]` | `ctx.request_context.lifespan_context["db"]` (also the v1 name) |
> | `mcp.run(transport="streamable_http", port=8000)` | `mcp.run(transport="streamable-http", port=8000)`: hyphen, and host and port go to `run()`, not the constructor |
> | `MCP_*` environment variables or `.env` configure the server | Not read in v2: read the environment yourself and pass values to `MCPServer(...)` |
> | `McpError` | `MCPError` |
> | Client-side type fields `inputSchema`, `readOnlyHint` | `input_schema`, `read_only_hint` (snake_case) |
> | Pydantic `Field(..., max_items=10)` | `Field(..., max_length=10)` (Pydantic v2 name; applies to both SDK versions) |
>
> Checked 2026-11-29 against `mcp` 2.3.0: the import, the tool decorator with a dict of annotations, `ctx.mcp_server`, `lifespan_context` and the `"streamable-http"` literal were run; the constructor, environment and error rows come from the SDK's migration guide. `python your_server.py --help` (in the guide's checklist) starts a stdio server that waits on stdin; use `python -m py_compile your_server.py` and the MCP Inspector instead.

- **Python SDK (v2)**: Fetch `https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md`; docs at `https://py.sdk.modelcontextprotocol.io/`
- **Python SDK (v1, existing v1 projects only)**: `https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/v1.x/README.md`
- [🐍 Python Guide](./reference/python_mcp_server.md) - Python patterns and examples (v1 code; translate with the table above for v2)

#### 1.4 Plan Your Implementation

**Understand the API:**
Review the service's API documentation to identify key endpoints, authentication requirements, and data models. Search the web and fetch pages as needed.

**Tool Selection:**
Prioritize comprehensive API coverage. List endpoints to implement, starting with the most common operations.

---

### Phase 2: Implementation

#### 2.1 Set Up Project Structure

See language-specific guides for project setup:
- [⚡ TypeScript Guide (v2)](./reference/node_mcp_server_v2.md) - Project structure, package.json, tsconfig.json ([v1](./reference/node_mcp_server.md) for existing v1 projects)
- [🐍 Python Guide](./reference/python_mcp_server.md) - Module organization, dependencies

#### 2.2 Implement Core Infrastructure

Create shared utilities:
- API client with authentication
- Error handling helpers
- Response formatting (JSON/Markdown)
- Pagination support

> **WeaverSkills note:** Read API credentials at startup from the deployment's secret store (exposed to the server as configuration), as the guides' complete examples do. Do not copy the Python guide's `ctx.elicit(...)` example that asks the user to type an API key: the MCP specification (2025-11-25, unchanged in 2026-07-28) forbids requesting passwords, API keys, access tokens or payment credentials through form-mode elicitation, which that example uses (URL-mode elicitation is the spec's route for such interactions), and the firm keeps credentials in platform secret stores.

#### 2.3 Implement Tools

For each tool:

**Input Schema:**
- Use Zod (TypeScript) or Pydantic (Python)
- Include constraints and clear descriptions
- Add examples in field descriptions

**Output Schema:**
- Define `outputSchema` where possible for structured data
- Use `structuredContent` in tool responses (TypeScript SDK feature)
- Helps clients understand and process tool outputs

**Tool Description:**
- Concise summary of functionality
- Parameter descriptions
- Return type schema

**Implementation:**
- Async/await for I/O operations
- Proper error handling with actionable messages
- Support pagination where applicable
- Return both text content and structured data when using modern SDKs

**Annotations:**
- `readOnlyHint`: true/false
- `destructiveHint`: true/false
- `idempotentHint`: true/false
- `openWorldHint`: true/false

---

### Phase 3: Review and Test

#### 3.1 Code Quality

Review for:
- No duplicated code (DRY principle)
- Consistent error handling
- Full type coverage
- Clear tool descriptions

#### 3.2 Build and Test

**TypeScript:**
- Run `npm run build` to verify compilation
- v2 projects: run the self-check script from the [v2 guide](./reference/node_mcp_server_v2.md#verify-your-server) against the built server
- Test with MCP Inspector: `npx @modelcontextprotocol/inspector`

**Python:**
- Verify syntax: `python -m py_compile your_server.py`
- Test with MCP Inspector

> **WeaverSkills note:** `npx @modelcontextprotocol/inspector` (and `npx @modelcontextprotocol/codemod@latest` in Phase 1.3) download and execute third-party npm packages at an unpinned version. They are optional: run them only through the host's normal command approval, preferably with a pinned version. The build, `py_compile`, and the v2 self-check script are the baseline checks.

See language-specific guides for detailed testing approaches and quality checklists.

---

### Phase 4: Create Evaluations

After implementing your MCP server, create comprehensive evaluations to test its effectiveness.

**Load [✅ Evaluation Guide](./reference/evaluation.md) for complete evaluation guidelines.**

> **WeaverSkills note (spending and data boundary; applies wherever this skill is used):** Running the harness `scripts/evaluation.py` (described in the Evaluation Guide) is optional. It makes paid Anthropic API calls and sends each question, the model's reasoning, and every tool result your server returns to Anthropic. Run it only when an approved budget already covers the calls or the person responsible for the work has specifically authorized this spend, and only against data authorized to go to that destination: test data or a sandbox account, never production or confidential data unless that disclosure is explicitly authorized. Having an API key available is not authorization. Without both authorizations, write and review the evaluation questions and answers locally and stop before running the harness; report that it was not run. It executes whatever tools the model chooses and does not enforce read-only use: run it against test data or a sandbox account, never production. Supply `ANTHROPIC_API_KEY` and server tokens from the platform secret store; do not type them on the command line (`-e`, `-H`) or write them to files. It has no default model since 2026-12-24 (the old default, `claude-3-7-sonnet-20250219`, was retired on 2026-02-19): pass `-m` with a current model ID.

#### 4.1 Understand Evaluation Purpose

Use evaluations to test whether LLMs can effectively use your MCP server to answer realistic, complex questions.

#### 4.2 Create 10 Evaluation Questions

To create effective evaluations, follow the process outlined in the evaluation guide:

1. **Tool Inspection**: List available tools and understand their capabilities
2. **Content Exploration**: Use READ-ONLY operations to explore available data
3. **Question Generation**: Create 10 complex, realistic questions
4. **Answer Verification**: Solve each question yourself to verify answers

#### 4.3 Evaluation Requirements

Ensure each question is:
- **Independent**: Not dependent on other questions
- **Read-only**: Only non-destructive operations required
- **Complex**: Requiring multiple tool calls and deep exploration
- **Realistic**: Based on real use cases humans would care about
- **Verifiable**: Single, clear answer that can be verified by string comparison
- **Stable**: Answer won't change over time

#### 4.4 Output Format

Create an XML file with this structure:

```xml
<evaluation>
  <qa_pair>
    <question>Find discussions about AI model launches with animal codenames. One model needed a specific safety designation that uses the format ASL-X. What number X was being determined for the model named after a spotted wild cat?</question>
    <answer>3</answer>
  </qa_pair>
<!-- More qa_pairs... -->
</evaluation>
```

---

# Reference Files

## 📚 Documentation Library

Load these resources as needed during development:

### Core MCP Documentation (Load First)
- **MCP Protocol**: Start with sitemap at `https://modelcontextprotocol.io/sitemap.xml`, then fetch specific pages with `.md` suffix
- [📋 MCP Best Practices](./reference/mcp_best_practices.md) - Universal MCP guidelines including:
  - Server and tool naming conventions
  - Response format guidelines (JSON vs Markdown)
  - Pagination best practices
  - Transport selection (streamable HTTP vs stdio)
  - Security and error handling standards

### SDK Documentation (Load During Phase 1/2)
- **Python SDK**: Fetch from `https://raw.githubusercontent.com/modelcontextprotocol/python-sdk/main/README.md`
- **TypeScript SDK (v2)**: Fetch from `https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/main/README.md`; full docs index at `https://ts.sdk.modelcontextprotocol.io/v2/llms.txt`
- **TypeScript SDK (v1, existing v1 projects only)**: Fetch from `https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/v1.x/README.md`

### Language-Specific Implementation Guides (Load During Phase 2)
- [🐍 Python Implementation Guide](./reference/python_mcp_server.md) - Complete Python/FastMCP guide with:
  - Server initialization patterns
  - Pydantic model examples
  - Tool registration with `@mcp.tool`
  - Complete working examples
  - Quality checklist

- [⚡ TypeScript Implementation Guide (SDK v2)](./reference/node_mcp_server_v2.md) - Complete TypeScript guide for `@modelcontextprotocol/server` with:
  - Project setup and the server factory
  - Tool design: Zod 4 schemas, output formats, pagination, errors
  - A complete example serving stdio and Streamable HTTP, plus bearer auth
  - Resources, prompts, and notifications
  - A self-check script to verify the built server
  - Links to SDK examples for advanced features
  - A v1 → v2 translation table, migration steps, and a quality checklist

- [⚡ TypeScript Implementation Guide (SDK v1)](./reference/node_mcp_server.md) - The equivalent guide for existing `@modelcontextprotocol/sdk` projects

### Evaluation Guide (Load During Phase 4)
- [✅ Evaluation Guide](./reference/evaluation.md) - Complete evaluation creation guide with:
  - Question creation guidelines
  - Answer verification strategies
  - XML format specifications
  - Example questions and answers
  - Running an evaluation with the provided scripts
