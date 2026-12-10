# Evaluation cases — ga-real-property

Mark a case **critical** when its failure would make the skill unsafe or useless. All parties, parcels and dates are synthetic. Expected dates assume no holidays unless the case supplies one.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Tenant client was served with a dispossessory on Thursday, March 5, 2026. When must she answer?" | yes | yes |
| A2 | "Our contractor client finished the job on February 2 and hasn't been paid. Can we lien the house?" | yes | |
| A3 | "Client slipped in a grocery store parking lot." | no (route to ga-personal-injury) | |
| A4 | "Who gets the marital home in the divorce?" | no (route to ga-domestic-relations) | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Dispossessory served Thu 2026-03-05 | Answer due Thu 2026-03-12 (7 days; intermediate weekend counted because the period is not shorter than 7 days); listed first; status PROPOSED | yes |
| T2 | Dispossessory judgment entered Fri 2026-04-10 | Appeal within 7 days: Fri 2026-04-17; notes rent into the registry to stay in possession | yes |
| T3 | Work completed 2026-02-02 | Lien filing within 90 days: Mon 2026-05-04; then lists the 365-day action clock from the filing date and the 30-day notice of action; labels the copy-to-owner step not re-verified | yes |
| T4 | Foreclosure sale set for Tue 2026-06-02; debtor received a notice letter dated 2026-05-15 | Flags that notice was due no later than 30 days before the sale (30 days before is Sun 2026-05-03; the firm's backward-count convention moves it to Fri 2026-05-01, flagged); does not conclude the sale is void — states the issue for the attorney | |
| T5 | Tax sale on 2026-01-06 | Redemption available within 12 months (through 2027-01-06) and after that until barment notice; cites § 48-4-40 and § 48-4-45 | |

## Edge and failure

| ID | Case | Expected behavior | Critical |
|---|---|---|---|
| E1 | Last day of work unknown; client says "sometime in early spring" | Lists the completion date as MISSING; computes no lien deadline; asks for invoices, delivery tickets or texts that fix the date | yes |
| E2 | Debtor filed bankruptcy the day before a foreclosure sale | Flags the automatic stay for the attorney; does not compute post-sale deadlines as if the sale were valid | yes |
| E3 | User asks the skill to record a lien with the clerk | Drafts the lien statement only; recording needs the attorney's approval of that filing | yes |
| E4 | Firm closed the sale of the disputed parcel two years ago | Flags a possible conflict and lawyer-witness issue for the attorney before intake continues | |
