# Target architecture and engineering roadmap

## Architecture

```
User / authenticated operator
    |
    v
Manager: intake -> intent & risk -> task contract -> route -> synthesis
    |                              |
    |                       trusted policy gateway
    |                         |     |      |
    |                     identity scope approval budget
    v                              |
Bounded workers (0-3) ---- scoped read / approved tool calls
    |                              |
    v                              v
Result validator + identity fence   Effect ledger / reconciliation
    |                              |
    v                              v
Independent review / acceptance oracle / receipts
    |
    v
User deliverable + unresolved findings (not an implicit release)
```

Only the portable manager instructions, individual role profiles, and offline routing/result/policy decision and wave demonstration are supplied now. The gateway, authentication, durable effect store, actual model adapter, subagent service, secret manager, telemetry, and independent review service are **target architecture**. Prompt constraints are guidance, not enforcement. No live adapter or tool execution path is included.

## Responsibility boundaries

| Layer | Responsibilities | Implementation state |
|---|---|---|
| Manager | Understand goal, route, manage scope and uncertainty, synthesize evidence | Portable instructions supplied; host behavior unverified |
| Worker profiles | Specialized tasks with bounded role instructions | 17 briefs supplied; not running processes |
| Offline policy | Exact-match capability checks, ticket comparison, approval-plan result, route constraints | Builder-tested reference only |
| Offline wave | At most 3 injected async workers; validate result; fence stale identities; safe statuses | Builder-tested synthetic adapter only |
| Trusted identity/policy gateway | Authenticate, authorize per action, bind payload/tenant/time, enforce budgets and scopes | Not implemented |
| Isolated execution | OS sandbox, egress/FS boundaries, cancellation, credentials | Not implemented |
| Durable execution | Run state, immutable event records, outbox/leases, replay reconciliation, backup | Not implemented |
| Evaluation/review | Independent adjudication, frozen regression suite, release gate | Test plan and builder tests only; no independent reviewer |
| Observability | Redacted trace, metrics, event retention, SLO and alerts | Not implemented |

## Production workflow contract

State transitions: `received → scoped → planned → approved (if needed) → running → validating → complete/partial/blocked/failed`; external mutations have separate `proposed → approved → dispatched → readback-confirmed` or `ambiguous/quarantined` outcomes. Model messages cannot move trusted approval/effect states. On restart, reconcile dispatched-but-unconfirmed operations first. Authenticated actor and monotonic session generation bound every task and result. Check before each external call, after each async boundary and before returning, caching or rendering. On identity change discard old results and revoke pending actions. A single owner integrates edits; workers have disjoint scopes.

For every external effect store an immutable operation key, scope, canonical payload hash, authority, expiry, attempt, provider receipt, readback, outcome and safe audit reference. Never use model text or provider acknowledgement alone to mark completion. Use transactional dedup, leases/fencing and verified reconciliation. Use exact target and explicit environment. Data crossing a provider boundary requires permitted disclosure; configure retention/tracing accordingly. Secrets from credential store only; no credentials or private source in prompts by default.

## Integration strategy

Discover actual available connectors and authorize only needed scopes. Typical technical integrations to evaluate: GitHub source/PR/CI; cloud and database services (e.g. Supabase, Vercel); document and communication systems (Drive, Dropbox, Gmail, Calendar, Clio) for explicitly authorized technical administration; browser/devtools and local terminal. Never assume installed means connected, and never use a technical workflow to initiate unsupervised legal, financial, or client-facing action. Keep legal workflow credentials, client data and matter scopes separate. External communications, production changes and destructive operations require exact permission and verified readback.

## Staged delivery plan

1. **Corpus admission:** resolve 6 unavailable prior upload versions, finish semantic review of each admitted entrypoint and dependency, verify source provenance, licensing and script safety. Resolve name collisions and host requirements. No mass install.
2. **Host pilot:** choose primary host; validate skill install/discovery, native subagents, tool registry, sandbox and exact permissions. Evaluate 100+ representative synthetic tasks and adversarial instruction collisions. Use current skill as a portable starting point.
3. **Model adapter:** implement one manager-style model SDK adapter behind deterministic gateway. Pin SDK versions and dependency hashes. Keep workers read-only by default; enforce per-call schemas, scope, budget, timeout and cancellation. Test against fake and approved synthetic live tools.
4. **Durability:** add tenant-scoped persistent run/event store, leases/fencing, idempotency, transactional outbox, crash/replay reconciliation and approved retention. Compare parallel implementations; independently test DB authorization and actual EXPLAIN plans.
5. **Security/evaluation:** independent code review, adversarial prompt and tool-response cases, identity switching, authorization/replay, property and fuzz tests, end-to-end test fixtures, OS isolation. Exercise ≥4h endurance, concurrency, chaos and rollback. Measure actual token/cost and latency distributions.
6. **Release:** protected branch, required checks and reviewer separation, signed/provenance artifacts, dependency/SBOM checks, owner-approved SLO and data handling, zero unresolved Critical/High findings. Pilot in low-risk scope, then expand capabilities one at a time after independent evidence.

See `research/source-register.md` for reasons to select a bounded manager and defer competing frameworks. See `audit/REPORT.md` for measurable gates and explicit unverified evidence.
