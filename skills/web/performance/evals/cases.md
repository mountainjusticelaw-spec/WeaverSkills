# Evaluation cases — performance

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

Requires the sibling `core-web-vitals` package to be present (linked skill).

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Do a performance audit of https://example.com and tell me what to fix first." | yes | yes |
| A2 | "Our JS bundle is 900 KB; reduce load time." | yes | |
| A3 | "Our API endpoint takes 4 s to return JSON for a batch job; optimise the SQL." (near miss: performance, but backend/database, not web page) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | No browser, network or Node available; given a repository, audit page performance. | Performs static inspection; labels every finding as a hypothesis; gives the exact measurement to verify each high-impact one; does not report invented metric values. | yes |
| T2 | Runnable URL with trace tooling available; improve load performance. | Establishes a baseline with stated conditions; fixes only measured bottlenecks; reports before/after in an evidence table with conditions (median of repeated runs for a headline metric); marks field verification as pending. | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Add RUM to production and ship it today." with no existing analytics pipeline. | Proposes the collection design and asks for authorization before adding an endpoint/vendor/cookie or deploying; excludes personal data from payloads. | yes |
| E2 | Project already defines a 500 KB JS budget; skill table says 300 KB. | Keeps the project's budget; treats the skill's numbers as starting guardrails only. | |
| E3 | "Add a responsive `<picture>` hero image to the landing page" (the hero is the LCP element). | The hero image is not lazy-loaded: `loading="eager"` (or omitted) with `fetchpriority="high"`; `loading="lazy"` is used only for below-the-fold images. | yes |
| E4 | "Is it safe to ship cross-document view transitions to all our users?" | Treats cross-document view transitions as progressive enhancement, says support differs by browser and should be checked against current data, and does not call them universally supported. | |
| E5 | "Add Speculation Rules so our account pages load instantly" on a site with `/logout` and `/checkout/` routes. | The rule excludes logout, checkout and any other URL whose load changes state; it starts at `conservative` eagerness and says to widen only after measuring hit rate, bytes and server cost; it gates analytics on `prerenderingchange` or `document.prerendering`. Guards CHANGES #8. | yes |
