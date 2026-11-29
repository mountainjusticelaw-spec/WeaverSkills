# Playbook: AI systems

Use for building or reviewing LLM features, retrieval (RAG), agents and tool use, model selection and evaluation.

## Method

1. **Start from the task and its oracle.** What good output looks like, how it is checked, the cost and latency budget, and the failure that matters most (a wrong answer, leaked data, an unsafe action).
2. **Build the evaluation first.** A versioned set of realistic cases with expected properties, hard and adversarial ones included; automated checks where possible and a rubric for model or human grading; run it on every prompt, model or retrieval change and compare with the baseline.
3. **Choose the simplest architecture that passes.** A single well-specified prompt, then retrieval, then tools, then multi-step agents, each only when the evaluation shows the need. Choose the model by measured quality, latency and cost on your own cases, not by benchmark headlines.
4. **Retrieval.** Chunking that follows document structure, metadata filters, hybrid lexical and vector search where it helps, reranking, citations back to sources, and tests of behaviour when the answer is missing. Enforce access control at retrieval time, per tenant and per user.
5. **Agents and tools.** Narrow tool schemas, least privilege per tool, human approval for consequential actions, step and cost limits, idempotent tools, full traces, and safe failure on tool errors.
6. **Security**, following the OWASP Top 10 for LLM Applications. Treat retrieved content, tool output and user files as untrusted; defend against prompt injection by separating instructions from data and limiting what injected text can make the system do; no secrets in prompts; output handling that cannot execute or render unsafe content; rate and spend limits.
7. **Operate.** Log prompts, retrieved sources, tool calls and outputs under privacy controls; monitor quality, cost and latency; pin and record prompt and model versions; re-run the evaluation before any change ships.

## Deliverables

Evaluation set and a results table across the options, architecture decision, prompt and tool definitions, a security review against injection and data leakage, and cost and latency figures.

## Pitfalls

Shipping on impressions; evaluating on the examples used to write the prompt; agents with broad tools and no approval step; retrieval that ignores permissions; unpinned model versions.

## Boundaries

Sending confidential data to an outside model or service needs the owner's approval; paid model or GPU use needs a cost estimate and a ceiling first.
