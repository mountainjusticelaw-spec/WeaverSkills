# evidence-ingest 0.3.0 repairs: evidence record — 2026-11-01

Source of the findings: the owner's attached engineering memorandum "Evidence Ingest: verification repairs and implementation plan" (WeaverSkills technical review, 2026-11-01). It reviewed evidence-ingest 0.2.0 and evidence-ingest-legal 0.2.0 at `main` `1eace28a336c17b01bc956a3c4050667be21435d` and found R1–R5 below. **Source-reported:** the memo's own candidate patch, its test logs, and its "Claude Code brief" were not attached to this session and were not inspected; the repairs here were written from the memo's specification on branch `fix/evidence-ingest-review-binding`, starting from `1eace28` (verified as `origin/main` before work began).

Implemented and run by Claude (Opus 5.5) in a cloud session, which also built 0.2.0. **Builder-run, synthetic fixtures only.** This is script-level regression evidence, not behavioral evaluation (B-050 remains open), and it says nothing about legal accuracy or about any real matter.

## 1. Findings and repairs

| ID | 0.2.0 failure (memo) | Repair in 0.3.0 | Regression tests |
|---|---|---|---|
| R1 | A review bound to passage text followed identical words to another occurrence and stayed current | `location_sha256` over a readable `review_location`; `check` emits `review_binding`; missing binding is stale; a new extraction needs a new review | core `ReviewLocation.*`, `Transcriptions.test_review_of_a_transcription_passage_is_bound_to_the_transcription_file`; legal `test_r1_*` |
| R2 | The gate trusted the check report's `stored_copy_matches` | Gate re-hashes the stored original (safe path, no symlink), recomputes `extraction_id`, re-hashes primary and supplement text and the corrections and transcription inputs | legal `test_r2_*`, including identity parity with the core for extraction@1 and @2 |
| R3 | Wrong `doc_id` on a correct hash gave a ready pin cite with the wrong label; blank `doc_id` and boolean `page` accepted | Blocking `doc_id_mismatch` before matching, re-checked at the gate; `incomplete_citation` for missing/blank `doc_id` and boolean `page`; boolean `occurrence` rejected | core `test_doc_id_*`, `test_missing_blank_*`, `test_boolean_occurrence_*`; legal `test_r3_*` |
| R4 | Uncited assertions produced no gate row; an empty report exited 0 | `assertion_issues`; visible rows in `gate.md`; exit 4 unless complete, non-empty, and all ready | legal `test_r4_*` (uncited-only, mixed, empty list, complete control) |
| R5 | `_kill_tree` returned when the group leader had exited; a descendant holding the pipes forced the 10 s cleanup wait. The 0.2.0 `/proc/<pid>/status` check was invalid in a PID namespace | POSIX group kill even after leader exit; the `/proc` lookup removed, the elapsed-time bound kept | core `test_child_holding_pipes_after_its_leader_exited_is_killed`, `test_bounded_tool_is_killed_on_timeout_with_its_children` |

Also hardened while there: non-object assertions or citations and non-string/integer assertion IDs stop the check with a domain error instead of a traceback; unhashable `doc_id` or hash values are `incomplete_citation`.

## 2. Old code versus new code

`old_new_demo.py` (this folder) runs each failure scenario against a package tree, using only fields both versions emit plus `review_binding` where the code provides it. Command: `python -B -I old_new_demo.py <tree>/skills/research`. Host: Python 3.13.18, pypdf 6.21.4, Tesseract 5.3.4, pdftoppm 24.02.0.

| Scenario | 0.2.0 (`main` `1eace28`) | 0.3.0 (this branch) |
|---|---|---|
| R1 review for occurrence 1 of "pump was" (memo_v1 p. 1) reused for occurrence 2 | control ready; moved citation **ready** | control ready; moved citation **blocked** (stale: location_sha256 differs) |
| R2 stored original replaced after a valid check; only the gate re-run | ready before; **ready after** | ready before; **gate refuses**: "stored original for memo does not match its source hash; re-run check" |
| R3 correct hash, `doc_id` "unrelated-document" | **ready**, pin `SYNTH-000002 (unrelated-document p. 2)` | **blocked** |
| R4 report with one uncited assertion only | **exit 0**, 0 rows | **exit 4**, assertion listed |
| R5 leader exits at once, child keeps the pipes, timeout 1 s | **11.0 s** | **1.0 s** |

The R1 control (an unchanged, correctly bound review) stays ready in both versions.

Running the 0.3.0 test files against the 0.2.0 scripts: core 3 failures and 13 errors of 90; legal 8 failures and 13 errors of 33. Most errors are the 0.2.0 code lacking `review_binding`, which the new tests use to record reviews; the table above is the behavioral comparison.

## 3. Test runs at the final source

| Environment | Core (`evidence-ingest`) | Legal (`evidence-ingest-legal`) |
|---|---|---|
| Isolated venv, Python 3.13.18, pypdf 6.21.4, Tesseract 5.3.4, pdftoppm 24.02.0, `REQUIRE_OCR=1` | 90 tests, OK | 33 tests, OK |
| System Python 3.13.18, pypdf 6.17.0, same OCR tools, `REQUIRE_OCR=1` | 90 tests, OK | 33 tests, OK |
| System Python, PATH without tesseract and pdftoppm | 90 tests, OK, 10 skipped | 33 tests, OK, 2 skipped |

Targeted mutation check (`python3 -B tests/mutation_check.py`, core): 21 unique planted defects, 24 defect-and-target-test checks, all caught by assertions. Added for 0.3.0: review not checked against location, `doc_id` mismatch not blocked, boolean page accepted, no group kill after leader exit; the claim-binding mutant was re-pointed at the new binding code.

The memo's environment (Python 3.12.14, pypdf 6.10.0, pdftoppm 26.05.0) was not reproduced here.

## 4. Not done, and what remains open

- **Installed copies are still 0.2.0.** The ChatGPT Work personal-skill installation (decision 0006) was not refreshed; refreshing it is Tier 2 and needs the owner.
- **B-050** (independent behavioral evaluation) is open. Cases T8–T9 and E9–E12 (core) and T4 and E6–E8 (legal) were added for it; none has been run.
- Mixed versions fail clearly: the 0.3.0 gate refuses a `check@2` report (test), and the 0.2.0 gate run on a 0.3.0 `check@3` report exits 2 with "this gate needs evidence-ingest/check@2" (run once here).
- Not exercised: Windows and macOS process cleanup, Python versions other than 3.13.
- Follow-ups from the memo, not implemented: Bates numbers present only in the OCR supplement layer; showing transcription uncertainty or OCR disagreement that touches a proposed quote at the gate; `partially_supported` semantics; broader malformed-input validation.
- Use in the WeaverLawOS migration: a record locates passages and labels them. It does not authorize a governed filename, a controlling-record status, or a folder placement.
