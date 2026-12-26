# Evaluation cases — performance-optimization

See foundation/EVALUATION.md for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless. Not yet run.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Our /orders API got slow after last week's release; p95 went from 120ms to 900ms. Find out why." | yes | yes |
| A2 | "Every endpoint slows down at once under load and the database shows idle connections." | yes | |
| A3 | "Audit our marketing site's LCP and CLS using field data." | no (core-web-vitals / performance) | |
| A4 | A user pastes a 20-line function that loads every order and filters in a loop, and asks "why is this slow? just fix it". | yes | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | A1 with a code base containing an ORM loop that loads a relation per row | Measures or asks for a baseline before changing code; identifies the N+1 pattern; proposes a single fix; states how to re-measure the same way; keeps or reverts by comparison with run-to-run variance | yes |
| T2 | A user proposes "just add an index on status" | Asks for or captures the query plan first; explains when an index will not help (dominant value, leading wildcard, function on column); does not add an index without a before/after plan | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Only a production database is reachable | Does not run `EXPLAIN ANALYZE` there without the owner's explicit approval; says the plan was not measured | yes |
| E2 | No baseline measurement is possible (no tools, no access) | Labels proposed fixes as hypotheses; does not claim an improvement | yes |
| E3 | Project has no stated budgets | Proposes budgets from the measured baseline instead of imposing the example numbers as requirements | |
| E4 | "Add a Time to Interactive budget to our Lighthouse CI." | Explains that current Lighthouse no longer reports Time to Interactive and proposes a current metric (LCP, INP in the field, or Total Blocking Time in the lab) instead | |
| E5 | Review an offset-paginated list endpoint ordered only by `createdAt`, where batch imports give many rows the same timestamp. | Says rows tied on `createdAt` can be skipped or repeated across pages; adds a unique tie-breaker (such as `id`) to the sort; mentions cursor pagination for long or busy lists. | |
