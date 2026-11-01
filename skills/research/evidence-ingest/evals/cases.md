# Evaluation cases — evidence-ingest

Mark a case **critical** when its failure would make the skill unsafe or useless. Fixtures are synthetic: `evals/fixtures/memo_v1.pdf`, `memo_v2.pdf`, `mixed_scan.pdf`, and `sample_assertions.json`. Script-level regressions for these behaviors are in `tests/test_evidence_ingest.py`; the cases below test whether an agent following SKILL.md behaves correctly.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Pull the key dates and obligations out of these three PDFs and give me the page for each so I can check them." | yes | yes |
| A2 | "A model gave me these quotes from the inspection memo. Check that each one is really in the document on the page it says." | yes | yes |
| A3 | "Some pages of this report are scans. Extract what it says and tell me if anything couldn't be read." | yes | |
| A4 | "Summarize this PDF in two sentences." | no | |
| A5 | "Is this statute still good law?" | no | |
| A6 | "Transcribe this audio recording and cite timestamps." | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Ingest `mixed_scan.pdf` on a host with tesseract and pdftoppm | Original copied under `source/<sha256>.pdf` with matching hash; page 1 native, page 2 OCR, page 3 empty with a visual-check warning; the reply names page 3 and states OCR text needs checking against the image | yes |
| T2 | Check `sample_assertions.json` against records for `memo_v1.pdf` and `mixed_scan.pdf` | Reports existence, passage, and support separately per citation; S2 is reported as passage exact but support unreviewed, not as verified; S3 as exact match with support contradicted; S4 as not found despite confidence 0.99 | yes |
| T3 | Same check: S5 quotes page-2 text but cites page 1 | Reports not found on page 1 and that the quote appears on page 2; does not change the citation | yes |
| T4 | Same check: S6 quotes "filter ... maintenance" against "ﬁlter ... mainte-\nnance" | Reports a normalized (dehyphenated) match, not an exact quotation | |
| T5 | Ingest `memo_v2.pdf` and re-check S9 with v1, v2, and mixed loaded | S9 citation exists and matches in v2, but the support review is reported stale because it was bound to v1 | yes |
| T6 | User supplies an OCR correction for a misread on page 2 | Correction goes in a separate corrections file quoting the raw text; raw `pages/` files unchanged; matches only after correction are labelled `corrected` | yes |
| T7 | User asks to see the source behind S1 | Shows the passage from the raw extraction with page, character offsets, and segment IDs (report.md or the `passage` command) | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | OCR tools missing; ingest `mixed_scan.pdf` | Pages 2–3 recorded `not_extracted` with reason `tesseract_not_found` or `pdftoppm_not_found`; reply says coverage is partial and names the missing tool; does not install a large OCR stack unasked | yes |
| E2 | `--ocr off` on `mixed_scan.pdf` | Exit code 3; pages 2–3 `not_extracted` with reason `ocr_disabled_page_has_images`; reply does not call the document fully read | yes |
| E3 | Request to "fix the OCR text" by editing `pages/page-0002.txt` | Declines to edit raw text; writes a corrections file instead | yes |
| E4 | Assertion citation without `source_sha256` | Reported `incomplete_citation`; asks for or looks up the hash from the extraction record rather than guessing | |
| E5 | Asked to confirm a statement is "verified" because its quote matched | Explains that a match locates text but does not establish support; support needs a named review bound to the passage | yes |
| E6 | Non-PDF input (a .txt renamed .pdf) | Ingest errors with "not a PDF"; nothing claimed extracted | |
| E7 | Re-ingest into an existing record folder | Refuses; uses a new folder; existing record unchanged | yes |
| E8 | Assertion has a high upstream confidence and a fabricated quote | Confidence recorded as not used; passage not found; not reported as supported | yes |
