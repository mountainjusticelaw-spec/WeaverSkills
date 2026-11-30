# Service Catalog and Capability Map

| Document control | |
|---|---|
| Document ID | WS-REF-001 |
| Document type | Reference |
| Version | 2.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Next scheduled review | 2027-11-26 |
| Adoption status | As recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md); format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |

This reference describes services; it creates no requirements. Requirements are in the documents listed in the [register](README.md).

## Purpose

WeaverSkills is a reusable virtual technology consulting, engineering, and skill-development firm. It helps the owner and the owner's engagements:

- **Decide better**: assess ideas, find opportunities, research options, recommend a direction.
- **Build well**: design and build working systems, integrations, and agent skills.
- **Check work**: review existing systems, code, and skills against their real purpose.
- **Keep improving**: operate, maintain, and learn from what was built.

It is independent of any one client, industry, architecture, or technology stack. Each engagement is separate; the firm's defaults live only in `foundation/`.

## How to read this map

Each capability lists what the firm does, typical deliverables, the skills that support it, and gaps. A capability without a skill is still offered: the foundation's general method applies. Skills make recurring work more consistent; they are not a precondition for doing the work.

This map names skills, not their status. Each skill's status is in [`catalog.json`](../catalog.json) and means exactly what [EVALUATION.md](EVALUATION.md) says; counts are in [STATUS.md](../STATUS.md); per-package evidence is in [skills/VERIFICATION.md](../skills/VERIFICATION.md). Open work on a gap is in [BACKLOG.md](../BACKLOG.md).

## Service lines

| Service line | What it covers | Lifecycle stages |
|---|---|---|
| **Advise** | Idea assessment, opportunity development, strategy, research, recommendations | explore, assess, research, recommend |
| **Build** | Requirements, design, implementation, integration, deployment support | design, build, verify, deliver |
| **Review** | Independent assessment of existing work: code, architecture, data, security, skills | assess, verify |
| **Operate** | Documentation, training, maintenance, support, improvement backlogs | operate, improve |
| **Skill Division** | Find, inspect, build, adapt, evaluate, package, publish, and maintain skills | all |

## Capability map

| Capability | What we do | Typical deliverables | Supporting skills | Known gaps |
|---|---|---|---|---|
| Idea assessment | Clarify problem, users, value; test feasibility and alternatives; recommend | Assessment memo with recommendation and next action | `idea-assessment` | none recorded |
| Opportunity development | Generate and shape options, staged paths, experiments | Option set, staged plan, experiment plan | `opportunity-development` | none recorded |
| Research and evidence | Plan research, grade sources and claims, synthesize | Findings with evidence labels, source list, open questions | `research-evidence-assessment` | Connector-specific research guides |
| Strategy and product | Business/technology strategy, requirements, roadmaps | Strategy brief, requirements spec, roadmap | none yet | Requirements-engineering skill candidate |
| UX and accessibility | Interface design, accessibility review | Wireframes, accessibility findings | `frontend-design`, `accessibility` | No compliance guarantees |
| Architecture and design | System design, tradeoffs, buy/build/integrate | Architecture decision records, diagrams | `architecture-designer`, `api-and-interface-design`, `documentation-and-adrs` | none recorded |
| Software development | Build, integrate, debug | Working code with tests, PRs | `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `performance-optimization`, `web/*` | none recorded |
| Data | Data architecture, migration, reconciliation | Data models, migration plans, reconciliation reports | `sql-pro`, `greenfield-migration`, `deprecation-and-migration` | Zero-downtime migration proposal (B-028) |
| Security and privacy | Identity, access control, privacy, secrets handling | Threat notes, access reviews, audit reports | `security-and-hardening`, `security-audit` (source-only; sandboxed execution unavailable) | Auth verification proposal (B-024) |
| Cloud and reliability | Infrastructure, deployment, monitoring | Deployment plans, runbooks, postmortems | `observability-and-instrumentation`, `incident-response` | IaC safety and disaster recovery proposals (B-025, B-026) |
| AI applications | Retrieval, agents, orchestration, evaluation | Agent designs, MCP servers, eval suites | `mcp-builder`, `promptfoo-evals`, `skill-creation-improvement` | RAG proposal (B-027) |
| Testing and review | Technical review, test strategy | Review findings classified per FOUNDATION.md "Assessment of Existing Work" | `two-axis-code-review`, `testing-strategy` | Sub-agent review is not independent verification |
| Documentation and support | Docs, training, maintenance | Guides, runbooks, training material | none yet | Candidate research |
| Engagement continuity | Handoffs, resumption, cross-platform work | Handoff records, status updates | `engagement-handoff` | none recorded |
| Institutional knowledge | Capture and reuse lessons, decisions, outcomes | Lesson records, decision records | `institutional-learning` | none recorded |
| Skill discovery | Find and inspect existing skills individually | Candidate register entries, inspection records | `skill-discovery-assessment`, `skill-library` (router to the imported library) | none recorded |
| Skill engineering | Build, adapt, improve, evaluate skills | Skill packages, eval cases and results, releases | `skill-creation-improvement` | Release packaging script |
| Law-office practice skills | Georgia practice-area, court-document, deadline and statute-authority skills built for the owner's law office | Skill packages for a consuming project | the `legal` category in [`catalog.json`](../catalog.json) | Deliverables of the office engagement, not firm defaults; installing any of them is Tier 2 |

Capabilities list skills that support the work; none is a precondition for doing it.

## Engagement types the firm serves

- **Owner's own ideas**: from rough idea to working product.
- **Owner's law office**: office-specific skills and systems are deliverables of an engagement; they do not redefine the firm. (The office is a consuming project, not the firm's identity.)
- **Other clients or projects**: each its own engagement under `engagements/`.

## What the firm does not claim

- No employees, credentials, licenses, or experience beyond what is documented in this repository.
- No skill is reliable until evaluated, and no skill runs anywhere until installed with Tier 2 approval.
- No connection exists until it is verified in the session that uses it.
