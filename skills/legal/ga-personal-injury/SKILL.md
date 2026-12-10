---
name: ga-personal-injury
description: Attorney-supervised Georgia personal injury and wrongful death workbench for motor vehicle, trucking, premises and negligent security, dog bite, product and medical negligence claims. Five sub-skills - deadlines (limitations, ante litem notice to cities, counties and the State, pre-suit motor vehicle offers under 9-11-67.1, offers of settlement, nonparty fault notice, UM service, and the SB 68 (2025) tort reform changes), intake and conflicts with lien and insurance inventory, case workbench (liability, damages, medical specials, settlement and trial), client updates, and authority checks. Use for any Georgia bodily injury or death claim, plaintiff or defense. Every date is PROPOSED until an attorney confirms it.
---

# GA Personal Injury

## Purpose

Help a Georgia lawyer handle injury and death claims from the first call through settlement, trial and disbursement: compute limitation and notice deadlines with the arithmetic shown, inventory insurance and liens at intake, build liability and damages under the post-SB 68 rules, keep the client informed, and cite only checked authority. The attorney decides strategy and approves anything that leaves the firm.

## When to use

- Motor vehicle, trucking, motorcycle, pedestrian and rideshare collisions.
- Premises liability and negligent security; dog bites; products; medical and other professional negligence.
- Wrongful death and estate survival claims.
- Pre-suit demands (including § 9-11-67.1 offers), uninsured/underinsured motorist claims, settlement, minor settlements, lien resolution and disbursement.
- Defense of any of these claims.

## When not to use

- Workers' compensation claims before the State Board: flag for the attorney; not covered (third-party claims arising from a work injury are covered).
- Property-damage-only disputes with no injury: use `ga-civil-litigation`.
- Opening the estate needed to bring a death claim: use `ga-estates-trusts` alongside this skill.
- Federal Tort Claims Act claims against the United States: flag for the attorney; federal rules govern.

## Inputs required

- Date, place and type of incident; each potential defendant and its type (private, city, county, State, federal); vehicles and owners.
- Every insurance policy (liability, UM/UIM, medical payments, health, Medicare, Medicaid, ERISA plans) with limits where known.
- Treating providers, dates of treatment and any lien notices.
- The client's age and status (minor, incapacitated, deceased) and who has standing.
- Court and case number if suit is filed; the firm's holiday list for day-count rolls.

If an input is missing or conflicting, list it under MISSING / CONFLICTING and do not compute anything that depends on it.

## Sub-skills

| # | Sub-skill | Reference |
|---|---|---|
| 1 | Deadlines | [references/deadlines.md](references/deadlines.md) |
| 2 | Intake and conflicts (insurance and lien inventory) | [references/intake-conflicts.md](references/intake-conflicts.md) |
| 3 | Case workbench | [references/workbench.md](references/workbench.md) |
| 4 | Client updates | [references/client-updates.md](references/client-updates.md) |
| 5 | Authority checks | [references/authority-checks.md](references/authority-checks.md) |

## Method

1. **Defendant type first.** A city needs written notice within 6 months; a county within 12 months; the State within 12 months under the Tort Claims Act. Identify every possible government defendant before anything else.
2. **Bind to the matter** and gather inputs with sources.
3. **Compute** under rule 0 of references/deadlines.md with raw and rolled dates and each rule's label; a court order that sets a date controls.
4. **Apply SB 68 (2025) where it governs.** Record the accrual and filing dates first. Negligent security and medical-expense evidence (§ 51-12-1.1) reach only causes arising on or after the Act's effective date, reported as April 21, 2025 (SB 68 § 9(b); confirm the approval date); damages argument limits, phased trials, voluntary dismissal timing and the discovery stay reach pending cases; seat-belt evidence for an action commenced before SB 69's effective date is contested (SB 69 § 5(c)(2)) and is flagged. See references/deadlines.md section 5.
5. **Pre-suit offers are contracts.** A § 9-11-67.1 offer must contain only the listed material terms and be sent the required way; check every element before it goes out, and read incoming offers element by element with the acceptance date computed.
6. **Check authority** before anything is filed or sent (sub-skill 5).
7. **Send, file, settle, disburse and calendar only on instruction** of the attorney for that item.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- Every potential government defendant is named with its notice deadline.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- A § 9-11-67.1 offer review lists each statutory element as present or missing.
- Damages work shows medical specials both as billed and as paid or payable (§ 51-12-1.1) with sources.
- Liens are inventoried before any settlement figure is discussed with the client.
- Nothing leaves the firm without the attorney's approval of that item.

## Known limitations

- Rule text was checked against public sources on 2026-11-19; some rules are labeled not re-verified. Tort law changed substantially in 2025 (SB 68); expect appellate decisions construing it. Re-verify before relying on a date or rule.
- Medicare, Medicaid and ERISA lien rules are federal or contractual and are flagged, not computed.
- Settlements for minors and incapacitated persons need court approval thresholds and procedures that were not re-verified here.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.
