---
name: ga-real-property
description: Attorney-supervised Georgia real property workbench - title and boundary disputes, quiet title, adverse possession, partition, easements, landlord-tenant and dispossessory actions, security deposits, foreclosure under power of sale and confirmation, mechanics and materialmen's liens, tax sales and redemption, and purchase-and-sale disputes. Five sub-skills - deadlines (7-day dispossessory answer and appeal, 30-day foreclosure notice and confirmation report, 90-day lien filing and 365-day lien action, 12-month tax redemption, prescription periods), intake and conflicts, case workbench, client updates, and authority checks. Use for any Georgia real estate dispute or transaction problem. Every date is PROPOSED until an attorney confirms it.
---

# GA Real Property

## Purpose

Help a Georgia lawyer handle real property disputes and transaction problems: compute the short statutory clocks (some only 7 days) with the arithmetic shown, clear conflicts among the many parties a parcel can involve, build the title and possession case, keep the client informed, and cite only checked authority. The attorney decides strategy and approves anything that leaves the firm.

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

1. **Short clocks first.** Dispossessory answers and appeals run 7 days; compute them the moment a summons or judgment is mentioned. Periods under 7 days exclude intermediate weekends and holidays (rule 0); 7-day periods do not.
2. **Bind to the parcel and the matter.** Gather inputs with sources.
3. **Compute** under rule 0 of references/deadlines.md with raw and rolled dates and each rule's label; a court order that sets a date controls.
4. **Title before strategy.** Confirm record ownership and encumbrances from the title evidence before advising on remedies; list gaps.
5. **Check authority** before anything is filed or sent (sub-skill 5).
6. **File, record, send and calendar only on instruction** of the attorney for that item.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- Any 7-day clock appears first.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- Lien work states all three lien clocks (filing, action, notice of action) and which one controls next.
- Title conclusions cite the instrument (book and page) they rest on.
- Nothing leaves the firm without the attorney's approval of that item.

## Known limitations

- Rule text was checked against public sources on 2026-11-19; some rules are labeled not re-verified. Re-verify after each legislative session.
- Magistrate court practice and local dispossessory procedures vary by county; the skill asks for local forms and practice.
- Federal overlays (CARES Act notice periods for covered properties, bankruptcy automatic stay, servicemember protections) are flagged, not computed.
- No title search is performed; the skill works from title evidence provided.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.
