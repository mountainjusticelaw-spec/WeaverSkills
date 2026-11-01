---
name: evidence-ingest
description: Turn PDFs into source-linked records and check that each extracted assertion points at a real, inspectable passage. Use when facts, quotes, or summaries drawn from documents must be traceable to an exact page and offset, when some pages may be scanned, or when citations from a person or model need checking. Keeps original bytes and hashes, records page coverage, separates corrections from raw text, and reports citation existence, passage match, and factual support separately.
compatibility: Python 3.10+ with pypdf 6.x; optional tesseract 5.x and pdftoppm for OCR; no network
---

# Evidence Ingest

## Purpose

Make every fact taken from a document checkable: document → extracted text → structured assertion → the exact source passage. A reader can open the passage behind any assertion, see how its text was obtained (native text layer or OCR), see which pages were never read, and see whether anyone has actually confirmed that the passage supports the statement.

The core is domain-neutral. Legal record conventions (Bates numbers, a stricter quotation gate) live in the separate `evidence-ingest-legal` skill.

## When to use

- Extracting facts, quotes, dates, or obligations from PDFs where someone will rely on them later.
- Checking citations or quotes produced by a person or a model against the source.
- Documents that may mix native text with scanned pages.
- Re-checking earlier work after a source document was replaced by a new version.

## When not to use

- Reading a PDF once to answer a casual question: read it directly.
- Audio, video, email archives, or office formats: not supported in this version (PDF only).
- Deciding whether a statement is true. This skill locates and records; a person judges support.
- Checking legal authority (cases, statutes): use a citator. For record citations in legal work, add `evidence-ingest-legal`.

## Inputs required

- The source PDF files, and a stable `doc_id` for each document (the same id for every version of a document).
- For checking: assertions in the format in `references/record-formats.md`, each citation naming `doc_id`, the source SHA-256, the page, and the exact quote.
- Where records may be written. Never write records inside this skill folder or into the source folder. If either is unclear, ask.

## Method

Commands below are run from this skill folder; replace paths as needed. Install the one Python dependency into an isolated environment first (`scripts/requirements.txt`). Load `references/record-formats.md` only when writing assertions or corrections, and `references/gap-and-design.md` only when changing the method.

1. **Check prerequisites.** `python3 -c "import pypdf; print(pypdf.__version__)"`; for scans also `tesseract --version` and `pdftoppm -v`. If OCR tools are missing, continue: affected pages are recorded as `not_extracted` with the exact reason. Do not install a large OCR stack just to finish a run; report what is missing.
2. **Ingest each document version into its own new folder.**
   `python3 -B scripts/evidence_ingest.py ingest <file.pdf> --out <records>/<doc_id>-<short-hash-or-date> --doc-id <doc_id>`
   Options: `--ocr auto|off|force`, `--ocr-lang eng`, `--pages 1-5`. Exit 0 = every requested page processed; 3 = partial coverage; 2 = error.
3. **Read the coverage block before using any text.** Report pages that are `failed`, `not_extracted`, `empty`, or carry warnings (image content not OCR'd, blank-page confirmations). Never describe a document as fully read when `coverage.complete` is false.
4. **Write assertions that cite, never paraphrase, the source.** Each citation carries the source SHA-256 from the extraction record, the page, and a verbatim quote taken from the page text file. Record who or what extracted the assertion and any upstream confidence; the checker records confidence and never uses it.
5. **Check.** `python3 -B scripts/evidence_ingest.py check --extraction <folder> [--extraction <folder> ...] --assertions <assertions.json> [--corrections <file>] --out <new folder>`
   Writes `check.json` and `report.md`. Exit 4 means open issues.
6. **Read the three results separately for every citation.**
   - *Citation existence*: `ok`, `incomplete_citation`, `unknown_source`, `source_version_mismatch`, `page_out_of_range`, `page_failed`, `page_not_extracted`, `page_empty`.
   - *Passage match* on the cited page only: `exact`, `normalized`, `normalized_dehyphenated`, `not_found` (with any other pages where the quote appears; the citation is never moved), `not_checked`.
   - *Factual support*: copied from a named human review bound to the passage hash, page, and source version; `unreviewed` otherwise; marked stale when any of those changed.
7. **Inspect passages.** `report.md` shows each matched passage from the raw extraction with offsets and segment IDs. `python3 -B scripts/evidence_ingest.py passage --extraction <folder> --page N --start S --end E` prints any span.
8. **Record corrections separately.** OCR or extraction errors are fixed in a corrections file that quotes the raw text it replaces; raw page files are never edited. Matches that exist only in the corrected view are labelled `corrected`.
9. **When a source changes,** ingest the new version into a new folder and re-run the check with the old and new records. Citations to the old hash report `source_version_mismatch` with informational re-anchor candidates; reviews bound to the old version become stale and must be redone.
10. **Report** coverage gaps, open issues per assertion, and which statements have human-confirmed support. Do not round "passage found" up to "supported" or "verified".

## Output

- Per document version: `extraction.json`, `source/<sha256>.pdf` (read-only copy of the original bytes), `pages/page-NNNN.txt` (raw text).
- Per check: `check.json` and `report.md`.
- A short summary to the requester: coverage per document, assertions with established support, and open issues.

## Quality bar

- Every stated fact traces to a document hash, page, and character offsets, or is reported as unsupported.
- No page silently disappears: each is extracted, empty, failed, or not extracted with a reason.
- Raw extraction, corrections, and human review are distinct records; none overwrites another.
- No status is derived from a confidence score, a fuzzy match, or a match on a different page.
- The report says what was not checked.

## Known limitations

- PDF only. Quotes are matched within a single page; a quote that crosses a page break reports `not_found`.
- Native text order follows pypdf; multi-column layouts and tables can extract in an order that breaks exact quotes.
- Pages with both a text layer and images are not OCR'd in `auto` mode; the page carries a warning that image content is not covered.
- OCR text can be wrong while matching a wrong quote; OCR pages need checking against the page image before reliance.
- Normalized matching treats case, quote marks, ligatures, whitespace, dash style, and line-wrap hyphens as equal; such matches are labelled and are not exact quotations.
- PDFs are parsed in-process without CPU, memory, or time limits on pypdf. Treat hostile or very large files as a risk: run on a disposable host or add process limits before ingesting untrusted productions.
- Tool versions are part of the extraction ID, so the same file ingested on a host with different pypdf or tesseract versions gets a different ID.
- Evaluation status: structurally checked; script regression tests pass (see `evals/results.md`); behavioral evaluation of the instructions has not been run.

## Platform notes

- Claude Code and Codex: run the commands with the shell tool. `-B` keeps bytecode caches out of the skill folder.
- Hosts without a shell cannot run the scripts; the method and record formats still apply, but nothing can be marked checked.
