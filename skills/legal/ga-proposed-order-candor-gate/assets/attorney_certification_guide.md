# Attorney certification guide

Some courts require a signed certification when AI was used to prepare, draft, alter or review a filing. This guide says what the gate does and does not do about that, and what the attorney has to do.

## What the gate does

- Records the venue's circuit-orders row and whether an AI order applies.
- Quotes the order's trigger language into the audit log when a certification is required.
- Marks the certification `pending_attorney_signature` until the attorney says otherwise.
- Never holds a filing only because a certification is pending. Pending is an attorney action item. It does hold the filing when the venue is unknown, the order's row is only a lead, or applicability has not been determined.

## What the gate does not do

It does not draft the certification, fill in a court's form, pre-sign, or choose the answers. There is deliberately no certification template in this package. A stand-in form could be filed in place of the court's own, or its wording could be mistaken for the court's.

## What the attorney does

1. Get the court's own form from the order itself (the Appalachian superior-court order, for example, attaches its Exhibit A) or from the clerk or chambers. Some orders have no form and want a statement in the paper itself, before the signature block; take its wording from the order.
2. Decide whether AI was used in the way the order describes, counting this gate's review if the order reaches AI used to "review" a filing. That decision is yours; the gate lists the trigger language and stops.
3. Complete and sign the court's form yourself. A mistake, lack of technical expertise or time pressure is not accepted as a good-faith excuse under the Appalachian order as excerpted.
4. Record the signature in the ledger (`certification_status: signed_by_attorney`, with the reviewer and the date under `attorney`) and re-run the gate so the audit log reflects it. Recording it does not change the verdict.
5. Read every authority's full text before filing. A real case cited for a proposition it does not support passes every mechanical check.

## If an AI order may apply and the row is only a lead

Read the court's current order, and the assigned judge's, before filing. Ask chambers if it cannot be found. Do not rely on the absence of a row.
