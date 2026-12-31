---
name: ga-estates-trusts
description: Attorney-supervised Georgia estates and trusts workbench - probate of wills (common and solemn form), administration and personal representative duties, notice to creditors, inventory, year's support, renunciation (disclaimer), will caveats and estate litigation, and trust administration and breach-of-trust claims under the Georgia Trust Code (including the 2025 HB 327 limitation change). Five sub-skills - deadlines, intake and conflicts (who the client is), case workbench, client updates, and authority checks. Use for any Georgia probate, estate administration, estate planning follow-through or trust matter. Every date is PROPOSED until an attorney confirms it.
---

# GA Estates and Trusts

## Purpose

Help a Georgia lawyer probate and administer estates, handle trust matters and litigate estate and trust disputes: compute administration and limitation deadlines with the arithmetic shown, identify who the client is, build the file, keep fiduciaries and beneficiaries properly informed, and cite only checked authority. The attorney decides strategy; nothing is filed, served, published or sent outside the firm without the owner's own approval of that item (decision 0038).

## When to use

- A death has occurred and someone asks what to do with the will, the estate or the property.
- Petitions for probate (common or solemn form), letters of administration, temporary administration, no-administration-necessary orders.
- Personal representative duties: creditor notice, inventory, returns, sales, distributions, discharge.
- Year's support for a surviving spouse or minor children.
- Renunciation (disclaimer) of an inheritance or trust interest.
- Will caveats and estate litigation; trust administration, trustee duties, breach-of-trust claims, modification.

## When not to use

- Drafting a new estate plan from scratch: flag for the attorney; this skill covers administration, probate and disputes (it can check an existing plan's provisions).
- Guardianship and conservatorship of a living adult or minor: flag for the attorney; not covered.
- Divorce-related property division: use `ga-domestic-relations`.
- Title litigation over real property not tied to the estate: use `ga-real-property`.
- Federal estate, gift and income tax returns: flag for the attorney and tax professional; due dates are noted only as flags.

## Inputs required

- Decedent's date of death and county of domicile; probate court; whether a will exists and where the original is.
- Fiduciaries (nominated and serving), beneficiaries and heirs, surviving spouse and minor children, known creditors.
- Date of qualification of the first personal representative; dates of creditor-notice publication.
- For trusts: the trust instrument, amendments, trustee, beneficiaries, and the dates reports were sent.
- The firm's holiday list for day-count rolls.

If an input is missing or conflicting, list it under MISSING / CONFLICTING and do not compute anything that depends on it.

## Sub-skills

| # | Sub-skill | Reference |
|---|---|---|
| 1 | Deadlines | [references/deadlines.md](references/deadlines.md) |
| 2 | Intake and conflicts (who is the client) | [references/intake-conflicts.md](references/intake-conflicts.md) |
| 3 | Case workbench | [references/workbench.md](references/workbench.md) |
| 4 | Client updates | [references/client-updates.md](references/client-updates.md) |
| 5 | Authority checks | [references/authority-checks.md](references/authority-checks.md) |

## Method

1. **Identify the client first.** The personal representative, a beneficiary, an heir, the surviving spouse and the trustee can all have different interests. Sub-skill 2 settles who the firm represents before advice is given.
2. **Bind to the estate or trust** and gather inputs with sources.
3. **Compute** under rule 0 of references/deadlines.md: qualification date drives the creditor, inventory and six-month clocks; date of death drives year's support and the will-offering limit.
4. **Pick the appeal route by county.** Probate courts in counties meeting § 15-9-120 (population over 90,000 and the judge's law-practice requirement) appeal directly to the appellate courts; others go by **petition for review** to the reviewing court (§ 5-3-7), heard de novo. State the route assumed.
5. **Check authority** before anything is filed or sent (sub-skill 5).
6. **File, serve, publish, distribute and send only on the owner's approval of that item.** Petitions, service, creditor notices, distributions and messages to fiduciaries, beneficiaries, heirs or anyone else outside the firm go out only after the owner approves that specific item (decision 0038). A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval; prepare the item and present it instead. Calendar entries are written only after the attorney approves them.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- The client is identified before any advice; adverse interests among fiduciaries and beneficiaries are flagged.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- Trust breach limitations apply the 2025 text (measured from the date a report was sent; HB 327 effective 2025-07-01, source-reported) and, for reports sent before that date, show both readings.
- Probate appeal dates state the route (petition for review or direct appeal), the event that starts the time, and why.
- Nothing is filed, served, published or sent outside the firm without the owner's own approval of that item (decision 0038), and nothing is calendared without the attorney's approval.

## Known limitations

- Rule text was checked against public sources on 2026-11-19; some rules are labeled not re-verified. HB 327 (2025) amended many Title 53 sections; its effective date (July 1, 2025) is source-reported from the Senate Research Office summary (2026-12-14), and whether the new trust-report rule reaches reports sent before that date is not settled. Re-verify after each legislative session.
- Probate court forms and local practice vary; the skill asks for the court's current standard forms.
- Federal tax deadlines (estate tax, final income tax, fiduciary income tax) are flags only.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.

## Changelog

- 0.1.5 (2026-12-30): superior-court appeal under former §§ 5-3-20 and 5-3-29 replaced with the § 5-3-7 petition for review (trigger, 5-day service, jury demand, one extension); § 15-9-123(a) exceptions added; case T5 rewritten and E8 added. Read through a connector; LEAD, no citator run (B-245).
- 0.1.4 (2026-12-28): year's-support row notes HB 413 (2026), Act 379: § 53-3-5(c) unchanged; (a) now subject to § 44-17-5(a) on transfer-on-death deeds, and the act's § 44-17-2 changes noted (B-224).
- 0.1.3 (2026-12-21): new section "Court orders on AI use" and critical case E7 (decision 0049, B-208).
- 0.1.2 (2026-12-14, daily review): HB 327 effective date (July 1, 2025) added from the Senate Research Office summary, with a both-readings rule for trust reports sent before it; § 5-3-20(a) 30-day appeal relabeled Source-reported with its wording; filing, publishing and sending now need the owner's own approval of the item (decision 0038, B-176); eval cases T4 and T5 updated, E5 and E6 added.
