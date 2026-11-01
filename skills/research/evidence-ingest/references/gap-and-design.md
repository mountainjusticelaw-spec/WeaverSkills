# Gap and design record

Load this file when changing the method or scripts. It records why the package works the way it does. Dated 2026-10-31.

## Demonstrated gap

Before this package, WeaverSkills had no document-ingestion capability (no skill, script, engagement, or candidate on `main` at `885b53747992622e32a119d3c7fe58d9487e7ed8` or on the three other remote branches). The general PDF-reading guidance available to agents decides "scanned or not" for a whole document and then concatenates per-page text.

Probe (test `BaselineGap` in `tests/test_evidence_ingest.py`) on `evals/fixtures/mixed_scan.pdf`, a three-page synthetic file whose page 1 has a text layer, page 2 is a scanned image, and page 3 is an image with no text:

- `pdffonts` lists embedded fonts, so the document is treated as text-based.
- Concatenating `extract_text()` over all pages returns only page 1. The scanned page's sentence ("Pressure gauge G-3 read 42 psi after restart.") is absent, and nothing records that pages 2 and 3 produced no text.
- A citation to page 2 is then indistinguishable from a fabricated one, and there is no hash, page offset, or extraction version to tie any quote to.

The gap: no page-accounted, hash-anchored extraction record, so silent page loss and unverifiable citations are possible.

## What this package adds

1. Original bytes preserved (read-only copy named by SHA-256) before parsing.
2. One record per page, always: `extracted`, `empty`, `failed`, or `not_extracted` with a reason. OCR only where native text is unusable, and only if the tools exist; otherwise the precise missing prerequisite is recorded.
3. Tool versions and configuration in the record and in the extraction ID.
4. Line segments with offsets and hashes so passages are addressable.
5. Three separate citation results: existence, passage match, factual support. Support only from a named human review bound to a passage hash.
6. Corrections as a separate layer that must quote the raw text.
7. Source-version awareness: citations pin a source hash; new versions are new records; old reviews go stale.

## Candidate comparison (inspected 2026-10-31)

Full inspection notes: `sources/research/2026-10-31-evidence-ingest-candidates.md` in the WeaverSkills repository.

| Candidate | Revision | License | Relevant part | Decision |
|---|---|---|---|---|
| contextgem | `c4810412cdb6648c38d114d152711a18a989c7ea` | Apache-2.0 | LLM selects paragraph or sentence IDs; extracted item text is the source unit's raw text | Pattern adopted (citations point at source units; passage text comes from the record). Library not used: needs LLM calls (litellm, openai) and network |
| exculpata | `bd9fb6156fce7dfd571699cc1d848501a35476df` | Apache-2.0 | Per-page pypdf extraction with image-coverage evidence; `needs_ocr` state; references carry source version and excerpt digest; assertion review status separate from support | Patterns adopted. Code not reused: tightly coupled to a FastAPI workbench and store |
| docuchat.app | `f37a93ec344d93c5d456c84ad954942687779be2` | MIT | `pipeline/verifier.py` mechanical substring check with a normalized-to-raw offset map | Normalizer adapted (see THIRD_PARTY_NOTICES.md). Its "verified" label for a substring match is not adopted |
| CiteOrDie | `09be59a56666ea52bb7a6570617df36f3cbaf45c` | MIT | Four-step matcher: exact, similarity ≥0.85, substring, keyword overlap ≥0.70 | Rejected as a pattern: similarity and keyword fallbacks can bind a claim to text that does not say it. Kept as a counter-example |

## Design choices

- **No fuzzy matching.** A one-word change must not match (`test_near_miss_is_not_matched`). Normalization only removes or canonicalizes characters.
- **Cited page only.** A quote found on another page is reported, not substituted.
- **Confidence never sets status.** Upstream scores are recorded with `upstream_confidence_used: false`.
- **Write-once records.** `ingest` refuses an existing record folder; `check` refuses existing output files.
- **Standard library plus pypdf.** OCR uses the system `tesseract` and `pdftoppm` as separate programs, so no OCR Python stack is required.

## Not done in this slice

Audio, video, email, office formats, table structure, bounding boxes for visual highlighting, cross-page quotes, OCR on mixed text-and-image pages, and any model-driven assertion extraction.
