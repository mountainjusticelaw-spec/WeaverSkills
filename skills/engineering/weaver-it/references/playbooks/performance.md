# Playbook: performance

Use for slow requests, pages, jobs or queries, high resource use, and capacity questions.

## Method

1. **Define the target.** Which operation, which percentile (p50, p95, p99), what budget, on what data size and environment. Get baseline numbers before touching code.
2. **Measure, do not guess.** Reproduce with representative data; profile CPU, memory, I/O and locks; trace the request across services; for databases, read the plan with plain `EXPLAIN` first, and check indexes, row estimates and lock waits. `EXPLAIN ANALYZE` executes the statement: use it on a read-only query, or on a write only in a non-production copy or inside a transaction that is rolled back (a rollback still takes locks, advances sequences and cannot undo external side effects), never against production data without approval; for the web, Core Web Vitals and the network waterfall.
3. **Find the one bottleneck.** Most gains come from one place: N+1 queries, a missing or unused index, an unbounded loop or payload, synchronous calls in series, cache misses, contention, a cold start. Confirm it with evidence before changing anything.
4. **Change one thing.** Prefer removing work to speeding it up: fewer round trips, batching, pagination, the right index, caching with a clear invalidation rule, asynchronous handling of slow side effects. Keep correctness tests green.
5. **Re-measure the same way.** Warmed runs, several iterations, distributions rather than single numbers; report before and after with the environment stated. Watch for regressions elsewhere, such as write amplification from new indexes or memory growth from caches.
6. **Guard it.** A benchmark or performance test with a budget in CI where practical, and a dashboard or alert on the production percentile.

## Deliverables

Baseline and target, the evidence that located the bottleneck, the change and its tests, before-and-after numbers with the method, and the guard.

## Pitfalls

Optimizing without a profile; micro-benchmarks that do not match production; caches that serve stale data or another tenant's data; claiming production gains from a laptop run.

## Boundaries

Load tests against shared or production systems, production index builds and configuration changes need approval naming target and window.
