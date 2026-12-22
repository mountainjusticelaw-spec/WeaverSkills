# Circuit and judge AI standing orders

A matrix of Georgia courts' AI standing orders, used to decide whether a filing needs a certification and whether the gate can treat the venue as known. The Appalachian rows were verified 2026-11-25 via connector, not direct (Tavily extract of the court's posted PDF, read in excerpts). Rows dated 2026-12-21 are leads from web searches and page summaries. **Read the court's current order before filing.** Orders change, and a row here is a pointer, not a substitute.

## How the gate uses this file

- The venue row in the ledger names a row below and records its status: `verified_excerpt`, `verified_full`, `lead` or `none`.
- A `lead` or `none` row, an unknown venue, or an undetermined answer to "does an AI order apply" holds the filing. A lead cannot clear a filing, in either direction.
- When a verified order requires a certification, the gate records it as an attorney action item. It does not prepare, fill in or sign the court's form.

## Rows

| Row | Court | Status | What is known |
|---|---|---|---|
| `appalachian-superior` | Superior Courts of the Appalachian Judicial Circuit (Pickens, Gilmer and Fannin Counties) | `verified_excerpt`, Med-High | Standing order on AI use, effective immediately and applicable to all filings submitted after May 18, 2026. It governs preparation of "all briefs, proposed orders, and other written submissions filed in this court's criminal and civil dockets," plus evidence. Any attorney or self-represented party who "uses AI in any capacity to prepare, draft, alter or review a filing or evidence" must sign and certify the order's Exhibit A. Noncompliance may bring striking of the filing or evidence, sanctions or disciplinary referral. Mistake, lack of technical expertise and time constraints are not accepted as good-faith excuses. It cites Ga. R. Prof. Conduct 1.1 and 3.1 and attaches Shahid and Payne as exhibits. Posted at appalachiancourts.com under a May 2026 upload path. Read in excerpts; read the PDF before relying on any term not quoted here |
| `appalachian-juvenile` | Juvenile Courts of the same three counties | `verified_excerpt`, Med-High | A separate PDF on the same site with the same operative terms for juvenile filings. Confirm separately |
| `blue-ridge-superior` | Superior Court of Cherokee County (Blue Ridge Judicial Circuit) | `lead`, 2026-12-21 | Standing order reported as signed August 21, 2026 by the circuit's four judges, recorded October 2, 2026 (Superior Book 202, pages 2268 to 2269) and applying to filings submitted after entry, civil and criminal: briefs, proposed orders and other written submissions. Reported trigger: AI used "in any capacity to prepare, draft or review a filing." Reported duty: a statement before the signature block that names the tool, with two certifications under penalty of perjury (independent review; every citation exists and supports its proposition). No court form is reported. WSB-TV reports that the order is also filed in each case, so check the case docket. Sources: theexpertrecord.com/ai-in-court/cherokee-county-ai-standing-order (its author read the clerk's PDF) and WSB-TV, October 7, 2026. The clerk's PDF at cherokeecourtclerk.com was not opened here |
| `cherokee-magistrate` | Magistrate Court of Cherokee County | `lead`, 2026-12-21 | A separate, earlier order. tribuneledgernews.com reported in mid-2025 that a filing must name any AI tool used to create, prepare, draft or review it and certify independent review. The order was not found or opened, and its date is not stated |
| `southern-judicial-circuit` | Southern Judicial Circuit | `lead` | A claimed order dated May 28, 2026. The PDF could not be fetched, so no terms are recorded and none may be assumed |
| `cherokee-circuit`, `mountain-circuit`, `fulton-leftridge` | Cherokee Judicial Circuit (Bartow and Gordon Counties, not Cherokee County, which is `blue-ridge-superior`); Mountain Judicial Circuit; a Fulton County judge's order | `lead` | Seen only on secondary trackers. A tracker describes "dismissal or default judgment" language in the Fulton order; that is unverified and the gate records no sanction terms for any lead row |
| `dekalb-state-div6` | DeKalb State Court, Division 6 | `lead` | The order found is one judge's, not a county-wide rule. Do not generalize it to DeKalb County |
| `official-pdfs-not-read` | Towaliga Judicial Circuit; Fulton Superior Court, Judges Emadi, Ellerbe and Schwall; DeKalb Superior Court, Division 5; Douglas County Juvenile Court | `lead`, 2026-12-21 | AI orders posted on the courts' or clerks' own sites, seen in search results. None was read in full; the Towaliga PDF was read as a summary and its signing date is not legible |
| `unknown` | Venue not identified | none | HOLD. Identify the court and the assigned judge, then look for the circuit's and the judge's orders |

One web search each on 2026-12-21 found no AI order for the Enotah Judicial Circuit (Union, Towns, Lumpkin and White Counties) or the Northeastern Judicial Circuit (Hall and Dawson Counties). They stay `none`: no clerk, chambers or court website was checked.

All other Georgia courts and judges are `none`: not checked. Absence from this table is not evidence that no order exists.

## Practical traps

1. **The gate is itself AI use.** The Appalachian order's trigger language reaches AI used to "review" a filing. Running this gate, or any AI-assisted review, in that circuit may require the certification. Whether it does is the attorney's call; the gate lists the trigger language and leaves the certification pending.
2. **Proposed orders are covered.** The Appalachian superior-court order expressly reaches proposed orders, the artifact this skill exists for.
3. **Two orders, not one.** The superior-court and juvenile-court orders are separate documents. An earlier summary treated them as one.
4. **Certification is the attorney's.** Use the court's own form, or the wording the order requires where there is no form. Do not draft a stand-in; see `assets/attorney_certification_guide.md`.
5. **Judge-level orders.** A circuit with no order may still have a judge who does. Ask chambers or check the judge's page.

## Keeping this file current

Re-check each row at the start of any run that depends on it. When a lead is read in full, change its status and record the date, the tool and the tier in the same change that relies on it. Add a row only for an order that was actually retrieved.
