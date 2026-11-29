# Playbook: reliability and observability

Use for service-level objectives, monitoring and alerting, capacity, resilience, disaster recovery and backup restores.

## Method

1. **Define what users need.** A few SLIs per user journey (availability, latency at a percentile, correctness, freshness); SLOs agreed with the owner; the error budget they imply and what happens when it is spent (slower releases, fixes first).
2. **Instrument.** Structured logs with correlation IDs; metrics (RED for requests: rate, errors, duration; USE for resources: utilization, saturation, errors; the four golden signals); traces across service boundaries, with OpenTelemetry where possible. No secrets or personal data in telemetry.
3. **Alert on symptoms.** Page on SLO burn rate and user-visible failure, not every CPU spike; every alert has an owner, a runbook and an action; delete alerts nobody acts on.
4. **Remove single points of failure** in proportion to the SLO: redundancy across zones, timeouts, retries with backoff and jitter on idempotent calls only, circuit breakers, bulkheads, graceful degradation and load shedding.
5. **Capacity.** Measure headroom with warmed load tests on a production-like environment; model growth; set autoscaling limits and budgets; test the limits, not just the average.
6. **Disaster recovery.** RPO and RTO agreed per system; backups encrypted and immutable or offline, restored on a schedule with the time recorded; runbooks for losing a region, a database, a vendor or the keys to a system; game days and controlled fault injection in non-production first.
7. **Learn.** Blameless reviews of incidents and near misses with tracked actions; recurring issues fed into the backlog.

## Deliverables

SLO document, instrumentation and dashboard changes, alert rules with runbooks, resilience gaps ranked by risk, and a DR plan with tested restore evidence.

## Pitfalls

Averages instead of percentiles; alerting on causes instead of symptoms; retries that amplify outages; untested backups; chaos experiments in production without a stop condition and approval.

## Boundaries

Load tests, fault injection, failover tests, and alert or scaling changes on shared or production systems need approval naming scope, window and rollback.
