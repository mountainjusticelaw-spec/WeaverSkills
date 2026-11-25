---
name: ga-estates-trusts
description: Attorney-supervised Georgia estates and trusts workbench - probate of wills (common and solemn form), administration and personal representative duties, notice to creditors, inventory, year's support, renunciation (disclaimer), will caveats and estate litigation, and trust administration and breach-of-trust claims under the Georgia Trust Code (including the 2025 HB 327 limitation change). Five sub-skills - deadlines, intake and conflicts (who the client is), case workbench, client updates, and authority checks. Use for any Georgia probate, estate administration, estate planning follow-through or trust matter. Every date is PROPOSED until an attorney confirms it.
---

# GA Estates and Trusts

## Purpose

Help a Georgia lawyer probate and administer estates, handle trust matters and litigate estate and trust disputes: compute administration and limitation deadlines with the arithmetic shown, identify who the client is, build the file, keep fiduciaries and beneficiaries properly informed, and cite only checked authority. The attorney decides strategy and approves anything that leaves the firm.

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
4. **Pick the appeal route by county.** Probate courts in counties meeting § 15-9-120 (population over 90,000 and the judge's law-practice requirement) appeal directly to the appellate courts; others appeal to superior court for a de novo hearing. State the route assumed.
5. **Check authority** before anything is filed or sent (sub-skill 5).
6. **File, publish, distribute, send and calendar only on instruction** of the attorney for that item.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- The client is identified before any advice; adverse interests among fiduciaries and beneficiaries are flagged.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- Trust breach limitations apply the 2025 text (measured from the date a report was sent) and flag reports sent before the change.
- Probate appeal dates state the route (superior court or appellate court) and why.
- Nothing leaves the firm without the attorney's approval of that item.

## Known limitations

- Rule text was checked against public sources on 2026-11-19; some rules are labeled not re-verified. HB 327 (2025) amended many Title 53 sections; its effective date and applicability were not confirmed in this pass. Re-verify after each legislative session.
- Probate court forms and local practice vary; the skill asks for the court's current standard forms.
- Federal tax deadlines (estate tax, final income tax, fiduciary income tax) are flags only.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.
