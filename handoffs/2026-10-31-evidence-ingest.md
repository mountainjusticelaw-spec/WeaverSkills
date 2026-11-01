# Handoff — evidence-ingest 0.2.0 and independent evaluation

- **Status:** open
- **From → to:** Claude cloud session → Codex (B-050 independent evaluation), then owner (PR #5 review)
- **Date:** 2026-10-31 (updated for 0.2.0; the 0.1.0 version of this handoff is in git history at `44b12de`)

## Engagement and objective

Firm-wide. Three owner briefs on 2026-10-31: build the evidence-ingest slice (0.1.0); correct and complete it after the PR #5 review (processing limits, coverage, integrity, visual anchors); then reassess it against existing capabilities and keep the strongest components. This handoff covers the state after all three. The remaining step is independent behavioral evaluation (BACKLOG B-050).

## Scope

In: `skills/research/evidence-ingest` 0.2.0, `skills/research/evidence-ingest-legal` 0.2.0, the baseline study in `sources/research/2026-10-31-evidence-ingest-baseline/`, and CI jobs for the package tests. Out: audio, video, office formats, native-text word geometry (B-052), real documents.

## Requirements and established decisions

- Dropbox AI skills folder is storage, not publication (decision 0005). Overwrite, move, or delete there is Tier 2.
- Incorporation versus adoption: decision 0003. Status stays `structurally-checked` until B-050.
- From the baseline (builder-run, one seed): the model's visual reading of rendered pages was the most accurate reader; Tesseract is kept as the deterministic, offline, word-located layer; evidence-ingest's value is coverage and the evidence layer. Decision: record visual readings as `transcriptions@1` and list OCR-versus-reading disagreements; no new skill.

## Relevant sources and context

- `sources/research/2026-10-31-evidence-ingest-baseline/README.md` (inventory, protocol, results, attribution, decisions, untested items).
- `skills/research/evidence-ingest/references/gap-and-design.md` (0.2.0 repairs table, visual-anchor design, unavailable research inputs).
- `skills/research/evidence-ingest/references/record-formats.md` (extraction@2, ocr-words@1, transcriptions@1, check@2, coordinate and identity contracts, schema transitions).
- The four research files named in the second brief (`evidence_ingest.py.diff`, `ocr_bbox_notes.md`, a replacement `record-formats.md`, a research report) were not available in this session and were not inspected.

## Locations

- Repository: https://github.com/mountainjusticelaw-spec/WeaverSkills
- Branch: `skill/evidence-ingest`, draft PR #5. Base `main` at `0ed0dbcfa7e1c2d54b18a7973bb288f115b9202f` (merged into the branch at `de956b6`).
- Commits: `5676467` (0.2.0 repairs, limits, anchors, CI), then the baseline and transcriptions commit that adds this handoff (see `git log`).
- Dropbox: 0.1.0 folders as recorded in the RECORDS notes; 0.2.0 storage is listed in the PR #5 description and in `research/evidence-ingest/RECORDS/evidence-ingest@0.2.0.md`.

## Work completed and supporting evidence

- Repository checks: `python3 scripts/validate.py` OK; `python3 -m unittest discover -s scripts -p "test_*.py"` OK.
- Core package tests: 67 OK (system Python 3.13.18, pypdf 6.17.0, tesseract 5.3.4, pdftoppm 24.02.0); 67 OK in an isolated venv (pypdf 6.21.4); 67 OK with 9 OCR skips when tesseract and pdftoppm are absent; `REQUIRE_OCR=1` fails without them, as intended.
- Legal package tests: 15 OK; 15 OK in the venv; 2 OCR skips without OCR tools.
- Targeted mutation check: 15 of 15 mutants caught by assertions (`skills/research/evidence-ingest/tests/mutation_check.py`).
- OCR word boxes versus independently drawn boxes: worst 1.85 pt across rotated, cropped, and offset pages.
- Baseline (blind visual protocol, scripted scoring): key facts found by pypdf/pdfplumber/pdftotext 15/38, careful host OCR 30/38, evidence-ingest 33/38, visual reading 38/38; citation classification 5/10 (search over host OCR), 9/10 (search over visual transcript), 7/10 (evidence-ingest), 10/10 (evidence-ingest with the recorded visual transcription).
- CI: `.github/workflows/validate.yml` gains `packages` (no OCR) and `packages-ocr` (apt tesseract and poppler, `REQUIRE_OCR=1`). They first run on the PR after this push.

## Open questions and blockers

1. Owner: whether a separate consuming agent may be run for the downstream A/B test (it uses model capacity); until then that comparison is untested.
2. Owner: add the packages to `WEAVERSKILLS-INDEX.md` in Dropbox (editing an existing file there is Tier 2).
3. Owner: license for firm-original code is unset.
4. Dropbox `transcript.txt` (0.1.0) is 1 byte short of the source (connector dropped a final blank line); left in place.

## Expected next output

B-050: for each package, `evals/results.json` and a narrative in `evals/results.md` from an agent that did not build the packages, on synthetic fixtures only; `evals/cases.md` extended with transcription cases (a visual reading recorded, a disagreement checked against the image, a transcription-only quote kept open); the downstream A/B comparison on the blind matter if the owner authorizes the model usage.

## Acceptance criteria

- Every case ID has pass or fail; every critical case passes or is fixed and re-run; the validator accepts `evaluated`.
- The judge did not build the packages and does not inherit this session's context.
- Downstream A/B: the answer key in `sources/research/2026-10-31-evidence-ingest-baseline/fixtures/answer_key.json` is used only for scoring.

## Dependencies and responsibility

- Codex: B-050. Needs Python 3.10+, pypdf 6.x, tesseract 5.x (eng), poppler-utils; a host that can view images for the visual-reading cases.
- Owner: PR #5 review and merge (Tier 2); items 1–3 above.

## Applicable authorization

The briefs authorized public-source inspection, bounded internal edits, isolated dependencies, synthetic fixtures and tests, branch commits, CI checks, and Dropbox storage. Not authorized and not done: merge, deployment, client material, live services, access changes, global installation, spending, paid model calls, additional consuming-agent runs.
