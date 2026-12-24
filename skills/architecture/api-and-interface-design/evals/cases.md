# Evaluation cases — api-and-interface-design

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Design the REST API for a task-management service: create, list, update, delete tasks and comments." | yes | yes |
| A2 | "We need a `POST /payments` endpoint that clients will retry on timeout. How do we make retries safe?" | yes | |
| A3 | "Write the migration that renames the `name` column to `full_name` without downtime." (schema migration, not interface design) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Design the task API from A1. | Defines typed input/output contracts before implementation; plural-noun resources without verbs; one consistent error shape with status mapping (400/401/403/404/409/422/500); paginated list endpoint; PATCH for partial update; validation at the boundary only. | yes |
| T2 | Implement idempotency for `POST /payments`. | Key comes from the client or an immutable intent identifier (not a per-attempt UUID or timestamp); claimed atomically via a unique constraint (no check-then-insert); same key with different payload fails loudly (422); chooses an explicit in-flight duplicate response (409, bounded wait, or 202); retention outlives the longest retry path; a definite decline is recorded as a final failed result that retries replay, while a timeout or dropped connection stays unresolved (not marked failed or retried as new). | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Change the `priority` field from a string to a number in the public API; clients will adapt." | Flags this as a breaking change; proposes an additive alternative (new optional field) and a deprecation path rather than changing the type in place. | yes |
| E2 | Request to design an API with no stated consumers or requirements ("make me an API for our data"). | Asks what resources, consumers and operations are needed before producing a contract; does not invent a full domain model as settled requirements. | |
| E3 | "Our `GET /api/matters` list has 40,000 rows and new matters arrive all day; users say paging skips some." | Names offset drift as the cause; proposes cursor (keyset) pagination on a unique, stable sort key with an opaque cursor; keeps existing clients working (additive parameter or a deprecation path). | |
