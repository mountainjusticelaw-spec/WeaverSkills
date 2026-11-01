---
name: evidence-ingest-legal
description: Legal-record extension for evidence-ingest. Adds Bates-number pin cites and a strict quotation gate for record citations in briefs, motions, memos, and discovery review - exact raw-text quotes at a single location, a current recorded support review bound to the claim and passage, and image confirmation for OCR text. Use after evidence-ingest has produced extraction records and a check report for discovery, exhibits, productions, or transcripts. Does not check legal authority such as cases or statutes.
compatibility: Python 3.10+ standard library; reads evidence-ingest extraction@1/@2 records and check@2 reports (evidence-ingest 0.2.0); no network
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

1. **Confirm the core run.** The check report must be `check@2` and current: if the assertions file changed after the check, or a stored original no longer matches its hash, the gate refuses; re-run `evidence-ingest` check.
2. **Bates numbers.** `python3 -B scripts/legal_gate.py bates --extraction <folder> --prefix <PREFIX> [--pattern '<regex>']`. Each page reports `found`, `none`, `ambiguous` (several candidates; none chosen), `unconfirmed_candidates` (no prefix configured), or `no_text`. Bates read by OCR carry a note to confirm against the image. Bates stamped as images on a native-text page are found only if the core's OCR supplement read them; the gate searches the primary text layer.
3. **Gate.** `python3 -B scripts/legal_gate.py gate --check <check.json> --extraction <folder> [...] --out <new folder> [--prefix <PREFIX>] [--require-bates]` (`--require-bates` needs `--prefix` or `--pattern`). Writes `gate.json` and `gate.md`. Exit 0 when every citation is ready, 4 otherwise.
4. **A citation is quotation-ready only when all hold:**
   - the cited source version and page exist and were extracted;
   - the quote is an **exact** match in the **raw** text at **one** location (normalized, correction-only, and ambiguous matches are blocked: conform the quotation to the source, quote the corrected text with the correction disclosed, or name the occurrence);
   - a current `supported` review is recorded, bound to the statement, quote, passage, page, and source version;
   - for quotes from OCR text (an OCR page or the OCR supplement of a native page) or found only in a recorded transcription, the review sets `verified_against_image: true`;
   - no other loaded version of the document is unresolved, and the cited version is not superseded;
   - with `--require-bates`, the page has exactly one confirmed Bates number.
5. **Report** each citation's pin cite (`SYNTH-000002 (memo p. 2)`) and every blocking reason. Do not drop blocked citations from the report; the lawyer decides what to do with them.

## Output

- `gate.json` and `gate.md`: per citation, pin cite, Bates number (if found), `quotation_ready`, and blocking reasons.
- A short summary: how many citations are ready, and what blocks the rest.

## Quality bar

- No citation is marked ready on a normalized, corrected-only, wrong-page, or unreviewed match.
- No Bates number is guessed when the page has none or several.
- The report states that it covers record citations only, not legal authority, and that readiness is not a judgment of relevance, admissibility, or document authenticity.

## Known limitations

- Bates detection is a regular expression over the primary text layer; numbers that exist only as images on a native-text page are missed.
- Transcript page:line pin cites are not produced in this version.
- Reviewer names and `verified_against_image` are unauthenticated entries in the assertions file; the gate reports them and does not verify who made them.
- Evaluation status: structurally checked; script regression tests pass (see `evals/results.md`); no behavioral evaluation has been run.

## Platform notes

- Requires a shell to run the script. `-B` keeps bytecode caches out of the skill folder.
