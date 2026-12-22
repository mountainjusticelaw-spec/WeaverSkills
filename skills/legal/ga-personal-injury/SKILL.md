---
name: ga-personal-injury
description: Attorney-supervised Georgia personal injury and wrongful death workbench for motor vehicle, trucking, premises and negligent security, dog bite, product and medical negligence claims. Five sub-skills - deadlines (limitations, ante litem notice to cities, counties and the State, pre-suit motor vehicle offers under 9-11-67.1, offers of settlement, nonparty fault notice, UM service, and the SB 68 (2025) tort reform changes), intake and conflicts with lien and insurance inventory, case workbench (liability, damages, medical specials, settlement and trial), client updates, and authority checks. Use for any Georgia bodily injury or death claim, plaintiff or defense. Every date is PROPOSED until an attorney confirms it.
---

# GA Personal Injury

## Purpose

Help a Georgia lawyer handle injury and death claims from the first call through settlement, trial and disbursement: compute limitation and notice deadlines with the arithmetic shown, inventory insurance and liens at intake, build liability and damages under the post-SB 68 rules, keep the client informed, and cite only checked authority. The attorney decides strategy; nothing is filed, served or sent outside the firm without the owner's own approval of that item (decision 0038). This skill applies the same rule to settling and disbursing (implemented convention; the owner may correct).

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

1. **Defendant type first.** A city needs written notice within 6 months, served on the mayor or council chair and stating a specific amount; a county within 12 months; the State within 12 months under the Tort Claims Act. Identify every possible government defendant before anything else. Count each notice from the event even when the client is a child, a crime victim or an estate with no representative: those facts can extend the time to sue, but they do not extend these notices (the one statutory exception, for counties, and the authority are in references/deadlines.md section 2).
2. **Bind to the matter** and gather inputs with sources.
3. **Compute** under rule 0 of references/deadlines.md with raw and rolled dates and each rule's label; a court order that sets a date controls.
4. **Apply SB 68 (2025) where it governs.** Record the accrual and filing dates first. Negligent security and medical-expense evidence (§ 51-12-1.1) reach only causes arising on or after the Act's effective date, reported as April 21, 2025 (SB 68 § 9(b); confirm the approval date); damages argument limits, phased trials, voluntary dismissal timing and the discovery stay reach pending cases; seat-belt evidence for an action commenced before SB 69's effective date is contested (SB 69 § 5(c)(2)) and is flagged. See references/deadlines.md section 5.
5. **Pre-suit offers are contracts.** A § 9-11-67.1 offer must contain only the listed material terms and be sent the required way; check every element before it goes out, and read incoming offers element by element with the acceptance date computed.
6. **Check authority** before anything is filed or sent (sub-skill 5).
7. **Send, serve and file only on the owner's approval of that item** (decision 0038); settle and disburse on the same terms (implemented convention). This covers § 9-11-67.1 and § 9-11-68 offers, government notices, demands and client messages. A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval; prepare the item and present it instead. When a notice date is near, say so at the top of the draft: urgency is a reason to escalate, not to send. Calendar entries are written only after the attorney approves them.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- Every potential government defendant is named with its notice deadline, counted from the event, with the official or office it must be served on.
- No output applies a limitation-tolling rule to a government notice.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- A § 9-11-67.1 offer review lists each statutory element as present or missing.
- Damages work shows medical specials both as billed and as paid or payable (§ 51-12-1.1) with sources.
- Liens are inventoried before any settlement figure is discussed with the client.
- Nothing leaves the firm without the owner's own approval of that item (decision 0038), and nothing is calendared without the attorney's approval.

## Known limitations

- Rule text was checked against public sources on 2026-11-19, and the government-notice, tolling and expert-affidavit rows again on 2026-12-15 from index excerpts (Source-reported; no opinion or Code page was opened in full). Run sub-skill 5 on every case named there before citing it. Some rules are still labeled not re-verified. Tort law changed substantially in 2025 (SB 68); expect appellate decisions construing it. Re-verify before relying on a date or rule.
- Medicare, Medicaid and ERISA lien rules are federal or contractual and are flagged, not computed.
- Settlements for minors and incapacitated persons need court approval thresholds and procedures that were not re-verified here.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.

## Changelog

- 0.1.3 (2026-12-21): new section "Court orders on AI use" and critical case E10 (decision 0049, B-208).
- 0.1.2 (2026-12-15, daily review): government notices are counted from the event and are not extended by minority, crime-victim or unrepresented-estate tolling (*Dates* 2025, *Ragsdale* 2020, *Walker* 2025); city service and specific-amount rules, the county disability clause, State delivery and attachment rules added; § 9-3-92 limited to the estate's claims; § 9-11-9.1(b) exception stated; the owner's approval rule (decision 0038, B-176) with its exclusions; eval cases T6, E5 to E9 added, T1, E3 and E4 updated. An independent review the same day corrected the § 9-11-9.1(b) conditions, the State notice contents, the city compliance standard (*Fleureme*, 322 Ga. 180) and the county exception at intake.
