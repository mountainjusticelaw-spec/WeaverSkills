---
name: evidence-ingest-legal
description: Legal-record extension for evidence-ingest. Adds Bates-number pin cites and a strict quotation gate for record citations in briefs, motions, memos, and discovery review - exact raw-text quotes only, named human support review bound to the passage, and image confirmation for OCR pages. Use after evidence-ingest has produced extraction records and a check report for discovery, exhibits, productions, or transcripts. Does not check legal authority such as cases or statutes.
compatibility: Python 3.10+ standard library; reads evidence-ingest extraction@1 and check@1 records; no network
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
- Whether the matter uses Bates numbers, and their pattern if it is not like `ABC-000123` or `ABC000123`.

## Method

Run from this skill folder.

1. **Confirm the core run.** The check report must be current: if the assertions file changed after the check, the gate refuses; re-run `evidence-ingest` check.
2. **Bates numbers.** `python3 -B scripts/legal_gate.py bates --extraction <folder> [--pattern '<regex>']`. Each page reports `found`, `none`, `ambiguous` (several candidates; none chosen), or `no_text`. Bates read by OCR carry a note to confirm against the image.
3. **Gate.** `python3 -B scripts/legal_gate.py gate --check <check.json> --extraction <folder> [...] --out <new folder> [--require-bates]`. Writes `gate.json` and `gate.md`. Exit 0 when every citation is ready, 4 otherwise.
4. **A citation is quotation-ready only when all hold:**
   - the cited source version and page exist and were extracted;
   - the quote is an **exact** match in the **raw** text (normalized or correction-only matches are blocked: conform the quotation to the source, or quote the corrected text with the correction disclosed);
   - a named human reviewed support, bound to the current passage hash, page, and source version, with status `supported`;
   - for OCR pages, the review sets `verified_against_image: true`;
   - with `--require-bates`, the page has exactly one Bates number.
5. **Report** each citation's pin cite (`SYNTH-000002 (memo p. 2)`) and every blocking reason. Do not drop blocked citations from the report; the lawyer decides what to do with them.

## Output

- `gate.json` and `gate.md`: per citation, pin cite, Bates number (if found), `quotation_ready`, and blocking reasons.
- A short summary: how many citations are ready, and what blocks the rest.

## Quality bar

- No citation is marked ready on a normalized, corrected-only, wrong-page, or unreviewed match.
- No Bates number is guessed when the page has none or several.
- The report states that it covers record citations only, not legal authority.

## Known limitations

- Bates detection is a regular expression over extracted text; numbers stamped only as images on native-text pages are missed (the core does not OCR those pages).
- Transcript page:line pin cites are not produced in this version.
- The gate trusts the reviewer fields in the assertions file; it does not authenticate reviewers.
- Evaluation status: structurally checked; script regression tests pass (see `evals/results.md`); no behavioral evaluation has been run.

## Platform notes

- Requires a shell to run the script. `-B` keeps bytecode caches out of the skill folder.
