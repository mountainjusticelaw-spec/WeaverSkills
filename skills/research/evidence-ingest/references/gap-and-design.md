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

- **No fuzzy matching.** A one-word change must not match (`test_near_miss_is_not_matched`). Normalization only canonicalizes characters that do not change meaning (see `record-formats.md`).
- **Cited page only.** A quote found on another page is reported, not substituted.
- **Confidence never sets status.** Upstream scores are recorded with `upstream_confidence_used: false`.
- **Write-once records.** `ingest` refuses any existing path at `--out` (including a symlink) and builds the record in a temporary sibling folder that is renamed into place; `check` refuses existing output files and a symlinked output folder, and links each file into place without replacing anything. (0.1.0 claimed this but wrote outputs with `exist_ok` folder creation and could write through a symlinked folder.)
- **Standard library plus pypdf.** OCR uses the system `tesseract` and `pdftoppm` as separate programs, so no OCR Python stack is required.

## 0.2.0 repairs (from the PR #5 self-review)

| Finding in 0.1.0 | Repair |
|---|---|
| "Support established by human review" from an unauthenticated file field, not bound to the claim | Renamed `support_recorded`; `authenticated: false`; reviews bind to statement and quote hashes as well as passage, page, and source |
| Stored copy written then not used; record integrity checked only for page text | Exclusive write, re-hash before parsing, parse the stored copy; `extraction_id` (now covering coverage and `doc_id`) recomputed on load; stored-copy match reported |
| Duplicate sources and assertion IDs accepted; first loaded version won | Both refused; `--current` designates the current version; unresolved versions are an open issue |
| First occurrence of a repeated quote silently chosen | `ambiguous` until the citation names `occurrence` |
| NFKC, quote deletion, entity and backslash decoding equated different text | Removed (see THIRD_PARTY_NOTICES.md) |
| No processing limits | Worker process, per-page timeouts, kill and restart, recorded limits and enforcement |
| Native-text pages with images reported complete | OCR supplement layer; `images_not_covered`; `complete` false when images are not covered |

## Visual anchors (0.2.0)

Built from Tesseract TSV word boxes, which the OCR step already produced. Page text is assembled from those words, so offsets map to word boxes without aligning two separately generated texts. Native-text geometry is deferred: pypdf's visitor callbacks give text-matrix positions per text run, not per character, and turning those into reliable passage boxes needs font metrics; the lighter route (pdfplumber character boxes) adds a dependency that was not justified within this increment.

Research inputs named in the brief (`evidence_ingest.py.diff`, `ocr_bbox_notes.md`, a replacement `record-formats.md`, and a research report) were not available to this session: they were not among the session's attachments, the claude.ai Project, or the Dropbox AI skills folder. They were not inspected. The brief's list of their defects (corrupt diff, placeholder code, pixel/point confusion, substring alignment, column merging, no repeat handling, swallowed exceptions, geometry missing from identity, "Unchanged" placeholders) was used as a checklist of failure modes; each has a test or a design rule above.

## Baseline comparison and transcriptions (0.2.0)

Measured against the host's PDF reading on a blind synthetic matter (`sources/research/2026-10-31-evidence-ingest-baseline/README.md`): the model's visual reading of rendered pages was the most accurate extractor (38/38 key facts; Tesseract-based routes 30–33/38, with a silently dropped faint line, garbled handwriting, and a misread Bates number). evidence-ingest's measured value was in coverage (no silent loss of scanned pages or stamps on native pages), table-line preservation, and the evidence layer (ambiguity, version change, hashes, locations), not in recognition. Decision: keep visual reading as the primary reader for hard pages and record it (`transcriptions@1`) instead of forcing all text through Tesseract; compare readings and list disagreements on names and numbers. Citation checks rose from 7/10 to 10/10 on that matter. No new skill.

Bounds and corrections (pre-merge review, 2026-10-31): those figures come from one visual reading of one six-page synthetic matter, scored by the builder; the complete host workflows (Claude's pdf-reading skill when its rasterize step is followed, and the ChatGPT PDF workflow, which prefers rendered-page review) include visual reading, so evidence-ingest did not out-read them; its contribution relative to those workflows is the record and the checks. Citation classification measures location and ambiguity handling only, not whether a claim is true or a review authentic. The original name-and-number set comparison was replaced by word counts plus critical-word order after deterministic cases showed it missed negations, repeats, omissions, and swaps. Details: section 7 of the baseline record.

## 0.3.1 accounting repairs (2026-11-02)

Checked against `main` `9904b6bd4eb8fc77199a49349d68a988ed86baba` before the change. Two defects were reproduced, not inferred from old notes:

- A native-text page whose worker returned `images: null` still had `coverage.complete: true` and `image_coverage: unknown`. 0.3.1 lists those pages in `images_unassessed` and does not call coverage complete.
- `evidence-ingest-legal` searched only the primary text for Bates numbers. A supplement whose only production number was `SYNTH-000555` was reported `none`. 0.3.1 reports that number with `bates_layer: ocr_supplement` and blocks quotation readiness until the review confirms the page image. If the primary text and the supplement name different numbers, the page is `ambiguous` and neither is chosen.

`batch` is the public entrypoint for a set of paths. A mix of a valid PDF, `.txt`, `.bin`, and a corrupt `.docx` exits 3, lists every file, and stores the regular files' bytes. It does not extract non-PDFs. Record: `sources/research/2026-11-02-evidence-ingest-0.3.1/README.md`.

## 0.3.0 repairs (engineering memo of 2026-11-01)

An independent technical review of 0.2.0 at `1eace28` (synthetic documents only) found four defects in what a later gate may conclude and one cleanup gap. Repairs keep the architecture; no rewrite. Old/new demonstrations and test runs: `sources/research/2026-11-01-evidence-ingest-0.3.0-repairs/README.md`.

| Finding in 0.2.0 | Repair |
|---|---|
| R1. A review bound to passage text followed identical words to another occurrence (different context) and stayed current | `location_sha256` over a readable `review_location` (doc, source, extraction, page, layer, view, offsets, passage binding, transcription file); `check` emits `review_binding`; a review without it is stale. A new extraction of the same PDF also needs a new review (conservative by design) |
| R2. The legal gate trusted the check report's `stored_copy_matches`; a stored original changed or removed after the check still passed | The gate re-hashes the stored original (path inside the folder, no symlink), recomputes `extraction_id`, re-hashes primary and supplement text, and re-hashes corrections and transcription inputs on every run |
| R3. A wrong `doc_id` on a correct hash produced only `doc_id_note` and a ready pin cite with the wrong label; blank `doc_id` and boolean `page` were accepted | `doc_id_mismatch` blocks before matching; the gate re-checks the label against the loaded record; blank or missing `doc_id` and boolean `page` are `incomplete_citation` |
| R4. The gate iterated citations only; an uncited assertion produced no row, and an empty report exited 0 | `assertion_issues` in `gate.json`, visible rows in `gate.md`; exit 4 unless every assertion is cited, a citation exists, and every row is ready |
| R5. `_kill_tree` returned when the group leader had exited, so a descendant holding the captured pipes kept the run waiting for the 10-second cleanup | POSIX kills the process group even after the leader exits. The 0.2.0 test's `/proc/<pid>/status` lookup was invalid in a PID namespace with a host-mounted `/proc` (it read an unrelated process); it was removed and the elapsed-time bound kept. That earlier failure was a test portability error, not an observed surviving child |

The gate mirrors the core's identity algorithm instead of importing the core, so the two packages stay independently installable; parity tests cover extraction@1 and @2. Follow-ups not done here: `partially_supported` semantics beyond "not ready"; broader malformed-input hardening; Windows descendant cleanup.

## 0.3.2 quote conflicts at the gate (2026-11-04)

`evidence-ingest-legal` 0.3.2 recomputes word differences and uncertain spans from the verified page text and transcription files. It does not trust `layer_comparison` in the check report. A declared uncertain span inside the quote, including a one-character word, or a word the quote contains that one reading has and the other lacks, is listed on `reading_conflicts` and blocks until `verified_against_image` is true. The conflict stays on the row after confirmation, including in `gate.md` when another reason still blocks the citation. A disagreement on another layer, or on words outside the quote, does not attach to the citation. Order-only flags are not treated as a conflict, because column and table reflow produces them without changing the words. The core package stays 0.3.1.

## 0.3.1 legal Bates supplement (2026-11-04)

The rule kept when merging `main` `65d6211` is the one in the accounting section above. A number found only in the OCR supplement is `found` with `bates_layer: ocr_supplement` and blocks quotation readiness until `verified_against_image` is true. If the primary text and the supplement do not name the same number, the page is `ambiguous` and neither is chosen. Several numbers only in the supplement stay `ambiguous`. A stamp the core never OCR'd is still missed. The primary-wins behavior previously on `main` (`0dde525`), which kept a unique primary-layer number and left a native quotation ready, is not the rule. The core package is 0.3.1.

## Not done

Audio, video, email, office formats, table structure, native-text word boxes, cross-page quotes, and any model-driven assertion extraction.
