---
name: evidence-ingest-legal
description: Legal-record extension for evidence-ingest. Adds Bates-number pin cites and a strict quotation gate for record citations in briefs, motions, memos, and discovery review - exact raw-text quotes at a single location, a current recorded support review bound to the claim and exact location, image confirmation for OCR text and for a recorded reading that conflicts with the quote, and a failing result when any assertion is uncited. Use after evidence-ingest has produced extraction records and a check report for discovery, exhibits, productions, or transcripts. Does not check legal authority such as cases or statutes.
---

# Evidence Ingest — Legal Records Extension

## Purpose

Apply the conventions legal work needs on top of the general `evidence-ingest` records: a production-number pin cite for each cited page, and a gate that says whether each quotation is ready to appear in work product. The core stays domain-neutral; everything legal-specific lives here.

## When to use

- Preparing record citations for a filing, brief, motion, or internal memo from discovery, exhibits, productions, or transcripts.
- Reviewing quotations someone else (a colleague or a model) pulled from the record.
- Finding the Bates number for each cited page.

## When not to use

- Without `evidence-ingest` records: run that skill first.
- Checking cases, statutes, rules, or other legal authority: use a citator. This extension never confirms authority.
- Judging whether an argument is sound or a fact is legally significant: that is the lawyer's call.
- Confidential client material on a host or workspace not approved for it.

## Inputs required

- One or more `evidence-ingest` extraction folders and the `check.json` produced from them, with the assertions file still at the path the check recorded.
- Whether the matter uses Bates numbers, and their prefix (for example `SYNTH`) or an explicit pattern. Without one, matches are reported only as unconfirmed candidates, because a generic pattern also matches form numbers, ZIP codes, and standards.

## Method

Run from this skill folder.

1. **Confirm the core run.** The check report must be `check@3` (evidence-ingest 0.3.0 or 0.3.1); an older report is refused with an instruction to re-run the check. Each time it runs, the gate re-verifies what the check relied on instead of trusting the report's flags: the assertions file, each stored original (present, not a symlink, inside its folder, matching its hash), each extraction ID recomputed from its record, the primary and supplement page text, and every corrections and transcription file the check used. Any mismatch stops the gate; re-run `evidence-ingest` check. Never repair a record to make it pass. Reading conflicts are recomputed from those verified page texts and transcription files. Deleting `layer_comparison` from the check report does not clear one.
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
5. **Report** each citation's pin cite (`SYNTH-000002 (memo p. 2)`), every blocking reason, and every uncited assertion by its ID. Do not drop blocked citations or uncited assertions from the report; the lawyer decides what to do with them.

## Output

- `gate.json` and `gate.md`: per citation, pin cite, Bates number (if found), `quotation_ready`, blocking reasons, and `reading_conflicts` when a recorded uncertainty or word disagreement touches the quote; `assertion_issues` for assertions with no citation.
- A short summary: how many citations are ready, and what blocks the rest.

## Quality bar

- No citation is marked ready on a normalized, corrected-only, wrong-page, or unreviewed match.
- No Bates number is guessed when the page has none or several.
- No uncited assertion disappears from the output, and an incomplete report never exits 0.
- The report states that it covers record citations only, not legal authority, and that readiness is not a judgment of relevance, admissibility, or document authenticity.

## Known limitations

- Bates detection is a regular expression over the primary text and the OCR supplement. Numbers that exist only as images are missed when that supplement was not produced. A supplement-only number stays unverified until someone confirms the page image. Disagreement between the two layers is not resolved by picking one.
- Transcript page:line pin cites are not produced in this version.
- Reviewer names and `verified_against_image` are unauthenticated entries in the assertions file; the gate reports them and does not verify who made them.
- Hash checks detect inconsistency with recorded identities. They do not authenticate a reviewer, certify a document's origin, or make an arbitrarily rewritten set of records trustworthy.
- The gate mirrors the core's extraction-identity algorithm rather than importing the core; tests check parity for extraction@1 and @2. A new extraction schema needs a matching gate change.
- A reading conflict is words, not order. Column or table reflow can flag names, numbers, or negations as out of order without changing them; that order flag alone does not show on the gate row.
- A `partially_supported` review blocks quotation readiness, the same as no review.
- Evaluation status: structurally checked; script regression tests pass (see `evals/results.md`); no behavioral evaluation has been run.

## Platform notes

- Requires a shell to run the script. `-B` keeps bytecode caches out of the skill folder.
