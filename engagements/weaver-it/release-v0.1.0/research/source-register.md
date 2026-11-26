# Research register and architecture rationale

Research date: 2026-11-25. Scope: initial source-backed architectural decision, not an exhaustive literature review or benchmark of competing frameworks. Official documentation describes capabilities; actual application safety and performance remain unverified until implemented and tested. No private uploads were sent to the public web or an external review provider.

## Upstream manifest verification

All twelve specified entrypoints (seven distinct repositories) were retrieved through the GitHub connector at the exact ref in `upstream-entrypoints.tsv`, including the originally approximate API design candidate `eb07f19f52c2669f2364897aaa293e2aaddd7b1c`. The connector returned file bytes as base64 and a Git blob SHA. Independent SHA-1 calculation over `blob <byte count>\0<bytes>` matched all twelve. The SHA-1 implementation was checked against the known `abc` vector. This proves content identity against the returned file metadata, not independently reconstructed commit/tree objects, protected branches, signed releases or complete upstream package safety. URLs are `https://github.com/<repository>/blob/<commit_ref>/<path>` for each TSV row. The entrypoint excerpts and headings support the following recommendations; supporting references/scripts were not fully reviewed. Do not auto-install these packages.

| Candidate | Evidence-backed observed intent | Decision |
|---|---|---|
| systematic-debugging | Investigation, pattern comparison, hypothesis/test, implementation | Consolidate into debugging lifecycle; require root cause before repair |
| test-driven-development | Test first, observe failure, minimal implementation, verify and refactor | Consolidate into core; no destructive deletion of existing work |
| verification-before-completion | Fresh command output before completion claim | Mandatory core verification; readback for external effects |
| code-review (Matt) | Pin base; separate spec and standards review | Adopt dual-axis approach when actual independent contexts available |
| security-and-hardening | Threat model, tiered authority, injection/auth/input validation | Integrate into defensive security; enforce in gateway |
| security-audit (Cloudflare) | Guidance default; explicit full audit scope; concrete boundary evidence | Specialist reference, full mode only with OS sandbox, qualified review, coverage ledger |
| architecture-designer | System design, ADR, tradeoffs and reference-based workflows | Architecture role, not automatic microservices selection |
| api-and-interface-design | Contracts, errors, boundary validation and idempotency | Integration role; include async identity and replay checks |
| sql-pro | SQL dialects, plans and query optimization | Data role, synthetic database only for destructive probes |
| accessibility | Rendered evidence, WCAG 2.2 workflow | Frontend role; no certification from automation alone |
| frontend-design | Deliberate visual direction, review against brief | Optional frontend reference |
| mcp-builder | Research, implementation, testing, evaluation | Integration role; add actual auth/egress/runtime validation gates |

License source checks (Source Verified for license text excerpt, not independent license advice or complete third-party dependency review): root `LICENSE` at the pinned refs above identifies MIT for obra/superpowers (`abf0390320aa14406af7a520b9b0739fdda9bf08`), mattpocock/skills (`f1dd2c09108dde1a5f56097cee8461b3ea834499`), addyosmani/agent-skills at `8bfcc1...` (`d67778ada6b9cda6227e9130da182c13e73c8b2e`), cloudflare/security-audit-skill (`6dbc9ecb3a5b9080e95b962869e8c7ab16cfdc20`), Jeffallan/claude-skills (`b77bf2ab726c6e7cb5a81a9d3b7dc38266ebfd3d`), addyosmani/web-quality-skills (`90715bb429f374dcc4e05c35535b049d3c077313`). The two Anthropic per-skill `LICENSE.txt` files show Apache 2.0 at the specified ref (frontend `f433b1a53f5b830a205fd2df78e2b34974656c7b`; MCP `4f881c52d1f72f4cfb720e339e2d35c3058d01a9`). API design's separate ref and licenses for all uploaded third-party components remain unverified. No upstream source packages are redistributed here; new instructions synthesize principles rather than copying substantial source text. Retain notices and verify all licensing obligations if later importing actual source.

## Primary technical sources

| ID | Source / pinpoint | Proposition supported | Classification / limit |
|---|---|---|---|
| R01 | [Agent Skills specification](https://agentskills.io/specification), Directory structure and SKILL.md format, lines 21–43 | Portable skill entrypoint and metadata with references/scripts | Source Verified; host-specific discovery and permissions remain separate |
| R02 | [Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents), opening and workflows vs agents, lines 46–51 | Prefer simple composable patterns; increase autonomy when justified | Source Verified for author's design guidance; not a comparative benchmark; older article flags newer tooling |
| R03 | [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/), features; [Agent orchestration](https://openai.github.io/openai-agents-python/multi_agent/), patterns | Manager with specialists, handoffs, sessions, sandbox agents, tracing | Source Verified for documented capability; no SDK run in this project |
| R04 | [OpenAI guardrails](https://openai.github.io/openai-agents-python/guardrails/), workflow boundaries and tool guardrails | Initial/final agent guardrails do not cover every call; some hosted tools and handoffs have different enforcement paths | Source Verified; requires application gateway across all tool paths |
| R05 | [OpenAI handoffs](https://openai.github.io/openai-agents-python/handoffs/), authorization and input filters | Handoff metadata is not authoritative state; transferred history requires filtering | Source Verified; tenant isolation is application responsibility |
| R06 | [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence), persistence introduction | Checkpointers/stores support recovery and conversational state | Source Verified for interface; not proof of exactly-once external effects |
| R07 | [AutoGen teams](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/teams.html), when to use a team; [Termination](https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/termination.html), built-in conditions | Team orchestration introduces extra steering overhead; explicit termination conditions exist | Source Verified for documentation; no runtime comparison |
| R08 | [CrewAI Flows](https://docs.crewai.com/v1.15.45/en/concepts/flows), core concepts | Candidate stateful workflow framework | Source Verified for documentation index; detailed behavioral comparison pending |
| R09 | [MCP Security Best Practices](https://modelcontextprotocol.io/docs/2025-11-25/tutorials/security/security_best_practices), introduction and threat sections, lines 21–70 | Confused deputy, token passthrough, SSRF, session hijacking, local server compromise and scope minimization are relevant risks | Source Verified; MCP is interoperability, not an authorization substitute |
| R10 | [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/), ASI01–ASI10 | Threat taxonomy: hijack, tools, identity, supply chain, execution, memory, communication, cascading failure, human trust, rogue agents | Source Verified; taxonomy not a certification |
| R11 | [SLSA v1.2](https://slsa.dev/spec/v1.2/), lines 39–52, 66–95 | Build/source tracks and attestation formats enable provenance and stronger supply-chain controls | Source Verified; package has no SLSA attestation |
| R12 | [Inspect AI sandboxing](https://inspect.aisi.org.uk/sandboxing.html), sandbox environment and tool documentation | Candidate isolated evaluator execution | Source Verified for documented capability; not installed or tested |
| R13 | [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/), trace/metric/log categories | Standardized telemetry interfaces for evidence and operations | Source Verified for documented categories; no collector configured |
| R14 | [Google SRE: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/), monitoring definitions and guidance | Operations monitoring must support useful human alerting and diagnosis | Source Verified for principles; SLOs must be defined for actual workloads |
| R15 | [Hypothesis documentation](https://hypothesis.readthedocs.io/en/latest/), lines 43–52 | Property testing samples broad input domains and edge cases | Source Verified; future test tool, not run here |
| R16 | [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), official framework portal | Governance/risk-management reference for later production controls | Source Verified for framework source; no compliance mapping or certification |

Google ADK endpoint redirected to a minimal redirect page; substantive comparison is Unverified. Do not score it as inferior. Additional candidates to evaluate at a later capability-specific gate: Temporal durable workflows, Open Policy Agent, Sigstore, OSV-Scanner, Semgrep, Gitleaks, Playwright/axe-core, k6/Locust, PostgreSQL docs, OpenAPI/JSON Schema, Promptfoo, SWE-bench, evaluation harnesses and OpenTelemetry collectors. These are research leads, not verified package recommendations or installed capabilities. Add a specialist module only for a demonstrated gap and a pinned, licensed, sandboxed evaluation.

## Architecture decision record ADR-001: bounded manager + separate controls

**Decision:** one portable skill and one canonical engineering lifecycle. Select role profiles dynamically; use actual host-native specialists only where available. For API deployment, a manager-style SDK adapter is the leading candidate, with separate deterministic authorization, result validation and effect reconciliation. Keep durable workflow orchestration separate until there is a real persistence requirement. Do not combine SDK, LangGraph, CrewAI and AutoGen just to maximize feature count.

**Alternatives:** (1) install all uploaded plugins: triggers overlap and authority conflicts; rejected for default use. (2) one giant prompt: simpler installation, excessive context and little isolation; rejected. (3) decentralized swarm: useful for some collaborative tasks but broad shared context and authority require extra isolation and termination control; defer. (4) graph framework from day one: attractive for resumable workflows but unnecessary dependency overhead for short runs; reconsider for durable jobs. (5) single agent only: appropriate default for simple tasks and where native subagents are unavailable. No empirical framework winner established.

**Consequences:** smaller default context and explicit control points, at the cost of adapter engineering, policy enforcement, and independent test work. The supplied implementation is intentionally an offline reference kernel and portable instructions, not a production agent service. Provider and host configuration must be validated for each deployment. This is a recommendation from source evidence and engineering tradeoffs, not a measured superiority claim.

## Six additional source-checked skill candidates

Retrieved the following at `addyosmani/agent-skills` commit ref `8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e`. GitHub-reported blob SHAs and excerpts are Source Verified, but unlike the twelve manifest entrypoints these six hashes were not independently recomputed. Each URL is the pinned `https://github.com/addyosmani/agent-skills/blob/8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e/skills/<name>/SKILL.md`. Full dependencies and behavioral tests remain Unverified.

| Skill | GitHub-reported blob | Use in Weaver IT |
|---|---|---|
| browser-testing-with-devtools | ca0044e859e5637c33250dbba1fc1a24540b7ad3 | Frontend real-browser oracle; requires configured DevTools MCP |
| performance-optimization | 296cf3f79eaa4c910cae44ecd50fcc4246e2b9d5 | Reliability measurement before optimization; avoid unsupported speed claims |
| documentation-and-adrs | eff8fddc25d972bc0e3b367d23afa0705b7a87b5 | Architecture and knowledge roles; durable rationale |
| spec-driven-development | 3fcc536f14f261dab1a785ef906ddf6f12074389 | Requirements and acceptance cases before implementation |
| debugging-and-error-recovery | 13c1a431626c23270542c7b570d7193ba79c3a96 | Merge triage and stop-the-line principles into canonical debugging workflow |
| code-review-and-quality | 08209ff2208d2883d48d945f7754c428b77f8d87 | Supplement dual-axis review with risk-specific dimensions, avoid duplicate reviews |

Two guessed candidate paths (`building-with-llms`, `ci-cd-and-devops`) returned HTTP 404 at this ref. Their existence under another path/version is Unverified; they are not counted as selected sources.
