# Results — evidence-ingest

**Status: structurally checked. No behavioral evaluation of the SKILL.md instructions has been run.** The runs below test the scripts, by their builder. They are regression evidence, not an evaluation under the firm's evaluation standard (no independent judge, no agent run against `evals/cases.md`).

## 0.4.1 script regression tests — 2026-12-30

Builder-run, daily skill review (`reviews/daily/2026-12-30.md`); no change to `scripts/evidence_ingest.py` (extractor 0.3.1). 0.4.1 raises the pypdf floor to 7.4.2 and adds boundary case E14.

| Environment | pypdf | tesseract | pdftoppm | Result |
|---|---|---|---|---|
| Isolated venv, Python 3.13.18, `REQUIRE_OCR=1` | 7.4.2 | 5.3.4 (eng) | 24.02.0 | 96 tests, OK, 27.2s |

`tests/mutation_check.py` on the same venv: 26 mutant checks killed, survivors and setup errors 0. This is the first recorded run of the package tests under pypdf 7 with OCR required. pypdf 7.3.1, 7.4.0, 7.4.1 and 7.4.2 list security fixes in text extraction and stream decoding (pypdf `CHANGELOG.md` on `main`, read 2026-12-30): CMap/`/ToUnicode` work limits, no stored encoded stream data for text extraction, and ASCII85 memory limits.

Not evaluated: no agent has run `evals/cases.md`; E13 and E14 are unrun (B-050).

## 0.3.1 script regression tests — 2026-11-02

Builder: this session, which also made the 0.3.1 changes. Baseline on `main` `9904b6bd4eb8fc77199a49349d68a988ed86baba` was 90 core tests and 33 legal tests, both OK, and it reproduced two defects (unknown image count treated as complete; Bates only in the OCR supplement reported absent). Record: `sources/research/2026-11-02-evidence-ingest-0.3.1/README.md`.

| Environment | pypdf | tesseract | pdftoppm | Result |
|---|---|---|---|---|
| Isolated venv, Python 3.12.3, `REQUIRE_OCR=1` | 6.21.4 | 5.3.4 (eng) | 24.02.0 | 96 tests, OK, 19.443s |

Added: `coverage.images_unassessed` blocks `complete` and the ingest exit code; `batch` on a valid PDF exits 0 and preserves bytes; a mix of that PDF, `.txt`, `.bin`, a corrupt `.docx`, and a corrupt `%PDF-` file exits 3 with every item listed; symlink, directory, and fifo are not followed; a second batch into the same folder exits 2 and leaves the manifest unchanged.

Targeted mutation check: 23 unique planted defects, 26 defect-and-target-test checks, survivors 0. Added for 0.3.1: unknown image count ignored; batch manifest forced complete.

`python3 scripts/validate.py` OK. `python3 -m unittest discover -s scripts -p "test_*.py"` 67 tests OK.

Not evaluated: no agent has run `evals/cases.md`. E13 was added for 0.3.1 and is unrun (B-050). Non-PDF formats are accounted for and not extracted. No hash-locked dependency file was added.

## 0.3.0 script regression tests — 2026-11-01

Builder: Claude (Opus 5.5), cloud session, which also built 0.2.0. Repairs R1–R5 from the owner-supplied engineering memorandum of 2026-11-01 (review binding to exact location, blocking `doc_id_mismatch`, citation type checks, process-group cleanup after leader exit); details and old-versus-new demonstrations in `sources/research/2026-11-01-evidence-ingest-0.3.0-repairs/README.md`.

| Environment | pypdf | tesseract | pdftoppm | Result |
|---|---|---|---|---|
| Isolated venv, Python 3.13.18, `REQUIRE_OCR=1` | 6.21.4 | 5.3.4 (eng) | 24.02.0 | 90 tests, OK |
| System Python 3.13.18, `REQUIRE_OCR=1` | 6.17.0 | 5.3.4 (eng) | 24.02.0 | 90 tests, OK |
| System Python, PATH without tesseract and pdftoppm | 6.17.0 | absent | absent | 90 tests, OK, 10 skipped (OCR) |

Targeted mutation check: 21 unique planted defects, 24 defect-and-target-test checks, all caught by assertions (four added for 0.3.0). The 0.2.0 process-cleanup test's `/proc/<pid>/status` lookup was removed: in a PID namespace with a host-mounted `/proc` it reads an unrelated process (memo R5); that lookup never established a surviving child. It passed on this host before and after the change.

Not evaluated: no agent has run `evals/cases.md`; T8–T9 and E9–E12 were added for 0.3.0 and are unrun (B-050).

## 0.2.0 pre-merge review update — 2026-10-31

Changes after the review of `d6dd3ee`: transcription reader fields are reduced to name, kind, and date and marked `identity_authenticated: false`; the reading comparison now uses word counts over all words plus the order of numbers, negation words, and capitalized words, per machine layer (the earlier set of names and numbers missed negations, repeats, omissions, swaps, and substitutions). OCR tools now get their resource limits through a small exec wrapper instead of `preexec_fn`, which Python documents as unsafe when the parent has threads. Core tests: 78 OK (system Python 3.13.18, pypdf 6.17.0, tesseract 5.3.4, pdftoppm 24.02.0). Targeted mutation check: 17 unique planted defects, all caught by assertions (19 defect-and-target-test checks, because two defects each have two target tests). Added in this update: set-based comparison, no order check, reader fields passed through, tool limits not applied; the earlier name-and-number defect was retired with the function it targeted. Known blind spot, pinned by `ReadingComparison.test_known_blind_spot_lowercase_words_trading_places`: lowercase words trading places are not detected.

The section below records the state at `7d660fa` and is kept as history. Its test counts are correct for that commit; its mutation figure was corrected on 2026-11-01 (see the note in that section).

## 0.2.0 script regression tests — 2026-10-31

Builder: Claude (Opus 5.5), cloud session. Same command as below.

| Environment | pypdf | tesseract | pdftoppm | Result |
|---|---|---|---|---|
| Session system Python 3.13.18 | 6.17.0 | 5.3.4 (eng) | 24.02.0 | 67 tests, OK |
| Isolated venv (only `scripts/requirements.txt`) | 6.21.4 | 5.3.4 (eng) | 24.02.0 | 67 tests, OK |
| System Python, PATH without tesseract and pdftoppm | 6.17.0 | absent | absent | 67 tests, OK, 9 skipped (OCR) |
| Same, with `REQUIRE_OCR=1` | 6.17.0 | absent | absent | fails at import, as intended |

New fixtures (`evals/fixtures/make_fixtures.py`): `stamp_scan.pdf` (a native-text production stamp over a scanned body) and `geometry.pdf` with `geometry_expected.json` (two-column page with a repeated line; a `/Rotate 90` page with an offset CropBox; a page with a nonzero MediaBox origin and smaller CropBox). Expected word boxes come from the drawing code, not from the code under test. Measured worst disagreement between OCR word boxes and drawn boxes: 1.85 pt (display and user space); tests allow 3 pt.

Targeted mutation check (`python3 -B tests/mutation_check.py`): 14 unique planted defects (16 defect-and-target-test checks), each reintroducing one defect; for each, the unmutated copy passes the target test and the mutated copy fails it with an AssertionError. All 14 were caught: r90 mapping (2 tests), pixel scale from nominal DPI, no column split, first occurrence wins (2 tests), review not bound to claim, images ignored in completeness, NFKC restored, render MediaBox instead of CropBox, no output preflight, coverage outside identity, page timeout ×10, kill only the direct child (caught by elapsed time, not by the grandchild check), transcription comparison blind, transcription outranking extracted text. (Corrected 2026-11-01: this paragraph first said "15 mutants"; the script at `7d660fa` defines 14 planted defects. The first 0.2.0 commit, `5676467`, defined 12, earlier reported as 13.)

Baseline comparison against the host's PDF reading, including the model's visual reading of rendered pages, on a blind synthetic matter: `sources/research/2026-10-31-evidence-ingest-baseline/README.md` in the WeaverSkills repository. Builder-run; one seed; downstream agent work not tested. It led to the transcriptions layer (method step 4).

The 0.1.0 results below are kept as history. Their mutation note was not re-run and is superseded by the check above.

## 0.1.0 script regression tests — 2026-10-31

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

## Walkthrough (0.1.0 records) — 2026-10-31

`evals/results/2026-10-31-walkthrough/` holds the transcript of a CLI run over the fixtures (`transcript.txt`), the resulting `check.json` and `check-report.md`, and the extraction records for `mixed_scan.pdf` with OCR on and off. Observed: exit codes 0 (complete), 3 (`--ocr off`, partial), 4 (open issues); OCR mean confidence 94.9 on the scanned page; the OCR text read "(Scanned page)" where the image says "(scanned page)", an example of why OCR text needs image checks.

## Codex installation and private-document canary — 2026-11-01

Codex independently exercised the installable package at historical commit `7d660fa` in the ChatGPT Work runtime. The exact client document, its text, identifying filename, matter name, and hash are excluded from this repository.

- Core regression suite: 67 tests, OK (Python 3.12.14, pypdf 6.10.0, tesseract 5.3.4, pdftoppm 26.05.0).
- Targeted mutation suite: 16 of 16 defect-and-target-test checks passed (14 unique planted defects at `7d660fa`), all caught; zero survivors or setup errors.
- Private four-page compound PDF: all requested pages produced OCR layers; the second run reproduced the same source hash, page methods, coverage result, and per-page OCR confidence values as the first.
- Visual review identified different document components and dates within the PDF, so the migration adapter correctly held it for compound-document split/duplicate review instead of treating the PDF as a single filing.
- The personal-skill validator rejected the unsupported `compatibility` frontmatter key. Both package headers were corrected to the supported `name` and `description` schema.

This is operational canary evidence for `7d660fa`, not B-050, not a consuming-agent A/B evaluation, and not a behavioral evaluation of the later pre-merge head. No client bytes or extracted client content were committed.
