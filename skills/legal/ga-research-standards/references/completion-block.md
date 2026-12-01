# COMPLETION block

Standard section 7: no work product is called "complete", "done" or "final" without this block at the end. Template, counting rules and the per-skill placement.

## Template

```
COMPLETION
Materials produced: [n]   Opened and reviewed: [n] ([x]%)   Not reviewed: [list]
Authorities cited: VERIFIED [n] / LEAD [n] / CHECK CURRENCY [n] / AUTHORITY NOT FOUND [n]
Cases carrying "Citator not run": [n] of [n]
Deadlines stated: [n], all TENTATIVE
Open items for the attorney: [list]
Items the attorney must personally confirm: [local orders, pending bills, citator checks]
```

The standard's wording is "Open items for George" and "Items George must personally confirm". The skills say "the attorney". The structure and the seven lines are the standard's.

## Counting rules

- **Materials produced** counts the files, documents or exhibits in the package under review. **Opened and reviewed** counts the ones actually opened and read, with the percentage. **Not reviewed** lists each unopened item by its identifier. A document that could not be opened (corrupt, unreadable scan, password-protected) is listed NOT REVIEWED and never summarized.
- **Authorities cited** counts each authority once, under the first line that applies: FAILED or REPEALED (named in the open items and not in the four counts, even when the authority also carries a CHECK CURRENCY flag), then AUTHORITY NOT FOUND, then CHECK CURRENCY (a flag on any other status still counts here, so the flag never double-counts), then VERIFIED, then LEAD. The four counts plus the named FAILED and REPEALED authorities equal the authorities cited, and the audit table shows the same totals. Status vocabulary: crosswalk section 3.
- **Cases carrying "Citator not run"** counts the cited cases that have no attorney-recorded citator run. No skill runs a citator, so at the start every cited case counts. When the attorney records a dated citator run for a case (service, date, result), that case leaves the count, its audit row carries the attorney-reported run in place of the sentence, and the open items say which cases and when.
- **Deadlines stated** counts every computed date. Each is TENTATIVE. If no deadline was computed, write "0, none computed". Do not omit the line.
- **If any count is zero because the work was not done, say so.** A zero is stated, never omitted.

## Placement by skill

| Skill | Where it goes | Notes |
|---|---|---|
| Strategist | After the Citation Audit Table, outside the document, and outside the "Note to attorney" line cap | Required on Deliverable and Deep outputs, and on any output that calls itself complete, done or final. Quick and Standard answers that make no such claim do not need it |
| Gate | Output item 6, after the verdict | Counts are VERIFIED 0 by construction, because the gate never clears a citation. "Deadlines stated: 0" |
| This package (audits) | At the end of the audit report | An audit is not a final work product, and says so |

## Example (invented figures)

```
COMPLETION
Materials produced: 12   Opened and reviewed: 9 (75%)   Not reviewed: exhibits C, D, F
Authorities cited: VERIFIED 0 / LEAD 14 / CHECK CURRENCY 2 / AUTHORITY NOT FOUND 1
Cases carrying "Citator not run": 6 of 6
Deadlines stated: 2, all TENTATIVE
Open items for the attorney: the authority not located at audit row 11 (nonexistence not established); the two conflicting calendar-call notices
Items the attorney must personally confirm: the judge's standing order; every citator check; the 2026 act flagged CHECK CURRENCY
```
