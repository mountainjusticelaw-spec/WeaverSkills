# Adaptation record — mcp-builder

Required for status `adapted`. One entry per change from the upstream revision named in INSPECTION.md. Apache-2.0 sources require that modified files carry notice of the change; this file plus a one-line note at the top of each modified file satisfies that.

- **Upstream revision adapted from (full SHA):** `ca45fc496a3436251f191354091d557da31c15b5` (https://github.com/anthropics/skills, path `skills/mcp-builder`)
- **Upstream license:** Apache License 2.0 (`LICENSE.txt`, Copyright 2026 Anthropic, PBC.)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` | Added `<!-- Modified by WeaverSkills on 2026-10-31; see CHANGES.md. -->` after the frontmatter. | Apache-2.0 §4(b) notice for a modified file. | 2026-10-31 | Claude Code (claude-opus-5-5) |
| 2 | `SKILL.md` | Added a "WeaverSkills note" under Phase 2.2: read credentials from the deployment's secret store; do not copy the Python guide's `ctx.elicit` API-key example. | `reference/python_mcp_server.md` shows a server eliciting an API key from the user; conflicts with the firm's credential rule (FOUNDATION.md, "Credentials and confidential material") and the MCP elicitation rules. Pointer added instead of editing the reference file. | 2026-10-31 | Claude Code (claude-opus-5-5) |
| 3 | `SKILL.md` | Added a "WeaverSkills note" under Phase 3.2: `npx @modelcontextprotocol/inspector` and `npx @modelcontextprotocol/codemod@latest` execute unpinned third-party packages, are optional, and run only through the host's normal command approval; baseline checks named. | Upstream presents execution of unpinned third-party code as a routine test step (brief: automatic execution of untrusted code). | 2026-10-31 | Claude Code (claude-opus-5-5) |
| 4 | `SKILL.md` | Added a "WeaverSkills note" at the start of Phase 4: the `scripts/evaluation.py` harness is optional, bills the Anthropic API (owner approval for spend unless budgeted), does not enforce read-only tool use (test/sandbox data only, never production), takes keys from the secret store rather than `-e`/`-H` or files, and its default model may be retired (`-m`). | `reference/evaluation.md` presents running the harness with `export ANTHROPIC_API_KEY=…` and command-line tokens as routine; conflicts with AUTHORIZATION.md Tier 2 items 6 (spending) and 8 (production data) and the credential rule. Pointer added instead of editing the reference file or script. | 2026-10-31 | Claude Code (claude-opus-5-5) |

No other file differs from upstream. `reference/*`, `scripts/*`, and `LICENSE.txt` are byte-identical to the pinned revision.

## Upstream changes since adaptation

None recorded. When the upstream source moves, record the new SHA, whether its changes were reviewed, and which were taken. A material upstream change triggers re-evaluation per EVALUATION.md.
