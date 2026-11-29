# Specialist registry and task routing

These are scoped role profiles, not running processes; a role entry is one row of the table below. For actual delegation use the active host's supported agent interface with a fresh minimal context. If unavailable, act inline. The lead owns the user contract, authority, shared changes and final synthesis. Reviewers are read-only. Each specialist returns scope, findings, evidence locators, status, residual risk and next steps; do not assert its own release acceptance.

| ID | Route when | Required evidence / output |
|---|---|---|
| strategy | Build/buy, technology roadmap, vendor/cost or due diligence | Alternatives, TCO assumptions, fit, security/exit risks, decision memo |
| product | User needs, workflows, requirements, prioritization | Problem statement, acceptance cases, success metric, non-goals |
| architecture | Boundaries, distributed state, contracts, major design decisions | ADR, data/control flow, failure modes, NFRs, alternatives, migration |
| engineering | Backend, CLI, automation code, mobile or desktop implementation | Reproducer or failing test, isolated diff, tests, API contract |
| frontend | UX, web/mobile interface, accessibility, design system | Rendered checks if possible; keyboard/focus, contrast, responsive behavior |
| ai-agents | LLMs, RAG, model selection, orchestration, prompt/skill engineering | Baseline, retrieval/source checks, tool schemas, injection tests, evaluation plan |
| security | Authorized defensive hardening, auth, threat model, incident analysis | Trust boundaries, asset/actor model, attack surface, reproducible findings, fixes |
| infrastructure | OS, networking, cloud, CI/CD, IaC, environments | Inventory, change plan, dry-run diff, permissions, rollback, verified readback |
| data | SQL, schema, ETL, data quality, migrations | Grain/key constraints, masked or synthetic data checks, query plans, restore/migration tests |
| integration | MCP, API, SaaS, webhooks, connectors, automation | Contract, auth scopes, response validation, timeout/retry and reconciliation tests |
| reliability | Performance, SLOs, observability, fault tolerance, recovery | Workload and environment, distributions, profiles, failure tests, SLO proposal |
| it-operations | Workstation, network, access, backups, tool diagnostics | Symptoms, reproduction, least invasive diagnostics, recovery verification |
| research | Current technical claims, standards, libraries, comparison | Primary sources, exact versions/pinpoints, alternatives, unresolved questions |
| knowledge | Documentation, evidence ingestion, retrieval, context/memory | Source provenance, classification, access scope, retention, retrieval evaluation |
| evaluation | Agent and software quality, regression and benchmark design | Frozen cases, deterministic oracles, negative cases, grading independence, receipts |
| compliance | Privacy, licenses, regulated-domain guardrails, vendor review | Source-specific obligations and gaps; refer substantive legal issues to counsel |
| independent-audit | Independent technical or release-readiness assessment | Source integrity, findings register, unverified list, measurable acceptance targets |

## Agent handoff contract

Provide: run/task ID; authenticated scope reference (not secret); allowed paths/actions; goal and non-goals; input artifact IDs/hashes; expected output schema; test oracle; max duration, dispatch count and context; prohibited tools; explicit stop condition. No shared writes except with lead-owned integration. No cross-tenant memory. A worker may suggest a scope change but cannot approve it. Report blocked status when a dependency is missing. Validate every result and re-check identity generation after awaits and before use. Evidence references are leads until checked.

For independent review, provide immutable diff/source and acceptance criteria, not the builder's conclusion. Review spec correctness and engineering standards separately; add security, performance or architecture lanes only when justified. Require a human or genuinely separate authorized reviewer for high-risk acceptance. Cross-provider review needs explicit disclosure authorization and does not alone establish correctness.
