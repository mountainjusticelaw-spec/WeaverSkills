---
name: testing-strategy
description: Design test strategies and test plans. Trigger with "how should we test", "test strategy for", "test plan", "what tests do we need", or when the user needs help with testing approaches, coverage, or test architecture for a system or release. For writing the tests for a specific change, use test-driven-development; for one failing test, systematic-debugging.
---

<!-- Modified by WeaverSkills on 2026-11-27 and 2026-12-23; see CHANGES.md. -->

# Testing Strategy

Design effective testing strategies balancing coverage, speed, and maintenance.

Start from what is actually in scope: the components, their interfaces, and what is already tested. If the user has not described the system, ask; a plan for an invented architecture is worse than no plan.

## Testing Pyramid

```
        /  E2E  \         Few, slow, high confidence
       / Integration \     Some, medium speed
      /    Unit Tests  \   Many, fast, focused
```

The pyramid shows rough proportions, not a quota. Put tests where the defects and the cost are: code that is mostly wiring between a UI, an API and a database may get more from integration tests than from many small unit tests.

## Strategy by Component Type

- **API endpoints**: Unit tests for business logic, integration tests for HTTP layer, contract tests for consumers
- **Data pipelines**: Input validation, transformation correctness, idempotency tests
- **Frontend**: Component tests, interaction tests, visual regression, accessibility
- **Infrastructure**: Smoke tests, chaos engineering, load tests

## What to Cover

Focus on: business-critical paths, error handling, edge cases, security boundaries, data integrity.

Skip: trivial getters/setters, framework code, one-off scripts.

Set coverage targets by risk, not as one percentage for everything: a blanket number rewards tests of trivial code and says nothing about whether the money, security and data paths are covered. Where a number helps, give it per area and say why.

Say how flaky tests will be handled: record each one with an owner and fix it. Automatic retries and skipped tests turn a real intermittent failure into a green build, so the plan should not rely on them to keep the suite passing.

## Test data

Plan for synthetic or approved test data. Do not copy production records, client files or personal data into fixtures, snapshots, seed scripts or test logs: test artifacts are committed, shared with CI services and kept long after the test runs. If a test needs realistic data, plan a generator or a scrubbed sample and name who approves it.

## Production boundary

This skill plans; it runs nothing. Load, soak, chaos and other disruptive tests belong in a non-production environment first. If the plan calls for running them against production, or against production data, mark those items as needing the owner's explicit approval before anyone runs them.

## Output

Produce a test plan with: what to test, test type for each area, risk-based coverage targets, example test cases, where the test data comes from, how flaky tests are handled, and any items that need approval. Identify gaps in existing coverage.
