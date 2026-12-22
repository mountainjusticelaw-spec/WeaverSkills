---
name: ga-civil-litigation
description: Attorney-supervised Georgia civil litigation workbench for superior, state and magistrate court cases (contract, business tort, debt collection, declaratory and injunctive relief, defense of suits). Six sub-skills - deadlines (limitations, ante litem, answer, default, discovery, motions, offers of settlement, apportionment notice, voluntary dismissal, appeal clocks, including the 2025 SB 68 changes), intake and conflicts, case workbench (pleadings, motions, discovery, trial, preservation), client updates, authority checks, and a stage checklist with a related-deadline register and transition gates. Use for any Georgia civil matter that is not primarily domestic relations, real property, estates and trusts, or personal injury. Every date is PROPOSED until an attorney confirms it.
---

# GA Civil Litigation

## Purpose

Help a Georgia lawyer run a civil case from intake through appeal: catch every deadline with the arithmetic shown, clear conflicts, build the case, keep the client informed, and cite only authority that has been checked. The attorney decides strategy and signs everything; this skill drafts, computes and flags.

## When to use

- A Georgia civil suit is being considered, filed, served or defended in superior, state or magistrate court.
- A complaint, summons, answer, motion, discovery request, scheduling order, offer of settlement, judgment or order arrives and someone asks what is due.
- Contract, open account, business tort, fraud, conversion, declaratory judgment, injunction, garnishment-adjacent and collection disputes.
- Questions about the Civil Practice Act, the Uniform Superior or State Court Rules, or appellate timing in a civil case.

## When not to use

- Divorce, custody, support, family violence: use `ga-domestic-relations`.
- Title, landlord-tenant, foreclosure, liens, tax sales: use `ga-real-property`.
- Wills, probate, year's support, guardianship-adjacent estate work, trusts: use `ga-estates-trusts`.
- Bodily injury, wrongful death, premises, motor vehicle, medical negligence: use `ga-personal-injury`.
- Criminal matters: use the firm's Georgia criminal skills (for deadlines, `ga-criminal-deadline-sentinel`).
- Federal court: the Federal Rules and local rules govern; this skill's Georgia deadlines do not apply.

## Inputs required

- Court (superior, state, magistrate), county, case number and judge.
- Parties, counsel, insurers and every other person or entity involved (for conflicts).
- The pleadings, orders and papers that trigger deadlines, each with its date and how it was served.
- For pre-suit work: the date the claim accrued, the defendant's type (private, city, county, State) and any notices already sent.
- The firm's holiday list for day-count rolls (the same `holidays.csv` the criminal sentinel uses).

If an input is missing or two sources conflict, list it under MISSING / CONFLICTING and do not compute anything that depends on it.

## Sub-skills

Run the sub-skill the request needs; a new matter usually runs 2, 1 and 3 in that order.

| # | Sub-skill | Reference |
|---|---|---|
| 1 | Deadlines | [references/deadlines.md](references/deadlines.md) |
| 2 | Intake and conflicts | [references/intake-conflicts.md](references/intake-conflicts.md) |
| 3 | Case workbench | [references/workbench.md](references/workbench.md) |
| 4 | Client updates | [references/client-updates.md](references/client-updates.md) |
| 5 | Authority checks | [references/authority-checks.md](references/authority-checks.md) |
| 6 | Stage checklist (quick form, register, stage controls, transition gates; source-reported, sets no periods) | [references/stage-checklist.md](references/stage-checklist.md) |

## Method

1. **Bind to the matter.** Confirm which matter and court. Gather the inputs with their sources (document and page, or record field).
2. **Deadlines first when a paper has arrived.** Answer clocks, the 15-day default window and the 7-day or 10-day appellate windows are the ones that end cases. Compute them before anything else.
3. **Compute, do not estimate.** Apply rule 0 of references/deadlines.md to every day count; show raw date, rolled date and the reason for any roll. A rule that requires an act *before* a day never rolls forward: if the last permitted day is not a business day, use the preceding business day and flag it. A scheduling order or other court order that sets a date controls over the default rule; report both and flag the difference.
4. **Separate what is verified from what is not.** Each rule in references/deadlines.md carries a label. Carry the label into the output. An unverified rule produces a date marked CONFIRM RULE.
5. **Check authority before it leaves the firm.** Every case, statute and rule cited in a draft goes through references/authority-checks.md.
6. **File, send and calendar only on approval.** Filings and messages to clients or anyone else outside the firm go out only after the owner approves that specific item (decision 0038). A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval. Calendar entries are written only after the attorney approves them.
7. **Stage control.** When a matter has several related deadlines or is about to change stage, work the section of sub-skill 6 for that stage and its transition gate. Sub-skill 6 adds checks; every period and computation still comes from sub-skill 1. Each date follows the date-source order in sub-skill 6: a date set by an order or contract in hand, a rule calculation, the earliest of conflicting supported dates (marked CONFLICTING), or UNKNOWN with immediate escalation when no date is supported; never an invented "protective" date.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Output

For deadlines:

```
| Deadline | Rule (label) | Trigger (date + source) | Count | Raw date | Rolled date (reason) | Status | Notes |
```

Status is always PROPOSED. Below the table: MISSING / CONFLICTING, STOPPED, and ATTORNEY QUESTIONS. For other sub-skills, the format each reference file names.

## Quality bar

- Every deadline names its rule, verification label, trigger date and trigger source.
- No date is called confirmed or final; unverified rules are marked CONFIRM RULE.
- Ante litem and limitations questions name the defendant type and the claim type, because both change the period.
- SB 68 (2025) changes are applied where they govern and flagged where applicability is unclear.
- Drafts cite only authority that passed the five checks, or mark the citation UNVERIFIED.
- Nothing is filed or sent outside the firm without the owner's own approval of that item (decision 0038), and nothing is calendared without the attorney's approval.

## Known limitations

- Rule text was checked against public sources on 2026-11-19, with later re-checks dated in the row (references/deadlines.md); since 2026-12-13 no row is labeled Not re-verified, but several are Source-reported (read in search-index excerpts or as quoted in opinions). Statutes and court rules change; re-verify after each legislative session and before relying on a date in a filing.
- Local standing orders, scheduling orders and judges' practices can shorten or change these periods; the skill reports the statutory or uniform-rule date and asks for the order.
- Federal court, arbitration and administrative proceedings are out of scope.
- No calculator script ships with this package; day counts follow rule 0 by hand or in ordinary date arithmetic.
- The stage checklist (sub-skill 6) is source-reported: converted from a Lexis+ AI response exported 2026-12-10, with a quick form from the owner's condensed Word workbook of the same date. It states no periods and was not checked against Georgia authority; a filled-in copy belongs in the matter's own system, not in shared notes.
- Not evaluated: structurally checked only.

## Platform notes

- **Claude with the Clio connector:** resolve the matter with the connector's matter search; read dates from the matter and documents; write calendar entries only through an approved write path and only after approval.
- **Clio Work (Vincent):** paste the parent section and each sub-skill reference as separate sub-skills; Vincent computes in prose, so check its arithmetic before relying on it.

## Changelog

- 0.2.3 (2026-12-21): new section "Court orders on AI use" and critical case E7 (decision 0049, B-208).
- 0.2.2 (2026-12-15, daily review): city notice row states the specific-amount and service rules; government notices are not extended by limitation tolling (*Dates*, *Ragsdale*); the owner's approval rule now lists what does not count as approval (B-176); eval T4 updated.
- 0.2.1 (2026-12-13, daily review): the six rows labeled Not re-verified (§§ 9-3-30/31, 9-11-33/34/36, 9-11-68 open period, 9-2-60, 9-12-60) re-checked and relabeled, with the § 9-11-68(c) deemed-rejection rule and the 45-day defendant rule for all early discovery stated; State Court Rule 6.2 relabeled Source-reported (its official PDF is 404) with the summary-judgment caution, matching `ga-state-court`; eval cases T11 (critical) and T12 added.
- 2026-12-10 (audit fix): critical eval T5 changed from the certificate-of-immediate-review route to direct appeal under § 9-11-56(h) within 30 days (Wed 2026-06-03), with the § 5-6-35(a) check; § 9-11-56(h) row added to the appeal table; § 9-11-4(d)(5) waiver-of-service answer row added; SB 68 § 9(b) and SB 69 seat-belt applicability stated from the as-passed acts.
