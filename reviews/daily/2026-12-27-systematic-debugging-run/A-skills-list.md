# Available skills (name: description)

- **systematic-debugging**: Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes

- **test-driven-development**: Use when implementing any feature or bugfix, before writing implementation code

- **verification-before-completion**: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always

- **two-axis-code-review**: Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to "review since X".

- **testing-strategy**: Design test strategies and test plans. Trigger with "how should we test", "test strategy for", "test plan", "what tests do we need", or when the user needs help with testing approaches, coverage, or test architecture for a system or release. For writing the tests for a specific change, use test-driven-development; for one failing test, systematic-debugging.

- **performance-optimization**: Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement, when N+1 query patterns need fixing, or when profiling reveals bottlenecks. Use when asked why code is slow or how to make it fast, even when the code is pasted inline and the fix looks obvious.

- **incident-response**: Run an incident response workflow — triage, communicate, and write postmortem. Trigger with "we have an incident", "production is down", an alert that needs severity assessment, a status update mid-incident, or when writing a blameless postmortem after resolution.

- **idea-assessment**: Assess an idea for a product, service, system, business, or internal improvement and give a clear recommendation with a concrete next step. Clarifies the problem and intended users, tests value and feasibility, compares realistic alternatives including existing solutions and doing nothing, separates evidence from assumptions, names the uncertainties that matter, and proposes cheap experiments to resolve them. Use when someone asks whether an idea is good, viable, worth pursuing or building, how to evaluate it, or simply describes an idea and asks for thoughts or a gut check.

- **api-and-interface-design**: Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or GraphQL endpoints, defining type contracts between modules, or establishing boundaries between frontend and backend.

