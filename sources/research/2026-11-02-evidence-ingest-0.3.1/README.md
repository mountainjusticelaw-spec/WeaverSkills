# evidence-ingest 0.3.1: accounting repairs — 2026-11-02

**Verified** on this checkout before the change, then re-checked after it. Synthetic fixtures only. This is script-level regression evidence by the same session that made the change. It is not an independent evaluation (B-050 stays open) and it says nothing about field accuracy, diarization, or a multimedia processor outside this repository.

## Where this work lives

The assignment named `https://github.com/mountainjusticelaw-spec/WeaverLawOS_EvidenceProcess`. **Verified:** that repository is not visible to this session (`gh repo view` and `git ls-remote` both returned not found on 2026-11-02). The processor in this checkout is `skills/research/evidence-ingest` plus the optional `evidence-ingest-legal` adapter. Audio, video, email, spreadsheets, and office files are not extracted. `batch` now records them as unsupported instead of omitting them.

`main` at the start of the work was `9904b6bd4eb8fc77199a49349d68a988ed86baba` (PR #10, evidence-ingest 0.3.0). Working tree clean. The open development PR for 0.3.0 had already merged. Open PRs at that time were #8, #11, and #12; none of them is this change.

## Baseline (before the change)

Recorded on the same machine that ran the later tests.

| Item | Value |
|---|---|
| Commit | `9904b6bd4eb8fc77199a49349d68a988ed86baba` |
| Python | 3.12.3 (`/home/ubuntu/.venvs/weaverskills-evidence-ingest`) |
| pypdf | 6.21.4 (the requirements file is a range, `pypdf>=6.0,<7`, not a hash lock) |
| PyYAML | 6.0.3 (system user site, used by `scripts/validate.py`) |
| tesseract | 5.3.4, leptonica 1.82.0 |
| pdftoppm | 24.02.0 |
| ffmpeg / ffprobe | 6.1.1-3ubuntu5 (present; the skill does not call them) |
| Host | Linux 6.12.94+, x86_64, 4 CPUs, 15 GiB RAM reported by `free` |
| Commands | `REQUIRE_OCR=1 python3 -B -m unittest discover -s tests -v` in each package, using the venv interpreter |

| Suite | Result |
|---|---|
| evidence-ingest | 90 tests, OK, 19.110s |
| evidence-ingest-legal | 33 tests, OK, 6.383s |
| `scripts/validate.py` and `scripts` unit tests | NOT_RUN at baseline; run after the change |

Historical claims that were re-checked against this code, not taken from old counts:

| Claim | Result on `9904b6b` |
|---|---|
| Legal gate recomputes support and rejects a changed record | **Verified still fixed.** Gate re-hashes the stored original, extraction id, page text, corrections, and transcriptions. Tests include `test_r2_stored_original_replaced_after_check_is_refused_at_gate_time`. |
| False success when an image count cannot be read | **Verified still broken** before this change. Forcing the worker to return `images: null` on `memo_v1.pdf` produced `coverage.complete: true` and `image_coverage: unknown` on all three pages. |
| Bates number only in the OCR supplement | **Verified still broken** before this change. Primary text without a production number and a supplement containing `SYNTH-000555` produced Bates status `none`. `load_extraction` did not keep supplement text. The legal skill's own limitation said this. |
| Real `stamp_scan.pdf` supplement | **Verified.** Tesseract on this host read both the logbook line and `SYNTH-000777`, which is also in the native text. Searching the supplement does not change that page's chosen number when the layers agree. |
| Media engine, speaker, stream clock, ASR resume, checkpoints, diarization | **Not present** in this repository. Not a regression of a fix here. NOT_RUN. |
| Dependency lock with hashes | **Still a range pin.** Not changed in this increment. |
| Independent accuracy, performance, and release acceptance | **Still open** (B-050). NOT_RUN. |

## What 0.3.1 changes

1. An extracted or empty page with `image_coverage: unknown` is listed in `coverage.images_unassessed` and `coverage.complete` is false. The ingest command exits 3.
2. Bates search reads the primary text and the OCR supplement. One confirmed number found only in the supplement is reported with `bates_layer: ocr_supplement` and blocks the legal gate until `verified_against_image` is true. Different numbers in the two layers are `ambiguous`; neither is chosen.
3. `batch` writes `evidence-ingest/batch@1`. Exit 0 only when every input is a PDF with complete extraction coverage. `.txt`, `.bin`, and a non-PDF `.docx` are `unsupported` and their bytes are stored. A corrupt `%PDF-` file is `failed`. Symlinks are not followed or hashed. A retry refuses an existing output folder.

Extractor version `0.3.1` is part of `extraction_id`. A new ingest does not reuse a 0.3.0 id. Records already written with 0.3.0 still load. The legal gate does not require a re-ingest to see a supplement that 0.3.0 already wrote.

Non-PDF formats are still not extracted. That is recorded on each batch item. It is not a claim that spreadsheets, email, audio, or video are supported.

## After the change

Same venv, same OCR tools, `REQUIRE_OCR=1`. Commands were run from the package directories with `python -B -m unittest discover -s tests -v`, then `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` from the repository root, then `python3 -B tests/mutation_check.py` from the core package.

| Check | Result |
|---|---|
| evidence-ingest | 96 tests, OK, 19.443s |
| evidence-ingest-legal | 35 tests, OK, 6.973s |
| `scripts/validate.py` | OK |
| repository unit tests | 67 tests, OK |
| mutation check | 23 unique planted defects, 26 defect-and-target-test checks, survivors 0 |

Script hashes at the time of those runs (the research note and the result write-ups are not part of these hashes):

| File | SHA-256 |
|---|---|
| `skills/research/evidence-ingest/scripts/evidence_ingest.py` | `b136772b721428912d73ea0da3ca723bc950699f23f74bc7ea5024709c2d05fb` |
| `skills/research/evidence-ingest-legal/scripts/legal_gate.py` | `af74a55020440b18ac8b0d828517d7af387df27b61e131762f670957bcb5f916` |

The two new mutants were killed: dropping `images_unassessed` from the completeness check made ingest exit 0 (`AssertionError: 0 != 3`); forcing the batch manifest's `complete` flag to true did the same on the mixed TXT + BIN + corrupt DOCX case.

## Merge with main (2026-11-04)

`origin/main` was `65d62116eef994ea5daee71ee7110e28efd53ff3`. That history includes `0dde525`, where `evidence-ingest-legal` 0.3.1 kept a unique primary-layer Bates number when the supplement contained other matches and left a native quotation ready when the only number was in the OCR supplement. This merge keeps the rule in "What 0.3.1 changes" item 2. The main checks were rewritten to that rule: an extra supplement match makes the page `ambiguous`, and a supplement file that holds the only number blocks until `verified_against_image`. Re-run: 39 legal tests, OK, 8.447s, `REQUIRE_OCR=1`, same venv.

## Still open

- B-050: no independent run of `evals/cases.md`. Core E13 and legal E9 were added and not run by an agent.
- B-054: installed copies are still 0.2.0. Refreshing them is Tier 2.
- B-055: transcription or OCR disagreement at the gate, `partially_supported`, broader malformed-input errors, and Windows descendant cleanup are not done.
- No checkpoint, ASR, diarization, spreadsheet, or email extractor exists here. `batch` does not pretend otherwise.
- `scripts/requirements.txt` for the package remains `pypdf>=6.0,<7` without hashes. The run above used 6.21.4.
- Python 3.12.3 was tested. The 0.3.0 record's 3.13.18 run was not repeated. Windows and macOS were NOT_RUN.
