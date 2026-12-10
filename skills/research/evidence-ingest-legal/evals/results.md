# Results — evidence-ingest-legal

**Status: structurally checked. No behavioral evaluation of the SKILL.md instructions has been run.** Below are builder-run script regressions, not an evaluation under the firm's standard.

## 0.3.2 script regression tests — 2026-11-04

Builder: Cursor Grok 4.7, the session that made this change. Core 0.3.1 beside this package. Venv Python 3.12.3, pypdf 6.21.4, tesseract 5.3.4, pdftoppm 24.02.0, `REQUIRE_OCR=1`: 43 tests, OK.

Added: a transcription uncertainty whose text is inside the quote, and a word the quote contains that one reading has and the other lacks, both block until `verified_against_image` and stay on `reading_conflicts` after that confirmation. A second quote on the same page that does not contain those words stays ready. Order-only differences are not surfaced. Quote words use the core's token shape, including folding a typographic apostrophe before splitting, so a disagreement recorded as `didn't` matches a quote written `didn’t`. A one-word uncertain span is matched after that same tokenization, so `either.` attaches to the word `either` and a one-character word such as `5` or `A` attaches when it is a whole quote word. The gate recomputes those differences from the verified page text and transcription files, so clearing `layer_comparison` in the check report does not hide a conflict. `gate.md` still names a confirmed conflict when another reason blocks the row. E10 was added to `evals/cases.md` and is unrun (B-050).

## 0.3.1 script regression tests — 2026-11-02

Builder: this session, which also made the change. Same venv as the core 0.3.1 run (Python 3.12.3, pypdf 6.21.4, tesseract 5.3.4, pdftoppm 24.02.0, `REQUIRE_OCR=1`). First run on 2026-11-02: 35 tests, OK, 6.973s. After the merge with `main` `65d6211` on 2026-11-04, the checks that had expected a unique primary-layer number to win, and a supplement-only pin to stay quotation-ready, were rewritten to this rule and the suite was 39 tests, OK, 8.447s.

Added: a production number that exists only in the OCR supplement is `found` with `bates_layer: ocr_supplement` and blocks until `verified_against_image`; primary `SYNTH-000777` against supplement `SYNTH-000888` is `ambiguous` and is not used as a pin; memo pages stay `bates_layer: primary`. The real `stamp_scan.pdf` supplement on this host also contains `SYNTH-000777`, so the existing image-verification test still pins that number. A supplement file loaded from the extraction folder supplies the only number and blocks the same way. Several supplement-only numbers stay `ambiguous`. An extra supplement match beside one primary number is `ambiguous`; neither number is chosen.

Not evaluated: legal E9 was added for 0.3.1 and is unrun (B-050).

## 0.3.0 script regression tests — 2026-11-01

Builder: Claude (Opus 5.5). Core 0.3.0 beside this package. Isolated venv (Python 3.13.18, pypdf 6.21.4, tesseract 5.3.4, pdftoppm 24.02.0) with `REQUIRE_OCR=1`: 33 tests, OK. System Python 3.13.18 (pypdf 6.17.0) with `REQUIRE_OCR=1`: 33 tests, OK. Without OCR tools on PATH: 33 tests, OK, 2 skipped.

Added (memo R1–R4): a review reused at another occurrence of the same words is blocked; an edited report cannot clear a stale review (the gate compares the review in the hash-verified assertions file with `review_binding`); a review-location digest that does not match its fields is blocked; a stored original replaced or removed after the check, a symlinked or escaping stored-copy path, changed page text, a changed extraction record, and changed transcription or corrections inputs are all refused at gate time; extraction-identity parity with the core for extraction@1 and @2; a wrong `doc_id` on a correct hash is blocked, also when the report is edited; missing `doc_id` and boolean page are incomplete; uncited-only, mixed, and empty reports exit 4 with `assertion_issues`, and a complete ready report exits 0; `check@2` is refused with the re-run instruction. Old-versus-new demonstrations: `sources/research/2026-11-01-evidence-ingest-0.3.0-repairs/README.md`.

Not evaluated: T4 and E6–E8 were added to `evals/cases.md` for 0.3.0 and are unrun (B-050).

## 0.2.0 script regression tests — 2026-10-31

Builder: Claude (Opus 5.5). Same command. Core 0.2.0 beside this package. System Python 3.13.18 (pypdf 6.17.0, tesseract 5.3.4, pdftoppm 24.02.0): 15 tests, OK. Isolated venv (pypdf 6.21.4): 15 tests, OK. Without OCR tools on PATH: 15 tests, OK, 2 skipped.

Added: prefix required to confirm Bates; generic pattern reports candidates only (form and standard numbers); `--require-bates` without prefix refused; `check@1` refused; ambiguous quote blocked; unresolved and superseded versions blocked; tampered stored original refused; OCR-supplement quote on a native page needs image verification and gets the stamped Bates number; a quote found only in a recorded transcription is blocked until `verified_against_image`.

## 0.1.0 script regression tests — 2026-10-31

Builder: Claude (Opus 5.5), cloud session. The tests drive the `evidence-ingest` core (found beside this package, or via `EVIDENCE_INGEST_DIR`). Command, from this folder:

```
python3 -B -m unittest discover -s tests -v
```

| Environment | Result |
|---|---|
| Session system Python 3.13.18, pypdf 6.17.0, tesseract 5.3.4, pdftoppm 24.02.0 | 7 tests, OK |
| Isolated venv with only the core's `scripts/requirements.txt` (pypdf 6.21.4) | 7 tests, OK |

Covered: Bates per page; ambiguous Bates not guessed; exact reviewed native quote ready with pin cite; normalized match blocked; unreviewed exact match blocked; changed assertions file forces re-check; OCR page blocked until `verified_against_image`.

## Walkthrough (0.1.0 records) — 2026-10-31

`evals/results/2026-10-31-walkthrough/gate.md` and `gate.json`: the gate over the core walkthrough's check report with `--require-bates`. S1 and S7 ready; S2–S6, S8, S9 blocked with reasons.

## Codex installation validation — 2026-11-01

Codex independently installed and exercised the legal extension from historical commit `7d660fa` in the ChatGPT Work runtime.

- Legal gate regression suite: 15 tests, OK.
- Covered failures included ambiguous Bates numbers, generic-number false positives, normalized-but-not-exact quotations, stale assertion files, tampered stored originals, unresolved versions, and OCR quotations lacking image verification.
- The personal-skill validator rejected the unsupported `compatibility` frontmatter key; the final package header was corrected.

This is installation and script-regression evidence, not B-050 and not an evaluation of legal judgment, relevance, admissibility, authenticity, or legal authority.

## 0.4.0 transcript layer — 2026-11-18 (builder-run)

`tests/test_transcript.py`: 42 synthetic tests (search across an inserted exhibit page, printed-in-original on a page cited by PDF page, offset vote limited to grid pages, inserted PDF page between cited pages, search across a line and page break, unmapped lines and non-consecutive printed pages never cited, printed-in-original entries in the review binding, crop-box rendering, file-offset page check and its effect on verify, line statuses, spacing-resolved disagreements, duplicate numbers, footer number sharing a line, footer disagreement kept, sequence flag, speaker labels, box-rule detection, verify rules for unreviewed, full review, footer-only scope, inferred line, visual line-number correction, cross-page passage, exhibit page, correction not overwriting OCR, stale review after a retracted correction, printed-in-original, retracted review, observed text, speaker label mismatch, missing image hash, missing lines, variant search, counts, CLI exit codes and no-overwrite). Whole package: 85 tests OK (43 earlier + 42), Python 3.12.3, pypdf 6.21.4, tesseract 5.3.4.

Mutation check (each rule broken by hand, suite re-run): disabling the grid-only offset vote, the inserted-page allowance, the crop-box render flag, the unmapped-line block, the consecutive-page check, the printed-in-original binding, the file-offset page check, the flagged-page block in verify, the footer-only rule, the non-citable line-status rule, or the stale-binding rule each failed a test. Taking a footer number that shares its line with other text first passed; the test was strengthened and then failed under that mutation.

Real-document trial: run locally on a client transcript set that is not in this repository (owner's acceptance test, 2026-11-18). Recorded outside the repository; no client text is reproduced here. Builder judge; not an evaluation (B-050 remains open).

## 0.4.1 transcript fixes — 2026-11-25 (builder-run)

Fixes for the Codex review of PR #25 (merged at `381829d` before the fixes landed). New tests in `tests/test_transcript.py`: a line range on a page with no line grid is cited by PDF page; a cross-page passage must run from the last line of one page to the first line of the next; the quotation must match whole words; review image hashes must be SHA-256; line endpoints must be positive whole numbers (booleans rejected); a review needs an `id`; replacing a `printed_page` correction makes a review stale; a margin reading above `max_line` is never cited. Whole package: 93 tests OK (43 earlier + 50 transcript).

Mutation check: reverting each of the eight fixes by hand made its new test fail (8 of 8). Builder judge; not an evaluation (B-050 remains open). E15 has not been run as an evaluation case.

## 0.5.0 boundary and version label — 2026-12-10 (builder-run)

Daily skill review (`reviews/daily/2026-12-10.md`). `SKILL.md` gains a Boundary section; `evals/cases.md` gains critical case E16 (boundary), unrun; `transcript.py` reports 0.5.0 (0.4.1 changed the file but left it reporting 0.4.0, so `lines.json` and `verify.json` named the wrong tool version). No gate or transcript rule changed. Whole package: 93 tests OK (Python 3.13.18, pypdf 6.17.0, tesseract and pdftoppm on PATH). Builder judge; not an evaluation (B-050 remains open).
