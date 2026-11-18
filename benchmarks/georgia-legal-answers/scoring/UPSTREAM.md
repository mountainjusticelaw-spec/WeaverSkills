# Upstream source

The files in this folder, other than this one, are copied from Open Legal-Answer Quality
Benchmark (Vaquill AI). `score.py` carries one local change (see Changes); the others are
unchanged:

- Repository: https://github.com/Vaquill-AI/open-legal-answer-benchmark
- Revision: `b2d8e70533b2d97a3b93653bf7089cb28d37feb7` (2026-09-06)
- Retrieved: 2026-11-17
- Code license: MIT (`LICENSE` in this folder, copied from the repository root)
- The one upstream question in `../data/ga_golden.jsonl` (`antislapp_ga_deadline`) is from the
  upstream data, licensed CC BY 4.0. Attribution: Open Legal-Answer Quality Benchmark
  (2026-07 snapshot), Vaquill AI.

| File | SHA-256 (current) | SHA-256 (upstream) |
|---|---|---|
| `score.py` | `6857e7458ea787d747514595bde740be9c9c7b9ab1cb9ab3c41d982cd8c71f85` | `643aceeba2ca96e066171d4f50d7847ea74d9907773d7fbc03664916d9f44cf9` |
| `deterministic_citation.py` | `f9ef751e125a2e18e0322d608cedb384ecaf91caccc0e41b3ad51ceb42d858a4` | same |
| `judge_prompt.md` | `1c9a41d1960d4997334d4a062e405b3c7ea90e6521b983ea089c51c9599135eb` | same |

What was read before copying: `score.py` and `deterministic_citation.py` in full. Both use only
the Python standard library. `score.py` makes a network call only with `--judge`, to the model
endpoint set in `JUDGE_BASE_URL`.

## Changes

1. `score.py`, `citation_numbers` (2026-11-18). Upstream reads any `[N-...]` as a citation
   range and calls `int()` on the rest, so a bracketed Georgia Code section such as
   `[9-11-41]` raised `ValueError` and stopped the whole run (reported by Cursor Bugbot on
   PR #23, reproduced before fixing). Now only `[N]` and a two-number range `[N-M]` count as
   citation markers; other bracketed text is skipped. `deterministic_citation.py` was
   checked and does not have the problem (its pattern is `\[(\d+)\]`).
   Regression test: `test_bracketed_code_section_is_not_a_citation` in
   `scripts/test_ga_benchmark.py`.

To update from upstream, copy the new files, re-apply or drop each change above, record the new
revision and hashes here, and rerun `scripts/test_ga_benchmark.py`.
