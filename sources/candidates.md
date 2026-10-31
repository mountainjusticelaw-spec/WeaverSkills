# Skill candidate register

Candidates only. **Nothing here is retrieved, adopted, or installed.** Pipeline and license policy: [README.md](README.md). Repository-level records: [upstream/](upstream/).

**Examination of 2026-10-31.** Method: shallow clones at the pinned SHAs below, read with `cat`, `sed`, and `grep`; no script run; nothing installed. Work was done by a research subagent in a Claude session. The lead agent then checked the SHAs, root and per-skill license files, the openai/skills deprecation notice, and the spec's frontmatter limits directly against the clones. Per the examiner's own report, SKILL.md files were read in full for `webapp-testing`, `verification-before-completion`, and superpowers' `using-superpowers`; other SKILL.md files and scripts were read in part, and long reference files were not read line by line. So every entry below is at most **examined**, not EVALUATION.md `inspected`.

## Pinned revisions

| Short | Repository | Full SHA | Commit date |
|---|---|---|---|
| AS | https://github.com/anthropics/skills | `ca45fc496a3436251f191354091d557da31c15b5` | 2026-10-28 |
| SP | https://github.com/obra/superpowers | `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b` (v7.0.1) | 2026-10-21 |
| OS | https://github.com/openai/skills (deprecated by its owner) | `49f948faa9258a0c61caceaf225e179651397431` | 2026-06-23 |

## Register

| ID | Candidate | Source path | License (governing file) | Stage | Dependencies and needs | Conflicts with firm rules | Usefulness (judgment) | Next step |
|---|---|---|---|---|---|---|---|---|
| C-001 | skill-creator | AS `skills/skill-creator/` | Apache-2.0 (`skills/skill-creator/LICENSE.txt`) | examined | Python + PyYAML; `run_eval.py`, `improve_description.py`, `run_loop.py` shell out to the `claude` CLI; `generate_review.py` starts a local server, kills whatever holds its port, opens a browser | Advises "pushy" descriptions (over-triggering); packaging step leads toward installing (Tier 2) | High: its eval loop maps onto EVALUATION.md | Full inspection; candidate to **adapt** the eval workflow as firm tooling. Guidance already informs our `skill-creation-improvement` draft (no text copied). |
| C-002 | mcp-builder | AS `skills/mcp-builder/` | Apache-2.0 (`skills/mcp-builder/LICENSE.txt`) | examined | `anthropic>=0.39.0`, `mcp>=1.1.0`; `scripts/evaluation.py` needs `ANTHROPIC_API_KEY`; fetches live MCP docs; runs `npx @modelcontextprotocol/inspector` | API key must come from a secret store, never a file | Medium-High for integration engagements | Inspect when an engagement needs an MCP server. References change often; re-pin at retrieval. |
| C-003 | doc-coauthoring | AS `skills/doc-coauthoring/` | **None stated** (no LICENSE file, no frontmatter license, no root LICENSE) | examined | None; optional connectors and a sub-agent for "reader testing" | Broad trigger ("when user mentions writing docs"); suggests enabling connectors (access change, Tier 2 if acted on) | Medium-High method | **Do not retrieve** (no license). May inform an original drafting skill. |
| C-004 | webapp-testing | AS `skills/webapp-testing/` | Apache-2.0 (`skills/webapp-testing/LICENSE.txt`) | examined | Python, Playwright, Chromium (undeclared); `scripts/with_server.py` runs given commands with `shell=True` | "DO NOT read the source until you try running the script first" conflicts with inspect-before-execute | Medium; web-app engagements only | Park until an engagement needs it. |
| C-005 | verification-before-completion | SP `skills/verification-before-completion/` | MIT (root `LICENSE`, Copyright 2025 Jesse Vincent) | examined (SKILL.md read in full) | None | None found; reinforces "never claim it ran unless it ran" | High; small and aligned | **Next to inspect and retrieve** as a firm-wide engineering skill. |
| C-006 | systematic-debugging | SP `skills/systematic-debugging/` | MIT (root) | examined | `find-polluter.sh` (Bash); one TypeScript example | Rigid phrasing ("You MUST complete each phase"); substance matches "demonstrated cause" | High | Inspect; adapt wording to explain reasons rather than command. |
| C-007 | writing-plans | SP `skills/writing-plans/` | MIT (root) | examined | None | Requires other superpowers skills by name; fixed plan path (overridable) | Medium-High once decoupled | Inspect; adapt to remove cross-skill coupling. |
| C-008 | test-driven-development | SP `skills/test-driven-development/` | MIT (root) | examined | None | "Write code before the test? Delete it. Start over." conflicts with "preserve sound existing work"; triggers on every feature | Medium | Adapt only with the deletion rule removed; or reference. |
| C-009 | brainstorming | SP `skills/brainstorming/` | MIT (root) | examined | Optional Node/Bash local server; loads a remote logo by default (the project calls this telemetry; can be disabled) | Mandatory trigger "You MUST use this before any creative work"; hard gate before any building | Medium; good questioning technique | Reference only; our `idea-assessment` and `opportunity-development` cover the need without the gates. |
| C-010 | writing-skills | SP `skills/writing-skills/` | MIT (root); `references/anthropic-best-practices.md` appears to reproduce Anthropic documentation, which MIT may not cover | examined | `render-graphs.js` runs the `dot` binary | Mandatory chains ("REQUIRED BACKGROUND", "MUST STOP and complete the deployment process"); suggests PRs to third-party repo (Tier 2) | Medium-High: subagent pressure-testing of skills | Reference for our evaluation method; do not retrieve the Anthropic-derived reference file. |
| C-011 | superpowers plugin as a whole | SP `hooks/`, `skills/using-superpowers/` | MIT (root) | examined | Session-start hook injecting a skill on every start | "If you think there is even a 1% chance a skill might apply... you ABSOLUTELY MUST invoke the skill" — forces collection-wide use | Low as a collection | **Rejected as a collection.** Select individual skills only, without the hook. |
| C-012 | skill-creator (Codex) | OS `skills/.system/skill-creator/` | Apache-2.0 (`LICENSE.txt` in folder) | examined | Python + PyYAML; writes `agents/openai.yaml` | Mild ("always run init_skill.py") | Medium: Codex-side counterpart to C-001 | Re-locate in the successor repository (openai/plugins) before any retrieval. |
| C-013 | define-goal | OS `skills/.curated/define-goal/` | Apache-2.0 (`LICENSE.txt` in folder) | examined | Codex-specific `create_goal` tool | None noted | Low-Medium; platform-bound | Park. |
| C-014 | skill-installer | OS `skills/.system/skill-installer/` | Apache-2.0 | identified | Fetches from GitHub and installs to `$CODEX_HOME/skills` | Installing is Tier 2 | Low | Rejected for firm use; noted for awareness. |

## Not yet researched (ideas, not candidates)

Areas in [CAPABILITIES.md](../foundation/CAPABILITIES.md) with no skill and no candidate yet: requirements engineering, architecture review, data migration and reconciliation, security review, accessibility review, documentation. Research each individually when an engagement needs it.
