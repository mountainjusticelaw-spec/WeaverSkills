# Upstream source

The files in this folder, other than this one, are copied from Open Legal-Answer Quality
Benchmark (Vaquill AI). `score.py` and `deterministic_citation.py` carry local changes (see
Changes); `judge_prompt.md` and `LICENSE` are unchanged:

- Repository: https://github.com/Vaquill-AI/open-legal-answer-benchmark
- Revision: `b2d8e70533b2d97a3b93653bf7089cb28d37feb7` (2026-09-06)
- Retrieved: 2026-11-17
- Code license: MIT (`LICENSE` in this folder, copied from the repository root)
- The one upstream question in `../data/ga_golden.jsonl` (`antislapp_ga_deadline`) is from the
  upstream data, licensed CC BY 4.0. Attribution: Open Legal-Answer Quality Benchmark
  (2026-07 snapshot), Vaquill AI.

| File | SHA-256 (current) | SHA-256 (upstream) |
|---|---|---|
| `score.py` | `e4f06d355514e918e3e1d2b9d2a1056ea06d2dbe1dd37a3293396882ea20e084` | `643aceeba2ca96e066171d4f50d7847ea74d9907773d7fbc03664916d9f44cf9` |
| `deterministic_citation.py` | `e34a3d7fda30817b4695f0dc9fd5999003863da48633ff2d8cf642e4c0baf81d` | `f9ef751e125a2e18e0322d608cedb384ecaf91caccc0e41b3ad51ceb42d858a4` |
| `judge_prompt.md` | `1c9a41d1960d4997334d4a062e405b3c7ea90e6521b983ea089c51c9599135eb` | same |

What was read before copying: `score.py` and `deterministic_citation.py` in full. Both use only
the Python standard library. `score.py` makes a network call only with `--judge`, to the model
endpoint set in `JUDGE_BASE_URL`.

## Changes

1. `score.py`, `citation_numbers` (2026-11-18). Upstream reads any `[N-...]` as a citation
   range and calls `int()` on the rest, so a bracketed Georgia Code section such as
   `[9-11-41]` raised `ValueError` and stopped the whole run (reported by Cursor Bugbot on
   PR #23, reproduced before fixing). Now only `[N]` and a two-number range `[N-M]` count as
   citation markers; other bracketed text is skipped. The parsing now lives in
   `deterministic_citation.expand_marker` and both files use it.
   Regression test: `test_bracketed_code_section_is_not_a_citation`.

2. Codex code review of PR #23 (2026-11-18). Eleven findings, each checked against the code
   before changing it, and each covered by a regression test in `scripts/test_ga_benchmark.py`
   that fails on the upstream files and passes on these:

   | Finding | Upstream behavior | Change | Test |
   |---|---|---|---|
   | Weak citations count as support | A citation to a source that matches nothing was left out of the rate, so an answer whose only citation is unrelated scored 1.0 | Counted as unsupported; an answer with no citations is reported as n/a, not 1.0 | `test_citation_to_unrelated_source_is_unsupported`, `test_answer_without_citations_is_not_scored_as_perfect` |
   | Repeated markers skipped | Only the first `[N]` for each source was scored | Every occurrence is scored | `test_every_repeated_marker_is_scored` |
   | Grouped markers ignored | `[1,2]` and `[1-3]` were invisible to the support scorer | Parsed the same way in both files | `test_grouped_markers_are_scored` |
   | Window borrows a neighbouring claim | Support was measured on 400 characters before and 200 after the marker | Measured on the marker's own sentence, skipping legal abbreviations such as "O.C.G.A." and "Ga. App." | `test_support_does_not_borrow_a_neighbouring_sentence` |
   | Missing answers inflate metrics | An omitted item scored 1.0 on support, range, and must_not | A missing item scores 0 on every metric | `test_missing_answers_score_zero` |
   | Source-less answers excluded from retrieval | An answer with no sources was dropped from `right_authority_retrieved` | Counted as a miss | `test_answer_without_sources_is_an_authority_miss` |
   | Authority search truncated | Only the first 1,200 characters of each source were searched | Full text is searched | `test_authority_found_past_the_first_1200_characters` |
   | Any single token counted | A year such as "2025" or one party-name word satisfied a case citation | Needs the full citation, a dotted or dashed section number with boundaries (so "9-11-41" does not match "9-11-410"), or a party name from each side | `test_single_common_token_is_not_an_authority_hit` |
   | Rejecting a stale rule penalized | Any mention of a `must_not_include` phrase was a violation | A phrase in a sentence that rejects it ("no longer", "does not apply", "replaced", and similar) is reported as `must_not_rejected` for review instead | `test_explicit_rejection_of_stale_rule_is_not_a_violation` |
   | Judge missed cited evidence | Sources after the 12th were dropped and each was cut to 500 characters | Every cited source is shown, up to 2,000 characters, with a warning when one is cut | `test_judge_prompt_includes_cited_sources_beyond_twelve` |
   | Unbacked validation claim | The docstring said judge scores were validated against human graders and pointed to `human_validation.py`, which was not copied | Docstring and report now say the judge is not validated | (text change) |

   Effect on calibration: `SUPPORT_FLOOR` (4.0) was calibrated upstream on the wider window.
   Sentence windows contain fewer words, so a borderline citation can now fall below the
   floor. That errs toward marking a citation unsupported. Recalibrate once real answers
   have been scored and an attorney has reviewed the results.

3. Cursor Bugbot on PR #23 at `8bbaec1` (2026-11-18): grouped markers written with spaces,
   "[1, 2]" or "[1 - 3]", or with an en dash, "[2–3]", were still ignored. Both patterns now
   allow spaces, and `expand_marker` strips them; "[9 - 11 - 41]" is still not a marker.
   Regression test: `test_spaced_grouped_markers_are_scored`.

To update from upstream, copy the new files, re-apply or drop each change above, record the new
revision and hashes here, and rerun `scripts/test_ga_benchmark.py`.
