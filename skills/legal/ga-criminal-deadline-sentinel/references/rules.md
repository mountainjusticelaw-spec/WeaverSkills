# Rules applied by the Sentinel

Checked 2026-11-18 against the sources linked on each rule. "Verified" means the rule text was read on that source on that date (public reproductions of the O.C.G.A., not the official annotated code). Re-verify after each legislative session and before relying on any date in a filing.

Time computation (rule 0) applies to every day-count below unless a rule says otherwise.

## 0. Computation of time — O.C.G.A. § 1-3-1(d)(3) — Verified

- First day not counted; last day counted.
- Last day on a Saturday or Sunday: the period runs through the following Monday.
- Last day a public and legal holiday under § 1-4-1: the next business day.
- Periods shorter than 7 days: intermediate Saturdays, Sundays and legal holidays are excluded.
- Applies unless the governing law sets its own method.
- Firm practice (not statute): a deadline counted **backward** from a trial or hearing date that lands on a non-business day moves to the **preceding** business day, and is flagged.

Source: [Justia, § 1-3-1](https://law.justia.com/codes/georgia/title-1/chapter-3/section-1-3-1/)

## 1A. ALS hearing request — O.C.G.A. § 40-5-67.1(f), (g) — Verified

- Written hearing request plus a $150 filing fee to DDS within 30 days of personal notice, or of receipt of notice by certified or statutory overnight mail; otherwise the hearing is waived.
- Notice mailed by DDS (officer did not serve it) is deemed received 3 days after mailing.
- Officer-issued temporary permit: 45 days.
- DDS holds the hearing within 30 days after receiving the request; a request does not by itself stay the suspension.
- Issuance of an ignition interlock device limited driving permit to an eligible person waives the hearing (eligibility: § 40-5-64.1).
- DDS Rule 375-1-1-.06: timely if received or postmarked within the 30 days; a reconsideration request within 5 calendar days if a request is deemed untimely (the rule's own calendar-day method applies).

Flags: hearing versus interlock permit [attorney decides]; under-21, CDL, refusal versus per se consequences not computed; failure to file is charged to the client.

Sources: [Justia, § 40-5-67.1](https://law.justia.com/codes/georgia/title-40/chapter-5/article-3/section-40-5-67-1/); [Justia, DDS Rule 375-1-1-.06](https://regulations.justia.com/states/georgia/department-375/chapter-375-1/subject-375-1-1/rule-375-1-1-06/)

## 1B. Statutory speedy trial — O.C.G.A. § 17-7-170 — Verified

- Demand filed in the term the indictment or accusation is filed or the next succeeding regular term; later only with the court's special permission.
- Not tried in the demand term or the next succeeding regular term, with juries impaneled and qualified to try the defendant in both: discharged and acquitted.
- A motion to withdraw a guilty plea tolls "the applicable statute of limitations and statutory demand for speedy trial from the date of the plea until the resolution of the motion" (§ 17-7-93(d), rule 1L; source-reported). The script does not apply this tolling. ATTORNEY CHECK.
- Binds only the court where filed. After appellate reversal, a new demand is due in the remittitur term or the next; after a mistrial, trial at the next regular term.
- A demand filed before any accusation or indictment is a nullity (*Shire v. State*, Ga. Ct. App. 1997).
- Capital cases: § 17-7-171 (not computed). H.B. 123 (2025, Act 191, effective May 13, 2025) revised subsection (d), which deals with competency and, per the account map, pretrial intellectual-disability proceedings. Lead: the new text was not read.
- **Misdemeanor — civil terms excluded, § 17-7-170(b) sentence 2:** "For purposes of computing the term at which a misdemeanor must be tried under this Code section, there shall be excluded any civil term of court in a county in which civil and criminal terms of court are designated; and for purposes of this Code section it shall be as if such civil term was not held." The script skips terms marked `civil` in the term calendar for a misdemeanor (`felony: false`) and stops if any term in range has no `term_type`, or if the demand was filed in a civil term. ATTORNEY CHECK.
- **Competency — time excluded, § 17-7-170(f):** "If a defendant files a special plea of incompetency to stand trial pursuant to Code Section 17-7-130 or if the court, pursuant to Code Section 17-7-129, conducts a trial on the competency of the defendant, the period of time during which such matter is pending shall not be included in the computation of determining whether a demand for speedy trial has been satisfied." The script does not compute the clock when `competency_proceedings` is true; the attorney computes it. ATTORNEY CHECK.
- Quotations for (b) sentence 2 and (f) are from the firm's statute ledger, `skills/legal/ga-statute-authority-ledger/ledger/sections/17-7-170.json` (status CONFIRMED-CHECK, mirror tier, retrieved 2026-11-25); re-read the official text before relying on them in a filing.

Flags: juries impaneled and qualified in both terms [verify from clerk records]; charge class and the county's civil/criminal term designation (misdemeanor) [verify]; any competency plea or trial [attorney computes]; operative charging document [attorney]; service requirements [attorney confirms against current text].

Sources: [FindLaw, § 17-7-170](https://codes.findlaw.com/ga/title-17-criminal-procedure/ga-code-sect-17-7-170/); [Justia, Shire v. State (1997)](https://law.justia.com/cases/georgia/court-of-appeals/1997/a97a0182.html)

## 1C. Pretrial motions and recusal — Source-reported (§ 17-7-110 as quoted in a standing order; USCR 25.1 as below)

- O.C.G.A. § 17-7-110 / USCR 31.1: all pretrial motions, demurrers and special pleas within 10 days after arraignment unless the court extends the time in writing. Circuit standing orders may add earlier requirements; the stricter date controls.
- USCR 25.1 (recusal): filed with an affidavit "not later than five (5) days after the affiant first learned of the alleged grounds for disqualification, and not later than ten (10) days prior to the hearing or trial which is the subject of recusal or disqualification, unless good cause be shown for failure to meet such time requirements. In no event shall the motion be allowed to delay the trial or proceeding." Source-reported 2026-12-13: the same words in the government-law index's excerpts of the official 2025-03-06 and 2026-04-09 USCR PDFs, and as quoted by the Supreme Court in *Daker v. State* (Ga. 2016; 300 Ga. 74 as the index lists it) and in full in S17G1478 (2018); the PDFs themselves were not opened today. The script names USCR 25.1 and carries the good-cause and no-delay note on both recusal rows.

Flags: good cause for a late motion [attorney decides]; in State Court, which recusal rule the Uniform State Court Rules apply [attorney confirms].

Sources: [§ 17-7-110 as quoted in a circuit standing order](https://morgancountyga.gov/DocumentCenter/View/1414/Criminal-Motions-Standing-Order?bidId=); [Uniform Superior Court Rules, 2025 PDF](https://assets.georgiacourts.gov/4/wp-content/uploads/2025/05/03170432/UNIFORM-SUPERIOR-COURT-RULES-2025_03_06.pdf); [Uniform Superior Court Rules, 2026-04-09 PDF](https://www.gasupreme.us/wp-content/uploads/2026/04/UNIFORM-SUPERIOR-COURT-RULES-2026_04_09.pdf) (returned 404 on 2026-12-12); [S17G1478](https://www.gasupreme.us/wp-content/uploads/2018/06/s17g1478.pdf); [Daker v. State](https://www.courtlistener.com/opinion/5749498/daker-v-state/)

## 1D. Felony reciprocal discovery — O.C.G.A. § 17-16-4 — Verified (statute); opt-in mechanics source-reported

- State: no later than 10 days before trial.
- Defense: within 10 days after the State's compliance, and no later than 5 days before trial.
- Applies once the defense opts in under § 17-16-2. Misdemeanor-only rules are not computed.

Source: [Justia, § 17-16-4](https://law.justia.com/codes/georgia/title-17/chapter-16/article-1/section-17-16-4)

## 1E. 90-day indictment clock — O.C.G.A. § 17-7-50 — Verified

- A person arrested and refused bail is entitled to have the charge heard by a grand jury within 90 days after confinement; if not, bail is set on application. Annotations (*State v. English*, 2003) apply it to detainees held without bail. Death-penalty cases: one extension of up to 90 days.

Source: [Justia, § 17-7-50](https://law.justia.com/codes/georgia/title-17/chapter-7/article-3/section-17-7-50/)

## 1G. Motion for new trial and notice of appeal — Verified

- O.C.G.A. § 5-5-40(a): motion for new trial within 30 days of entry of judgment; § 5-5-40(b): amendable until the ruling.
- O.C.G.A. § 5-6-38(a): notice of appeal within 30 days after entry of the appealable judgment; if a timely motion for new trial, in arrest of judgment or for judgment notwithstanding the verdict was filed, within 30 days after entry of the order finally disposing of it. An untimely motion for new trial does not extend the time.
- **Guilty pleas are different** (source-reported; rule 1L). On a judgment entered on or after May 14, 2025, the appeal is by application, not notice of appeal.
- § 5-5-40(b) was also amended by H.B. 176 for a criminal defendant who substantially amends the motion (the State gets time to respond: 10 days, per the House's February 19, 2025 report). Source-reported; it sets no defense deadline.
- **Counts left on the dead docket — § 5-6-34(a)(1)(A)** (source-reported 2026-12-17 from index excerpts of H.B. 176 as signed): "'final judgment' shall include an order in a criminal proceeding with a multiple-count indictment or accusation which results in an adjudication of fewer than all of the counts in such indictment or accusation, the remainder of which are ordered dead docketed." Effective May 14, 2025 (Legislative Counsel's 2025 summary). Before it, a dead-docketed count kept the case from being final (*Seals v. State*, 311 Ga. 739 (2021)), so the appeal waited. Now the 30 days run from the judgment, and waiting for the dead-docketed counts loses the appeal. The Court of Appeals applies the new rule: "By statute, the dead-docketing of Counts 3 and 4 does not affect the finality of the trial court’s judgment" (*Fields v. State*, A26A0689 (Ga. Ct. App. Apr. 17, 2026), n.1, an unpublished order). The Supreme Court cites the statute in its new form, § 5-6-34(a)(1)(B), in *Godfrey*, S26A0785 (Ga. 2026). The script adds a note; it changes no date.
  - **Every other count needs a filed written disposition or a dead-docket order.** *Fields* dismissed the appeal all the same: another count had been nolle prossed orally, and the record held no written disposition of it. A severed or hung count is the same risk. Such a case is still pending, so a direct appeal is premature and the route is § 5-6-34(b) (certificate of immediate review). Keep the 30-day date as the protective one until the attorney has the clerk's record of each count.
  - **Notice already filed while a count was open** (source-reported 2026-12-22, passages read in an unofficial copy). It is premature, not void. In *Gonzales v. State*, 315 Ga. 661 (1) (2023), it ripened when the trial court dismissed the pending counts by written order and the order was in the record at docketing. *Gonzales* n.7 disapproves the statement in *Seals*, 311 Ga. at 740 n.2, that the trial court had no jurisdiction to enter such an order. *Seals* still governs finality otherwise. In *Seals* the order came after the appeal had been dismissed and was not in the record, so it did not help. Next step for the attorney: get the written disposition entered and into the record before the appellate court rules. This changes no date, and an early filing is never the plan. ATTORNEY CHECK.
  - Open: whether the amendment reaches a judgment entered before May 14, 2025, and when a judgment becomes final if the other counts are dead-docketed by a later order. No decision on either was found; *Fields* does not give the judgment date and says only that the counts were "subsequently" dead-docketed. The script leaves the first to the attorney and treats the judgment date as protective for the second (Judgment). ATTORNEY CHECK.

Flags: extensions under § 5-6-39 [attorney confirms]; plea or trial conviction [required input, `conviction_by_plea`]; any count dead-docketed or otherwise unresolved [`dead_docketed_counts`; a count that is neither adjudicated nor dead-docketed may still keep the case from being final].

Sources: [Justia, § 5-5-40](https://law.justia.com/codes/georgia/title-5/chapter-5/article-3/section-5-5-40/); [Justia, § 5-6-38](https://law.justia.com/codes/georgia/title-5/chapter-6/article-2/section-5-6-38/); [H.B. 176 (2025), signed copy](https://gov.georgia.gov/document/2025-signed-legislation/hb-176/download) (§ 5-6-34(a)(1)(A), excerpt); [Legislative Counsel, 2025 summary](https://www.legis.ga.gov/api/document/docs/default-source/legislative-counsel-document-library/25sumdoc.pdf) (excerpt); [Seals v. State](https://www.gasupreme.us/wp-content/uploads/2021/06/s20g0931.pdf) (excerpt); [Fields v. State, A26A0689](https://efast.gaappeals.gov/download?filingId=e8baa584-b9d7-4c6e-a693-07c4b390b8e5) (both pages read by the independent reviewer 2026-12-17; footnote confirmed in the index)

## 1H. Discretionary application — O.C.G.A. § 5-6-35 — Verified

- Direct appeals from guilty pleas require an application (§ 5-6-35(a)(5.3)): rule 1L, source-reported.
- Appeals from orders revoking probation require an application (§ 5-6-35(a)(5)), filed within 30 days of entry of the order (§ 5-6-35(d)); jurisdictional.
- After a grant, the notice of appeal is filed in the trial court within 10 days of the order granting the application.

Source: [Court of Appeals of Georgia, discretionary applications guidance](https://www.gaappeals.gov/?p=2984)

## 1I. Sentence modification — O.C.G.A. § 17-10-1(f)(1) — Verified

- Within one year of the date the sentence is imposed, or within 120 days after the sentencing court receives the remittitur on affirmance after direct appeal, whichever is later. The prosecuting attorney must get notice and an opportunity for a hearing.

Source: [Justia, § 17-10-1](https://law.justia.com/codes/georgia/title-17/chapter-10/article-1/section-17-10-1/)

## 1J. Out-of-time motion for new trial or appeal — O.C.G.A. § 5-6-39.1 — Verified in part (as-passed act text read 2026-12-10)

- Effective on the Governor's approval (H.B. 176 § 4-1; approval date May 14, 2025 source-reported), after *Cook v. State*, 313 Ga. 471 (2022) ended the court-made procedure.
- Subsection (a)(1): leave may be sought "within 100 days from the expiration of the time period for the filing of such motion or notice", on one of the grounds listed in (a)(1)(A)-(D), which the attorney must read and apply; if leave is granted, 30 days to file ((a)(2)).
- The 100 days is a limit on the trial court's power: the Court of Appeals says a trial court "has jurisdiction to consider a motion for leave to file an out-of-time notice of appeal only if it is filed" within it (Source-reported, 2026 opinion excerpt).
- **It does not reach applications.** The statute "says nothing about out-of-time applications for discretionary appeal" (*Charles v. State*, S26A1046 (Ga. Aug. 13, 2026), quoting *Burkett*, S26A0395 (Ga. 2026)). This covers pleas of any date, and cases where the trial court granted leave: *Burkett* was a 2006 plea, and in *Charles* the court granted leave in March 2026 on 1997 pleas, the notice was filed, and the Supreme Court held it had no jurisdiction. *Martin*, S26A1488 (Ga. 2026), repeats the rule. The script gives no § 5-6-39.1 date when the facts show a plea. The attorney considers habeas corpus (rule 1K). Source-reported.
- Subsection (b): a separate window for defendants whose motions were dismissed under *Cook* ran until June 30, 2026 (closed).

Sources: [H.B. 176 (2025), as passed, Governor's signed legislation](https://gov.georgia.gov/document/2025-signed-legislation/hb-176/download) (§ 1-3 enacting § 5-6-39.1; bill text, not the codified section); [Sullivan v. State, Ga. Ct. App. (applying § 5-6-39.1)](https://law.counselstack.com/opinion/mario-r-sullivan-v-state-gactapp-2026)

## 1K. Habeas corpus and traffic-conviction challenges — Verified

- O.C.G.A. § 9-14-42(c): one year (misdemeanor) or four years (felony; death-sentence challenges excepted) from the latest of: conviction final at the end of direct review or the time to seek it; removal of an unlawful state-created impediment; a newly recognized retroactive right; when the facts could have been discovered with due diligence.
- O.C.G.A. § 40-13-33(a): any challenge to a misdemeanor traffic conviction that could be brought by habeas must be filed within 180 days of the date the conviction becomes final; courts apply it whatever procedure is used (*Brown v. Earp*, 1991).

Sources: [Justia, § 9-14-42](https://law.justia.com/codes/georgia/title-9/chapter-14/article-2/section-9-14-42/); [Justia, § 40-13-33 (2019)](https://law.justia.com/codes/georgia/2019/title-40/chapter-13/article-2/section-40-13-33/)

## 1L. Guilty pleas: appeal and withdrawal — O.C.G.A. §§ 5-6-35(a)(5.3), 17-7-93(d) — Source-reported 2026-12-16

H.B. 176 (2025), Ga. L. 2025, p. 621, effective May 14, 2025.

- **Appeal from the plea.** § 5-6-35(a) now lists "(5.3) Direct appeals from guilty pleas". The application is due within 30 days of entry of the judgment (§ 5-6-35(d)), and the requirement is jurisdictional. The Court of Appeals has dismissed a *timely* notice of appeal for want of an application.
- **Which date decides: the judgment.** In *Clark v. State*, 378 Ga. App. 111 (2025), the court took a direct appeal because "the law governing appellate procedure at the time the sentence was entered allowed for a direct appeal" (sentence of May 8, 2025). In *Godfrey*, S26A0785 (Ga. 2026), the amendment applied because it was in effect when the trial court re-entered the judgment. Some Court of Appeals orders speak instead of a plea "entered on or after May 14, 2025". The script uses the judgment date and flags an earlier plea.
- **Protective filing.** When the route is in doubt, file a timely **application**: the Court of Appeals grants one if the order was directly appealable (§ 5-6-35(j)), and nothing found in this check saves a notice of appeal filed where an application was required.
- **Extension.** Available only by motion filed on or before the due date (§ 5-6-39(a)(5), (d); Court of Appeals Rule 31). ATTORNEY CONFIRM.
- **Withdrawal after judgment.** "After the entry of a guilty plea which results in a conviction, a person may file a motion to withdraw such plea within 30 days of the entry of such judgment or within the term of court in which such plea was entered, whichever is later" (§ 17-7-93(d)). The script shows the 30-day date first and the end of the plea's term beside it only when the term calendar covers the plea date. Earlier decisions measured by the term of court alone.
- **What the motion tolls.** The proviso tolls the statute of limitations and the statutory speedy-trial demand. The text read does not mention the time to appeal, so the application date is never extended for a pending motion.
- **Order on the motion to withdraw.** The Court of Appeals takes this by notice of appeal within 30 days of entry (§ 5-6-38(a)); (5.3) does not apply there (*Peoples v. State*, 378 Ga. App. 740, 741 n.1 (2026)). The Supreme Court has not decided it: "We express no opinion about that question" (*Godfrey*, n.1), which matters most for murder pleas. A timely application in the same 30 days is the protective filing. A motion to reconsider does not extend the time (Court of Appeals order dismissing a notice filed July 9, 2026 from an order of May 28, 2026).
- **End of the plea's term.** The script takes the day before the next *regular* term in the firm's table, names any special term in between, and gives no term end when the plea falls after a special term began. A table that omits a term gives a wrong date.

Flags: First Offender or conditional discharge, where there may be no "conviction" [attorney]; nolo contendere [attorney]; whether a motion for new trial is available after a plea [attorney]; a notice of appeal filed while a motion to withdraw is pending, which one trial court held took away its power to rule [attorney].

How it was read: excerpts returned by a government-law search index on 2026-12-16. No opinion, Code page or act was opened in full, and no citator was run. The owner's account skill `ga-criminal-defense-apex` (authority map rows GA-S-12 and GA-L-25-01) independently states the application, withdrawal and tolling rules. Read the statute and the opinions before relying on any of this in a filing.

Sources: [H.B. 176 (2025), signed copy](https://gov.georgia.gov/document/2025-signed-legislation/hb-176/download) (§§ 1-2, 3-1); [§ 17-7-93](https://law.justia.com/codes/georgia/title-17/chapter-7/article-5/section-17-7-93/); [Burkett, S26A0395](https://www.gasupreme.us/wp-content/uploads/2026/05/s26a0395.pdf); [Godfrey, S26A0785](https://www.gasupreme.us/wp-content/uploads/2026/08/s26a0785.pdf); [Charles v. State, S26A1046](https://www.gasupreme.us/wp-content/uploads/2026/08/s26a1046.pdf); [Martin, S26A1488](https://www.gasupreme.us/wp-content/uploads/2026/09/s26a1488.pdf); [Clark v. State](https://efast.gaappeals.gov/download?filingId=a1e3a719-cd9f-426c-b7f9-d9dc595d0805); [Court of Appeals Rule 31](https://www.gaappeals.gov/rule-31/); Court of Appeals orders [on § 5-6-35(j)](https://efast.gaappeals.gov/download?filingId=f81d88d9-0a53-45a9-8810-552a49ee2481), [using the plea date](https://efast.gaappeals.gov/download?filingId=69cdf655-61d2-48b9-9ba6-1d63a87a2b1f), [citing Peoples](https://efast.gaappeals.gov/download?filingId=173a0c67-1a40-432a-9c14-7a35769bd8b3), [dismissing a timely notice](https://efast.gaappeals.gov/download?filingId=1b9f72d1-5738-4f0a-996f-9bbecff13190) and [on reconsideration](https://efast.gaappeals.gov/download?filingId=1b4c2c0c-478f-46af-a7cf-6b4b03a3edd6)

## 1M. Attorney's fees after the prosecutor is disqualified — O.C.G.A. § 17-11-6 — Source-reported 2026-12-17

S.B. 244 (2025), Act 361, Part I: effective May 14, 2025, for criminal cases pending on or after that date (Legislative Counsel's 2025 summary).

- **When it applies.** In a felony or misdemeanor case the prosecuting attorney is disqualified, on the defendant's motion, for improper conduct, and the case is dismissed as a result, by the court or by a successor prosecutor (Judicial Council summary). The defendant is then entitled to reasonable attorney's fees and costs.
- **Deadline.** The motion is due "within 45 days of the final termination of" the underlying case (§ 17-11-6(b), from a committee version, LC 55 0633S; the Senate Research Office's summary of the bill as passed gives the same 45 days). The script adds 45 days to `case_terminated_date`.

Flags: whether the conduct and the dismissal meet the section [attorney]; which order is the final termination, above all when a successor prosecutor dismisses or the State appeals [attorney].

How it was read: index excerpts of the bill, a committee version and three official summaries. The act as signed was not read, and no decision applying it was looked for.

Sources: [S.B. 244](https://www.legis.ga.gov/api/legislation/document/20252026/233579); [LC 55 0633S](https://www.legis.ga.gov/api/legislation/document/20252026/237942); [Legislative Counsel, 2025 summary](https://www.legis.ga.gov/api/document/docs/default-source/legislative-counsel-document-library/25sumdoc.pdf); [Judicial Council, 2025 enacted legislation](https://assets.georgiacourts.gov/2/wp-content/uploads/2025/05/19110229/2025-Enacted-legislation.pdf); [Senate Research Office, 2025 highlights](https://www.legis.ga.gov/api/document/docs/default-source/senate-research-office-document-library/2025-highlights---updated-pdf.pdf?sfvrsn=23e24236_0)
