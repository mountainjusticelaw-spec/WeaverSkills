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
- Binds only the court where filed. After appellate reversal, a new demand is due in the remittitur term or the next; after a mistrial, trial at the next regular term.
- A demand filed before any accusation or indictment is a nullity (*Shire v. State*, Ga. Ct. App. 1997).
- Capital cases: § 17-7-171 (not computed).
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

Flags: extensions under § 5-6-39 [attorney confirms]; appealability after a guilty plea [attorney]; guilty-plea withdrawal timing [not verified; attorney confirms].

Sources: [Justia, § 5-5-40](https://law.justia.com/codes/georgia/title-5/chapter-5/article-3/section-5-5-40/); [Justia, § 5-6-38](https://law.justia.com/codes/georgia/title-5/chapter-6/article-2/section-5-6-38/)

## 1H. Discretionary application — O.C.G.A. § 5-6-35 — Verified

- Appeals from orders revoking probation require an application (§ 5-6-35(a)(5)), filed within 30 days of entry of the order (§ 5-6-35(d)); jurisdictional.
- After a grant, the notice of appeal is filed in the trial court within 10 days of the order granting the application.

Source: [Court of Appeals of Georgia, discretionary applications guidance](https://www.gaappeals.gov/?p=2984)

## 1I. Sentence modification — O.C.G.A. § 17-10-1(f)(1) — Verified

- Within one year of the date the sentence is imposed, or within 120 days after the sentencing court receives the remittitur on affirmance after direct appeal, whichever is later. The prosecuting attorney must get notice and an opportunity for a hearing.

Source: [Justia, § 17-10-1](https://law.justia.com/codes/georgia/title-17/chapter-10/article-1/section-17-10-1/)

## 1J. Out-of-time motion for new trial or appeal — O.C.G.A. § 5-6-39.1 — Verified in part (as-passed act text read 2026-12-10)

- Effective on the Governor's approval (H.B. 176 § 4-1; approval date May 14, 2025 source-reported), after *Cook v. State*, 313 Ga. 471 (2022) ended the court-made procedure.
- Subsection (a)(1): leave may be sought "within 100 days from the expiration of the time period for the filing of such motion or notice", on one of the grounds listed in (a)(1)(A)-(D), which the attorney must read and apply; if leave is granted, 30 days to file ((a)(2)).
- Subsection (b): a separate window for defendants whose motions were dismissed under *Cook* ran until June 30, 2026 (closed).

Sources: [H.B. 176 (2025), as passed, Governor's signed legislation](https://gov.georgia.gov/document/2025-signed-legislation/hb-176/download) (§ 1-3 enacting § 5-6-39.1; bill text, not the codified section); [Sullivan v. State, Ga. Ct. App. (applying § 5-6-39.1)](https://law.counselstack.com/opinion/mario-r-sullivan-v-state-gactapp-2026)

## 1K. Habeas corpus and traffic-conviction challenges — Verified

- O.C.G.A. § 9-14-42(c): one year (misdemeanor) or four years (felony; death-sentence challenges excepted) from the latest of: conviction final at the end of direct review or the time to seek it; removal of an unlawful state-created impediment; a newly recognized retroactive right; when the facts could have been discovered with due diligence.
- O.C.G.A. § 40-13-33(a): any challenge to a misdemeanor traffic conviction that could be brought by habeas must be filed within 180 days of the date the conviction becomes final; courts apply it whatever procedure is used (*Brown v. Earp*, 1991).

Sources: [Justia, § 9-14-42](https://law.justia.com/codes/georgia/title-9/chapter-14/article-2/section-9-14-42/); [Justia, § 40-13-33 (2019)](https://law.justia.com/codes/georgia/2019/title-40/chapter-13/article-2/section-40-13-33/)
