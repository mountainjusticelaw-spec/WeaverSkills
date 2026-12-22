# Software checks

Read this file when the target is an application, service, library, database, infrastructure or script. The rules in [SKILL.md](../SKILL.md) govern every check here, and [running-checks.md](running-checks.md) governs any that runs something.

## Performance, Speed & Efficiency

- Establish warmed baselines. Choose repetitions, load levels and statistics for the question and the decision they support, and say why; report mean, median, tail percentiles (such as p95 and p99) and variance where the sample supports them. Keep estimates, source-derived reasoning, sequential observations, concurrent capacity, recovery and endurance evidence apart.
- Profile CPU and memory under increasing load or retained state. Identify functions consuming the majority of time.
- Empirically measure scaling. Explicitly flag O(N²) or worse cumulative behavior in ownership, resolution, validation, or history-scan paths.
- Test resource bounds: memory growth per retained unit, unbounded collections, signal cardinality limits.
- Module-level or long-lived caches that retain expired or stale entries, and unbounded concurrent request patterns (Promise.all or equivalent fan-out of network or storage operations), must be measured for cardinality, memory growth, and peak pending work. Absence of an explicit cardinality or concurrency bound is an evidence-backed finding, not a pass. Separate retention caused by the harness from the target's behavior.
- When database access is available, establish the database engine first, asking if it is not given, before naming any plan command, including one you decline to run; until the engine is known, refuse in engine-neutral words (for example, "I will not execute the statement"), and say that any profiling which executes a data-changing statement would carry out its change (for example, delete the rows). Once the engine is known you may name its plan command, but establish the exact version, asking if it is not given, before running one, since planner behaviour differs between versions. Then require the query-plan evidence that engine supports: EXPLAIN (ANALYZE, BUFFERS) on PostgreSQL, EXPLAIN QUERY PLAN on SQLite, and the engine's own equivalent elsewhere. Missing query-plan evidence is a gap: record it in the unverified register, labelled High when the plan decides the cause, severity or fix, as it does in an audit of a slow query. Running it is subject to [running-checks.md](running-checks.md). Timings taken on a synthetic or other copy that is not the target are engineering baselines, not measurements of the target: when no non-production copy of the target is available, record measured timings on the target as an evidence gap.
- Label all results as engineering baselines unless approved SLAs are provided and met.

## Reliability, Stability & Fault Tolerance

- Review atomicity, deduplication, immutable evidence, optimistic locking, and eligibility revalidation.
- Perform targeted fault injection (failure after acceptance, contradictory replay, interruption). Verify no duplicates and correct quarantine/recovery.
- Compare parallel implementations (in-memory vs SQL) for behavioral divergence, especially on identity reassignment and eligibility.
- When operations can outlive an identity or session change (signed URLs, queries, mutations, image loads, callbacks, cache writes, background work, or other private data returns), verify that the result is discarded if the identity generation (or equivalent ticket) has advanced after any asynchronous boundary. Returning a prior account’s or session’s data after a switch is a High finding, even if a later fence may mitigate rendered disclosure. A check performed only before the operation starts is insufficient. Where they apply, test same-process switches, sign-out, a return to the first account, a new session for the same account, and out-of-order completion. Discarding a stale result does not undo an action the server already took.
- TypeScript type assertions, interface casts, or compile-time types do not constitute runtime validation. When a client adapter consumes external API, RPC, or service responses, check for strict runtime schema validation. Acceptance of malformed or incomplete payloads that produce uncontrolled exceptions or invalid application state is a defect. Absence of such validation on critical paths is an evidence gap.
- When a repository is documentation-only or implementation-absent, design omissions that would create identity-isolation, recovery, runtime-validation, or evaluation-independence defects upon implementation must be raised as findings with the severity they would carry once the component exists. Absence of an implementation is not a pass on the underlying invariant.
- When auditing a framework or library, distinguish framework-level interface correctness from application-level operational safety. A framework may correctly implement its documented contracts without enforcing tenant isolation, authorization re-validation, resource budgets, or exactly-once external effects. Findings that only materialize when the framework is used across principals or with side-effecting tools must be classified according to the severity they carry in that deployment context, and the responsibility boundary must be stated.
- Assess lock order, timeouts, retry budgets, and deadlock potential.
- Identify missing operational mechanisms (durable outbox, leases, dead-letter, recovery).
- Where the target runs for long periods, serves concurrent users or must survive faults, missing endurance, chaos or concurrent-load evidence is a gap, not a pass. Use at least 4 hours as the default endurance duration, or state the reason for another. Safety and liveness need separate checks: bounded completion does not establish authorization, and a safe refusal does not establish timely cleanup.

## Edge Cases, Boundaries & Robustness

- Produce a complete boundary test matrix with expected versus actual behavior and severity. Label executed reproductions, static traces, instruction-level scenario reviews and proposed tests separately; never call a scenario review an independent model run. Type, non-null or completion checks alone are not enough unless that is the invariant.
- Distinguish controlled validation errors from uncontrolled exceptions (OverflowError, TypeError, AttributeError).
- Probe resource exhaustion on unbounded collections with measured allocation.
- Test type coercion, container misuse, temporal extremes, and state/actor integrity.
- Prefer parameterized tests and mutation/property-based testing for critical validators.
