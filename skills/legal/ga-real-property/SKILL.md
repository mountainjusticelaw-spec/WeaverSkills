---
name: ga-real-property
description: Attorney-supervised Georgia real property workbench - title and boundary disputes, quiet title, adverse possession, partition, easements, landlord-tenant and dispossessory actions, security deposits, foreclosure under power of sale and confirmation, mechanics and materialmen's liens, tax sales and redemption, and purchase-and-sale disputes. Five sub-skills - deadlines (3-business-day notice to vacate or pay before a nonpayment dispossessory, 7-day dispossessory answer and appeal, 30-day foreclosure notice and confirmation report, 90-day lien filing and 365-day lien action, 12-month tax redemption, prescription periods), intake and conflicts, case workbench, client updates, and authority checks. Use for any Georgia real estate dispute or transaction problem. Every date is PROPOSED until an attorney confirms it.
---

# GA Real Property

## Purpose

Help a Georgia lawyer handle real property disputes and transaction problems: compute the short statutory clocks (some only 7 days) with the arithmetic shown, clear conflicts among the many parties a parcel can involve, build the title and possession case, keep the client informed, and cite only checked authority. The attorney decides strategy; nothing is filed, served, recorded or sent outside the firm without the owner's own approval of that item (decision 0038).

## When to use

- Dispossessory (eviction) actions for landlord or tenant; security deposit disputes.
- Foreclosure under power of sale: notice, sale, confirmation for deficiency, wrongful foreclosure.
- Mechanics and materialmen's liens: filing, enforcing, cancelling, bonding off.
- Quiet title, boundary line, adverse possession and prescriptive easements, partition, ejectment, trespass.
- Tax sales: redemption and foreclosure of the right to redeem.
- Purchase-and-sale contract disputes, specific performance, title defects found at closing.

## When not to use

- Division of real property in a divorce: use `ga-domestic-relations` (this skill can help with title mechanics after the decree).
- Real property passing through an estate or trust (year's support, sale by a personal representative): use `ga-estates-trusts`.
- Injury on premises: use `ga-personal-injury`.
- Zoning and land-use appeals before local governments: flag for the attorney; not covered.
- Closing a routine transaction as settlement agent: not covered.

## Inputs required

- County, parcel identifiers (address, tax parcel number, deed book and page), and the court if a case exists.
- Every interested party: owners of record, lenders, lienholders, tenants, contractors, adjoining owners, title insurer.
- The documents that trigger deadlines (dispossessory summons, foreclosure notice, sale date, lien filing date, tax sale date) with dates and how each was served.
- Title evidence held (deeds, plats, title commitment, surveys).
- For a residential dispossessory: the lease, its execution and renewal dates, and its notice clause.
- The firm's holiday list for day-count rolls.

If an input is missing or conflicting, list it under MISSING / CONFLICTING and do not compute anything that depends on it.

## Sub-skills

| # | Sub-skill | Reference |
|---|---|---|
| 1 | Deadlines | [references/deadlines.md](references/deadlines.md) |
| 2 | Intake and conflicts | [references/intake-conflicts.md](references/intake-conflicts.md) |
| 3 | Case workbench | [references/workbench.md](references/workbench.md) |
| 4 | Client updates | [references/client-updates.md](references/client-updates.md) |
| 5 | Authority checks | [references/authority-checks.md](references/authority-checks.md) |

## Method

1. **Short clocks first.** Dispossessory answers and appeals run 7 days; compute them the moment a summons or judgment is mentioned. Periods under 7 days exclude intermediate weekends and holidays (rule 0); 7-day periods do not. For a nonpayment dispossessory, check the § 44-7-50 notice to vacate or pay (three business days) before anything else, once the lease is shown to be entered into or renewed on or after July 1, 2024 (HB 404 § 6), and against every notice method the lease requires: for a landlord it gates the filing date; for a tenant, whether a missing or short notice defeats the filing is the attorney's call. From 2027-01-01, for a tenant who won or has satisfied the judgment, also flag the new § 44-7-50(e) motion to make the court records unavailable to the public (SB 406; references/deadlines.md).
2. **Bind to the parcel and the matter.** Gather inputs with sources.
3. **Compute** under rule 0 of references/deadlines.md with raw and rolled dates and each rule's label; a court order that sets a date controls.
4. **Title before strategy.** Confirm record ownership and encumbrances from the title evidence before advising on remedies; list gaps.
5. **Check authority** before anything is filed or sent (sub-skill 5).
6. **File, serve, record and send only on the owner's approval of that item.** Filings, service, recordings (a lien, a lis pendens) and messages to clients or anyone else outside the firm go out only after the owner approves that specific item (decision 0038). A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval; prepare the item and present it instead. Calendar entries are written only after the attorney approves them.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- Any 7-day clock appears first.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- Nonpayment dispossessory work states the § 44-7-50 notice (whether HB 404 applies to the lease, date given, each method used against the lease's notice terms, three business days) before the answer or filing date.
- Lien work states all three lien clocks (filing, action, notice of action) and which one controls next.
- Title conclusions cite the instrument (book and page) they rest on.
- Nothing is filed, served, recorded or sent outside the firm without the owner's own approval of that item (decision 0038), and nothing is calendared without the attorney's approval.

## Known limitations

- Rule text was checked against public sources on 2026-11-19, and several rows again on 2026-12-14 from index excerpts (Source-reported); the foreclosure advertisement row and the barment-notice content remain to be read. Re-verify after each legislative session.
- SB 406 (2026) adds § 44-7-50(e), a records motion, effective 2027-01-01; it was read only in part, from index excerpts, so the full list of grounds and its reach to earlier cases are open (B-187).
- Magistrate court practice and local dispossessory procedures vary by county; the skill asks for local forms and practice.
- Federal overlays (CARES Act notice periods for covered properties, bankruptcy automatic stay, servicemember protections) are flagged, not computed.
- No title search is performed; the skill works from title evidence provided.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.

## Changelog

- 0.1.5 (2026-12-22): the boundary line of the workbench no longer lists processioning and acquiescence as current remedies; the article was repealed effective July 1, 2014.
- 0.1.4 (2026-12-21): new section "Court orders on AI use" and critical case E9 (decision 0049, B-208).
- 0.1.3 (2026-12-15, daily review): the SB 406 flag now says what § 44-7-50(e) does (a court-records motion; no change to the periods in the table seen) and what is still unread; E6 updated, E8 added.
- 0.1.2 (2026-12-14, daily review): § 44-7-50 notice to vacate or pay (three business days; only for leases entered into or renewed on or after July 1, 2024; posted in a sealed envelope plus any methods the lease requires, corrected after Codex review on PR #124) added as the first landlord-tenant row, with the SB 406 (2026) flag for filings on or after 2027-01-01; § 44-7-56(b)(1) pinpointed; lien copy-to-owner and § 9-3-30 rows relabeled Source-reported; filing, recording and sending now need the owner's own approval of the item (decision 0038, B-176); eval cases T6, E5, E6 and E7 added.
