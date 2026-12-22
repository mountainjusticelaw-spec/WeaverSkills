---
name: ga-domestic-relations
description: Attorney-supervised Georgia domestic relations workbench - divorce, alimony, equitable division, custody and parenting plans, child support (including the guideline changes effective January 1, 2026), legitimation, modification, contempt and family violence protective orders. Six sub-skills - deadlines (residency, answer, financial affidavit, uncontested decree timing, family violence hearing, support-modification bar, discretionary and direct appeals), intake and conflicts with a safety screen, case workbench, client updates, authority checks, and a stage checklist with a related-deadline register and transition gates. Use for any Georgia family-law matter. Every date is PROPOSED until an attorney confirms it.
---

# GA Domestic Relations

## Purpose

Help a Georgia lawyer handle family-law matters: compute every deadline with the arithmetic shown, screen for safety and conflicts at intake, build the financial and parenting case, keep the client informed without putting them at risk, and cite only checked authority. The attorney decides strategy and signs everything; nothing is filed, served or sent outside the firm without the owner's own approval of that item (decision 0038).

## When to use

- Divorce (contested or uncontested), separate maintenance, alimony, equitable division, annulment.
- Custody, parenting plans, child support (initial, modification, enforcement), legitimation and paternity.
- Contempt, modification, domestication of foreign orders.
- Family violence petitions and protective orders (petitioner or respondent).
- A domestic petition, rule nisi, temporary order, financial affidavit, child support worksheet, parenting plan, settlement agreement or final decree arrives and someone asks what is due.

## When not to use

- Adoption, juvenile dependency or delinquency, and guardianship of a minor's estate: flag for the attorney; not covered.
- Probate of a deceased spouse's estate or year's support: use `ga-estates-trusts`.
- Title disputes about marital real property after the decree (for example quiet title): use `ga-real-property`.
- Criminal family-violence charges: use the firm's Georgia criminal skills.

## Inputs required

- Court and county; case number; judge; whether the circuit has a domestic standing order or mandatory parenting seminar or mediation.
- Each spouse's residence history (six-month residency); date of separation; children's names (initials in shared notes), ages and residences.
- Service date and method; answer date; temporary hearing and mediation dates.
- Income, asset and debt information for the financial affidavit and child support worksheet.
- Any safety concern, protective order or criminal case.
- The firm's holiday list for day-count rolls.

If an input is missing or two sources conflict, list it under MISSING / CONFLICTING and do not compute anything that depends on it.

## Sub-skills

| # | Sub-skill | Reference |
|---|---|---|
| 1 | Deadlines | [references/deadlines.md](references/deadlines.md) |
| 2 | Intake and conflicts (with safety screen) | [references/intake-conflicts.md](references/intake-conflicts.md) |
| 3 | Case workbench | [references/workbench.md](references/workbench.md) |
| 4 | Client updates | [references/client-updates.md](references/client-updates.md) |
| 5 | Authority checks | [references/authority-checks.md](references/authority-checks.md) |
| 6 | Stage checklist (quick form, register, stage controls, transition gates; source-reported, sets no periods) | [references/stage-checklist.md](references/stage-checklist.md) |

## Method

1. **Safety first.** At intake and whenever a new fact suggests risk, run the safety screen in sub-skill 2 before anything else, and route communications accordingly.
2. **Bind to the matter** and gather inputs with their sources.
3. **Deadlines.** Compute under rule 0 of references/deadlines.md; show raw and rolled dates; carry each rule's verification label. A standing order, rule nisi or scheduling order that sets a date controls; report both.
4. **Appeal procedure is a judgment call.** Divorce, alimony and most domestic orders need a discretionary application; a child custody case (not a divorce with custody issues) may be directly appealable. State the procedure each date assumes and flag it for the attorney.
5. **Check authority** before anything is filed or sent (sub-skill 5).
6. **File, send and calendar only on approval.** Filings and messages to clients or anyone else outside the firm go out only after the owner approves that specific item (decision 0038). A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval; prepare the item and present it instead. Calendar entries are written only after the attorney approves them.
7. **Stage control.** When a matter has several related deadlines or is about to change stage, work the section of sub-skill 6 for that stage and its transition gate. Sub-skill 6 adds checks; every period and computation still comes from sub-skill 1. Each date follows the date-source order in sub-skill 6: a date set by an order or contract in hand, a rule calculation, the earliest of conflicting supported dates (marked CONFLICTING), or UNKNOWN with immediate escalation when no date is supported; never an invented "protective" date.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Output

Deadline table as in references/deadlines.md, then MISSING / CONFLICTING, STOPPED, SAFETY FLAGS and ATTORNEY QUESTIONS. Other sub-skills use the format their reference names.

## Quality bar

- A safety concern is surfaced before any other output.
- Every deadline names its rule, label, trigger date and source; nothing is marked final.
- Child support work states which guideline version applies (before or after January 1, 2026) and shows the worksheet inputs.
- Appeal dates name the procedure assumed (discretionary application or direct appeal).
- No contingent fee is proposed for securing a divorce or for the amount of alimony, support or property division.
- Nothing leaves the firm without the owner's own approval of that item (decision 0038).

## Known limitations

- Rule text was checked against public sources on 2026-11-19; the protective-order length and child-selection rows were re-checked on 2026-12-14 from index excerpts (Source-reported). The service-by-publication row of USCR 24 remains not re-verified. Re-verify after each legislative session.
- Circuit standing orders (automatic restraints, parenting seminars, mediation) vary by circuit and are not computed; the skill asks for them.
- The child support worksheet must be run in the Georgia Child Support Calculator; the skill prepares inputs and checks results, it does not replace the calculator.
- Juvenile court, adoption and international custody (Hague) matters are out of scope.
- The stage checklist (sub-skill 6) is source-reported: converted from a Lexis+ AI response exported 2026-12-10, with a quick form from the owner's condensed Word workbook of the same date. It states no periods and was not checked against Georgia authority; a filled-in copy belongs in the matter's own system, not in shared notes.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** read dates from the matter and documents; write calendar entries only after approval.
- **Clio Work (Vincent):** paste the parent and each reference as sub-skills; check its arithmetic before relying on it.

## Changelog

- 0.2.3 (2026-12-22): the family violence hearing row and the intake note add § 19-13-3(e), the additional 30 days before dismissal when the court finds a party is avoiding service to delay the hearing; eval case T3 updated to match. No evaluation was run.
- 0.2.2 (2026-12-21): new section "Court orders on AI use" and critical case E7 (decision 0049, B-208).
- 0.2.1 (2026-12-14, daily review): § 19-13-4(c) protective-order length corrected to the 2025 Code text (Source-reported; HB 177's own text not read) (up to 1 year; conversion to not more than 3 years or permanent after motion, notice and hearing) and relabeled Source-reported; § 19-9-3(a)(5) and the 11-to-13 paragraph restated and relabeled Source-reported; decision 0038 exclusions (staff instruction, delegation, standing approval, other-item approval, silence) stated in Purpose, Method 6 and client updates (B-176); eval cases T10 and E6 (boundary, critical) added.
