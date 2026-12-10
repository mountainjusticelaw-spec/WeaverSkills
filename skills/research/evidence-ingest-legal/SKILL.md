---
name: evidence-ingest-legal
description: Legal-record extension for evidence-ingest. Adds Bates-number pin cites, transcript page:line citations verified against the page image, and a strict quotation gate for record citations in briefs, motions, memos, and discovery review - exact raw-text quotes at a single location, a current recorded support review bound to the claim and exact location, image confirmation for OCR text and for a recorded reading that conflicts with the quote, and a failing result when any assertion is uncited. Use after evidence-ingest has produced extraction records and a check report for discovery, exhibits, productions, or transcripts. Does not check legal authority such as cases or statutes.
---

# Evidence Ingest — Legal Records Extension

## Purpose

Apply the conventions legal work needs on top of the general `evidence-ingest` records: a production-number pin cite for each cited page, and a gate that says whether each quotation is ready to appear in work product. The core stays domain-neutral; everything legal-specific lives here.

## When to use

- Preparing record citations for a filing, brief, motion, or internal memo from discovery, exhibits, productions, or transcripts.
- Reviewing quotations someone else (a colleague or a model) pulled from the record.
- Finding the Bates number for each cited page.
- Finding a passage in a scanned court transcript and turning it into a page:line citation that a reviewer has checked against the page image.

## When not to use

- Without `evidence-ingest` records: run that skill first.
- Checking cases, statutes, rules, or other legal authority: use a citator. This extension never confirms authority.
- Judging whether an argument is sound or a fact is legally significant: that is the lawyer's call.
- Confidential client material on a host or workspace not approved for it.

## Boundary

- **Touches:** reads the `evidence-ingest` record folders, check report, source PDFs, and passage, corrections and name-variant files the person names, and the assertions, corrections and transcription files at the paths the check report records. Writes only new files the person names: `gate` refuses an existing `gate.json` or `gate.md`, `verify` refuses a folder that is not empty, and `layout` refuses an existing `--out` file; `bates`, `search` and `counts` only print. It never edits the core's records, the stored originals, the assertions file, or the OCR text; corrections are a separate append-only log.
- **Runs:** Python standard library. `transcript.py layout --digit-passes` also runs the local `pdftoppm` and `tesseract` programs on page images in a temporary folder that it deletes; no other command runs an outside program.
- **Sends and spends:** nothing. The scripts make no network calls and use no paid service.
- **Default:** every run is a report for a lawyer to read. A ready row means the quotation matches a reviewed location; it does not file, send, or insert anything into work product, and it is not a judgment of relevance, admissibility, or authenticity.
- **Asks before:** working on client-privileged transcripts or productions in a workspace the owner has not approved for that matter (AUTHORIZATION.md Tier 2 item 9); recording or changing a support review, `verified_against_image`, a transcript review, or a correction under a person's name (each entry says who looked at the page image; a model's own reading is recorded under the model's name, never as the person's); writing anywhere the person has not named; or sending record text to any outside service.

## Inputs required

- One or more `evidence-ingest` extraction folders and the `check.json` produced from them, with the assertions file still at the path the check recorded.
- Whether the matter uses Bates numbers, and their prefix (for example `SYNTH`) or an explicit pattern. Without one, matches are reported only as unconfirmed candidates, because a generic pattern also matches form numbers, ZIP codes, and standards.

## Method

Run from this skill folder.

1. **Confirm the core run.** The check report must be `check@3` (written by evidence-ingest 0.3.0 or any later release that still writes `check@3`); an older report is refused with an instruction to re-run the check. Each time it runs, the gate re-verifies what the check relied on instead of trusting the report's flags: the assertions file, each stored original (present, not a symlink, inside its folder, matching its hash), each extraction ID recomputed from its record, the primary and supplement page text, and every corrections and transcription file the check used. Any mismatch stops the gate; re-run `evidence-ingest` check. Never repair a record to make it pass. Reading conflicts are recomputed from those verified page texts and transcription files. Deleting `layer_comparison` from the check report does not clear one.
2. **Bates numbers.** `python3 -B scripts/legal_gate.py bates --extraction <folder> --prefix <PREFIX> [--pattern '<regex>']`. Each page reports `found`, `none`, `ambiguous` (several candidates, or the primary text and the OCR supplement disagree; none chosen), `unconfirmed_candidates` (no prefix configured), or `no_text`. The gate searches the primary text and the OCR supplement. `bates_layer` is `primary`, `ocr_supplement`, or `both`. A number found only in the supplement is OCR: the pin can use it, and the citation is not quotation-ready until the review sets `verified_against_image: true`. A number that exists only as an image is missed when the core did not OCR that image.
3. **Gate.** `python3 -B scripts/legal_gate.py gate --check <check.json> --extraction <folder> [...] --out <new folder> [--prefix <PREFIX>] [--require-bates]` (`--require-bates` needs `--prefix` or `--pattern`). Writes `gate.json` and `gate.md`. Exit 0 only when every assertion has at least one citation, at least one citation was gated, and every citation is ready; 4 otherwise. Assertions with no citation (and a report with no assertions) are listed in `assertion_issues`; a ready row means that citation is ready, not that the report is complete.
4. **A citation is quotation-ready only when all hold:**
   - the cited source version and page exist and were extracted;
   - the quote is an **exact** match in the **raw** text at **one** location (normalized, correction-only, and ambiguous matches are blocked: conform the quotation to the source, quote the corrected text with the correction disclosed, or name the occurrence);
   - the citation's `doc_id` matches the document its source hash identifies (a mislabeled pin cite is blocked; correct the citation);
   - a current `supported` review is recorded, bound to the statement, quote, passage, page, source version, and exact location (the check's complete `review_binding`), and the review in the assertions file equals that binding;
   - for quotes from OCR text (an OCR page or the OCR supplement of a native page) or found only in a recorded transcription, the review sets `verified_against_image: true`;
   - no recorded reading marks part of the quote uncertain, and no word the quote contains is a listed disagreement between that reading and the quote's own text layer (`native`, `ocr`, or `ocr_supplement`). A one-character word such as `5` or `A` counts when it is a whole word of the quote. Either conflict blocks until `verified_against_image: true`. The conflict stays on the row after confirmation, and `gate.md` still names it when another reason blocks the citation. A disagreement on another layer, on words outside the quote, or only in word order does not;
   - no other loaded version of the document is unresolved, and the cited version is not superseded;
   - with `--require-bates`, the page has exactly one confirmed Bates number.
5. **Transcripts (page:line).** For scanned transcripts with numbered lines, after the core `ingest` with OCR:
   - `python3 -B scripts/transcript.py layout --extraction <folder> --pdf <source.pdf> --digit-passes --proceeding "<name>" [--volume "<vol>"] --out <lines.json>` maps every OCR row to a printed line and the page to a printed page number. The digit passes are separate digits-only readings of the margin numbers and of the footer below the transcript box; both engine readings are kept. Each line gets a status: `ocr_both`, `margin_pass_only`, `page_pass_only`, `disagreement_spacing_resolved`, `inferred_spacing` (a position guessed from spacing; never cited), or `unresolved`. A footer number that shares its line with other text is not a page number; a printed page that disagrees with both neighbours, or with the page offset most of the file shares, is flagged, not changed, and cannot carry a page:line citation until a `printed_page` correction records what the image shows.
   - `python3 -B scripts/transcript.py search --lines <lines.json>... --query "<text>" [--variants <name-variants.json>] [--corrections <corrections.json>]` returns hits with their line status, including phrases that run across a line or page break. A hit is never a citation.
   - To cite, open the page image (render it; do not rely on the OCR text), write the passage (source SHA-256, PDF page and line range for each page it covers, the quotation, the speaker), and run `verify` once to get its `passage_binding_sha256`. Then record a review bound to that value, under the name of whoever actually read the image (see Boundary): reviewer, date, scope (`rows`, `full_page`, `region`, or `footer_only`), the hash of each image read, what was inspected (`text`, `speaker`, `printed_page`, `line_numbers`: `match`, `mismatch`, or `not_inspected`), and `observed_text` as read from the image.
   - `python3 -B scripts/transcript.py verify --lines <lines.json>... --passages <passages.json> [--corrections <corrections.json>] --out <new folder>` writes `verify.json` and `verify.md`. `verified_page_line` (for example `38:17-18`, or `38:25-39:2` across a page break) needs a current review with text, printed page, and line numbers inspected as a match, observed text containing the quotation, a citable printed page, and no line in range whose position is inferred or unresolved. A `footer_only` review never verifies text. A passage whose page has no line grid (exhibits, covers, indexes without numbers) or whose line positions are not citable gets `verified_text_pdf_page` and a PDF-page reference. Exit 0 only when every passage is verified.
   - **Corrections** (`transcript-corrections@1`) are an append-only log beside the OCR, never edits to it: the OCR reading, the confirmed reading, the line, the field (`text`, `speaker`, `printed_line`, `printed_page`), reviewer, date, and the image hash read. `kind: printed_in_original` keeps a word the transcript itself prints wrongly, as printed, and flags it. A later entry with `retracts` withdraws an earlier one. A quotation that matches only after corrections names them. Adding, changing, or retracting a correction that touches a reviewed passage makes its review stale.
   - **Name variants** (`name-variants@1`) record a confirmed spelling and the OCR misreadings of it, with where the spelling was confirmed. Search uses them to find and flag; they never change text.
   - `python3 -B scripts/transcript.py counts --lines <lines.json>...` reproduces line-status and printed-page totals from the line maps.
   Formats: `references/transcript-formats.md`.
6. **Report** each citation's pin cite (`SYNTH-000002 (memo p. 2)`), every blocking reason, and every uncited assertion by its ID. Do not drop blocked citations or uncited assertions from the report; the lawyer decides what to do with them.

## Output

- `lines.json` (`transcript-lines@1`), `verify.json` and `verify.md` (`transcript-verify@1`) for transcripts.
- `gate.json` and `gate.md`: per citation, pin cite, Bates number (if found), `quotation_ready`, blocking reasons, and `reading_conflicts` when a recorded uncertainty or word disagreement touches the quote; `assertion_issues` for assertions with no citation.
- A short summary: how many citations are ready, and what blocks the rest.

## Quality bar

- No citation is marked ready on a normalized, corrected-only, wrong-page, or unreviewed match.
- No Bates number is guessed when the page has none or several.
- No uncited assertion disappears from the output, and an incomplete report never exits 0.
- The report states that it covers record citations only, not legal authority, and that readiness is not a judgment of relevance, admissibility, or document authenticity.

## Known limitations

- Bates detection is a regular expression over the primary text and the OCR supplement. Numbers that exist only as images are missed when that supplement was not produced. A supplement-only number stays unverified until someone confirms the page image. Disagreement between the two layers is not resolved by picking one.
- Transcript layout assumes numbered lines in a left margin and the printed page number as the lowest text on the page, below the transcript box (or a "Page N" footer). Other layouts need checking before use; the margin and footer fractions are parameters of `layout_page`.
- Speaker labels are pattern-matched (`Q.`, `A.`, `THE COURT:`, `MR. NAME:`, titles such as `AGENT`, `D.A.`); who `Q.` and `A.` are must come from the examination heading and the reviewer.
- Transcript reviews, corrections, and name variants are unauthenticated entries; the tool reports them and does not verify who made them.
- Reviewer names and `verified_against_image` are unauthenticated entries in the assertions file; the gate reports them and does not verify who made them.
- Hash checks detect inconsistency with recorded identities. They do not authenticate a reviewer, certify a document's origin, or make an arbitrarily rewritten set of records trustworthy.
- The gate mirrors the core's extraction-identity algorithm rather than importing the core; tests check parity for extraction@1 and @2. A new extraction schema needs a matching gate change.
- A reading conflict is words, not order. Column or table reflow can flag names, numbers, or negations as out of order without changing them; that order flag alone does not show on the gate row.
- A `partially_supported` review blocks quotation readiness, the same as no review.
- Evaluation status: structurally checked; script regression tests pass (see `evals/results.md`); no behavioral evaluation has been run.

## Platform notes

- Requires a shell to run the script. `-B` keeps bytecode caches out of the skill folder.
