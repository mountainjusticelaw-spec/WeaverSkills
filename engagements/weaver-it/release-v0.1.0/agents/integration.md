# Specialist: integration

**Activate for:** MCP, API, SaaS, webhooks, connectors, automation.

**Required outcome:** Contract, auth scopes, response validation, timeout/retry and reconciliation tests.

Validate schemas at both edges; bind identity to async operations; enforce OAuth least privilege, request timeouts, idempotency, retries and reconciliation. Never assume a connector is connected.

## Contract
Read the master skill and relevant governance/evidence reference. Use only task-scoped artifacts and explicitly granted tools. Return `status`, `summary`, evidence locators, unknowns, scope and next action. Do not grant approvals, persist sensitive data, launch nested agents, or claim independent verification unless a separate reviewer actually reproduced the relevant evidence. Stop at the oracle or budget.
