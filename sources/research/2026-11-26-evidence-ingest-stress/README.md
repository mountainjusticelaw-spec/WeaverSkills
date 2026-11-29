# Evidence-ingest stress audit — 2026-11-26

Synthetic inputs only. The packages under test were not modified. This note records what this session ran and what it did not run.

Rerun from the repository root with the interpreter that has pypdf. The PDF worker is `sys.executable -I`, so the default `python3` (PyYAML only) cannot run the probes:

```
.venv/bin/python -B sources/research/2026-11-26-evidence-ingest-stress/stress_25.py
```

The harness exits 2 when that interpreter cannot import pypdf in isolated mode. The recorded run used `/tmp/ei-venv`, which meets the same requirement. Exit code 1 is the two product findings.

**Judge.** This session is not an independent judge under `foundation/EVALUATION.md`. It reconciled the Bates rule on the branch that became PR #13. A builder's measurements do not make either package `evaluated`. Separate-model reviewers were not available: Claude Opus 5.5, GPT-5.6 Sol, and Gemini 4 Argon were rejected for weekly usage, and Claude Fable 5.2 was rejected until its data-retention policy is acknowledged. Those models were not retried and were not replaced.

**Disposition.** Suitable for continued synthetic development under the existing supervised limits. Not a production acceptance. Catalog status stays `structurally-checked`. Installed ChatGPT Work copies stay the 0.2.0 copies in decision 0006. Decision 0007 approves a refresh only to the 0.3.1 trees at `6e173f8` and does not cover legal 0.4.1. This session did not copy either skill into ChatGPT Work. B-050 stays open.

Overall risk for continued synthetic work: **Medium**. The gate will run a caller-supplied regular expression with no time limit. One non-integer image value is classified as "no images." Neither defect is a path the current PDF worker takes on its own.

## Pin

| Item | Value | Class |
|---|---|---|
| Commit | `38bdf74543b511634c72897b047e3bf2aa98b9d5` (`origin/main` at measurement) | Source Verified |
| `evidence_ingest.py` blob | `87ad5657d0f97d6217fcaa0bcb06e2bda1997515` | Source Verified (git blob matches working tree) |
| `legal_gate.py` blob | `483f3cf6c1e18ea35fca9d6fc250b5719e668e35` | Source Verified |
| `transcript.py` blob | `ea856090b598d5e874fe4e5fcc8fcc8685085ac7` | Source Verified |
| Core extractor version | `0.3.1` (`EXTRACTOR_VERSION` and catalog) | Source Verified |
| Legal catalog version | `0.4.1` | Source Verified |
| `legal_gate.py` reported version | `0.3.2` (stated in `evals/cases.md` as unchanged) | Source Verified |
| `transcript.py` reported version | `0.4.0` | Source Verified |
| Python | 3.12.3, venv `/tmp/ei-venv`, pypdf 7.1.1 | Independently Measured |
| OCR tools present | tesseract 5.3.4, pdftoppm 24.02.0 | Independently Measured |
| When | 2026-11-26, about 4:26 AM Eastern | Independently Measured |
| Commit signature | RSA signature present; `git verify-commit` could not check it (`No public key`, key `B5690EEEBB952194`) | Unverified |

The probes call the package functions. They are not a reimplementation. Raw unittest output is `stress_25.log` in this folder. The harness is `stress_25.py`. It is not named `test_*.py` under a package `tests/` directory, so CI does not collect it. Exit code 1 is the two contract failures below.

## What was re-run

| Command | Result | Class |
|---|---|---|
| `skills/research/evidence-ingest` unittest discover, venv, OCR tools present | 96 tests, OK, 21.945s | Independently Measured |
| `skills/research/evidence-ingest-legal` unittest discover, same interpreter | 93 tests, OK, 8.183s | Independently Measured |
| `python3 scripts/validate.py` | OK, after removing a `__pycache__` the probes had written | Independently Measured |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | 268 tests, OK, 8.271s | Independently Measured |
| GitHub check runs on the pinned commit, run `45790504408` | `validate`, `packages`, `packages-ocr`, and `imported` concluded success (started 4:16 AM Eastern, finished by 4:17 AM Eastern) | Source Verified metadata. Not Independently Measured outcomes |
| Catalog status `structurally-checked` | The label in `catalog.json` | Developer Reported until this re-run; the re-run covers the structural suites only |

## Findings

### F-1 — A boolean false image count is treated as no images

- Severity: Low. Priority: P2.
- Evidence: Independently Measured.
- Observed: forcing every worker page reply to `images: False` on `memo_v1.pdf` stored `image_coverage: "none"`, `coverage.complete: true`, `images_unassessed: []`. Probe S08 expected `unknown` and `complete: false`. The other image values in that probe matched the written rule: `None` is unknown and not complete; integer `0` is none and complete; `True`, `-1`, and `"2"` are `not_covered` and not complete.
- Why: coverage uses `not images` and then `images == 0`. In Python `False == 0`, so a boolean false takes the "no images" branch. The worker itself returns `len(page.images)` or `None`.
- Impact: a hand-edited record or a future worker that emits JSON `false` can report extraction complete without an image count. Ordinary pypdf extraction does not do this.
- Remediation: treat "no images" as `type(images) is int and images == 0`, the same strict integer test the citation checker uses for page numbers. Any other missing count is `unknown` and blocks `complete`.

### F-2 — A caller-supplied Bates pattern has no time limit

- Severity: Medium. Priority: P1.
- Evidence: Independently Measured.
- Observed: `bates_for_extraction(..., pattern=r"(a+)+$")` on a near-miss (`"a" * n + "!"`). Status `none` when it returned. Times: 22 characters of `a` then `!` in 0.255s, 24 in 0.972s, 26 in 3.834s. Probe S23 kills the 29-character case (`"a" * 28 + "!"`) at 1 second, the same bound as acceptance target 2. A string of only `a` matches immediately and is not the expensive case. Prefixes are `re.escape`d; S23's `SYNTH.` prefix did not match `SYNTHX0001234` and did match `SYNTH.0001234`.
- Impact: the pattern is an argument, not text taken from the PDF. Document text alone cannot select it. A caller, config file, or wrapper that passes an untrusted pattern can hold the process. Growth was about four times per two extra characters on this pattern.
- Remediation: reject or wrap caller patterns with a deadline and raise `GateError` when the deadline trips. Keep `re.escape` on prefixes.

### F-3 — The transcript tool still reports 0.4.0

- Severity: Low. Priority: P2.
- Evidence: Source Verified.
- Observed: catalog `evidence-ingest-legal` is `0.4.1`. `transcript.py` sets `VERSION = "0.4.0"` and prints that string on verify output. `legal_gate.py` sets `VERSION = "0.3.2"`. `evals/cases.md` says the gate version is intentionally still 0.3.2. `STATUS.md`'s research row still describes legal 0.3.2. The catalog row is the newer identifier.
- Impact: a verify report and `STATUS.md` can be read as an older package than the catalog entry for this commit.
- Remediation: set `transcript.py` `VERSION` to `0.4.1` on this commit. Acceptance target 3 is unmet until that string matches the catalog. The mismatch is not deferred to a later behavior change. Leave the gate string at 0.3.2, which `evals/cases.md` documents as intentional, and update the `STATUS.md` research row to 0.4.1. This audit does not edit `transcript.py`.

### F-4 — The two skills declare no instruction-size budget

- Severity: Low. Priority: P2.
- Evidence: Independently Measured sizes; Source Verified that no budget is declared.
- Observed bytes: `evidence-ingest/SKILL.md` 14,033; `references/record-formats.md` 25,025; `references/gap-and-design.md` 13,878; `evidence-ingest-legal/SKILL.md` 12,709; `references/transcript-formats.md` 8,553. The four foundation files a session is told to read first total 33,726 bytes (`FOUNDATION.md` 16,499, `AUTHORIZATION.md` 3,121, `EVALUATION.md` 5,475, `OPERATING.md` 8,631). No byte or token budget is stated in those files.
- Impact: startup cost is unbounded by the texts themselves. This does not change extraction or gate results.
- Remediation: set an explicit budget for the mandatory files and keep the long references on demand.

## Probe results

Expected behavior is the written contract in the two `SKILL.md` files and `references/record-formats.md`. A pass means the code matched that contract on the synthetic input.

| Probe | Result |
|---|---|
| S01 Mixed batch: real PDF, PDF bytes in a `.txt`, missing `%PDF-`, empty, missing path, directory, symlink, fifo, encrypted, corrupt, oversized | Pass. Counts sum to 11. `complete` false. Symlink not followed. Second batch into the same folder raised and left the manifest bytes unchanged |
| S02 Two hardlink names for one file | Pass. Two extractions, same sha, batch complete |
| S03 `doc_id` containing a newline and backticks | Pass. JSON loaded. Coverage flag not taken from the name |
| S04 Pages `1,3,999` on a 3-page memo | Pass. Page 2 not extracted, 999 out of range, not complete |
| S05 `max_pages` 1 | Pass. Later pages kept and not complete |
| S06 `max_seconds` 0 | Pass. Not complete; a page recorded `time_budget_exhausted` |
| S07 Unknown image count on page 2 only | Pass. `images_unassessed == [2]`, not complete |
| S08 Image-count types | Fail on `False` only (F-1). The other five values matched |
| S09 One blank page | Pass. Images `0`, status `empty`, `complete` true. `complete` does not mean the page had words. Recorded by a separate one-page probe as well as S09 |
| S10 Page text at the character limit and one over | Pass. At the limit extracted; one over failed that page |
| S11 One partial PDF and one complete PDF in one batch | Pass. Counts 1 and 1, batch not complete |
| S12 Twenty-five copies | Pass. Requested 25, extracted complete 25, indexes 1..25. Elapsed 2.801s for that one run |
| S13 Symlink and fifo | Pass. The worker process returned within 5s and is killed if it does not. Both items failed. The output folder contains only `manifest.json`; no extraction directory and no partial batch directory remain |
| S14 Page text with a 12-backtick run | Pass. Report fence stayed outside the run. Coverage stayed a structural flag |
| S15 Forty citations, one fabricated | Pass. Thirty-nine exact and unreviewed; the fabrication `not_found` |
| S16 Non-integer pages, including `True` | Pass. `True`, `1.0`, `"1"`, `1.5`, and `None` are incomplete. `0` and `-1` are out of range |
| S17 Wrong `doc_id` | Pass. Mismatch, not ready, record label not substituted into the pin |
| S18 Two loaded versions | Pass. Blocked until `--current` names one sha; then the reviewed quote was ready |
| S19 Supplement-only Bates | Pass. String `"true"` and integer `1` did not confirm. Boolean `True` did. Two different supplement numbers stayed ambiguous and chose neither |
| S20 `SYNTH-000001` and `SYNTH 000001` | Pass. Ambiguous, `bates` null. Same digits, different separators, neither chosen |
| S21 Prefixes `SYN` and `SYNTH` | Pass. `SYNTH-0001234` was not confirmed as `SYN`. Order of the prefix list did not change the candidate set |
| S22 Several numbers versus one shared number | Pass. Extras stayed ambiguous. One number in both layers was `found` / `both` |
| S23 Literal prefix and caller pattern | Fail. The escaped prefix assertions passed. The 29-character near-miss did not return within 1 second |
| S24 Tampered supplement; one ready row and one uncited assertion | Pass. Ready row stayed ready, `gate_passed` false, tamper raised a hash mismatch |
| S25 Reading conflict | Pass. A changed word blocked until `verified_against_image` was boolean `True`, and the conflict stayed listed after that. Deleting `layer_comparison` from `check.json` did not clear it. Order-only reversal did not block. Uncertain `or` did not fire inside a longer word |
| S26 Transcript page:line | Pass. A search hit's citation text starts with `not verified`. An unreviewed passage is `unreviewed`. A bound review of line 17 is `verified_page_line` `38:17`. `footer_only` is `not_verified`. A retracted review drops out. An `inferred_spacing` line is not `verified_page_line` |

## Engineering baselines

Not capacity, not an SLA, not production RPS. One process on this host.

Warmed sequential ingest of `memo_v1.pdf` (24,471 bytes), one discarded warmup (0.1213s), then 7 runs: mean 0.1142s, median 0.1115s, p95 0.1237s, p99 0.1268s, variance 0.000032 s². Samples: 0.1276, 0.1114, 0.1101, 0.1147, 0.1115, 0.1132, 0.1109.

Four of those ingests started together finished in 0.1163s wall time, none still running, no errors.

One ingest, `resource.getrusage`: parent max RSS 29,432 KB after the call (23,200 KB before), child max RSS 33,620 KB. One sample. No growth curve across retained extractions.

The 25-copy batch (S12) took 2.801s once. That is sequential accounting, not a throughput claim.

## Gaps (not passes)

- No run of four hours or longer.
- No chaos injection (killed disk, clock jumps, partial writes beyond the tamper in S24).
- No concurrent load above four in-process ingests.
- No memory-growth series.
- Branch protection and rulesets were not retrieved. The protection API returned 403 (`Resource not accessible by integration`). The rulesets API returned 403 (GitHub Pro / public-repo feature). B-005 still says `main` is unprotected; that backlog line is Developer Reported, not something this session confirmed or cleared.
- Signature validity is Unverified (key not present).
- No database. Query plans are Not Applicable.
- No production requests per second.
- B-050 behavioral evaluation, including the downstream chronology task, was not run.
- ChatGPT Work installation was not inspected. Catalog text says the installed copies are still 0.2.0.

## Acceptance targets

1. `images: false` yields `image_coverage: "unknown"` and `coverage.complete: false` on a memo ingest.
2. `bates_for_extraction` with `pattern=r"(a+)+$"` and text `"a" * 28 + "!"` returns or raises within 1 second.
3. `transcript.py` `VERSION` equals catalog `0.4.1` on this commit. Unmet: the file reports `0.4.0`.
4. B-050 still required before either package is marked `evaluated`.
5. No use on real client documents beyond the supervised limits already in decision 0006, and no install of 0.4.1 until the owner names that revision.
