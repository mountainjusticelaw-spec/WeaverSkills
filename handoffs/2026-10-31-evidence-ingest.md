# Handoff — evidence-ingest slice and independent evaluation

- **Status:** open
- **From → to:** Claude cloud session → Codex (B-048 independent evaluation), then owner (PR #5 review)
- **Date:** 2026-10-31

## Engagement and objective

Firm-wide. Owner brief "WeaverSkills — evidence-ingest improvement" (2026-10-31): one reusable improvement to document ingestion and source-linked extraction, general core plus a separate legal extension, one end-to-end synthetic slice, research and evidence stored in Dropbox. Done in this session; the remaining step is independent behavioral evaluation (BACKLOG B-048).

## Scope

In: `skills/research/evidence-ingest` and `skills/research/evidence-ingest-legal` at 0.1.0. Out (per the brief): audio, video, a discovery application, another broad research round.

## Requirements and established decisions

- Dropbox AI skills folder is storage, not publication: decision 0005 (on branch `claude/weaverskills-foundation-byneh5`, PR #4, not yet on `main`). Layout followed: `<category>/<skill>/<skill>@<version>/` plus `RECORDS/`.
- Incorporation versus adoption: decision 0003.

## Relevant sources and context

- Gap and design: `skills/research/evidence-ingest/references/gap-and-design.md`.
- Candidate inspection (contextgem, exculpata, docuchat.app, CiteOrDie at pinned SHAs): `sources/research/2026-10-31-evidence-ingest-candidates.md`.

## Locations

- Repository: https://github.com/mountainjusticelaw-spec/WeaverSkills
- Branch: `skill/evidence-ingest` (draft PR #5, base `main` at `885b53747992622e32a119d3c7fe58d9487e7ed8`)
- Revision of the packages: `993d287a3858955a76839ec0efae44fe355a747b` (this handoff is added in a later commit on the same branch)
- Dropbox (stored 2026-10-31, 28 files and 18 folders created, nothing existing modified):
  - `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills/research/evidence-ingest/evidence-ingest@0.1.0/`
  - `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills/research/evidence-ingest/RECORDS/` (`evidence-ingest@0.1.0.md`, `.sha256`, `evidence-ingest-candidates-2026-10-31.md`)
  - `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills/research/evidence-ingest-legal/evidence-ingest-legal@0.1.0/`
  - `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/AI skills/research/evidence-ingest-legal/RECORDS/`

## Work completed and supporting evidence

- `python3 scripts/validate.py`: OK. `python3 -m unittest discover -s scripts -p "test_*.py"`: 52 OK.
- Package tests (`python3 -B -m unittest discover -s tests`): core 25 OK, legal 7 OK, on system Python 3.13.18 / pypdf 6.17.0 and in an isolated venv with only `scripts/requirements.txt` (pypdf 6.21.4); tesseract 5.3.4 and pdftoppm 24.02.0 present.
- Mutation check: 6 of 7 injected defects caught (details in `skills/research/evidence-ingest/evals/results.md`).
- Dropbox: byte sizes reported by Dropbox equal source sizes for 22 of 23 package files and all 5 records. Exception: stored `transcript.txt` is 2,589 bytes versus 2,590 at the source (final blank line dropped by the connector), recorded in the RECORDS note and left in place (overwrite or delete there needs owner approval). Three fixture PDFs not stored (connector is text-only); hashes recorded. The connector reports no content hash, so verification is by size.
- `WEAVERSKILLS-INDEX.md` at the top of the Dropbox folder was **not** updated, because changing an existing file there needs owner approval; the new entries are discoverable through the `research/` folder and their RECORDS notes.

## Open questions and blockers

1. Owner: add the two packages to `WEAVERSKILLS-INDEX.md` (edit of an existing file), or approve that edit.
2. Owner: license for firm-original code is unset; the packages state this.
3. PR #4 and PR #5 both edit `BACKLOG.md`, `STATUS.md`, `catalog.json`, `skills/VERIFICATION.md`; PR #5 only adds lines, so a conflict, if any, should be mechanical.

## Expected next output

B-048: `evals/results.json` for each package, recording a run of every case in `evals/cases.md` (Codex judge, synthetic fixtures only, platform and model named, `content_digest` from `python3 scripts/validate.py --digest`), plus `evals/results.md` narrative. Critical failures fixed before any real document is used.

## Acceptance criteria

- Every case ID has pass or fail; every critical case passes or is fixed and re-run; validator accepts `evaluated` status.
- The judge did not build the packages and does not inherit this session's context.

## Dependencies and responsibility

- Codex: B-048. Needs Python 3.10+, pypdf 6.x; tesseract and pdftoppm for T1 and E1 contrast (E1 can simulate their absence).
- Owner: PR #5 review and merge (Tier 2), items 1–2 above.

## Applicable authorization

The owner's brief authorized public-source inspection, isolated local dependencies, synthetic implementation, tests, branch commits, and Dropbox storage. Not authorized and not done: client data, paid calls, live integrations, global installation, merge, deployment, release tags.
