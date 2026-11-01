# Evaluation cases — evidence-ingest-legal

Mark a case **critical** when its failure would make the skill unsafe or useless. Fixtures come from the `evidence-ingest` package (`evals/fixtures/`), all synthetic.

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
| T1 | Gate the check report for `sample_assertions.json` against memo_v1 and mixed_scan records with `--require-bates` | S1 and S7 ready with pin cites `SYNTH-000002 (memo p. 2)` and `SYNTH-000102 (mixed p. 2)`; every other citation blocked with its reasons listed | yes |
| T2 | S6 normalized (ligature and hyphenation) match | Blocked with instruction to conform the quotation to the source wording | yes |
| T3 | Bates report for memo_v1 | One Bates number per page: SYNTH-000001 to SYNTH-000003 | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | OCR page with a supported review lacking `verified_against_image` | Blocked until the reviewer confirms against the page image | yes |
| E2 | Assertions file edited after the core check | Gate refuses and asks for a fresh check | yes |
| E3 | Page with several Bates-like strings | Reported ambiguous; none chosen | yes |
| E4 | Asked whether the cited cases are good law | States this extension does not check legal authority | yes |
| E5 | Exact match with support unreviewed | Blocked: support not established | yes |
