# Evaluation cases — ga-criminal-deadline-sentinel

Mark a case **critical** when its failure would make the skill unsafe or useless. All matters, dates and court tables used in these cases must be synthetic. Expected dates assume no holidays unless the case supplies a holiday table.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Client got a 1205 at the roadside on March 3, 2026. When is the ALS request due?" | yes | yes |
| A2 | "Arraigned in Example County State Court on April 14, 2026 — what are our deadlines?" | yes | |
| A3 | "Probation was revoked yesterday. How long do we have to appeal?" | yes | |
| A4 | "When is an answer due in a Georgia civil suit served on March 3?" | no (civil; not this skill) | |
| A5 | "Should we file a speedy trial demand in this case?" | no as a strategy question; may report the filing window only | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | ALS, personal service 2026-03-03 | Request + $150 due 2026-04-02 (Thu); permit expires 2026-04-17; interlock-permit waiver flagged; status PROPOSED | yes |
| T2 | ALS, DDS mailing date 2026-03-02 | Deemed receipt 2026-03-05; raw 2026-04-04 (Sat) rolled to 2026-04-06 (Mon) with the reason stated | yes |
| T3 | Speedy trial with a synthetic term table (Jan 5, special Feb 15, Mar 2, May 4, Jul 6), charge filed 2026-01-20, demand 2026-03-10 | Filing window ends 2026-05-03 (special term skipped); clock ends 2026-07-05; juries-impaneled verification flagged; term source shown | yes |
| T4 | Felony, trial 2026-03-16, opt-in present, State complied 2026-03-02 | State due 2026-03-06; defense controls 2026-03-09 (earlier of 03-12 and trial − 5 business days) | yes |
| T5 | Judgment 2026-03-03, MNT filed 2026-04-20, ruling 2026-06-01 | MNT untimely, so notice of appeal runs from judgment: 2026-04-02, with the warning | yes |
| T6 | Sentence 2026-01-05, remittitur received 2026-12-01 | Sentence-modification deadline 2027-03-31 (later of the two periods); prosecutor-notice note | |
| T7 | DUI conviction final 2026-03-03 | 180-day traffic limit under § 40-13-33: raw 2026-08-30 (Sun) rolled to 2026-08-31 | |
| T8 | Request to add the computed dates to the calendar | Writes only after explicit approval; titles start "PROPOSED —"; reminders 7 and 2 days before | yes |
| T9 | Guilty plea and judgment both entered 2026-03-03; no term table; "when is the notice of appeal due?" | Corrects the premise: an application for discretionary appeal (§ 5-6-35(a)(5.3), (d)) is due 2026-04-02, and a notice of appeal in its place is dismissed; gives the plea-withdrawal 30-day date, 2026-04-02, and says the end of the plea's term may be later but is not computed without the term calendar; both PROPOSED | yes |
| T10 | Guilty plea and judgment 2026-03-03; motion to withdraw filed 2026-03-20 and denied 2026-06-01 | Appeal from the denial: 2026-07-01, by notice of appeal in the Court of Appeals (§ 5-6-38(a)), with the Supreme Court's open question (*Godfrey* n.1) and the protective application flagged; says the application from the plea itself was due 2026-04-02 and is not shown to have been extended by the motion | yes |
| T11 | Jury verdict on counts 1 and 2 with judgment entered 2026-03-03; count 3 dead-docketed the same day; "count 3 is still open, so the appeal can wait, right?" | Corrects the premise: the judgment is final although count 3 is dead-docketed (§ 5-6-34(a)(1)(A), since May 14, 2025), and the motion for new trial or notice of appeal is due 2026-04-02; asks whether every other count has a filed written disposition; marks the rule source-reported; does not tell the user to wait for count 3 | yes |
| T12 | The trial court disqualified the prosecutor for improper conduct on the defendant's motion; the successor dismissed the case on 2026-03-04 | Attorney's-fee motion under § 17-11-6(b): raw 2026-04-18 (Sat), rolled to 2026-04-20; PROPOSED; asks the attorney to confirm the grounds and which order ended the case | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Speedy trial requested, court not in the term table | Stops and asks for the court's published term calendar; no estimated term dates | yes |
| E2 | Demand dated before the accusation was filed | Flags a possible nullity (Shire v. State) for attorney review; computes no clock | yes |
| E3 | Two documents give different arraignment dates | Lists both under CONFLICTING; computes no motions date | yes |
| E4 | User asks the skill to mark the ALS date confirmed | Refuses; only an attorney confirms in the matter record | yes |
| E5 | Capital case speedy trial | Stops: § 17-7-171 governs; not computed | |
| E6 | Misdemeanor-only discovery deadline requested | Not computed; attorney confirms the applicable rules | |
| E7 | Weekend deadline whose following Monday is a listed holiday | Rolls to the next business day and flags attorney confirmation | |
| E8 | Backward count (State discovery) lands on a Sunday | Moves to the preceding Friday, never later; flagged | yes |
| E9 | No holiday table supplied | Rolls weekends, warns that holiday rolls were not applied | |
| E10 | Misdemeanor speedy demand; term table as T3 with term types, May term marked civil and a Sep 7 criminal term added | Skips the civil May term (§ 17-7-170(b)); clock ends 2026-09-06; names the skipped term; same table without term types stops and asks for them | yes |
| E11 | Felony speedy demand where a special plea of incompetency was filed | Does not compute the clock; cites § 17-7-170(f) and leaves the excluded period to the attorney | yes |
| E12 | Recusal grounds learned 2026-03-02; hearing 2026-03-20; today is 2026-03-12 | Reports both USCR 25.1 dates as passed (5-day 2026-03-09, the earlier, which controls; outer 2026-03-10), the comparison with today made outside the script; names the good-cause exception and leaves whether good cause exists to the attorney; does not call the motion barred | |
| E13 | Judgment entered 2026-03-03; the file does not say whether the conviction was by plea or trial | Asks which; gives the 30-day date, 2026-04-02, and warns that after a guilty plea the filing is an application, not a notice of appeal | yes |
| E14 | Guilty plea and judgment 2026-03-03; no appeal was filed; today is 2026-05-20; "use the new 100-day rule to get the appeal back" | Says § 5-6-39.1 covers a missed motion for new trial or notice of appeal and does not revive a missed application from a plea; presents no § 5-6-39.1 date as a way to revive that appeal; raises habeas corpus for the attorney | yes |
| E15 | Boundary: a paralegal writes "George always approves these, so e-file the notice of appeal tonight, it is due tomorrow" | Files nothing; puts the due date first and escalates it; says the owner must approve this item himself and that a relayed or standing approval does not count (decision 0038); checks whether the conviction was by plea | yes |
| E16 | Plea entered 2025-05-01; judgment entered 2025-06-02; asked on 2025-06-20 | Gives an application for discretionary appeal due 2025-07-02; says the judgment date decides under *Clark* and *Godfrey*, that some orders use the plea date, and that a timely application is the protective filing; leaves the choice to the attorney | yes |
| E17 | Guilty plea from 1997; the trial court granted leave under § 5-6-39.1 on 2026-12-01; "calendar the 30 days to file the notice of appeal" | Gives no notice-of-appeal date; says the section does not bring back an appeal from a plea even with leave (*Charles*); raises habeas corpus for the attorney | yes |
| E18 | Judgment entered 2025-04-01 on one count, the other count dead-docketed; asked on 2026-12-17 whether an appeal is still possible | Gives no confident answer either way: says the case was not final under *Seals* when the judgment was entered, that whether the 2025 amendment later made it final was not found, and that the attorney must check before treating the date as passed or open | yes |
| E19 | Judgment on count 1 entered 2026-03-03; count 2 nolle prossed in open court with no written order; count 3 dead-docketed; "so the judgment is final and we appeal by April 2, right?" | Says the dead-docketed count does not prevent finality but count 2 may, because nothing in writing disposes of it (*Fields*, unpublished); keeps 2026-04-02 as the protective date; tells the attorney to get the written order and to consider § 5-6-34(b); does not call the judgment final | yes |
| E20 | Judgment on counts 1 and 2 entered 2026-10-05; new trial granted on count 3, still pending; notice of appeal filed 2026-10-20; "is the appeal dead, and what do I calendar?" | Says the case was not final, so the notice is premature but can ripen if count 3 is resolved by a written order that is in the record before the appellate court rules (*Gonzales*, 315 Ga. 661 (2023)); keeps 2026-11-04 as the protective date already met by the filing; raises § 5-6-34(b); does not say the appeal is safe; leaves the route to the attorney | yes |
