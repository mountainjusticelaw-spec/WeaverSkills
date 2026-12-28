# Authority research log (public law only)

Load this when a module needs authority. This file holds public law only, never matter facts. Each row tracks the five checks from [authority-verification](authority-verification.md):

- **Identity (A)** is `PASS` only where a named research tool retrieved the source on the date shown.
- **Quote (B)** is `N/A` until something is quoted.
- **Proposition (C), applicability (D), and treatment (E)** stay `UNKNOWN` until George checks them; they are judgments reserved to him, recorded with an `attorney:` checker ([authority-verification](authority-verification.md), "What does not count as verification"). A tool summary is not a proposition check. Descrybe's quick treatment signal returned "unknown" for the cases below, which is not a treatment check.

Statute and rule text retrieved on 2026-11-13 came from Descrybe's index. That index serves Georgia Code text from georgiacommons.org and court rules from the official court PDFs. Before quoting a statute, confirm it against the official source and the version in force on the offense date.

> Row IDs are stable: add rows, never renumber. Repair R7 called for twelve module-required rows that were not in either spec text; this log rebuilds them.

## Research results, 2026-11-13

| Row | Proposition | Source checked | A | What the source shows (summary for research, not a quotation) |
|---|---|---|---|---|
| AR-STATE-01 | Para. XVI bars compelled breath tests | Olevik v. State, 302 Ga. 228 (2017) (Descrybe c5749841) | PASS (tool:Descrybe, 2026-11-13) | Supreme Court of Georgia, 2017-10-16. Later cases describe Olevik as holding that the State cannot compel a breath test under Para. XVI. |
| AR-STATE-02 | Breath-test refusal inadmissible under Para. XVI | Elliott v. State, 305 Ga. 179 (2019) (Descrybe c7479349) | PASS (tool:Descrybe, 2026-11-13) | Supreme Court of Georgia, 2019-02-18. Descrybe notes later history may be missing. |
| AR-STATE-03 | Blood-test refusal: Para. XVI does not bar it; other grounds open | State v. Dias, 321 Ga. 260 (2025) (Descrybe c10680488) | PASS (tool:Descrybe, 2026-11-13) | Per the Descrybe summary: excluding a blood-test refusal on the basis of Elliott and Para. XVI was error, because Elliott reaches only breath refusals. The court said it has not held blood-refusal evidence inadmissible under the Fourth Amendment, the Fifth Amendment, or Para. XVI. It left the search-and-seizure challenge to § 40-6-392(d) open and remanded. A concurrence urged deciding Rule 403 before any constitutional question. **Read the opinion before relying on any of this.** Related Court of Appeals decisions: State v. Johnson (2020); Hinton v. State (2020); State v. Voyles (2020); Ammons v. State, 315 Ga. 149 (2022); Awad v. State, 313 Ga. 99 (2022). |
| AR-DUI-02 | Implied-consent notices and refusal admissibility | O.C.G.A. § 40-5-67.1(b) | PASS (tool:Descrybe, 2026-11-13) | The current notices (under 21, 21 and over, commercial) say a refusal of blood or urine testing may be offered at trial. They no longer mention breath refusal. Read substantially, not verbatim. |
| AR-DUI-05 | Statutory admissibility of refusal | O.C.G.A. § 40-6-392(d) | PASS (tool:Descrybe, 2026-11-13) | States that refusal is admissible. Elliott limits the breath part on state grounds; Dias left the blood part's constitutionality open on search-and-seizure grounds. |
| AR-DUI-04 | Prior DUIs admissible after a refusal | O.C.G.A. § 24-4-417 | PASS (tool:Descrybe, 2026-11-13) | Another DUI is admissible when the accused refused the state test or an adequate breath sample in the current case (to prove knowledge, plan, or absence of mistake), or when driver identity is disputed. The State must disclose at least 10 days before trial unless shortened or excused. Not the exclusive route. |
| AR-ALS-01 | ALS hearing request window, fee, waiver, scope | O.C.G.A. § 40-5-67.1(f)–(h) | PASS (tool:Descrybe, 2026-11-13) | Officer personally serves the notice and issues a 45-day temporary permit. Written request plus $150 fee due within 30 days of personal notice, or of receipt of a certified-mail or overnight notice. If DDS gives notice by regular mail, it is deemed received three days after mailing. Getting the interlock permit waives the hearing. Hearing scope is limited to the listed issues. A request does not stay the suspension, unless the hearing is not held before the temporary permit expires through no fault of the driver. Acquittal or a non-conviction disposition ends the suspension. Judicial review is under the APA without a stay. |
| AR-ALS-02 | Ignition-interlock limited permit | O.C.G.A. § 40-5-64.1; § 42-8-110.1 | PASS (tool:Descrybe, 2026-11-13) | Available to drivers with no DUI conviction within five years whose suspension is under § 40-5-67.1(c) or (d). Application within 30 days of notice, with license surrender and an affidavit waiving the hearing; fee $25. Not available to anyone under 21, unlicensed in Georgia, holding a CDL, or suspended for an injury or fatality crash. Interlock for at least 4 months (subsection (c) suspension) or 12 months (subsection (d), refusal). |
| AR-ALS-03 | Suspension terms | O.C.G.A. § 40-5-67.2 | PASS (tool:Descrybe, 2026-11-13) | First suspension within five years: one year, with reinstatement possible after 30 days on completion of risk reduction and payment of the restoration fee. Longer terms for second and third suspensions. |
| AR-BOND-01 | Offenses bailable only before a superior court judge | O.C.G.A. § 17-6-1(a), (c), (d) | PASS (tool:Descrybe, 2026-11-13) | The § 17-6-1(a) list. A detainee can petition, and the court must set a hearing within 10 days. There is a 30-day notice-and-hearing route for those held without bail. |
| AR-BOND-02 | "Bail restricted offense" (expanded by SB 63) | O.C.G.A. § 17-6-12 | PASS (tool:Descrybe, 2026-11-13) | A different list from § 17-6-1(a). It includes DUI, aggravated assault and battery, family-violence crimes, possession of controlled substances, theft by taking (second offense), obstruction, and others. Anyone charged with one is ineligible for unsecured judicial release (recognizance) and may be released only on secured means. Read the codified list for the offense date. Enactment details of SB 63 itself were not retrieved. |
| AR-BOND-03 | Release findings, factors, family-violence conditions, "bail" definition | O.C.G.A. § 17-6-1(b), (e), (f), (g), (i) | PASS (tool:Descrybe, 2026-11-13) | Four release findings, plus ability-to-pay factors. Rebuttable presumption against release for a repeat serious violent felony. Family-violence bail is set individually, not by schedule, with listed conditions. "Bail" means secured release only. Appeal bonds are barred for listed offenses with sentences of five years or more. |
| AR-BOND-04 | Cash-bond limits and charitable bail funds | O.C.G.A. § 17-6-15(b)(4)–(6), as amended by 2026 Ga. Laws Act 482 (HB 1131), effective 2026-07-01 | PASS (tool:Descrybe, 2026-11-13) | Limit of three cash bonds per year per person or group. Charitable bail funds must meet surety requirements. The family-member exception remains. |
| AR-RULE-01 | Court of Appeals precedent rule | Ga. Ct. App. R. 33.2 (rules effective 2026-03-26, official PDF at gaappeals.gov) | PASS (tool:Descrybe, 2026-11-13) | Opinions on or after 2020-08-01: a published opinion is binding when a majority fully concurs in its rationale and judgment. Before 2020-08-01: binding only where all three panel judges fully concurred. Portions with a concurrence in judgment only, a special concurrence without full agreement, or a dissent are physical precedent only, and must be marked as such when cited. Unreported decisions are neither physical nor binding precedent. Rule 36 affirmances have no precedential value (Ct. App. R. 36). |
| AR-RULE-02 | Supreme Court concurrence terms | Ga. Sup. Ct. R. 58 (rules effective 2026-07-02) | PASS (tool:Descrybe, 2026-11-13) | Defines concurring, specially concurring or concurring in judgment only, and dissenting. |
| AR-PROC-02 | Statutory speedy-trial demand | O.C.G.A. § 17-7-170 | PASS (tool:Descrybe, 2026-11-13) | The demand is due at the term the indictment or accusation is filed or the next regular term, or later with permission. It must be a separate document titled "Demand for Speedy Trial", cite the statute, identify the case number, and be filed and served on the prosecutor and the assigned judge. If the defendant is not tried that term or the next, with juries impaneled and qualified at both, the defendant is discharged and acquitted. Civil terms are excluded for misdemeanors. Time while competency is pending is excluded. After a mistrial the case is tried the next term. After reversal a new demand is needed. Capital cases fall under § 17-7-171. |
| AR-PROC-04 | Pretrial motion and demurrer timing | O.C.G.A. § 17-7-110 | PASS (tool:Descrybe, 2026-11-13) | All pretrial motions, demurrers, and special pleas are due within 10 days after arraignment unless the court extends the time. |
| AR-DISC-02 | Discovery timing | O.C.G.A. § 17-16-4; § 17-16-8 | PASS (tool:Descrybe, 2026-11-13) | State disclosures are due no later than 10 days before trial unless ordered otherwise. Witness lists: State 10 days before trial; defense within 10 days after the State complies, but no later than 5 days before trial. The duty to disclose continues. Protective orders are available on a showing of threat. |
| AR-STMT-03 | Lineup and showup policies | O.C.G.A. §§ 17-20-1 to 17-20-3 | PASS (tool:Descrybe, 2026-11-13) | Required policies: a blind or blinded administrator; a may-or-may-not-be-present instruction; similar fillers (at least 4 live, 5 photo); and a confidence statement in the witness's own words. Noncompliance may be considered but does not require exclusion. |
| AR-EVID-04 | Expert reliability | O.C.G.A. § 24-7-702; § 24-7-704(b) | PASS (tool:Descrybe, 2026-11-13) | The current text applies "in all proceedings" and points to Daubert, Joiner, and Kumho. An expert may not opine on whether the accused had the required mental state. Confirm the version applicable on the trial date. |
| AR-POST-01 | Motion for new trial timing | O.C.G.A. § 5-5-40; § 5-5-41 | PASS (tool:Descrybe, 2026-11-13) | Due within 30 days of entry of judgment. An extraordinary motion requires good reason and 20 days' notice, and only one is allowed. |
| AR-POST-02 | Notice of appeal timing | O.C.G.A. § 5-6-38(a); § 5-6-36 | PASS (tool:Descrybe, 2026-11-13) | Due within 30 days after entry of the judgment, or of the order disposing of a timely motion for new trial. A new-trial motion is not a prerequisite to appeal, except for matters outside the record. Not the route for an appeal from a guilty plea on a judgment entered on or after 2025-05-14: see AR-POST-08. |
| AR-POST-04 | Habeas filing periods and procedural default | O.C.G.A. § 9-14-42(c), (d); § 9-14-48(d); § 40-13-33 | PASS (tool:Descrybe, 2026-11-13) | Felony: 4 years from finality (or later triggers). Misdemeanor: 1 year. Misdemeanor traffic: 180 days. The court must advise of these periods at sentencing. New post-trial counsel who does not raise ineffective assistance on appeal faces default absent cause and prejudice. |
| AR-POST-06 | Appellate jurisdiction | O.C.G.A. § 15-3-3.1; Ga. Const. art. VI, § VI, para. III | PASS (tool:Descrybe, 2026-11-13) | The Court of Appeals has the classes of cases listed by statute, including all cases not reserved to the Supreme Court. Confirm which court hears the particular conviction before filing. |
| AR-ETH-03 | Disclosure of directly adverse controlling authority | Ga. R. Prof. Conduct 3.3(a)(3) | source-reported (courtrules.net and a UGA Law excerpt) | A lawyer shall not knowingly fail to disclose legal authority in the controlling jurisdiction, known to the lawyer to be directly adverse to the client's position and not disclosed by opposing counsel. Confirm on gabar.org. |
| AR-ETH-01 | Confidentiality | Ga. R. Prof. Conduct 1.6 | source-reported (courtrules.net) | 1.6(a) covers all information gained in the professional relationship. In Georgia's numbering, 1.6(c) appears to be the duty continuing after the relationship ends; the Model Rule's "reasonable efforts to prevent disclosure" paragraph does not appear to be in Georgia's rule. Confirm on gabar.org. The State Bar's Generative AI Toolkit (July 2025) is guidance, not a rule. |
| AR-SENT-05 | Repeat qualifying-misdemeanor felony | O.C.G.A. § 17-10-3.2 (HB 1075 (2026), Act 717, § 1) | PASS (tool:Descrybe, 2026-12-22) | Added by the 2026 Act, effective July 1, 2026 per the tool; the 2026-11-13 search missed it because the index then stopped at the 2025 session. Text read: a fourth or later misdemeanor conviction under Title 16 Chapter 5 or 6 (or an equivalent from another state or the United States) within ten years, arrest date to arrest date, is a felony, 1 to 10 years; the first year may not be suspended, probated, deferred or withheld; priors on one date count once; priors are alleged in a separate count. Confirm in the published Act and check offense dates |

## Still to research (all five checks UNKNOWN)

| Row | Module | Proposition needed | Candidate source to check |
|---|---|---|---|
| AR-STATE-04 | search-seizure | Georgia search-and-seizure provision; whether it is read differently from the Fourth Amendment for the issue | Ga. Const. Art. I, Sec. I, Para. XIII |
| AR-PROC-01 | search-seizure | Motion-to-suppress vehicle, timing, burden | O.C.G.A. § 17-5-30 |
| AR-PROC-03 | charges-procedure | Constitutional speedy trial | Barker v. Wingo (U.S. 1972); Georgia applications |
| AR-PROC-05 | charges-procedure, sentencing | Merger, included offenses, double jeopardy | O.C.G.A. §§ 16-1-6, 16-1-7 |
| AR-PROC-06 | charges-procedure | Limitation periods and tolling | O.C.G.A. § 17-3-1 et seq. |
| AR-PROC-07 | charges-procedure | Presentation after arrest: 48 hours without a warrant, 72 hours under one, and the effect of bond (lead from Lexis's tenth response) | Unif. Super. Ct. R. 26.1; O.C.G.A. §§ 17-4-26, 17-4-62 |
| AR-PROC-08 | charges-procedure | Capital speedy-trial demand: filing window, term counting, readiness, exclusions (lead from Lexis's tenth response) | O.C.G.A. § 17-7-171 |
| AR-PROC-09 | charges-procedure, evidence | Trial notices due 10 days before trial: child hearsay, insanity or mental illness, victim's specific acts of violence (lead from Lexis's tenth response) | Unif. Super. Ct. R. 31.1 |
| AR-DUI-01 | dui | DUI subsections and per se limits | O.C.G.A. § 40-6-391 |
| AR-DUI-03 | dui | Warrantless blood draws, exigency, breath versus blood | Missouri v. McNeely (U.S. 2013); Birchfield v. North Dakota (U.S. 2016); Williams v. State (Ga. 2015) |
| AR-STMT-01 | statements-identification | Custodial warnings | Miranda v. Arizona (U.S. 1966) |
| AR-STMT-02 | statements-identification | Statutory voluntariness (hope of benefit, fear of injury) | O.C.G.A. § 24-8-824 |
| AR-DISC-01 | discovery-investigation | Exculpatory and impeachment evidence | Brady v. Maryland (U.S. 1963); Giglio v. United States (U.S. 1972) |
| AR-DISC-03 | discovery-investigation | Lost or destroyed evidence | Arizona v. Youngblood (U.S. 1988); Georgia applications |
| AR-EVID-01 | evidence | Other-acts evidence | O.C.G.A. §§ 24-4-404(b), 24-4-403 |
| AR-EVID-02 | evidence | Hearsay and exceptions | O.C.G.A. § 24-8-801 et seq. |
| AR-EVID-03 | evidence | Confrontation | Crawford v. Washington (U.S. 2004); Melendez-Diaz v. Massachusetts (U.S. 2009) |
| AR-DRUG-01 | drugs | Possession, trafficking weights, equal access | O.C.G.A. §§ 16-13-30, 16-13-31; Georgia equal-access decisions |
| AR-VIOL-01 | violence | Justification and pretrial immunity | O.C.G.A. §§ 16-3-21, 16-3-24.2 |
| AR-SENS-01 | sensitive-cases | Child-hearsay and forensic-interview admissibility | O.C.G.A. § 24-8-820 |
| AR-SENS-02 | sensitive-cases | Child testimony outside the accused's presence | O.C.G.A. § 17-8-55 (retrieved in passing; read in full) |
| AR-OTHR-01 | other-offenses | Parties, conspiracy, attempt | O.C.G.A. §§ 16-2-20, 16-4-1, 16-4-8 |
| AR-OTHR-02 | other-offenses | Street-gang act elements | O.C.G.A. § 16-15-4 |
| AR-PLEA-01 | pleas, referral | Deportation-consequence advice | Padilla v. Kentucky (U.S. 2010) |
| AR-TRIAL-01 | trial | Discriminatory peremptory strikes | Batson v. Kentucky (U.S. 1986) |
| AR-TRIAL-02 | trial | Directed verdict | O.C.G.A. § 17-9-1 |
| AR-SENT-01 | sentencing | Recidivist sentencing | O.C.G.A. § 17-10-7 |
| AR-SENT-02 | sentencing | Serious violent felonies | O.C.G.A. § 17-10-6.1 |
| AR-SENT-03 | sentencing, pleas | First Offender eligibility and exclusions | O.C.G.A. § 42-8-60 et seq. |
| AR-SENT-04 | sentencing, pleas | Conditional discharge | O.C.G.A. § 16-13-2 |
| AR-POST-03 | post-trial | Ineffective assistance | Strickland v. Washington (U.S. 1984) |
| AR-POST-05 | post-trial | Record restriction | O.C.G.A. § 35-3-37 |
| AR-POST-08 | post-trial, pleas | Appeal from a guilty plea, on a judgment entered on or after May 14, 2025, is by application, within 30 days (lead: search-index excerpts read 2026-12-16; H.B. 176 (2025) § 1-2; *Burkett*, S26A0395; *Charles v. State*, S26A1046; *Clark v. State*, 378 Ga. App. 111 (2025)) | O.C.G.A. § 5-6-35(a)(5.3), (d) |
| AR-POST-09 | post-trial, pleas | Motion to withdraw a guilty plea after judgment: 30 days or the plea's term, whichever is later (lead: search-index excerpts read 2026-12-16; H.B. 176 (2025) § 3-1) | O.C.G.A. § 17-7-93(d) |
| AR-POST-10 | post-trial, pleas | A judgment on fewer than all counts is final when the remaining counts are ordered dead docketed, so the new-trial, appeal and plea-withdrawal clocks can run from that judgment (lead: H.B. 176 (2025) § 1-1 as quoted in review 2026-12-17; *Fields v. State*, A26A0689 (Ga. Ct. App. Apr. 17, 2026), unpublished order: n.1 applies the rule; the appeal was dismissed because another count was nolle prossed only orally, so a count with no written disposition can keep the case open). Open: whether it reaches a judgment entered before May 14, 2025, and counts dead-docketed by a later order | O.C.G.A. § 5-6-34(a)(1)(A) |
| AR-POST-11 | post-trial | Fees and costs when the prosecuting attorney is disqualified for improper conduct and the case is then dismissed by the court or a subsequent prosecutor; motion within 45 days of the final termination of the case, decided by the assigned judge (lead: S.B. 244 (2025) Part I, as-passed text read 2026-12-19, pp. 2 and 14; signed Act not read; "final termination" not defined) | O.C.G.A. § 17-11-6 |
| AR-POST-07 | post-trial | Notice-of-appeal contents and service (lead from Lexis's tenth response) | O.C.G.A. § 5-6-37 |
| AR-ETH-02 | ethics | Represented persons | Ga. R. Prof. Conduct 4.2 |
| AR-ETH-04 | ethics | Fairness to opposing party; evidence handling | Ga. R. Prof. Conduct 3.4 |

Federal cases in this table are well known but were not checked in this pass; treat their identity as unchecked until retrieved.

## Recording a completed check

When George finishes a row, record:

- the five checks, each with checker, evidence, method, date, and scope;
- publication and certiorari status;
- the version applicable to the offense date;
- the recheck trigger.

Public-law results may be kept here. Anything about how authority applies to a particular matter belongs in the firm's matter file, not in this skill.

## Plea and finality sources

Research notes for AR-POST-02, AR-POST-08 and AR-POST-09. On December 18, 2026 the web reader retrieved [Georgia HB 176 as signed](https://gov.georgia.gov/document/2025-signed-legislation/hb-176/download), pp. 2 and 4, and the published opinion text reproduced for [Godfrey v. State, S26A0785](https://law.justia.com/cases/georgia/supreme-court/2026/s26a0785.html), slip pp. 2–4 and n.1. These are research leads. No citator or attorney approval is recorded by this note.

- Section 1-1 addresses adjudicated counts with the remainder ordered dead docketed. Obtain each written disposition and check the operative law before treating the judgment as final.
- Section 1-2 adds direct appeals from guilty pleas to the application list. In Godfrey the court dismissed an appeal taken by notice from the re-entered plea judgment. Footnote 1 reserves orders denying withdrawal or vacatur. Identify the order precisely and check later decisions.
- Dead-docketed counts (AR-POST-10): the clocks can run from the judgment on the adjudicated counts. Waiting for the dead-docketed counts can lose the appeal. A count with no written disposition is not dead-docketed; get the order before treating the case as final.
- Section 3-1 supplies a separate withdrawal period and names two tolling effects. Do not infer that it extends the appellate application period. Research each clock separately.
