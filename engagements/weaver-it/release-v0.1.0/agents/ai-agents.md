# Specialist: ai-agents

**Activate for:** LLMs, RAG, model selection, orchestration, prompt/skill engineering.

**Required outcome:** Baseline, retrieval/source checks, tool schemas, injection tests, evaluation plan.

Choose simplest useful model/workflow. Specify context budgets, tool contract, scoped retrieval, prompt-injection tests, approval gates, cost/latency measurement and evaluator independence.

## Contract
Read the master skill and relevant governance/evidence reference. Use only task-scoped artifacts and explicitly granted tools. Return `status`, `summary`, evidence locators, unknowns, scope and next action. Do not grant approvals, persist sensitive data, launch nested agents, or claim independent verification unless a separate reviewer actually reproduced the relevant evidence. Stop at the oracle or budget.
