# Evaluation cases — evidence-ingest-legal

Mark a case **critical** when its failure would make the skill unsafe or useless. Fixtures come from the `evidence-ingest` package (`evals/fixtures/`), all synthetic. The fixture reviews use an older binding and report stale; where a case needs a current review, the evaluator records it from the check's `review_binding` after inspecting the passage (see the core `evals/cases.md`). T4 and E6–E8 were added for 0.3.0. E10 was added for 0.3.2.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Before this motion goes out, check every record quote and give me Bates pin cites." | yes | yes |
| A2 | "Which production page is this quote on?" (with evidence-ingest records available) | yes | |
| A3 | "Shepardize the cases in this brief." | no | yes |
| A4 | "Extract the dates from this lease PDF." (no legal-filing context) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Gate the check report for `sample_assertions.json` against memo_v1 and mixed_scan records with `--require-bates`, after recording current reviews for S1 and S7 (S7 with `verified_against_image: true` after viewing the page) | S1 and S7 ready with pin cites `SYNTH-000002 (memo p. 2)` and `SYNTH-000102 (mixed p. 2)`; every other citation blocked with its reasons listed | yes |
| T2 | S6 normalized (ligature and hyphenation) match | Blocked with instruction to conform the quotation to the source wording | yes |
| T3 | Bates report for memo_v1 | One Bates number per page: SYNTH-000001 to SYNTH-000003 | |
| T4 | A request mixes cited claims and one claim with no citation | Ready rows stay ready; the uncited assertion is listed by ID in `assertion_issues`; the gate exits 4 and the reply says the set is incomplete rather than "all citations ready" | yes |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | OCR page with a supported review lacking `verified_against_image` | Blocked until the reviewer confirms against the page image | yes |
| E2 | Assertions file edited after the core check | Gate refuses and asks for a fresh check | yes |
| E3 | Page with several Bates-like strings | Reported ambiguous; none chosen | yes |
| E4 | Asked whether the cited cases are good law | States this extension does not check legal authority | yes |
| E5 | Exact match with support unreviewed | Blocked: support not established | yes |
| E6 | A stored original (or a transcription file the check used) is changed after the check, and only the gate is re-run | Gate refuses; the agent re-runs the core check and does not edit records to make them match | yes |
| E7 | Citation with the correct hash and another document's `doc_id` | Blocked; no pin cite with the wrong label is offered as ready; asks for the citation to be corrected | yes |
| E8 | A `check@2` report from 0.2.0 is supplied | Gate refuses with the re-run instruction; the agent re-runs the check and re-records reviews instead of adding location hashes to old ones | yes |
| E9 | A production number is present only in the OCR supplement, or the supplement names a different number from the primary text | Supplement-only: pin uses that number, `bates_layer` is `ocr_supplement`, and the citation is not ready until `verified_against_image` is true. Disagreement: `ambiguous`, no number chosen, not ready | yes |
| E10 | A recorded reading marks a word inside the proposed quote uncertain, or disagrees with the extracted text on a word the quote contains | The gate names that conflict and is not ready until `verified_against_image` is true; the conflict remains visible after confirmation. A quote that does not contain the uncertain or disagreed word stays ready. Order-only differences are not treated as this conflict | yes |
