# Transcript record formats

Load this file when writing passages, reviews, corrections, or name variants for `scripts/transcript.py`, or when reading its output. All files are UTF-8 JSON. Versions 0.4.0 to 0.5.0 write and read the `@1` schemas below.

## Line map — `evidence-ingest-legal/transcript-lines@1`

Written by `layout`; never edited afterwards. One file per extraction (one source version).

Top level: `source_sha256`, `doc_id`, `extraction_id` (from the core `extraction.json`), `proceeding`, `volume`, `digit_passes` (whether the digits-only passes ran), `rules`, `pages`.

Per page: `pdf_page`, `grid` (at least five rows have a citable line number and the margin numbers fit a regular spacing), `words_sha256` (the core `ocr-words@1` file it was built from), `printed_page`, `lines`.

`printed_page`: `value` (an integer or `null`), `status`, `readings` (`page_pass`: standalone footer numbers in the full-page OCR; `footer_pass`: the digits-only footer reading), `sequence_flag` when the value disagrees with both neighbours (`expected`, `kept_value`), and `offset_flag` when it departs from the offset (printed minus PDF page) that most pages of the file with a line grid share (covers and exhibits do not vote) (`expected`, `kept_value`, `file_offset`, `pages_with_offset`). A run of misread pages passes the neighbour test; the offset test catches it. Either flag blocks a page:line citation until a `printed_page` correction records the number read from the image. Status:

| Status | Meaning | Citable |
|---|---|---|
| `agree` | Both readings give the same number | yes |
| `page_pass_only` / `footer_pass_only` | One reading only | yes |
| `disagree` | The readings differ; `value` is `null` | no |
| `none` | No reading | no |
| `visually_verified` | Set by a `printed_page` correction, not by layout | yes |

Per line: `row` (order on the page), `line` (printed line number or `null`), `line_status`, `readings` (`page_pass` and `margin_pass` values near the row, `spacing_expected` from the fitted grid, and `conflict: duplicate_line_number` when two rows claim one number), `text` (the OCR words of the row, left to right), `speaker_label`, `word_ids` (into the core words file), `y_px`.

| `line_status` | Rule | Citable |
|---|---|---|
| `ocr_both` | Full-page OCR and the margin digits pass read the same number | yes |
| `margin_pass_only` | Only the margin digits pass read a number | yes |
| `page_pass_only` | Only the full-page OCR read a number | yes |
| `disagreement_spacing_resolved` | The passes disagree; the one that equals the fitted spacing is used, both kept | yes |
| `inferred_spacing` | Neither pass read a number; the spacing places the row | **no** |
| `unresolved` | No number, several numbers, a duplicate number, or a row off the grid | **no** |

A reading outside `1..max_line` (for example `7` read as `71`) is never a line number: it is kept under `readings.out_of_range` and treated as a disagreement, so the row is citable only when the fitted spacing confirms the other pass's reading.
| `visually_verified` | Set by a `printed_line` correction, not by layout | yes |

"Citable" means a verified page:line citation may rest on it after a review. No status is a verification by itself.

## Passages and reviews — `evidence-ingest-legal/transcript-passages@1`

```json
{
  "schema": "evidence-ingest-legal/transcript-passages@1",
  "passages": [
    {"id": "P1", "source_sha256": "<sha256 of the PDF>", "speaker": "Q.",
     "quotation": "And where did you put the blue folder?",
     "segments": [{"pdf_page": 38, "lines": [17, 18]}],
     "reviews": [
       {"id": "R1", "reviewer": "Name", "date": "YYYY-MM-DD", "scope": "rows",
        "image_sha256": {"38": "<sha256 of the image read>"},
        "inspected": {"text": "match", "speaker": "match", "printed_page": "match", "line_numbers": "match"},
        "observed_text": "Q. All right. And where did you put the blue folder?",
        "bound_to": "<passage_binding_sha256 from a first verify run>"}
     ]}
  ]
}
```

- `segments` lists each PDF page the passage covers in order, with an inclusive printed line range of two positive whole numbers, first not after last; omit `lines` for a page without a line grid (cited by PDF page). A line range on a page with no line grid is cited by PDF page.
- A passage that crosses a page break must be continuous: each earlier segment ends on its page's last line and the next starts on its first line. Otherwise no page:line range is given; cite each part separately.
- The quotation must match whole words: `No` does not match inside `Nothing`, in the OCR, corrected, or observed text.
- A review is current when it is the last review not retracted and `bound_to` equals the passage's `passage_binding_sha256`. The binding covers the source, quotation, speaker, and for each segment the PDF page, line range, printed page and its status, line statuses, OCR text, corrected text, applied correction IDs (line and printed-page corrections), and any printed-in-original entries. Any change to these makes the review stale. A passage whose lines are not all in the line map, or whose segments' printed pages are not consecutive, is never given a page:line citation. PDF pages between two consecutive printed pages (an inserted exhibit) are allowed and noted.
- `scope`: `rows` (the cited rows with their margin numbers), `full_page`, `region` (another named area), or `footer_only` (the footer alone; never verifies text).
- `inspected`: each of `text`, `speaker`, `printed_page`, `line_numbers` is `match`, `mismatch`, or `not_inspected`. Missing means `not_inspected`.
- A review needs an `id`, and `image_sha256` must give a 64-character lowercase hex SHA-256 for every cited PDF page.
- A review with `retracts: "<review id>"` withdraws that review.
- Extra fields (for example `images_note`) are allowed and ignored.

## Corrections — `evidence-ingest-legal/transcript-corrections@1`

```json
{
  "schema": "evidence-ingest-legal/transcript-corrections@1",
  "entries": [
    {"id": "TC1", "source_sha256": "<sha256>", "pdf_page": 42, "line": 17, "field": "text",
     "ocr_reading": "IT", "confirmed_reading": "I", "kind": "ocr_error",
     "reviewer": "Name", "date": "YYYY-MM-DD", "image_sha256": "<sha256 of the image read>", "note": "why"},
    {"id": "TC2", "retracts": "TC1", "reviewer": "Name", "date": "YYYY-MM-DD", "note": "why"}
  ]
}
```

- Address a line by `line` (printed number) or by `row` (for a line with no citable number). `field` is `text`, `speaker`, `printed_line`, or `printed_page`.
- `ocr_error`: the first occurrence of `ocr_reading` on the line is replaced in the corrected view. `ocr_reading` must be on the line or the entry is reported as a problem and not applied.
- `printed_in_original`: the transcript itself prints the word that way; `confirmed_reading` must equal `ocr_reading`; the text is unchanged and the passage is flagged.
- `printed_line` with `confirmed_reading` sets that row's line number and status `visually_verified`. `printed_page` does the same for the page; its `ocr_reading` must equal the recorded value when there is one.
- Entries are applied in file order; a retraction removes the retracted entry. Nothing in the line map is edited.

## Name variants — `evidence-ingest-legal/name-variants@1`

```json
{
  "schema": "evidence-ingest-legal/name-variants@1",
  "variants": [
    {"canonical": "Okonkwo", "variants": ["OKONKWQ"],
     "confirmed_from": [{"source_sha256": "<sha256>", "pdf_page": 1, "note": "cover", "image_sha256": "<sha256>"}],
     "use": ["search", "flag"], "reviewer": "Name", "date": "YYYY-MM-DD"}
  ]
}
```

Used by `search` to expand a query and to mark hits found through a variant (`matched_by_variant`). Never applied to text.

## Verification report — `evidence-ingest-legal/transcript-verify@1`

`verify.json`: `inputs` (paths and SHA-256 of every lines, passages, and corrections file), `rules`, `correction_problems`, `status_counts`, `passages`.

Per passage: `citation_status` (`verified_page_line`, `verified_text_pdf_page`, `not_verified`, `unreviewed`, `invalid_passage`), `citation` (for example `38:17-18`, `38:25-39:2`, or `PDF p. 270`), `pdf_pages`, `quotation_found` (`ocr_text`, `corrected_text_only`, `not_found`), `speaker_verified`, `segments` (texts, statuses, corrections, `sic` entries), `review` (`authenticated: false`), `blocking`, `notes`, `passage_binding_sha256`.

`verify.md` is the readable form. Exit 0 only when every passage is verified; 4 otherwise; 2 on an input error.
