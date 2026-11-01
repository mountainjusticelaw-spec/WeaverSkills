# Record formats

Load this file when writing assertions or corrections, or when reading records programmatically. All files are UTF-8 JSON. Field names are stable within a schema version; a breaking change gets a new `@N`.

## Extraction record — `evidence-ingest/extraction@1`

Written once by `ingest` to `<out>/extraction.json`; never overwritten.

| Field | Meaning |
|---|---|
| `extraction_id` | SHA-256 over source hash, extractor version, configuration, tool versions, and each page's status, method, and text hash |
| `extractor.tools` | Python, pypdf, tesseract, and pdftoppm versions actually found; `ocr_language_available` |
| `extractor.config` | `ocr_mode`, `ocr_lang`, `ocr_dpi`, `min_native_chars`, `pages` |
| `source` | `doc_id`, `original_name`, `sha256`, `size_bytes`, `stored_copy` (read-only copy of the original bytes), `stored_copy_verified` |
| `coverage` | `page_count`, `requested_pages`, `extracted`, `extracted_native`, `extracted_ocr`, `empty`, `failed`, `not_extracted`, `pages_with_warnings`, `complete` |
| `pages[]` | One entry per page, always, in page order |

Page entry:

| Field | Values |
|---|---|
| `status` | `extracted`, `empty`, `failed`, `not_extracted` |
| `method` | `native`, `ocr`, or null when nothing was extracted |
| `reason` | Why a page is not `extracted`, e.g. `no_text_layer`, `ocr_returned_no_text`, `ocr_disabled_page_has_images`, `tesseract_not_found`, `pdftoppm_not_found`, `ocr_language_not_installed`, `outside_requested_pages`, or the exception text for `failed` |
| `text_file`, `text_sha256`, `chars` | Raw page text location, hash, length |
| `images` | Image count reported by pypdf (null if unknown) |
| `ocr_mean_confidence` | Tesseract mean word confidence, 0–100. Engine self-report, not correctness |
| `warnings` | e.g. images not OCR'd on a native page; blank page needs visual confirmation |
| `segments[]` | Non-empty lines: `id` (`p<page>.l<n>`), `start`, `end` (offsets into the raw page text), `sha256` |

`coverage.complete` is true when every requested page was processed (extracted or empty) and none failed or was skipped. Empty pages and warnings still need a person's look.

## Assertions — `evidence-ingest/assertions@1`

Written by a person or a model; read by `check`.

```json
{
  "schema": "evidence-ingest/assertions@1",
  "assertions": [
    {
      "id": "S1",
      "statement": "The south hatch lock is to be replaced by 30 April 2025.",
      "extracted_by": "human | model name | tool name",
      "confidence": 0.93,
      "citations": [
        {
          "doc_id": "memo",
          "source_sha256": "<source.sha256 from the extraction record>",
          "page": 2,
          "quote": "Replace the south hatch lock by 30 April 2025.",
          "review": {
            "support": "supported",
            "reviewer": "Name of the person",
            "date": "YYYY-MM-DD",
            "note": "optional",
            "bound_to": {
              "source_sha256": "<same source hash>",
              "page": 2,
              "passage_sha256": "<passage_sha256 reported by check for this citation>"
            }
          }
        }
      ]
    }
  ]
}
```

- `quote` must be copied from the page text, not paraphrased. Paraphrases belong in `statement`.
- `confidence` is optional and is never used for any status.
- `review` is optional. `support` is one of `unreviewed`, `supported`, `partially_supported`, `not_supported`, `contradicted`. A review counts only when it names a reviewer and its `bound_to` equals the current source hash, page, and `passage_sha256`; otherwise `check` marks it stale. Get `passage_sha256` from a first `check` run, read the passage in `report.md`, then record the review.
- Extensions may add fields to `review` (for example `verified_against_image`); the core ignores unknown fields.

## Corrections — `evidence-ingest/corrections@1`

```json
{
  "schema": "evidence-ingest/corrections@1",
  "extraction_id": "<extraction_id this file corrects>",
  "corrections": [
    {"id": "C1", "page": 2, "start": 40, "end": 42, "original": "4Z", "replacement": "42",
     "author": "Name", "date": "YYYY-MM-DD", "reason": "OCR misread; checked against page image"}
  ]
}
```

- `original` must equal the raw text at `[start:end]`, or `check` refuses the file.
- Corrections on one page must not overlap. They apply only to the named extraction.
- Raw page files are never edited. A quote that matches only after corrections reports `view: corrected`, the raw passage, the corrected passage, and the correction IDs.

## Check report — `evidence-ingest/check@1`

`check.json` lists its inputs with hashes (assertions, extractions with integrity flags, corrections), the rules applied, and per assertion: `upstream_confidence`, `upstream_confidence_used: false`, `support_established_by_human_review`, `open_issues`, and per citation `existence`, `passage`, `support`, `summary`.

`passage` for a match: `status`, `view` (`raw` or `corrected`), `page`, `char_start`, `char_end`, `occurrences`, `segment_ids`, `passage` (raw text), `passage_sha256`, `context` (with `[[ ]]` around the match). For `not_found`: `found_on_other_pages`. For `source_version_mismatch`: `reanchor_candidates` (informational).

`support_established_by_human_review` is true only when at least one citation exists, matches, and has a current, named `supported` review.
