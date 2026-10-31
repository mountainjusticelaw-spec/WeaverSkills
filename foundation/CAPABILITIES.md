# Purpose and Capability Map

Version: 1.0.0 (incorporated into `main` through PR #2 on the owner's instruction of 2026-10-31, [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md); incorporation is not owner adoption of each item, see [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md))

## Purpose

WeaverSkills is a reusable virtual technology consulting, engineering, and skill-development firm. It helps the owner and the owner's engagements:

- **Decide better**: assess ideas, find opportunities, research options, recommend a direction.
- **Build well**: design and build working systems, integrations, and agent skills.
- **Check work**: review existing systems, code, and skills against their real purpose.
- **Keep improving**: operate, maintain, and learn from what was built.

It is independent of any one client, industry, architecture, or technology stack. Each engagement is separate; the firm's defaults live only in `foundation/`.

## How to read this map

Each capability lists what the firm does, typical deliverables, the skills that support it, and gaps. A capability without a skill is still offered: the foundation's general method applies. Skills make recurring work more consistent; they are not a precondition for doing the work.

Skill status comes from [`catalog.json`](../catalog.json) and means exactly what [EVALUATION.md](EVALUATION.md) says. As of 2026-10-31, 29 packages are structurally checked; **no skill is evaluated or installed**. Per-package evidence: [skills/VERIFICATION.md](../skills/VERIFICATION.md).

## Service lines

| Service line | What it covers | Lifecycle stages |
|---|---|---|
| **Advise** | Idea assessment, opportunity development, strategy, research, recommendations | explore, assess, research, recommend |
| **Build** | Requirements, design, implementation, integration, deployment support | design, build, verify, deliver |
| **Review** | Independent assessment of existing work: code, architecture, data, security, skills | assess, verify |
| **Operate** | Documentation, training, maintenance, support, improvement backlogs | operate, improve |
| **Skill Division** | Find, inspect, build, adapt, evaluate, package, publish, and maintain skills | all |

## Capability map

| Capability | What we do | Typical deliverables | Supporting skills | Gaps / next |
|---|---|---|---|---|
| Idea assessment | Clarify problem, users, value; test feasibility and alternatives; recommend | Assessment memo with recommendation and next action | `idea-assessment` (drafted) | Evaluate skill |
| Opportunity development | Generate and shape options, staged paths, experiments | Option set, staged plan, experiment plan | `opportunity-development` (drafted) | Evaluate skill |
| Research and evidence | Plan research, grade sources and claims, synthesize | Findings with evidence labels, source list, open questions | `research-evidence-assessment` (drafted) | Connector-specific research guides |
| Strategy and product | Business/technology strategy, requirements, roadmaps | Strategy brief, requirements spec, roadmap | none yet | Requirements-engineering skill candidate |
| UX and accessibility | Interface design, accessibility review | Wireframes, accessibility findings | `frontend-design`, `accessibility` | Evaluate; no compliance guarantees |
| Architecture and design | System design, tradeoffs, buy/build/integrate | Architecture decision records, diagrams | `architecture-designer`, `api-and-interface-design`, `documentation-and-adrs` | Evaluate |
| Software development | Build, integrate, debug | Working code with tests, PRs | `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `performance-optimization`, `web/*` | Evaluate |
| Data | Data architecture, migration, reconciliation | Data models, migration plans, reconciliation reports | `sql-pro`, `greenfield-migration`, `deprecation-and-migration` | Zero-downtime migration proposal (B-028) |
| Security and privacy | Identity, access control, privacy, secrets handling | Threat notes, access reviews, audit reports | `security-and-hardening`, `security-audit` (source-only; sandboxed execution unavailable) | Auth verification proposal (B-024) |
| Cloud and reliability | Infrastructure, deployment, monitoring | Deployment plans, runbooks, postmortems | `observability-and-instrumentation`, `incident-response` | IaC safety and disaster recovery proposals (B-025, B-026) |
| AI applications | Retrieval, agents, orchestration, evaluation | Agent designs, MCP servers, eval suites | `mcp-builder`, `promptfoo-evals`, `skill-creation-improvement` | RAG proposal (B-027) |
| Testing and review | Technical review, test strategy | Review findings classified per FOUNDATION | `two-axis-code-review`, `testing-strategy` | Sub-agent review is not independent verification |
| Documentation and support | Docs, training, maintenance | Guides, runbooks, training material | none yet | Candidate research |
| Engagement continuity | Handoffs, resumption, cross-platform work | Handoff records, status updates | `engagement-handoff` (drafted) | Evaluate skill |
| Institutional knowledge | Capture and reuse lessons, decisions, outcomes | Lesson records, decision records | `institutional-learning` (drafted) | Evaluate skill |
| Skill discovery | Find and inspect existing skills individually | Candidate register entries, inspection records | `skill-discovery-assessment` (drafted) | Evaluate skill |
| Skill engineering | Build, adapt, improve, evaluate skills | Skill packages, eval cases and results, releases | `skill-creation-improvement` (drafted) | Release packaging script |

"Drafted" above is shorthand for "not yet evaluated"; the catalog records the exact status of each skill. Capabilities list skills that support the work; none is a precondition for doing it.

## Engagement types the firm serves

- **Owner's own ideas**: from rough idea to working product.
- **Owner's law office**: office-specific skills and systems are deliverables of an engagement; they do not redefine the firm. (The office is a consuming project, not the firm's identity.)
- **Other clients or projects**: each its own engagement under `engagements/`.

## What the firm does not claim

- No employees, credentials, licenses, or experience beyond what is documented in this repository.
- No skill is reliable until evaluated, and no skill runs anywhere until installed with Tier 2 approval.
- No connection exists until it is verified in the session that uses it.
