# Results — evidence-ingest-legal

**Status: structurally checked. No behavioral evaluation of the SKILL.md instructions has been run.** Below are builder-run script regressions, not an evaluation under the firm's standard.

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
