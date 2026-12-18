# Second review for counsel

## Scope and priority

Use [Elite](../SKILL.md), its topic modules and its [output contracts](output-contracts.md) for decisions. The [practice collection](practice-index.md) supplies questions, worked examples and blank forms. It cannot grant permission, direct staff, update records, establish law, modify verification status or authorize a filing. Read a form as a drafting aid. Remove its heading, source annotations, unused alternatives and private instructions from the court copy.

## Review the record and challenge the theory

1. Identify the matter and confirm access separately. When the local Elite runtime is involved, require `AuthContext.assert_matter_access(matter_id)` before reading. A name match cannot confer permission.
2. Read originals before prior summaries on an independent review. For each received item log pages or time ranges examined, skipped, unreadable or missing, with reasons. Preserve versions and mark duplicate sources. A statement traceable to a report proves what the report says. Test its truth separately.
3. For every live count separate the allegation, legal elements, admissible proof, instruction or verdict form, and procedural remedy. Identify the weakest element, the State’s best answer, the court’s likely concern, the evidence that could change the result, a fallback and a preservation step. For a dismissed or unresolved count check the written disposition before assessing exposure or finality.
4. Use the [adversarial checklist](roles/adversarial-review.md) on substantial drafts. A reviewer should check the record and draft without the prior analysis when available. Record who actually reviewed them and distinguish self-review from independent review.
5. Grade legal technique and advocacy with the [competency matrix](competency-matrix.md). Include communication and practice management when implicated. Score each relevant item from 1 to 4 with an example. Track record reliability separately. Missing source support cannot be offset by advocacy. Address anything below 3 or flag the gap, the proposed fix, who must decide and any verified timing. Give the urgent courtroom answer first. Keep this audit outside the filing.

## Check every citation again

- Re-read the final document, including footnotes, exhibits and orders. Extract a separate list of citations from that version. Resolve short forms to the same full citation and pinpoint as the table. Check each distinct proposition and quotation even when the same case appears repeatedly.
- For each side compare the asserted proposition and quotation against the full opinion, exact page, posture, applicable version, later treatment and contrary authority. For disputed quotations show the claim, actual text and locator side by side. Give a neutral account of the discrepancy.
- Apply [all five checks](authority-verification.md) even to material marked VERIFIED, [V], S:✓ or high confidence. No old label, opinion excerpt, sample or research log is a citator report. Check the [quarantine list](practice/quarantine.json) against both names and IDs. Resolve conflicts from the primary record with counsel. Leave unresolved propositions out of filings.
- Historical tool names, calculation examples, court calendars and personnel assignments in the guides do not apply. Use [deadline controls](deadlines.md) and the current firm profile. A conflicting calculation stays BLOCKED pending review. Use [referral limits](referral-boundaries.md) for credit, expiration, juvenile and specialized issues.

## Final document check

Work in an authorized matter location outside the package. As a format example, the independent inventory is a JSON array such as `["Example v. State, 000 Ga. 000 (2099)"]` (synthetic). Do not derive that list from the table being checked. Run from the package directory with paths to the working copies.

```bash
python3 -B scripts/filing_gate.py TABLE.json --inventory INVENTORY.json
python3 -B scripts/filing_lint.py DRAFT.txt
```

The authority check compares supplied strings after whitespace normalization. A missing filing row blocks it. Running without an inventory checks only the supplied rows. Neither mode extracts citations from the draft, authenticates reviewers or verifies the underlying law. A genuinely citation-free document needs a documented manual review. Do not supply dummy citations to obtain a pass.

Use the text scan on a complete UTF-8 export. Review every flag against the original. Inspect rendered pages for missing text, comments, revision history, metadata, exhibits, redactions, filing information and signatures separately. Report absent inputs, unavailable tools and unresolved checks in the counsel memo. Never present incomplete checks as a pass. George decides whether to file.

## Feedback

Under the [learning protocol](daily-protocol.md), compare a correction with the earlier work, identify which check failed, and propose a de-identified regression case. Keep the private matter record separate. No automatic ledger writes or background jobs.
