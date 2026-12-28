---
name: ga-criminal-deadline-sentinel
description: Computes Georgia criminal-case and DDS administrative license deadlines (ALS hearing request, statutory speedy trial terms, pretrial motions and recusal, felony reciprocal discovery, 90-day indictment clock, motion for new trial, notice of appeal, guilty-plea appeal and withdrawal, discretionary application, sentence modification, out-of-time relief, habeas limits, fee motion after a prosecutor is disqualified) from a matter's dates and documents and returns PROPOSED calendar entries with the rule, trigger, count and weekend or holiday roll shown. Use when a Georgia criminal matter needs deadlines, or a DDS 1205 notice, citation, accusation, indictment, arraignment notice, scheduling order, judgment or revocation order is provided. Not for Georgia civil deadlines.
---

# GA Criminal Deadline Sentinel

## Purpose

Give a Georgia criminal-defense attorney every statutory and administrative deadline a matter has triggered, with the arithmetic shown, so the attorney can confirm each one. A missed date here can waive a client's rights (an attorney's failure to send a timely ALS request is charged to the client), so the skill stops rather than guesses. Every date it produces is **PROPOSED**; only an attorney marks a date confirmed.

It covers the deadlines that general court-rule calendaring may not: term-based speedy trial clocks, DDS administrative deadlines, and post-conviction periods. Where the firm's calendaring system already computes a court-rule deadline, use that system and treat this skill as a cross-check.

## When to use

- A Georgia criminal matter is opened or updated and someone asks for deadlines, a docket check or "what's due."
- A DDS notice of intent to suspend (1205), traffic citation, accusation, indictment, arraignment notice, scheduling order, trial notice, judgment, sentence, revocation order or remittitur arrives.
- A question about the ALS hearing deadline, a speedy trial demand, the motions deadline, discovery deadlines, recusal timing, the 90-day indictment rule, a motion for new trial, a notice of appeal, a discretionary application, sentence modification, out-of-time relief or habeas timing.

## When not to use

- Georgia civil matters: use `ga-civil-litigation`, `ga-domestic-relations`, `ga-real-property`, `ga-estates-trusts` or `ga-personal-injury`.
- Federal criminal cases, or cases outside Georgia.
- Strategy questions (whether to file a demand, request a hearing or appeal). Report the deadline; the decision is the attorney's.

## Inputs required

From the matter record and documents, each with its source (field name, or document and page):

- Court and county; charging document type and filing date.
- DDS notice method (personal service or mailed), service date or mailing date.
- Arraignment date or waiver date; any written extension order; the circuit's criminal motions standing order.
- Felony or not; discovery opt-in date; trial date; State's compliance date.
- Custody status, confinement date, indicted or not, and whether bail was refused.
- Speedy demand filing date; capital case or not; whether a competency plea or competency trial has been filed or held.
- **Whether the conviction is by guilty plea or trial**, and the plea date: on a judgment entered on or after May 14, 2025, an appeal from a plea goes by application, and a notice of appeal filed instead is dismissed.
- **Whether any count was dead-docketed** when the others were decided. Since May 14, 2025 that no longer keeps the judgment from being final, so the appeal period is already running, **if every other count has a filed written disposition or dead-docket order**. A count with neither can make an appeal premature (*Fields*, 2026): ask for the status of each count.
- If the prosecutor was disqualified for improper conduct and the case was dismissed: the date the case finally ended.
- Judgment, motion-for-new-trial filing and ruling dates; any order on a motion to withdraw the plea; revocation order, grant of application, sentence, remittitur, missed-deadline and finality dates; conviction class.
- Firm tables (see [references/firm-tables.md](references/firm-tables.md)): the court's **term calendar** (required for speedy trial) and the **holiday list** (required for holiday rolls).

If an input is missing or two sources conflict, list it under MISSING / CONFLICTING and do not compute anything that depends on it.

## Method

1. **Bind to the matter.** Confirm which matter. Gather the inputs above with their sources.
2. **Compute in code, not in prose.** Write the dates to a facts file and run `scripts/ga_deadlines.py` with the holiday and term tables. It applies the rules in [references/rules.md](references/rules.md) and O.C.G.A. § 1-3-1(d)(3) time computation, and lists every input it could not use under STOPPED. If code cannot run, compute by hand following references/rules.md and show each step.
3. **Never infer a court term.** Term dates come only from the firm's term calendar, taken from the court's published calendar. If the court is missing, stop the speedy trial computation and ask.
4. **Check each rule's flags.** References/rules.md lists, per rule, what the attorney must decide or verify (for example, whether juries were impaneled in both terms; the interlock-permit election; § 5-6-39.1 conditions; the vehicle for an appeal from a guilty plea). Carry every flag into the output.
5. **Present the table**, soonest first, then MISSING / CONFLICTING, STOPPED and ATTORNEY QUESTIONS.
6. **Calendar only on instruction.** Create calendar entries only after the attorney approves the specific entries. Title each `PROPOSED — <deadline> — <rule>`, put the computation in the description, and set reminders 7 days and 2 days before. If the calendar tool is not available, say so and give the table for manual entry.
7. **Record the run** as a matter note: inputs used, output, who approved any calendar entries.

## Boundary

- **May touch:** the matter's dates and documents, read-only; the firm's term and holiday tables; a facts file it writes for the script.
- **Default is a table, not an action.** It files, serves and sends nothing. A hearing request, demand, notice of appeal, application or message to anyone outside the office needs the owner's own approval of that specific item (decision 0038). A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval. When a date is near, say so first and escalate; urgency is not approval.
- **Asks first:** before writing any calendar entry (Method 6).
- **Stays in the matter:** run records go in the matter's own system, never in this package or an outside service.

## Output

```
| Deadline | Rule | Trigger (date + source) | Count | Raw date | Rolled date (reason) | Status | Notes |
```

Status is always PROPOSED. Below the table: MISSING / CONFLICTING inputs, STOPPED computations with the reason, and ATTORNEY QUESTIONS. The ALS deadline, when present, is listed first in bold.

## Quality bar

- Every row names its rule, its trigger date and the trigger's source.
- Raw and rolled dates are both shown; every roll states its reason.
- Nothing is marked confirmed or final.
- A missing term calendar, holiday table, opt-in date or conflicting date produces a stop, not an estimate.
- Backward-counted deadlines ("no later than N days before trial") never roll to a later date.

## Known limitations

- Rule text was verified against public statute sources on 2026-11-18 (references/rules.md); statutes change. Re-verify before relying on the skill after each legislative session.
- Speedy trial depends on facts the skill cannot see (juries impaneled and qualified in each term); it reports the term boundary only.
- For a misdemeanor the speedy trial clock excludes civil terms (§ 17-7-170(b)); the script applies this only when the term calendar marks each term's `term_type`, and stops otherwise. Time a competency plea or trial is pending is excluded (§ 17-7-170(f)); the script does not compute the clock in that case.
- Misdemeanor-only discovery, capital-case speedy trial (§ 17-7-171), extensions under § 5-6-39, and the conditions of § 5-6-39.1(a) are flagged for the attorney, not computed.
- The guilty-plea rules (references/rules.md 1L, added 2026-12-16), the dead-docket rule (1G) and the fee-motion rule (1M, both added 2026-12-17) are source-reported from search-index excerpts, not read in full. The end of the plea's term is computed only from the firm's term calendar, and the tolling of a speedy demand by a motion to withdraw is flagged, not applied.
- A weekend that rolls onto a Monday holiday, backward counts that land on a non-business day and 29 February anniversaries are computed one reasonable way and flagged for attorney confirmation.
- Holiday and term tables are firm-maintained; the skill is only as current as they are.
- Not evaluated: structurally checked, with script unit tests on synthetic dates only.

## Platform notes

- **Clio Work (Vincent):** a paste-ready Clio Work skill with sub-skills, built from this method, is in [references/clio-work-skill.md](references/clio-work-skill.md). Vincent cannot run the script; its version computes in prose, so check its arithmetic against the script before relying on it. It has no sub-skill for the § 17-11-6 fee motion.
- **Claude with the Clio connector:** resolve the matter with the connector's matter search; read dates from the matter and documents; run the script in the code environment; write calendar entries only through an approved write path (the connector's Manage actions if they support calendar entries, otherwise the Clio API v4) and only after approval.

## Changelog

- 0.1.5 (2026-12-22): premature notices of appeal (B-233). A notice filed while a count is open can ripen once a written order resolves that count (*Gonzales*, 2023, which disapproves one statement in *Seals*; references/rules.md 1G). No date changed, and the script and the Clio Work text are unchanged. Eval case E20 added, not run.
- 0.1.4 (2026-12-17, daily review): two 2025 acts (B-194). A judgment on fewer than all counts is final when the rest are dead-docketed (H.B. 176, § 5-6-34(a)(1)(A)), so the rows that run from the judgment now warn against waiting for those counts, and against assuming finality when a count has no written disposition (*Fields*, 2026). They ask when the fact is not given. New row: the 45-day motion for attorney's fees after a prosecutor is disqualified (S.B. 244, § 17-11-6). No existing date changed. Seven tests and eval cases T11, T12, E18 and E19 added; not evaluated.
- 0.1.3 (2026-12-16, daily review): guilty-plea rules from H.B. 176 (2025). An appeal from a plea is an application under § 5-6-35(a)(5.3), where the script used to print a notice of appeal; motion to withdraw the plea (§ 17-7-93(d)), the appeal from that order, and the 30 days after out-of-time leave are now computed; no § 5-6-39.1 date is given for a plea, because that section does not bring the appeal back even with leave; plea facts without a judgment date now stop. Boundary section with the owner's approval rule (decision 0038, B-176). Eighteen tests and eval cases T9, T10, E13 to E17 added. An independent review the same day corrected the date test (judgment, per *Clark*), the leave-granted trap (*Charles*), the term end and the open question in *Godfrey*.
- 0.1.2 (2026-12-13, daily review): the recusal rows name USCR 25.1 and carry its good-cause exception and no-delay sentence (references/rules.md 1C, source-reported from the official PDFs' indexed text); Clio Work text aligned; unit test and eval case E12 added.
