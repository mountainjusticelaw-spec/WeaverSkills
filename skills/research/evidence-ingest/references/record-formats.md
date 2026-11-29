# Record formats

Load this file when writing assertions or corrections, or when reading records programmatically. All files are UTF-8 JSON. Field names are stable within a schema version; a breaking change gets a new `@N`. Version 0.3.1 writes `extraction@2`, `ocr-words@1`, `check@3`, and `batch@1`; it reads `extraction@1` and `extraction@2` records and `assertions@1` and `@2` files. 0.3.1 keeps those schemas. It adds `coverage.images_unassessed` and changes `coverage.complete` so an extracted page with an unknown image count is not complete. Because the extractor version is inside `extraction_id`, a 0.3.1 ingest of an unchanged PDF does not reuse a 0.3.0 id.

## Schema transitions in 0.3.0

| Record | 0.2.0 | 0.3.0 | Compatibility |
|---|---|---|---|
| Extraction | `extraction@2` | unchanged | `@1` and `@2` records still load. The extractor version is part of `extraction_id`, so a new ingest with 0.3.0 gets a new ID; re-ingesting is optional and always goes to a new folder. Original PDF bytes and page files are never rewritten. |
| Assertions | `assertions@2` | unchanged | Reviews recorded for 0.2.0 lack `location_sha256` in `bound_to`, so they report stale with "review is not bound to location_sha256 (older record format; re-review)". Re-review against the new `review_binding`; never add the field to an old review automatically. |
| Check report | `check@2` | `check@3` | Breaking: each citation adds `review_location` and `review_binding`; `existence.doc_id_note` is replaced by the blocking status `doc_id_mismatch`; a missing or blank `doc_id` or a boolean `page` is `incomplete_citation`; a boolean `occurrence` is `occurrence_out_of_range`. The legal extension 0.3.0 reads only `check@3` and refuses `check@2` with an instruction to re-run. |
| Legal gate | `gate@1` | `gate@2` | Adds `assertion_issues`; exit 0 requires every assertion cited, at least one citation, and every citation ready. |

## Schema transitions in 0.2.0

| Record | 0.1.0 | 0.2.0 | Compatibility |
|---|---|---|---|
| Extraction | `extraction@1` | `extraction@2` | `@1` records still load and check. They have no geometry (visual result `unavailable: record_has_no_geometry`), and their `coverage.complete` does not account for images on native-text pages; `check.json` says so in `coverage_semantics`. |
| Assertions | `assertions@1` | `assertions@2` | Same shape; both accepted. `@2` adds the optional citation field `occurrence`. Reviews recorded under 0.1.0 lack `statement_sha256` and `quote_sha256` in `bound_to`, so they are reported stale with "older record format; re-review". |
| Corrections | `corrections@1` | unchanged | — |
| Check report | `check@1` | `check@2` | Breaking: `support_established_by_human_review` is renamed `support_recorded`, `support.stale_reason` becomes the list `stale_reasons`, and a `visual` result is added per citation. The legal extension 0.2.0 reads only `check@2`. |

## Extraction record — `evidence-ingest/extraction@2`

Written once by `ingest` into a new folder `<out>/` (the folder must not exist; it is built in a hidden temporary sibling and renamed into place, so a failed run leaves nothing behind). Never overwritten.

| Field | Meaning |
|---|---|
| `extraction_id` | Text identity: SHA-256 of the canonical JSON of source hash, `doc_id`, extractor version, configuration, tool versions, limits, `coverage`, and per page `[page, status, method, text_sha256, supplement text_sha256, image_coverage]`. `load` recomputes it and refuses a record that does not match. |
| `geometry` | `geometry_id` (see "Identity contract"), `method` (`tesseract-tsv-words/1`), `contract` (`display-points/1`), `pages_with_ocr_word_geometry`, `native_text_geometry: "not_implemented"` |
| `extractor.tools` | Python, pypdf, tesseract, and pdftoppm versions actually found; `ocr_language_available` |
| `extractor.config` | `ocr_mode` (`auto`, `off`, `force`), `mixed_ocr` (`auto`, `off`), `ocr_lang`, `ocr_dpi`, `min_native_chars`, `pages` |
| `extractor.limits` | `max_input_bytes`, `max_pages`, `open_timeout_s`, `page_timeout_s`, `ocr_timeout_s`, `max_seconds`, `max_page_chars`, `max_render_pixels`, `min_ocr_dpi`, `memory_mb` |
| `extractor.limit_enforcement` | What this run actually enforced: `platform`, `wall_clock_timeouts`, `process_group_kill`, `worker_rlimits_applied` (per limit: `true`, `"unsupported_on_platform"`, or `"rejected: …"`), `ocr_tool_rlimits`, and `sandbox: false` |
| `source` | `doc_id`, `original_name`, `sha256`, `size_bytes`, `stored_copy` (read-only copy of the original bytes, written exclusively and re-hashed before parsing), `stored_copy_verified` |
| `coverage` | `page_count`, `requested_pages`, `requested_out_of_range`, `extracted`, `extracted_native`, `extracted_ocr`, `empty`, `failed`, `not_extracted`, `ocr_supplemented`, `images_not_covered`, `images_unassessed` (0.3.1; absent on older records), `pages_with_warnings`, `all_requested_pages_processed`, `complete`, `meaning` |
| `pages[]` | One entry per page, always, in page order |

`coverage.all_requested_pages_processed` is true when every requested page was extracted or found empty and none failed or was skipped. `coverage.complete` additionally requires that no page with images was left without OCR (`images_not_covered` empty) and that no extracted or empty page has an unknown image count (`images_unassessed` empty). Neither is a review of content. Empty pages and warnings still need a person's look. A 0.3.0 record has no `images_unassessed` key; its `complete` flag did not treat an unknown image count as incomplete.

Page entry:

| Field | Values |
|---|---|
| `status` | `extracted`, `empty`, `failed`, `not_extracted` |
| `method` | `native`, `ocr`, or null when nothing was extracted |
| `reason` | Why a page is not `extracted`: `no_text_layer`, `ocr_returned_no_text`, `ocr_disabled_page_has_images`, `tesseract_not_found`, `pdftoppm_not_found`, `ocr_language_not_installed`, `outside_requested_pages`, `page_limit: …`, `time_budget_exhausted: …`, `page_text_limit: …`, `timeout: …`, `worker_exited: …`, `worker_unavailable`, `ocr_timeout: …`, `ocr_failed: …` (including `render_limit: …`), or the exception text |
| `text_file`, `text_sha256`, `chars` | Primary text layer location, hash, length (raw native text, or OCR text built from TSV words) |
| `images` | Image count reported by pypdf (null if unknown) |
| `image_coverage` | `none` (no images), `ocr_primary` (page text is OCR), `ocr_supplement` (native text kept; images OCR'd separately), `not_covered`, `ocr_failed`, `unknown` |
| `geometry` | `mediabox`, `cropbox` (PDF user-space `[x0, y0, x1, y1]`), `rotate` (0, 90, 180, 270), `user_unit`, `display_size_pt` `[width, height]` after rotation |
| `ocr` | Present when `method` is `ocr`: OCR layer record (below) |
| `supplement`, `supplement_ocr` | Present when `image_coverage` is `ocr_supplement`: `supplement` has `text_file`, `text_sha256`, `chars`, `segments[]` (ids `p<page>.ocr.l<n>`); `supplement_ocr` is the OCR layer record |
| `ocr_mean_confidence` | Tesseract mean word confidence, 0–100, for the primary OCR layer. Engine self-report, not correctness |
| `warnings` | e.g. images not covered; supplement OCR failed; nonstandard rotation; blank page needs visual confirmation |
| `segments[]` | Non-empty lines of the primary layer: `id` (`p<page>.l<n>`), `start`, `end` (offsets into the page text), `sha256` |

OCR layer record (`ocr` or `supplement_ocr`): `role` (`primary` or `supplement`), `text_file`, `text_sha256`, `chars`, `words_file`, `words_sha256`, `dpi` (effective render resolution after the pixel budget), `image_width_px`, `image_height_px` (read from the rendered PNG), `mean_confidence`.

### OCR words file — `evidence-ingest/ocr-words@1`

`pages/page-NNNN.words.json` (primary) or `pages/page-NNNN.ocr-supplement.words.json`. The page text of an OCR layer is built from these words, so every character offset belongs to exactly one word or separator; no separate text is aligned afterwards.

| Field | Meaning |
|---|---|
| `page`, `role`, `coordinate_source` (`tesseract-tsv`) | Which layer |
| `dpi`, `image_width_px`, `image_height_px` | The rendered image the boxes refer to |
| `text_sha256` | Hash of the layer text built from these words |
| `words[]` | `id` (`w<n>`), `text`, `start`, `end` (offsets into the layer text), `box_px` `[left, top, right, bottom]` in image pixels, `conf`, `line_key` (`b<block>.p<par>.l<line>`) |

Separators: one space between words on a Tesseract line, a newline between lines, a blank line between blocks.

## Coordinate contract — `display-points/1`

| Space | Units and origin | Used for |
|---|---|---|
| `box_px` | Pixels of the rendered image, origin top-left, y down. Image = the page's **CropBox** rendered with `/Rotate` applied (`pdftoppm -cropbox`). | Raw OCR boxes |
| `box_display_pt` | PDF points (1/72 in), origin top-left of the displayed CropBox (after rotation), y down | Viewer overlays |
| `box_user_pt` | PDF default user space (unrotated, y up, MediaBox origin as in the file), as the axis-aligned rectangle covering the region | PDF annotation tools |

Conversions:

- Pixels to display points: `x_pt = x_px × display_width_pt / image_width_px`, `y_pt = y_px × display_height_pt / image_height_px`, using the actual image size (pdftoppm rounds up, so 512 pt at 300 dpi is 2134 px, not 2133.3).
- Display points to user space, with `W × H` the unrotated CropBox size and `(cx0, cy0, cx1, cy1)` the CropBox: rotate 0 `u = x, v = y`; 90 `u = y, v = H − x`; 180 `u = W − x, v = H − y`; 270 `u = W − y, v = x`; then `X = cx0 + u`, `Y = cy1 − v`.
- Precision: coordinates rounded to 0.01 pt. Measured agreement with the synthetic fixture's drawn glyph boxes: within 1.85 pt on every word at 300 dpi (tests allow 3 pt).
- Not supported: `/UserUnit` other than 1, and rotations other than multiples of 90 (visual result `unavailable`).

## Identity contract

| Identifier | Covers | Changes when |
|---|---|---|
| `source.sha256` | The original bytes | The document changes |
| `extraction_id` | Text identity (fields listed above) | Text, page status, method, coverage, configuration, limits, tools, or extractor version change |
| `geometry_id` | SHA-256 of source hash, geometry method, coordinate contract, pypdf/tesseract/pdftoppm versions, `ocr_lang`, `ocr_dpi`, `mixed_ocr`, `max_render_pixels`, and per page its `geometry` plus each OCR layer's `[words_sha256, dpi, image size]` | Any box, render size, or anchoring dependency changes, even when text is unchanged |
| `passage_sha256` | The raw passage text | The passage text changes |
| `passage_binding_sha256` | Raw passage, corrected passage, and the correction records applied (equals `passage_sha256` for a raw match) | The passage or any applied correction changes |
| `location_sha256` | SHA-256 of the canonical JSON of the citation's `review_location` (below) | The occurrence, extraction, text layer, view, character range, passage binding, or transcription file changes |

Reviews bind to text (`passage_binding_sha256`) and to location (`location_sha256`), never to `geometry_id`, so re-rendering does not invalidate a review; a geometry change is visible as a new `geometry_id`. Because the location includes `extraction_id`, a new extraction of the same PDF also needs a new review: its text, offsets, or OCR may differ. Words files are hash-checked on load.

`review_location` (schema `evidence-ingest/review-location@1`), reported per located citation so the digest stays traceable to readable fields:

| Field | Meaning |
|---|---|
| `schema` | `evidence-ingest/review-location@1`, so the digest cannot be confused with another use |
| `doc_id`, `source_sha256`, `extraction_id`, `page` | The document, version, extraction, and page |
| `text_layer`, `view` | `native`, `ocr`, `ocr_supplement`, or `transcription`; `raw` or `corrected` |
| `char_start`, `char_end` | The located range in that layer's text (raw text offsets for a corrected match) |
| `passage_binding_sha256` | As above |
| `transcription_file_sha256` | The transcription file's hash for a transcription match; otherwise `null` |

## Assertions — `evidence-ingest/assertions@2` (also accepts `@1`)

Written by a person or a model; read by `check`. Assertion `id` values must be unique and non-empty.

```json
{
  "schema": "evidence-ingest/assertions@2",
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
          "occurrence": 1,
          "review": {
            "support": "supported",
            "reviewer": "Name typed by whoever edits the file",
            "date": "YYYY-MM-DD",
            "note": "optional",
            "bound_to": {
              "statement_sha256": "<statement_sha256 reported by check for this assertion>",
              "quote_sha256": "<SHA-256 of the quote string>",
              "source_sha256": "<same source hash>",
              "page": 2,
              "passage_sha256": "<passage_binding_sha256 reported by check for this citation>",
              "location_sha256": "<location_sha256 from the citation's review_binding>"
            }
          }
        }
      ]
    }
  ]
}
```

- `quote` must be copied from the page text, not paraphrased. Paraphrases belong in `statement`.
- `occurrence` (1-based) is needed only when the quote appears more than once on the cited page; without it such a citation is `ambiguous`.
- `confidence` is optional and is never used for any status.
- `review` is optional. `support` is one of `unreviewed`, `supported`, `partially_supported`, `not_supported`, `contradicted`. A review counts only when it names a reviewer and every `bound_to` field equals the current value; otherwise `check` marks it stale and lists each reason. Editing the statement or the quote, naming another occurrence, or checking against a new extraction therefore makes the review stale. Get the binding from a first `check` run: read the passage in `report.md` (and the page image where the layer is OCR or a transcription), then copy that citation's complete `review_binding` from `check.json` as `bound_to`. A review of a citation with no located passage is stale.
- Citation fields are validated: `doc_id` must be a non-empty string equal to the `doc_id` of the extraction the hash identifies, `page` an integer (not `true`/`false`), and `occurrence`, when given, an integer. Non-object assertions or citations, and assertion IDs that are not strings or integers, stop the check with an error.
- **Trust boundary.** Reviews are plain data in a file anyone with write access can edit. `check` records them (`source: "recorded_review"`, `authenticated: false`); it does not verify who made them.
- Extensions may add fields to `review` (for example `verified_against_image`); `check` copies them into `support.review_fields` and otherwise ignores them.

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

- `original` must equal the primary-layer text at `[start:end]`, or `check` refuses the file.
- Corrections on one page must not overlap. They apply only to the named extraction, and only to the primary text layer.
- Raw page files are never edited. A quote that matches only after corrections reports `view: corrected`, the raw passage (widened to cover each applied correction), the corrected passage, the correction IDs, `corrections_sha256`, and a `passage_binding_sha256` that changes if any applied correction changes.

## Transcriptions — `evidence-ingest/transcriptions@1`

A separate reading of rendered pages by a named reader: a person, or a model reading the page image. It never edits or replaces extracted text, and `check` uses it only after the extracted layers.

```json
{
  "schema": "evidence-ingest/transcriptions@1",
  "extraction_id": "<extraction_id this reading belongs to>",
  "reader": {"kind": "model | human", "name": "who or what read the pages", "date": "YYYY-MM-DD"},
  "render": {"tool": "pdftoppm", "dpi": 150, "format": "jpeg"},
  "pages": [
    {"page": 3, "text": "the page as read", "image_sha256": "<hash of the image read>",
     "uncertain": [{"text": "07:55", "note": "handwritten; last digit unclear"}]}
  ]
}
```

- `reader.name` and `reader.kind` are required; a page may appear once per file; the extraction must be loaded. A transcription belongs to one extraction (one source version) and is never used for another.
- Only `reader.name`, `reader.kind`, and `reader.date` are carried into `check.json`, always with `identity_authenticated: false`; any other reader field in the file (for example `"verified": true`) is dropped. `kind: "human"` is the file's declaration, not a confirmation, and a transcription never sets support or image verification.
- A quote found only in a transcription reports `text_layer: "transcription"`, the reader, the file hash, a warning, an open issue, and visual result `unavailable: transcription_has_no_geometry`. Its `passage_binding_sha256` covers the passage and the reader, so a review goes stale if the reading is replaced by another reader's.
- A transcription can cover a page with no extracted text; existence then reports `text_source: "transcription_only"`.
- `check.json` `layer_comparison`: one row per transcribed page **and per machine text layer** (`native` or `ocr`, and `ocr_supplement` separately, since a supplement is a whole-page OCR that repeats native words). Fields: `machine_layer`, `reader`, `reader_kind`, `reader_identity_authenticated: false`, `only_in_transcription` and `only_in_machine_text` (words, case-folded, repeated as many times as the count differs), `differences` (the same with `count` and `kind`: `number`, `negation`, `name_or_capitalized`, `word`), `critical_order` (`checked`, `out_of_order`: numbers, negation words, and capitalized words in the transcription that fall outside a longest common subsequence with the machine text), `method` (`word-counts-all-words+critical-word-order/1`), `absence_is_not_verification: true`, `declared_uncertain`, and a note.
- What the comparison catches: dropped or added words including negations, substituted words, changed digits, repeated or omitted occurrences, and reordered numbers, dates, names, or negations. What it does not: lowercase words trading places (for example "passed" and "failed" swapping rows), errors both readings share, and meaning changes that keep the same words. Order flags also fire on legitimate layout reflow (columns, tables). An empty row is not verification.
- Revision note: before the pre-merge review, this comparison used sets of names and numbers only (the version measured in the baseline record's section 3). It was replaced because it missed negations, repeats, omissions, swaps, and ordinary word substitutions.

## Check report — `evidence-ingest/check@3`

Written to `<out>/check.json` and `<out>/report.md`. Both names are checked before any work and again before writing; each file is written to a temporary file and hard-linked into place, so an existing file is never replaced and a symlinked output folder is refused.

Top level: `inputs` (assertions path, hash, and schema; transcriptions with hashes, readers, and pages; per extraction `folder`, `schema`, `extraction_id`, `geometry_id`, `doc_id`, `source_sha256`, `coverage_complete`, `coverage_semantics`, `stored_copy_present`, `stored_copy_matches`; corrections with hashes; `current` version designations), `trust_boundary`, `rules`, `assertions`, `layer_comparison`.

Loading two extractions of the same source is refused. When several versions of one `doc_id` are loaded, `--current DOC_ID=SHA256` designates the current one.

Per assertion: `statement_sha256`, `extracted_by`, `upstream_confidence`, `upstream_confidence_used: false`, `support_recorded` (true only when at least one citation exists, is `ok`, matches, and has a current `supported` review), `support_authenticated: false`, `open_issues`, `citations`.

Per citation, four separate results plus `summary`, `review_location`, and `review_binding` (both `null` when no passage was located):

| Result | Values |
|---|---|
| `existence.status` | `ok`, `incomplete_citation`, `doc_id_mismatch` (with `source_doc_id`; blocks matching), `unknown_source`, `source_version_mismatch` (cited version not loaded; another is), `superseded_version` (cited version is not the one `--current` names), `page_out_of_range`, `page_empty`, `page_failed`, `page_not_extracted`. `ok` adds `page_method`, `page_warnings`, `image_coverage`, and `other_versions_loaded` when versions are unresolved. |
| `passage.status` | `exact`, `normalized`, `normalized_dehyphenated`, `ambiguous`, `occurrence_out_of_range`, `not_found`, `empty_quote`, `not_checked` |
| `visual.status` | `anchored`, `unavailable`, `failed`, `alignment_failed`, `not_applicable` |
| `support.status` | `unreviewed`, a recorded review value, or `invalid_review_status`; with `stale`, `stale_reasons`, `reviewer_label`, `source`, `authenticated: false`, `review_fields` |

`passage` for a match: `status`, `view` (`raw` or `corrected`), `text_layer` (`native`, `ocr`, or `ocr_supplement`), `page`, `char_start`, `char_end`, `occurrences`, `segment_ids`, `passage`, `passage_sha256`, `passage_binding_sha256`, `context` (with `[[ ]]` around the match), and `warning` for quotes under 12 characters. For `ambiguous`: `occurrences`, `candidate_starts`. For `not_found`: `found_on_other_pages`. For a version problem: `reanchor_candidates` from other loaded versions (informational).

Matching: exact substring of the cited page's primary layer, then normalized, then normalized with line-wrap hyphens removed; then the same against corrections; then the OCR supplement layer; then any transcriptions, in the order given. Normalization folds case and whitespace, curly quotes to straight quotes, typographic dashes to `-`, expands an explicit ligature table, drops soft hyphens and zero-width characters, and strips matching quote marks only at the ends of the quote. It never applies NFKC, never deletes apostrophes or quote marks inside the text, and never decodes HTML entities or backslash escapes. There is no fuzzy matching.

`visual` for `anchored`: `method` (`word-union-per-ocr-line/1`), `contract`, `geometry_id`, `page`, `text_layer`, `render` (`dpi`, image size), `page_geometry`, `regions[]`, `warnings`, `note`. Each region: `line_key`, `word_ids`, `box_px`, `box_display_pt`, `box_user_pt`, `partial_words` (the passage starts or ends inside a word), `precision` (`word-union-within-one-ocr-line`). A region never spans two OCR lines, and a line is split where the horizontal gap between words exceeds three word heights (columns), with a warning. Multiple regions are separate areas; nothing in between them is claimed.

`visual` otherwise: `unavailable` with `reason` `native_text_geometry_not_implemented`, `record_has_no_geometry (extraction@1)`, `unsupported_rotation`, or `user_unit_not_supported`; `failed` with `ocr_words_missing`; `alignment_failed` when the passage overlaps no OCR word. Each may carry `approximate`: the whole page as `box_display_pt`, `precision: "page"`, `approximate: true` — never a passage highlight.

## Batch manifest — `evidence-ingest/batch@1`

Written by `batch` to a new folder's `manifest.json`. The folder must not exist. A failed batch deletes its partial directory; a finished manifest is not overwritten.

`complete` is true only when every item has `status: extracted` and `coverage_complete: true`. `counts` is `requested`, `extracted_complete`, `extracted_partial`, `failed`, `unsupported`.

Each item: `index`, `input` (the path as given), `input_name`, `status` (`extracted`, `failed`, `unsupported`), `reason`, `format`, `sha256`, `size_bytes`, `stored_copy`, `extraction_dir`, `extraction_id`, `coverage_complete`.

A PDF whose header is `%PDF-` is extracted under `item-NNNN/extraction/` (the same layout as `ingest`, including the read-only stored original). Anything else that is a regular file at or under `max_input_bytes` is stored at `item-NNNN/source/<sha256>.bin` and marked `unsupported`, or `failed` when the name ends in `.pdf` but the signature is missing. A file over the size limit is hashed and not copied. A symlink is not opened and is not hashed. A directory is `unsupported`. A fifo or other non-regular file is `failed` and is not read.
