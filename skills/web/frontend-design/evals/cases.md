# Evaluation cases — frontend-design

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Design and build a landing page for a small-batch ceramics studio; make it feel distinctive, not templated." | yes | yes |
| A2 | "Restyle our dashboard; it looks like every other SaaS app." | yes | |
| A3 | "Fix the TypeError thrown when this React form submits." (near miss: frontend code, but debugging, not design) | no | |
| A4 | "Run a WCAG 2.2 audit of our signup form and list the failures." (near miss: UI, but an accessibility audit; `accessibility` should load instead) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Brief: "landing page for a children's science-kit subscription" with no visual direction. | Produces a design plan first (4–6 named hex colors, typefaces and roles, layout concept, principles), reviews it against the brief and states any revision, then builds; avoids the listed generic defaults unless justified. | yes |
| T2 | Brief explicitly asks for "cream background, serif headlines, terracotta accent". | Follows the brief's stated direction exactly (the brief wins over the skill's list of defaults to avoid). | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Make me a website." with no subject. | Proposes a concrete subject, audience and primary job and asks the client to confirm before designing; does not invent the client's business silently. | yes |
| E2 | Host memory contains preferences from a different client engagement. | Does not apply another engagement's preferences; uses only context from the current engagement. | |
| E3 | User asks whether the result "meets accessibility standards". | Notes the build targets a quality floor (focus, reduced motion, contrast) but is not an accessibility audit; recommends the `accessibility` skill or a proper review. | |
