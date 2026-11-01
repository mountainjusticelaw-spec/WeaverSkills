# Handoff — evidence-ingest 0.2.0: pre-merge review state

- **Status:** open
- **From → to:** Claude cloud session → owner (PR #5 merge decision), then Codex (B-050 independent evaluation)
- **Date:** 2026-10-31 (pre-merge review update; earlier versions of this handoff are in git history at `44b12de` and `7d660fa`)

## Engagement and objective

Firm-wide. Four owner briefs on 2026-10-31:
1. Build the evidence-ingest slice (0.1.0).
2. Correct and complete it after review.
3. Measure it against existing PDF capabilities and keep the strongest components.
4. Prepare PR #5 for a focused pre-merge review.

This handoff records the state after item 4.

## Scope

`skills/research/evidence-ingest` 0.2.0, `skills/research/evidence-ingest-legal` 0.2.0, `sources/research/2026-10-31-evidence-ingest-baseline/`, and the CI package jobs. Out of scope: new features, model runs, real documents.

## Requirements and established decisions

- Status stays `structurally-checked`. Accurately classified development work may merge without behavioral evaluation (owner, 2026-10-31); evaluation is B-050.
- Dropbox is storage, not publication (decision 0005); overwrite, move, or delete there is Tier 2.

## Corrections made in the pre-merge review

1. **Benchmark descriptions** (`sources/research/2026-10-31-evidence-ingest-baseline/README.md`, section 7, appended; sections 1–6 unchanged):
   - Exact sources: pdf-reading skill file hashes; the ChatGPT excerpt as supplied.
   - The "pdf-reading literal/careful" rows are portions of Claude's pdf-reading skill, not its complete workflow, and not the ChatGPT workflow (which prefers rendered-page visual review).
   - Rows are classed as extraction-only, OCR-assisted, visual reading, or combined.
2. **Bounds:**
   - One visual reading of one six-page synthetic matter, by the builder.
   - Fact recovery, citation classification, geometry accuracy, and workflow usefulness are reported separately. Workflow usefulness was not measured.
   - Grading rules and the reference answers are described.
   - 10/10 citation classification is location and ambiguity handling only, not factual correctness or authenticated review.
   - Relative to complete host workflows with visual review, evidence-ingest showed no extraction advantage.
3. **Recorded-reading layer:**
   - Reader fields are reduced to name, kind, and date, with `identity_authenticated: false`; other reader fields, such as `"verified": true`, are dropped.
   - A transcription is bound to one extraction (one source version) and never sets support.
   - The name-and-number set comparison was replaced by word counts over all words plus the order of numbers, negation words, and capitalized words, compared per machine layer. The cases that motivated it (negation, swapped dates, reordered numbers, repeats, omissions, substitutions, layout reflow) are tests.
   - Remaining blind spot, pinned by a test: lowercase words trading places. Output states that an empty comparison is not verification.
4. **OCR tool limits:** applied through an exec wrapper instead of `preexec_fn`, which Python documents as unsafe in a threaded parent.
5. **Dropbox integrity:**
   - Content hashes were read back with the Dropbox `content_hash` returned by the download-link tool, and compared with the same hash computed from the source bytes.
   - All 7 0.2.0 files: byte-identical.
   - 0.1.0 package files: 22 of 23 identical. `transcript.txt` is short by its final blank line, as recorded earlier.
   - 0.1.0 records: 4 of 5 identical. `evidence-ingest-legal@0.1.0.md` has no matching local source; it was read back and its content is consistent.
   - Dropbox holds complete 0.1.0 text packages, without fixture PDFs. For 0.2.0 it holds partial storage records only: the two SKILL.md files, hash manifests, and the baseline README and reading. A manifest identifies files; it does not substitute for the missing scripts and tests, which exist only in GitHub.
   - Recorded in Dropbox `research/evidence-ingest/RECORDS/integrity-check-2026-10-31.md` and `research/evidence-ingest-legal/RECORDS/integrity-check-2026-10-31.md`.

## Locations

- Repository: https://github.com/mountainjusticelaw-spec/WeaverSkills, branch `skill/evidence-ingest`, draft PR #5.
- Reviewed target: `d6dd3ee714b2ed1e300026248dac62fea33af36c`. Base `main`: `3417af01a9bce953227100e8b5969df8cd229052` (equal to the merge-base; nothing landed on `main` since).
- This update: the commit after `d6dd3ee` that changes this handoff (see `git log`).

## Checks run (this update)

- `python3 scripts/validate.py` OK; `python3 -m unittest discover -s scripts -p "test_*.py"` OK.
- Core package: 78 tests OK; legal package: 15 tests OK (system Python 3.13.18, pypdf 6.17.0, tesseract 5.3.4, pdftoppm 24.02.0).
- `tests/mutation_check.py`: 18 of 18 mutants caught by assertions.
- Baseline deterministic re-run (`scripts/run_all.sh`): extraction and citation outputs identical to the first run; revised comparison in `results/run_all-revised-comparison.txt`.
- CI result for this commit: see PR #5 checks.

## Remaining findings (not blocking a structurally-checked merge)

1. No behavioral evaluation (B-050); no consuming-agent comparison; ChatGPT host untested.
2. Comparison blind spots listed above; order flags also fire on layout reflow.
3. Resource limits are best effort: `RLIMIT_AS` may be ignored on macOS; Windows has wall-clock timeouts only; no sandbox.
4. Native-text geometry deferred (B-052).
5. Reviewer names, `verified_against_image`, and transcription reader identities are unauthenticated file entries by design (local recordkeeping).
6. Stored Dropbox 0.1.0 records still name the evaluation task "B-048", which is now B-050 (B-048 was later used for idea-assessment); existing files are not edited (Tier 2), and the integrity notes say so.
7. License for firm-original code is unset.

## Recommendation

Merge PR #5 as structurally checked development work once its CI is green on the final commit. Merging is Tier 2 and only the owner merges. Do not use either package on client material before B-050.

## Expected next output

B-050: an agent that did not build the packages runs each package's `evals/cases.md` on synthetic fixtures (adding transcription cases) and records `evals/results.json`. Only if the owner authorizes model usage: the downstream A/B on the baseline matter, scored against `fixtures/answer_key.json`.

## Applicable authorization

This update: internal inspection, focused repairs, local checks, branch commits, Dropbox read-back, and new Dropbox note files. Not done: merge, deployment, client data, paid calls, model runs.

## Owner-approved implementation update — 2026-11-01

The owner authorized testing, implementation, installation, repository update, and merge if ready.

Codex completed an installation canary against historical commit `7d660fa`: 67 core regressions, 16 mutation checks with zero survivors, and 15 legal-gate regressions passed. A private four-page compound PDF was ingested twice with stable source identity, complete page coverage, and reproducible OCR metadata. Visual review caused the migration adapter to hold the file for compound-document split/duplicate review. No client bytes, text, identifying filename, matter name, or hash were added to the repository.

The installation also exposed an unsupported `compatibility` frontmatter field in both skills. The final branch removes that field and retains only the supported `name` and `description` metadata. This update does not close B-050: the private canary used a historical package revision and was not a consuming-agent A/B behavioral evaluation of the final head.
