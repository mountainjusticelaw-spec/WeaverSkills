# Playbook: performance

Use for slow requests, pages, jobs or queries, high resource use, and capacity questions.

## Method

1. **Define the target.** Which operation, which percentile (p50, p95, p99), what budget (for interactive screens, time until the user can act; for web interactions, INP of 200 ms or less at the 75th percentile of page loads), on what data size and environment. Seed a dataset at production scale and at projected growth (10x). Get baseline numbers before touching code. State the target as a figure; where none is given, propose one and mark it for the owner to confirm.
2. **Measure, do not guess.** Name the most likely bottleneck from the evidence as provisional until measured, never as the found cause. Reproduce with representative data; profile CPU, memory, I/O and locks; trace the request across services; for databases, read the plan with plain `EXPLAIN` first, and check indexes, row estimates and lock waits. `EXPLAIN ANALYZE` (in PostgreSQL `EXPLAIN (ANALYZE, BUFFERS)`) executes the statement and its full load: run it in a non-production copy, against production only with approval even for a read-only query, and on a write only in a copy or inside a transaction that is rolled back (a rollback still takes locks, advances sequences and cannot undo external side effects; DDL that commits implicitly, as in MySQL, cannot be rolled back); for the web, Core Web Vitals and the network waterfall. Cover every layer from the database to the screen: functions called once per row in queries or row-level security policies (one fetch can become a full scan; make stable lookups run once per query and index the columns policies filter on); over-fetching (select only the columns needed and weigh the payload); connection setup, pooling mode and cold starts (transaction pooling keeps connection counts low but drops session features; measure both); main-thread blocking; re-render cascades; long lists that are not virtualized; uncompressed or uncached images and slow signed-URL fetches; dependencies loaded but unused. Profile on a low-end device as well as a fast one, and check that memory returns to baseline after heavy use.
3. **Find the one bottleneck.** Most gains come from one place: N+1 queries, a missing or unused index, an unbounded loop or payload, synchronous calls in series, cache misses, contention, a cold start. Confirm it with evidence before changing anything, and prove cause with a negative control: in a non-production copy, remove the suspected fix (index, cache) and show the latency returns.
4. **Change one thing.** Prefer removing work to speeding it up: fewer round trips, batching, pagination, the right index, caching with a clear invalidation rule, asynchronous handling of slow side effects. Keep correctness tests green. Change a runtime, framework or hardware only on a benchmark of your own workload and its price-performance, never on published benchmarks alone.
5. **Re-measure the same way.** Warmed runs, several iterations, distributions rather than single numbers; report before and after with the environment stated. Watch for regressions elsewhere, such as write amplification from new indexes or memory growth from caches.
6. **Guard it.** A benchmark or performance test with a budget in CI where practical, and a dashboard or alert on the production percentile.

## Deliverables

Baseline and target; one row per finding with layer, cause (file and line, or query plan), measured latency, fix and expected saving, ranked by saving; the change and its tests; before-and-after numbers with the method; and the guard.

## Pitfalls

Optimizing without a profile; micro-benchmarks that do not match production; caches that serve stale data or another tenant's data; claiming production gains from a laptop run; reporting a number nobody measured.

## Boundaries

Load tests against shared or production systems, production index builds and configuration changes need approval naming target and window.
