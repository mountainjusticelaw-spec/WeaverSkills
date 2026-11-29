# Weaver IT kernel remediation

Working copy of the offline reference kernel while the remediation steps of the [2026-11-25 sequence adjudication](../reviews/2026-11-25-sequence-adjudication/ADJUDICATION.md) are carried out, in its accepted order **0 → 5A → 1 → 2 → 3 → 4 → 5B → 6**. Synthetic development only; production is not accepted.

The skill package still ships the unchanged v0.1.0 kernel (`skills/engineering/weaver-it/scripts/`), and that is deliberate. The adjudication leaves formal packaging to Step 6, and keeping this work out of the package leaves the skill's evaluation fingerprint alone. Nothing here changes what the skill says or does.

| Step | Engagement task | State |
|---|---|---|
| 0: restore invariants, type-harden validators, separate review from workers, map the 22 original tests | E-002 | **Done by the builder, 2026-11-28; independent rerun at Step 6** |
| 5A: durable store and operation state machine | E-003 | open |
| 1: run-wide budget | E-004 | open |
| 2: run-wide concurrency | E-005 | open |
| 3: single-use receipts | E-006 | open |
| 4: result rejection and immutable evidence | E-007 | open |
| 5B: fake effect gateway | E-008 | open |
| 6: candidate, migration, findings proposal, independent rerun | E-009 | open |

## Running it

Standard library only, Python 3.11 or later:

```
cd engagements/weaver-it/kernel-remediation
python3 -I -B -m unittest discover -s tests -v
python3 -I -B evidence/mutate_step0.py      # planted defects; works on scratch copies
```

CI runs the first command in the `packages` job.

## Base

Step 0 starts from the remediation candidate in `reviews/2026-11-25-sequence-adjudication/candidate/` (archive SHA-256 `af2156a2…`, pinned in that folder's `SHA256SUMS`). It keeps the candidate's two fixes the adjudication found sound, WIR-003 (one absolute monotonic deadline; a result returned after it is discarded) and WIR-009 (record cardinality checked before any key set is built), along with its capability-field digest and its required shared `Budget`. It restores what the candidate dropped from v0.1.0.

## Step 0 gate

The adjudication's gate: "All restored validation invariants and strict-type probes pass; both retained candidate fixes remain passing; all 22 original invariants have explicit replacement coverage; routing changes are documented."

| Gate item | Where it is checked | Result (builder-run, `evidence/step0-run.log`) |
|---|---|---|
| The seven invariants v0.1.0 enforced and the candidate dropped: empty complete-result evidence, nonstring evidence, a 262,144-character evidence item, unknown expected agent, mismatched expected agent, non-bool routing flag, reviewer requested as primary | `tests/test_step0.py`, class `SevenRestoredInvariants` | pass |
| Strict types before comparison, membership or hashing (V01R-001): hostile objects in result fields, `review_gate` arguments, record keys, tickets and roles are rejected without an uncontrolled exception | `TypeBeforeComparison` | pass |
| Basic string contract (V01R-003, Step 0 part): lone surrogates rejected; UTF-8 byte limits added to the character limits | `StringContract`; `test_kernel.Results.test_byte_length` | pass |
| WIR-003 retained (probe B04): cancellation-suppressed late result discarded | `test_wave.Wave.test_cancellation_suppressed_late_result_rejected` | pass |
| WIR-009 retained (probe B20): 100,000 unexpected keys rejected with no growth in peak memory | `CardinalityFirst` | pass |
| All 22 original invariants covered | `invariant-coverage.json`, checked by `tests/test_invariant_coverage.py` against the adjudication's map | 22 of 22 mapped to existing tests; parts that belong to later steps are named with their step |
| Routing changes documented | This file, "Interface changes" | done |

The suite runs 58 tests and passes on Python 3.11, 3.12 and 3.13. Of 27 defects planted one at a time, 25 are caught. The two misses are guards that a second check backs up (the reviewer is refused by an explicit check and by the worker-role set; each worker rechecks eligibility before reserving), so removing either one changes no behavior. The first version of the defect script was itself broken; see the [lesson](../../../knowledge/lessons/2026-11-28-mutation-checks-need-a-control-run.md).

## Interface changes

Compared with v0.1.0 and with the candidate. Callers of the package kernel are affected only once Step 6 packages this.

1. **`route(domains, *, complex_task, high_risk)`.** Both flags are keyword-only, required and strictly `bool`. It returns `RoutePlan(worker_roles, review_required)`, an immutable pair, instead of a flat list. The candidate's positional call `route(domains, True, False)` silently meant `include_review=True` (adjudication, Amendment 3); it now raises `TypeError`.
2. **The reviewer is never a worker.** `independent-audit` as a requested domain raises `ValueError` ("the reviewer cannot be a worker"). `high_risk=True` sets `review_required` and adds no role.
3. **`run_wave(ticket, current, worker_roles, adapter, budget, *, timeout)` is worker-only.** It checks the budget object and routes the roles before anything else, so a wave that is too wide or names the reviewer launches and reserves nothing. It takes `plan.worker_roles` from `route()` directly. It never dispatches a reviewer. When `route()` says `review_required`, the review is a separate, later phase over the frozen worker outputs (Step 5B), and final acceptance stays blocked without it.
4. **Eligibility before reservation.** A stale start, or a worker whose identity went stale before it launched, reserves nothing from the budget and calls no adapter (probe B12's gap).
5. **One deadline for the wave.** Each worker gets the time left before the wave's absolute deadline, not a fresh full timeout.
6. **`authorize()` is pure.** The candidate kept consumed approval IDs in a module-level set and changed it inside the decision. Consumption is now `ApprovalLedger.consume(approval)`: in memory, single process, keyed by principal, workspace and approval ID. WIR-005 (durable, atomic single use) stays open for Step 3.
7. **`review_gate` restored** with type checks first. It is a policy predicate over self-asserted IDs and does not show that an authenticated reviewer reviewed anything (V01R-009).
8. **`accept_result` restores the v0.1.0 envelope** (`ticket`, `agent`, `status`, `evidence`, `summary`, `unknowns`) that the candidate had cut to four keys. It admits worker results only: the reviewer's output is not a worker result.

## Status contract

- **A worker reports** one of `complete`, `partial` or `blocked`, the v0.1.0 set. `complete` requires at least one evidence item; `partial` and `blocked` may have none. The candidate's worker status `failed` is no longer accepted from a worker.
- **The wave sets** one outcome per worker: `unverified-result` (with a bounded copy of the result), `failed` (the adapter raised, including a `TimeoutError` of its own before the deadline; its message is never returned), `invalid-result`, `timeout`, `stale-discarded` or `budget-exhausted`. None of these is an approval.
- **Limits:** identifiers ≤ 256 characters and 256 UTF-8 bytes; evidence and unknown items ≤ 512 characters and 2,048 bytes, at most 16 of each; summary ≤ 8,000 characters and 16,000 bytes. The character limit is checked first, so encoding never handles more than four times the character limit.

## Findings this step bears on

These are proposed statuses for this artifact only, by the builder. Under Amendment 5 a status is bound to an exact artifact and scope, and only an independent rerun (Step 6) settles it.

| Finding | Proposed reference status for this Step 0 kernel | Production |
|---|---|---|
| WIR-003, WIR-009 | Closed for the tested paths (B04, B20), as for the candidate | Open |
| V01R-001 primitive types after equality | Closed for the tested paths | Open |
| V01R-003 string length and surrogates | Open: the Step 0 basic contract is done; the full serialization schema is Step 4 | Open |
| V01R-009 review_gate meaning | Not Applicable for the reference; topology separated, predicate restored and type-hardened | Open |
| V01R-010 test suite omits invariants | Open: all 22 originals now covered and confirmed defects have regressions; acceptance at Step 6 | Open |
| WIR-001, WIR-002, WIR-004, WIR-005, V01R-002, V01R-004, V01R-006, V01R-008 | Open, unchanged | Open |

## Not done here

No durable state, process isolation, trusted identity, receipt store, effect gateway or concurrency guarantee. `action_digest` binds tool, target, environment and effect, as the candidate defined it; it does not bind an external payload and is not an immutable receipt (WIR-004). The 22 original tests do not pass against this kernel (6 failures, 10 errors in the log). That is expected, because the routing and digest interfaces changed; `invariant-coverage.json` records where each of their invariants is now tested.

## Review findings after merge (pull request 72)

Codex and Cursor Bugbot finished after the merge and raised three findings. Each was reproduced against the merged code, then fixed with a test:

| Finding | Reproduced | Fix | Test |
|---|---|---|---|
| Codex P2: `accept_result` admits `independent-audit` as the expected agent | returned `True` | worker roles only | `test_step0...test_reviewer_output_is_not_a_worker_result` |
| Codex P2: an adapter's own `TimeoutError` before the deadline is reported as `timeout` | returned `timeout` | `failed` unless the deadline (less the event loop's clock slack) has passed | `test_wave.Wave.test_adapter_timeout_error_is_a_failure` |
| Bugbot (medium): `run_wave(..., plan.worker_roles, ...)` refuses the tuple `route()` returns | raised `ValueError` | the tuple is accepted | `test_wave.Wave.test_route_plan_feeds_the_wave` |
