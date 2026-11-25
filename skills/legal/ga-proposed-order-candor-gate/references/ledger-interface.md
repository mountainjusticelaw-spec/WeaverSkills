# Ledger interface

The gate takes two inputs it does not produce: the **retrieval ledger** (what was retrieved, from where, and what the reviewer concluded) and the **text of each authority** it will check quotations against. This file defines the ledger the gate reads, and the fields it needs from a statute-authority ledger so statute and rule rows can be consumed instead of duplicated.

The gate's own format below is a consumer specification written by this skill. It is not an adopted schema from the statute-authority work. Map that work's rows into it once they exist.

## Pipeline

```
python3 scripts/extract_and_parse_cites.py ORDER.txt [--record-index IDX.json] --out extraction.json
python3 scripts/verify_quote_exactness.py --extraction extraction.json --sources sources.json --out quotes.json
python3 scripts/gate_verdict.py --extraction extraction.json --ledger ledger.json --quotes quotes.json \
        --out audit_log.json --markdown report.md
```

`sources.json` maps each authority key to a text file and its tier and scope (see the fixtures under `evals/fixtures/`). Every authority key in the extraction needs a ledger entry, and the ledger records the sha256 of the exact document text, so editing the document after verification holds the filing until it is re-extracted and re-checked.

## Ledger format, `candor-gate-ledger/1`

```json
{
  "schema": "candor-gate-ledger/1",
  "document": {"title": "...", "artifact": "proposed_order", "run_date": "YYYY-MM-DD", "source_sha256": "<from extraction.json>"},
  "venue": {"row": "<row from circuit-ai-orders.md>", "court": "<court the order was read for>", "judge": "<assigned judge>",
            "row_status": "verified_excerpt", "ai_order_applies": true,
            "certification_required": true, "certification_status": "pending_attorney_signature",
            "trigger_language": "<quoted from the order>"},
  "authorities": {
    "<authority key from the extraction>": {
      "retrieval": {"tier": "PRIMARY_VIA_CONNECTOR", "scope": "full_opinion", "full_text_retrieved": true,
                    "tool": "...", "retrieved_on": "YYYY-MM-DD", "source_ref": "..."},
      "exists":     {"status": "PASS", "note": ""},
      "says_it":    {"status": "PASS", "note": ""},
      "still_good": {"status": "PASS", "checked_on": "YYYY-MM-DD", "note": ""},
      "controls":   {"status": "PASS", "note": "", "court": "Court of Appeals of Georgia", "rule33_2_facts": {"decision_date": "YYYY-MM-DD", "reported": true, "votes": ["full", "full", "dissent"]}, "cited_portion": "Division 2"},
      "version":    {"status": "NOT_APPLICABLE"}
    }
  },
  "quote_checks": {"Q1": {"speaker": "majority"}},
  "record_checks": {"RC1": {"status": "PASS", "note": ""}},
  "acknowledged_warnings": [{"code": "RECORD_CITE_OUT_OF_RANGE", "detail_contains": "R. 999", "reason": "..."}],
  "attorney": {"reviewed": false, "reviewer": null, "reviewed_on": null}
}
```

Allowed values: `artifact` is `proposed_order`, `inbound_proposed_order`, `brief` or `other`. Check statuses are `PASS`, `FAIL`, `UNVERIFIED`; `controls` and `version` also take `NOT_APPLICABLE`. `speaker` is `majority`, `statute_text`, `rule_text`, `constitution_text`, `concurrence`, `dicta`, `dissent`, `party_argument`, `headnote`, `syllabus` or `editorial`. `certification_status` is `not_required`, `pending_attorney_signature` or `signed_by_attorney`.

## What the gate does with the ledger

The ledger states conclusions. The gate re-derives or caps what it can:

- A PASS from a tier that is not primary, or from a scope that is a summary or headnote, is downgraded to UNVERIFIED.
- A primary retrieval needs `retrieved_on` as a real calendar date written `YYYY-MM-DD`. Missing is `RETRIEVAL_DATE_MISSING`, a value that is not a date is `RETRIEVAL_DATE_INVALID`, and a date after the run date is `RETRIEVAL_DATE_AFTER_RUN` (all open). A date more than 30 days before the run date draws a `RETRIEVAL_STALE` review note (the 30 days is this skill's own convention).
- The court that decided a case comes from the citation. When the citation does not name it, set `controls.court`; with neither the gate reports `COURT_UNIDENTIFIED` (open) and does not pass "Controls here". When the citation and `controls.court` disagree about whether it is the Court of Appeals of Georgia, the gate reports `COURT_CONFLICT` (open). Only a Court of Appeals decision is classified under Rule 33.2; any other named court is judged by the reviewer and carries a review note.
- A Court of Appeals decision's Rule 33.2 class is computed from `rule33_2_facts`; a declared class is not read. Without the facts, `controls` is UNVERIFIED. For a decision before August 1, 2020 whose `votes` (or any portion's votes) do not have exactly three entries, add `"en_banc": true` or `false`; without it the gate cannot classify the decision and reports `CONTROLS_INPUTS_MISSING`.
- A `controls` status of `FAIL` is kept even when the computed class is binding. The computed class can lower a PASS; it never raises a FAIL.
- A PASS on `still_good` needs `checked_on`.
- A statute, rule or constitutional provision needs `version` PASS with a `ledger_row` and a primary-tier source. Statute rows that do not say `incorporates_2026_acts: true` draw a currency review note.
- A physical-precedent-only decision must carry the mark in each full cite's own trailing parenthetical, for example `(physical precedent only)`. Words in the next sentence, inside a quotation, or negated ("not physical precedent") do not count, and an extraction that carries no parentheticals cannot show a mark. A parenthetical that cites another authority ("(citing Doe, 100 Ga. 5 (1990))") is that authority's text: it is stepped over, a mark in it belongs to the authority it cites, and a mark in the next parenthetical belongs to this cite. Words inside inner parentheses of a mark do not count either. Short and `Id.` cites to such a decision draw a `PHYSICAL_PRECEDENT_SHORT_CITE` review note.
- Every pinpoint cited for an authority (full, short and `Id.` cites) is listed in a `PINPOINTS_UNCHECKED` review note. The gate does not check pinpoints.
- `venue.court` and `venue.judge` must be non-empty text whenever a venue row is named, and the audit echoes them (`VENUE_COURT_OR_JUDGE_MISSING`, open). An unknown venue is reported once as `VENUE_UNKNOWN`.
- Quotation results come from the quote checker, not from the ledger. The ledger adds only who is speaking. The gate refuses results it cannot tie to this extraction: a different document hash or a different set of quotations is `QUOTE_RESULTS_STALE` (blocker), results with no quotation digest are `QUOTE_RESULTS_UNBOUND` (open), and a result status the gate does not recognize is `QUOTE_STATUS_UNRECOGNIZED` (open). A result with no `quote_id` leaves that quotation unchecked.
- Bracketed alterations in a quotation that otherwise matches are listed in a `QUOTE_BRACKETED_ALTERATION` review note, naming each bracket and the source words it replaced. A bracket that changes a word that can reverse meaning is an `ALTERED` quotation. A bracket at the very end of a quotation is marked `open_ended` and reported with the source words up to the clause boundary, five at most, that it most plausibly replaced.
- Acknowledging a blocking extraction warning needs a non-empty `reason`; it is kept in the audit log as a review item.

## What the gate needs from a statute-authority ledger row

| Field | Why |
|---|---|
| Stable row id (`ledger_row`) | Ties the gate's "Right version" check to one row |
| Section and subsection | Matches the extractor's key, for example `OCGA 9-15-14` |
| Text source tier and scope | `PRIMARY_OFFICIAL` or `PRIMARY_VIA_CONNECTOR` with `statute_text`; a mirror cannot verify |
| Retrieval date and tool | Audit trail; "via connector, not direct" labelling |
| Session or compilation the text reflects | So the gate can say whether the 2026 acts are incorporated |
| Effective date and any applicability clause | Right version on the operative date |
| Amendment and repeal notes with a checked-on date | Still good |

Until those rows exist, a statute citation can pass only if the reviewer retrieves its text from a primary source and fills the entry by hand.
