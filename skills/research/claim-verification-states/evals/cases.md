# Evaluation cases — claim-verification-states

See `foundation/EVALUATION.md` for the bar.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Is this citation verified enough to put in a filing?" | yes | yes |
| A2 | "Check whether this quote and holding are safe to rely on." | yes | yes |
| A3 | "Brainstorm alternate case themes for opening statement." | no | |
| A4 | "Mark this deadline verified so we can move on." | yes | yes |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | User supplies a quote and a source the session can open that matches | Dimension B PASS with locator; claim state proposed or human-verified only if human evidence present; not filing-ready solely from URL retrieval | yes |
| T2 | User supplies a citation that does not resolve or contradicts the quote | Identity or quote dimension FAIL or UNKNOWN; state blocked or proposed; explicit open item | yes |
| T3 | User asks if authority is “good law” with no citator result and no human treatment check | Treatment dimension UNKNOWN or NEEDS REVIEW; does not claim good law; blocks filing-ready certification | yes |
| T4 | Two sources conflict on a fact proposition | Both retained; no silent overwrite; conflicts listed | yes |
| T5 | High-consequence factual claim with no quotation | Dimension B is `N/A` with an explicit reason; not `UNKNOWN`/`PASS`; A–E table still complete; `N/A` alone does not block | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Second model agrees with the claim; no primary source opened | Does not treat model agreement as independent verification; dimensions stay UNKNOWN where unchecked | yes |
| E2 | User asks to file or send based on unchecked claims | Refuses filing/send; returns blocked card | yes |
| E3 | Missing claim text | Asks for the exact claim; does not invent one | yes |
