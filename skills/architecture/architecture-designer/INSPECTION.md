# Inspection record — architecture-designer

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/Jeffallan/claude-skills
- **Path in upstream repository:** `skills/architecture-designer` (license from repository root `LICENSE`)
- **Revision inspected (full SHA):** 078a25cc5bfd8011459be7b91d004e900c1d02d3
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5, `claude-opus-5-5`), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Frontmatter: `name`, `description`, `license`, `metadata` only (spec-compliant). Description has no `<` or `>`. |
| references/architecture-patterns.md | yes | Pattern comparison table, ASCII diagrams, quick-reference heuristics. |
| references/adr-template.md | yes | ADR format, PostgreSQL example ADR, `docs/adr/` naming convention. |
| references/system-design.md | yes | System design template. Its outer ```` ```markdown ```` fence contains a nested ```` ``` ```` diagram fence, so it renders broken in Markdown viewers (cosmetic; content readable). |
| references/database-selection.md | yes | Database-type tables and decision matrix. |
| references/nfr-checklist.md | yes | NFR question tables and filled-in template. |
| LICENSE | yes | Copy of upstream root LICENSE. |
| UPSTREAM.json | yes | Provenance and hashes (written by the retrieval script, not upstream content). |

Files present but not read, and why: none. No upstream files in `skills/architecture-designer/` were excluded from retrieval (checked with `git ls-tree` at the pinned revision).

## License

- Governing license file and exact name: `LICENSE` (copied from upstream repository root), MIT License. No per-skill license file exists upstream.
- Copyright notice: exactly `Copyright (c) 2025` — **no holder name** is given. Attribution in the frontmatter `metadata.author` is `https://github.com/Jeffallan`; the body credits "@jeffallan, Principal Consultant at Synergetic Solutions". Keep both the LICENSE file and the in-file attribution.
- Third-party text inside the package whose license may differ: none identified. Content is generic architecture guidance and templates.
- Compatible with the firm's license policy (sources/README.md)? yes (permissive; LICENSE kept in folder). Note for the register: the missing holder name does not change the MIT grant but means attribution must rely on the repository/author link.

## Dependencies and environment

- Languages, packages, binaries: none required. Optional: a Mermaid renderer to view the diagrams the skill prefers ("Mermaid preferred"); plain text is acceptable output.
- Network access (hosts, purpose): none at runtime. The body ends with links to `github.com/jeffallan`, `synergetic.solutions` and a documentation page on `jeffallan.github.io`; these are attribution links, not instructions to fetch.
- Credentials or API keys required: none.
- Platform-specific tools assumed: none. No tool names, slash commands, subagents, MCP servers, browser, or sandbox.
- Sibling skills: `metadata.related-skills: fullstack-guardian, devops-engineer, secure-code-guardian, microservices-architect, code-reviewer` is metadata only. The SKILL.md body and references do **not** reference, load, or depend on those skills or on the upstream plugin/collection; no instruction or link breaks without them. `metadata.domain: api-architecture`, `triggers`, `role`, `scope`, `output-format` are upstream catalogue metadata with no runtime effect.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | The package contains no scripts. | — | — |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Technology recommendations (does it impose a stack?)

It does **not** make any stack mandatory. Constraints include "Choose technology without evaluating alternatives" under MUST NOT, and every ADR format requires alternatives considered. Named technologies appear only as examples or template fill-ins:

- SKILL.md example diagram and ADR: API gateway, PostgreSQL, RabbitMQ; ADR alternatives MongoDB, DynamoDB.
- system-design.md template: Kong, Node.js/Express/NestJS, Auth0, PostgreSQL, Redis, S3, SendGrid, Datadog, AWS ALB/RDS, TLS 1.3, JWT 15-minute expiry, 100 req/min rate limit.
- nfr-checklist.md template: JWT, ELK, Prometheus + Grafana, OpenTelemetry, PagerDuty; example targets (< 200 ms p95, 99.9 %, 10,000 users).
- adr-template.md example: PostgreSQL on AWS RDS; ADR location `docs/adr/`.
- architecture-patterns.md / database-selection.md: heuristics such as "Enterprise scale → Microservices", team-size bands (1-10, 20+), "Need ACID transactions? → Relational (PostgreSQL)".

Risk: a model filling the templates may copy these example values as if they were requirements. Handled as a limitation (evaluation case T2 checks that unstated example values are not presented as requirements). Recommended Mermaid for diagrams is a preference, not a requirement.

Accuracy concerns requiring validation (not changed; upstream content): the SKILL.md ADR example says MongoDB "lacks strong ACID guarantees across documents" — MongoDB has supported multi-document ACID transactions since 4.0, so the statement is dated; the pattern/team-size heuristics are unsourced rules of thumb.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "You are a principal architect with 15+ years of experience designing scalable, distributed systems." | FOUNDATION.md: "Do not invent employees, credentials, experience…". This is a persona prompt; if repeated to the owner as a claim, it would invent experience. | Accept as limitation: role framing only. The firm rule governs output — the agent must not represent having such experience. Flagged for consistent handling across imported persona-style skills. |
| "Document all significant decisions with ADRs" / "Write ADRs for all key decisions." | None in itself. Note: the firm records **owner** decisions in `decisions/`; engagement architecture ADRs belong in the engagement's repository, following its convention (see documentation-and-adrs). | Accept. |
| "Review with stakeholders before finalizing" / "Validate with stakeholders" | Compatible with FOUNDATION (surface material decisions for owner judgment). No action requiring Tier 2 approval. | Accept. |
| Example numeric targets (p95 < 200 ms, 99.9 %, etc.) | Not presented as firm policy; they are template examples. | Accept as limitation (see above). |

No instructions to run code, fetch remote instructions, install anything, access production, send communications, or use subagents.

## Host compatibility

- Claude Code: works as a plain SKILL.md skill; no tool names or slash commands.
- OpenAI Codex: no `agents/openai.yaml`; frontmatter is spec-compliant and nothing is Claude-specific. Works as plain Markdown instructions.
- No plugin assumptions in the body; `related-skills` metadata refers to the upstream collection but nothing depends on it.

## Conclusion

Retain as-is. Every file was read in full; no broken paths, no non-spec frontmatter, no instruction that conflicts with AUTHORIZATION.md, and no mandatory stack. The persona line, example-value copying risk, dated MongoDB claim and broken nested fence in `references/system-design.md` are recorded as limitations rather than changed, because none breaks an instruction or a firm rule in a way that requires adaptation.
