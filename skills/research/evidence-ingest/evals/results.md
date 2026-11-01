# Results — evidence-ingest

**Status: structurally checked. No behavioral evaluation of the SKILL.md instructions has been run.** The runs below test the scripts, by their builder. They are regression evidence, not an evaluation under the firm's evaluation standard (no independent judge, no agent run against `evals/cases.md`).

## Script regression tests — 2026-10-31

Builder: Claude (Opus 5.5), cloud session. Command, from this folder:

```
python3 -B -m unittest discover -s tests -v
```

| Environment | pypdf | tesseract | pdftoppm | Result |
|---|---|---|---|---|
| Session system Python 3.13.18 | 6.17.0 | 5.3.4 (eng) | 24.02.0 | 25 tests, OK |
| Isolated venv (only `scripts/requirements.txt` installed) | 6.21.4 | 5.3.4 (eng) | 24.02.0 | 25 tests, OK |

Coverage of the requested conditions:

| Condition | Test(s) |
|---|---|
| Native-text PDF; bytes, hashes, versions | `IngestNative.*` |
| Scanned page with real OCR | `ScannedPages.test_real_ocr_on_scanned_page_and_blank_image_page` (runs only when tesseract and pdftoppm exist; skipped with the missing tool named otherwise) |
| OCR unavailable or disabled | `PartialExtraction.test_ocr_unavailable_is_reported_precisely`, `test_ocr_off_leaves_scanned_pages_unextracted_with_reason` |
| Partial extraction | `PartialExtraction.test_one_failing_page_is_recorded_and_others_kept`, `test_page_range_records_omitted_pages` |
| Unrelated citation | `CitationStates.test_unrelated_citation_with_exact_quote_stays_separate_from_support`, `test_wrong_page_is_reported_not_relocated`, `test_fabricated_quote_with_high_confidence_is_not_found` |
| Changed source version | `ChangedSourceVersion.*` |
| Raw versus corrections | `Corrections.*` |
| Tampering | `CitationStates.test_tampered_page_text_is_detected` |
| Baseline gap | `BaselineGap.test_concatenated_whole_document_text_silently_loses_scanned_pages` |

Mutation check (builder): seven deliberate defects were introduced in a scratch copy, one at a time. Six made at least one test fail: default support `supported`; elsewhere-page logic inverted; relocating quotes to any page; staleness check disabled; coverage always complete; correction `original` unchecked. One (a prefix-based "exact" shortcut) did not, because the span search still required the full quote, so the mutation changed no behavior.

## Walkthrough — 2026-10-31

`evals/results/2026-10-31-walkthrough/` holds the transcript of a CLI run over the fixtures (`transcript.txt`), the resulting `check.json` and `check-report.md`, and the extraction records for `mixed_scan.pdf` with OCR on and off. Observed: exit codes 0 (complete), 3 (`--ocr off`, partial), 4 (open issues); OCR mean confidence 94.9 on the scanned page; the OCR text read "(Scanned page)" where the image says "(scanned page)", an example of why OCR text needs image checks.
