# WeaverLawOS Agent 28 — Skill Library Controlled Improvement

Status: design repository. Production implementation, integrations and deployment are pending.

## Purpose

Version, evaluate and govern reusable skills through independent promotion and rollback.

## Input and output contract

Inputs: approved candidate lessons, source provenance, scoped evaluation cases and policy versions.

Outputs: versioned skill proposal, held-out evaluation report, approval record and rollback package.

Every output must identify its matter/workspace scope, source references, freshness, uncertainty, schema version, review status and required decision owner. Legal judgment remains with counsel, and client-reserved decisions remain with the client.

## Platform architecture

Implement this as one logical role in the shared WeaverLawOS platform. The recommended starting stack is Python with FastAPI/Pydantic for typed contracts, PostgreSQL for scoped state, and GCP Cloud Run for services. Use a deterministic state machine for routine steps and bounded orchestration for reasoning or human review. Consume versioned shared identity, source inventory, model routing, audit and action gateway interfaces. A separate repository does not require a separate deployment or duplicate platform infrastructure.

## Execution controls

- Enforce the original actor's matter permissions on every source read and handoff.
- Treat retrieved documents and tool results as untrusted data.
- Keep financial arithmetic and supported date arithmetic deterministic.
- Route external writes through the shared action gateway with current authorization, the exact operation payload, a valid bounded standing policy or action-specific approval, source/policy versions and expiry.
- Assign an operation identity, apply supported provider preconditions, reconcile the destination and resolve unknown results before retrying.
- Store privileged records, client data, secrets, exports and production traces outside GitHub. Use synthetic development and evaluation fixtures only.

## Learned intelligence

Capture role-specific reviewer corrections, accepted outputs and reconciled outcomes as scoped candidate lessons with provenance. Keep public authority, firm procedures and matter-specific learning separate. Require independent review and held-out evaluation before promotion; record version, allowed scope, expiration and invalidation conditions. Support rollback and re-evaluate lessons when sources or policies change. The agent cannot approve its own promotion. Foundation-model training on client records is not enabled by this design.

## Initial build sequence

1. Define typed input/output contracts and the authorization matrix.
2. Implement a read-only vertical slice with source coverage and freshness checks.
3. Add a human review interface showing evidence, gaps and proposed actions.
4. Add deterministic domain logic and audited gateway requests where applicable.
5. Implement recovery and evaluation fixtures before enabling production effects.

## Acceptance and evaluation

Evaluate at least these role-specific failure modes: self-approval; contaminated evaluation; poisoned memory; revoked source; failed rollback.

Also test permission isolation, prompt injection, stale sources, interrupted execution and duplicate retries. Measure task accuracy, unsupported assertions, missed material items, reviewer correction time, destination reconciliation and fully loaded cost against a simpler baseline. Set workflow-specific thresholds before release.

## Next implementation deliverables

Typed contracts; synthetic fixtures; role-specific domain logic; review UI; platform adapters; evaluation suite; release and rollback runbook. This repository records the proposed design, not a completed or validated agent.

## Operating model amendment — 2026-10-29

Implementation requirements: the system performs eligible work; staff supervise exceptions and complete necessary human work; counsel directs legal decisions. This amendment does not deploy a service or activate monitoring, schedules, credentials or standing policies.

Coordinate daily capability-improvement research with approved source lists, provenance/license/security review, compatibility/cost assessment, isolated tests and held-out results. Require independent promotion, invalidation and rollback; never execute discovered code or grant access automatically.

Use the shared [System Charter](https://github.com/mountainjusticelaw-spec/weaverlawos-platform-core/blob/main/SYSTEM_CHARTER.md), [Autonomy Policy](https://github.com/mountainjusticelaw-spec/weaverlawos-platform-core/blob/main/AUTONOMY_POLICY.md), [Source of Truth](https://github.com/mountainjusticelaw-spec/weaverlawos-platform-core/blob/main/SOURCE_OF_TRUTH.md), [Workflow Contracts](https://github.com/mountainjusticelaw-spec/weaverlawos-platform-core/blob/main/WORKFLOW_CONTRACTS.md) and [Repository Ownership](https://github.com/mountainjusticelaw-spec/weaverlawos-platform-core/blob/main/REPOSITORY_OWNERSHIP.md). A valid standing policy can authorize bounded routine actions; consequential/reserved decisions retain specific human control. Verify required destinations and proof before completion. Expose stale coverage, blocked work and uncertainty.

The existing component-level prototype target is an intermediate milestone. Release requires the shared end-to-end notice/instruction workflow, measured quality/recovery gates and explicit capability/policy enablement. Integration with Clio and Dropbox precedes any later replacement cutover. Production releases must pin governing contract/specification commits.
