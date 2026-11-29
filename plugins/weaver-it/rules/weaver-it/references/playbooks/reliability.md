# Playbook: reliability and observability

Use for service-level objectives, monitoring and alerting, capacity, resilience, disaster recovery and backup restores.

## Method

1. **Define what users need.** A few SLIs per user journey (availability, latency at a percentile, correctness, freshness); SLOs agreed with the owner; the error budget they imply and what happens when it is spent (slower releases, fixes first).
2. **Instrument.** Track the four golden signals for every user-facing service: latency (at percentiles, successes and errors apart), traffic, errors (explicit, implicit and by policy) and saturation. Structured logs (JSON) with a correlation ID created at the edge and propagated through every service and queue (W3C Trace Context where possible), so one request can be followed end to end; metrics (RED for requests: rate, errors, duration; USE for resources: utilization, saturation, errors; the four golden signals); traces across service boundaries, with OpenTelemetry where possible. No secrets or personal data in telemetry.
3. **Alert on symptoms.** Page on SLO burn rate and user-visible failure, not every CPU spike. If an alert needs no immediate human action, it belongs in a report, not a page. For latency, set thresholds on percentiles (p95, p99; p99 to see a 1% tail), not on averages alone: an average of 200 ms can hide 1% of requests waiting 5 seconds; every alert has an owner, a runbook and an action; delete alerts nobody acts on. Correlate signals: a compute spike together with unusual outbound traffic is a possible security event, not a capacity one. Track certificate, domain and credential expiry, with alerts weeks ahead.
4. **Remove single points of failure** in proportion to the SLO: redundancy across zones, timeouts, retries with backoff and jitter on idempotent calls only, circuit breakers, bulkheads, graceful degradation and load shedding. Classify services by criticality (core transactions first, deferrable work such as analytics and batch jobs last) so shedding drops the lowest tier first, and scale in stages rather than all at once, within the provider's API rate limits.
5. **Capacity.** Measure headroom with warmed load tests on a production-like environment; model growth; set autoscaling limits and budgets; test the limits, not just the average.
6. **Disaster recovery.** RPO and RTO agreed per system; backups encrypted and immutable or offline, restored on a schedule with the time recorded; runbooks for losing a region, a database, a vendor or the keys to a system; game days and controlled fault injection in non-production first.
7. **Learn.** Blameless reviews of incidents and near misses with tracked actions; recurring issues fed into the backlog.

## Deliverables

SLO document, instrumentation and dashboard changes, alert rules with runbooks, resilience gaps ranked by risk, and a DR plan with tested restore evidence.

## Pitfalls

Averages instead of percentiles; alerting on causes instead of symptoms; retries that amplify outages; untested backups; chaos experiments in production without a stop condition and approval.

## Boundaries

Load tests, fault injection, failover tests, and alert or scaling changes on shared or production systems need approval naming scope, window and rollback.
