# 12 — Probation, Modification, Early Termination, Tolling, and Revocation

Research cutoff for this module: **Oct 29, 2026**. Tags per `00-authority-ledger.md`. `[V]` = statute text or opinion read this cycle. `[A]` = verified through code annotation only — read the opinion before citing it in a filing.

---

## 1. First question: what kind of probation is it?

| Type | Governing law | Key differences |
|---|---|---|
| Felony (DCS-supervised) | Art. 2, Ch. 8, Title 42 (§§ 42-8-20 to -44) | Revocation caps § 42-8-34.1; tolling § 42-8-36; early termination § 42-8-37 / § 17-10-1(a)(1)(B) |
| Misdemeanor / ordinance (county, municipal, or private provider) | Art. 6, Ch. 8, Title 42 (§ 42-8-100 et seq.) | Revocation caps § 42-8-102(f)(4); failure-to-pay hearing rules § 42-8-102(f)(2); tolling only by statute (§ 42-8-105) |
| First Offender | § 42-8-60 et seq. | Violation → adjudication of guilt and resentencing up to the statutory maximum (**§ 42-8-60(d)** after the 2016 rewrite — not (b); the "if so advised" condition is **not** in the statute; ledger RV rows) ( Kaylor v. State, 312 Ga. App. 633 (2011)) [A] |
| Conditional discharge (drugs) | § 16-13-2 | Violation → adjudication and sentence [K] |

Always pull: the **signed written sentence** (every page, every condition), any modification/consent orders, the petition, the DCS/provider file, payment ledger, and all tolling orders.

## 2. Jurisdiction and timing gates (check before anything else)

1. **Is the sentence still running?** A court cannot revoke a probation that expired before the petition was filed. Irving v. State, 367 Ga. App. 814, 888 S.E.2d 591 (2023) [A]. **Pre-commencement revocation (corrected Oct 30, 2026; D14 B-1; ledger RV-12/16/17):** the 2025 Code § 17-10-1(a)(1)(A) lets the sentencing judge revoke for "violation of the rules and regulations prescribed by the court, even before the probationary period has begun," subject to §§ 17-10-6.1 and 17-10-6.2 [V — 2025 Code text, read]. Conditions: (i) the violated rule must be one the court prescribed; (ii) **no revocation is effective while the defendant is in the legal custody of the State Board of Pardons and Paroles**, and probation following confinement does not begin until confinement is completed (§ 17-10-1(a)(4)); (iii) technical-only revoked time is served in a PDC/boot camp/weekend lockup/local jail/community alternative, not prison (§ 17-10-1(a)(3)(A)); (iv) § 42-8-34.1 procedure (admission or hearing — Greathouse). Lombardo v. State, 244 Ga. App. 885 (2000) held the opposite under the post-1992 text; the Act adding the clause is not yet identified — for older sentences treat the governing version as an open question. Router: `scripts/revocation_rules.py`. Do **not** file a "not yet begun" jurisdictional motion against a sentence governed by the current text; **do** check parole custody (a)(4).
2. **Continuing jurisdiction**: the sentencing judge (the office, not the person) keeps jurisdiction during the probated term; may revoke, rescind, or modify. § 42-8-34(g) [V]. Misdemeanor analog § 42-8-102(f)(1) [V].
3. **Was the sentence tolled — validly?** Felony tolling, § 42-8-36(a) [K — 2019 text; confirm no later amendment (D14 m-13)]:
   - Triggers: (A) failure to report as directed or failure to appear for a revocation hearing, evidenced by officer affidavit; or (B) return of non est inventus on a violation warrant.
   - **Tolling starts on the date the court enters a tolling order** and runs until the probationer reports, is taken into custody in Georgia, or is otherwise available to the court. § 42-8-36(a)(3) [V].
   - Tolled time is not credited as probation time. § 42-8-36(a)(4) [V].
   - Attack points: no tolling order; unsworn "affidavit" (Wilson v. State, 292 Ga. App. ___ (2008) — unsworn return fails as affidavit; full cite unverified) [A]; no non est return (Campbell v. State, 280 Ga. App. 561 (2006); Vincent v. State, 271 Ga. App. 138 (2004)) [A]; client was in Georgia custody (tolling ends) — but custody on unrelated charge does not end tolling unless it made the client "available to the court" (Cauldwell v. State, 211 Ga. App. ___, 439 S.E.2d 90 (1993) — pin cite unverified) [A].
   - Note: these tolling cases construe pre-2010 and post-2010 versions; confirm which version governs the client's sentence.
   - Misdemeanor tolling: Sentinel Offender Servs. v. Glover, 296 Ga. 315 (2014) held private-probation statutes did not allow tolling [A]; legislature then authorized it under conditions in § 42-8-105 (affidavit: two missed reports, two contact attempts, jail check, 10-day first-class letter) [A — verify current text].

## 3. Revocation exposure — the caps (felony probation, § 42-8-34.1) [V]

Statutory text read this cycle (2025 Code):

- **(a) "Special condition"** = a condition that (1) is expressly imposed as part of the sentence in addition to general conditions and court-ordered fines and fees, **and** (2) is identified **in writing in the sentence** as a condition whose violation authorizes revocation and service of up to the balance in confinement.
- **(b) Proof**: no revocation unless the defendant admits the violation as alleged, or the evidence at the revocation hearing establishes it **by a preponderance**.
- **(c) General condition** (other than new felony): court **shall consider alternatives** (community service, probation detention center, special alternative incarceration, others). If the defendant does not meet the criteria for alternatives, revoke **the balance or not more than two years in confinement, whichever is less**.
- **(d) New felony offense** (proved by preponderance or admitted): revoke no more than **the lesser of the balance or the maximum sentence authorized for the new felony**. "Felony offense" includes out-of-state misdemeanors (on/after July 1, 2010) that would be Georgia felonies.
- **(e) Special condition**: may revoke and require service of **the balance or a portion of the balance**.
- **(f)** Payment of restitution, costs, fines by lump sum or installments after considering ability to pay.
- **(g)** No more than **two years total probation supervision** for any one offense or series arising from the same transaction, except as provided by § 17-10-1(a)(2) and § 42-8-34(g).

Applying the caps (annotation-verified authorities [A] unless noted):

| Violation proven | Max confinement | Authority |
|---|---|---|
| General condition (failure to report, curfew, treatment, fees, etc.) | Lesser of balance or 2 years; alternatives must be considered on the record | § 42-8-34.1(c) [V]; Chester v. State, 287 Ga. App. 70 (2007) (no record of alternatives → error); Cockrell v. Brown, 263 Ga. 345 (1993) (stacking violations cannot exceed 2 yrs); Jordan v. State, 279 Ga. App. 399 (2006); Klicka v. State, 315 Ga. App. 635 (2012) |
| New **misdemeanor** (even violent) | 2-year cap still applies | Lawrence v. State, 228 Ga. App. 745, 492 S.E.2d 727; Henley v. State, 317 Ga. App. 776 (2012) (petition that doesn't identify a felony Code section → misdemeanor cap) |
| New felony | Lesser of balance or new-offense statutory max | § 42-8-34.1(d) [V]; Gibson v. State, 279 Ga. App. 838 (2006); Walker v. State, 289 Ga. App. 879 (2008) (overruled in part on other grounds, Gordon v. State, 334 Ga. App. 633 (2015)); Torregano v. State, 361 Ga. App. 65 (2021); Beavers v. State, 346 Ga. App. 373 (2018) (out-of-state offense) |
| Special condition | Balance — **only if** written-warning language is in the sentence itself | § 42-8-34.1(a)(2), (e) [V]; Harvey v. Meadows, 280 Ga. 166 (2006) (no written warning ≠ substantial compliance); Sheppard v. State, 319 Ga. App. 813 (2013); Gamble v. State, 290 Ga. App. 37 (2008); **Hodge v. State, 368 Ga. App. 839 (2023)** (oral pronouncement that all conditions are special is insufficient if the written order doesn't say so); Sullivan v. State, 370 Ga. App. 272 (2023) (failure to enter inpatient treatment was general, not special → 2-yr cap) |
| Both new felony and special condition | Court may proceed on either | Manville v. Hampton, 266 Ga. 857, 471 S.E.2d 872 |

**Probation detention center / alternatives** are not "confinement" for the 2-year cap: Syms v. State, 257 Ga. App. 521 (2002) [A]. Expect the State to propose a PDC/RSAT alternative exceeding two years; litigate eligibility and length.

### Misdemeanor probation caps (§ 42-8-102(f)) [V]
- **Failure to report or failure to pay** fines, surcharges, or supervision fees: court shall consider alternatives (community service, modification, others) **and whether non-payment was willful**; if no alternative, revoke **balance or not more than 120 days, whichever is less**. § 42-8-102(f)(4)(A) [V].
  - Confirmed applied: **Nolden v. State, No. A25A2176 (Ga. Ct. App. Jan. 29, 2026)** [V — opinion read]: misdemeanor sentence; revocation of ~8 months (241 days) on failure-to-report vacated — cap is 120 days; murder arrest alone, without testimony on elements, insufficient; no completion deadline in sentence → failure to complete DVIP not a violation; fees paid before hearing → no violation.
- **Any other general condition**: alternatives; if none, **balance or not more than two years**. § 42-8-102(f)(4)(B) [V].
- **Failure to pay as sole basis**: next available calendar; **no prehearing arrest warrant**; absent waiver, no revocation without a hearing, inquiry into reasons, and an **express written determination** that the probationer did not make sufficient bona fide efforts and failure was willful, or that adequate alternatives do not exist. § 42-8-102(f)(2)(A) [V]. Failure to pay alone does not bar early termination/modification eligibility. § 42-8-102(f)(2)(B) [V].
- **Failure to report as sole basis**: warrant requires officer affidavit averring (i) ≥ 2 missed reports, (ii) ≥ 2 phone/e-mail contact attempts (listed), (iii) jail-roster check, (iv) first-class letter to last known address warning of arrest/revocation unless report within 10 days, (v) 10 days elapsed without report. § 42-8-102(f)(3)(A) [V]. If the probationer reports within the 10 days → hearing on next calendar, not arrest. § 42-8-102(f)(3)(B) [V].

## 4. Due process and procedure at the hearing

- **Hearing is mandatory** absent admission. A prospective waiver of future revocation hearings in a consent order does not authorize revocation without admission or hearing: **State v. Greathouse, 323 Ga. 99, 923 S.E.2d 672 (2025)**, aff'g Greathouse v. State, 373 Ga. App. 769 (2024) (revocation on officer affidavit alone vacated) [A — high priority to read].
- Federal floor: written notice of violations, disclosure of evidence, opportunity to be heard and present evidence, confront and cross-examine adverse witnesses (absent good cause), neutral hearing body, written statement of evidence and reasons. Morrissey v. Brewer, 408 U.S. 471 (1972); Gagnon v. Scarpelli, 411 U.S. 778 (1973) [K].
- **Notice limits the case**: revocation on a ground not alleged in the petition is error — Ponder v. State, 341 Ga. App. 276 (2017) (petition alleged misdemeanor stalking; order found felony); Dillard v. State, 319 Ga. App. 299 (2012) (order relied on uncharged grounds → remand) [A]. But notice of a greater offense can cover a lesser included one on the same facts — Franklin v. State, 286 Ga. App. 288 (2007) [A]. Date variance not fatal if facts established — Wolcott v. State, 278 Ga. 664 (2004) [A].
- **Order must identify the basis**: an order that says only "see petition" invites vacatur where some grounds fail (Nolden [V]; Murphy v. State, 370 Ga. App. 738 (2024) — written order relying on grounds with no evidence) [A]. Ask for findings on each allegation.
- **Negotiated revocation terms**: court cannot revoke beyond agreed terms without letting defendant present evidence/withdraw — Troupe v. State, 372 Ga. App. 16 (2024) (first-offender) [A].
- Hearing location: sentencing court or court of equivalent jurisdiction in county of supervision; if not the sentencing court, 10 days' written notice to sentencing court before merits hearing. § 42-8-38(a)–(b) [K — 2022 text; read current text incl. 2026 HB 535 amendment (D14 m-13)].
- At first appearance on arrest the court may commit, release with/without bail, or dismiss. § 42-8-38(b) [V]. **Ask for bond.**
- Right to counsel: Gagnon case-by-case federally; Georgia indigent-defense coverage of revocation proceedings [U — confirm § 17-12-23 scope].

## 5. Evidence rules — where revocations are won

- **The Georgia Rules of Evidence apply in revocation hearings.** § 24-1-2(b); Grimes v. State, No. A22A0076 (Ga. Ct. App. June 28, 2022) [A]; Patrick v. State, No. A26A1250 (Ga. Ct. App. Aug. 6, 2026) (rules apply; admissions not hearsay, § 24-8-801(d)(2)) [A].
- **OBJECT to every hearsay statement — unobjected hearsay supports revocation.** § 24-8-802 [V — verbatim via Lexis]: "Hearsay shall not be admissible except as provided by this article; provided, however, that if a party does not properly object to hearsay, the objection shall be deemed waived, and the hearsay evidence shall be legal evidence and admissible." Applied to revocation: **Miller v. State, 374 Ga. App. 360 (2025)** [A] — no contemporaneous objection and ruling → hearsay is legal evidence supporting revocation; plain-error review failed. The pre-2013 rule that revocation hearsay has "no probative value" even unobjected (Barnett v. State, 194 Ga. App. 892 (1990); Goodson v. State, 213 Ga. App. 283 (1994)) is **superseded — do not rely on it.** Make the objection, state the ground, **get a ruling**.
- Objected-to hearsay erroneously admitted, remaining evidence insufficient → reversal: **Grimes v. State, 364 Ga. App. 518 (2022)** [A] (revocation must rest on competent evidence that the defendant violated probation in the specific manner charged). § 24-1-2 applies the evidence rules to probation revocation (exempts parole revocation only) [A].
- Hearsay offered "to explain conduct" cannot prove the violation — Smith v. State, 283 Ga. App. 317 (2007) [A]; informant hearsay insufficient — Brown v. State, 294 Ga. App. 1 (2008) [A].
- **Confrontation (due process)**: invoke it expressly and separately from hearsay. **Grigg v. State, 372 Ga. App. 96 (2024)** [A]: testimony and a refusal form were erroneously admitted because the trial court did not examine the State's reasons for failing to produce a competent witness. Demand the State show good cause for not producing the declarant (Morrissey/Gagnon balancing) and get a ruling.
- **New-offense allegations require proof of each element.** Arrest, charge, or officer's conclusion is not enough: Nolden [V]; Klicka v. State, 315 Ga. App. 635, 637–38 (2012) [A via Nolden]; Hunt v. State, 327 Ga. App. 692 (2014) [A].
- **Possession**: mere spatial proximity insufficient — Boatner v. State, 312 Ga. App. 147 (2011); Scott v. State, 305 Ga. App. 596 (2010); Smith v. State, 306 Ga. App. 54 (2010); Gray v. State, 313 Ga. App. 470 (2011); White v. State, 318 Ga. App. 581 (2012) [A].
- **Drug tests**: instant-test results need foundation of scientific reliability — Bowen v. State, 242 Ga. App. 631 (2000); Mann v. State, 285 Ga. App. 39 (2007) [A]. Demand lab confirmation, chain of custody, cutoff levels, and the collector/analyst.
- **Willfulness / voluntariness**: no violation where the conduct was involuntary — Jacobs v. State, 361 Ga. App. 8 (2021) (brought into banishment zone by police); Gray v. State, 313 Ga. App. 470 (2011) (discharge from program not caused by probationer); Marks v. State, 306 Ga. App. 824 (2010) (no completion deadline for program/community service → no violation; impossibility) [A]; Nolden [V].
- **Inability to pay**: Bearden v. Georgia, 461 U.S. 660 (1983) [K] — must find willful refusal or failure to make bona fide efforts, and consider alternatives before incarcerating for non-payment. Johnson v. State, 307 Ga. App. 570 (2011) (revocation reversed: court asked only about fitness to work) [A]; Orr v. State, 318 Ga. App. 77 (2012) (no balance shown due) [A]. Statutory presumption of significant financial hardship if indigent (< 100% FPL), developmentally disabled, totally and permanently disabled, or released within 12 months after > 30 days' incarceration — rebuttable only by preponderance. § 42-8-34(e)(3)(C) [V]; court **shall** waive/modify/convert on a hardship finding, § 42-8-34(e)(3)(B) [V]. Misdemeanor analog § 42-8-102(e) [V].
- **Unwritten conditions**: a condition not in the written sentence is a weak basis for revocation (Jayko v. State, 335 Ga. App. 684 (2016) — noted, but moot) [A]; Board/DCS cannot add conditions the court did not impose [K — AG op. line]. Work-release rule violation unproven without evidence defendant was told the rules — Legere v. State, 299 Ga. App. 640 (2009) [A].
- **Exclusionary rule does NOT apply at revocation hearings** — State v. Thackston, 289 Ga. 412 (2011) [A — Lexis, Shepard's-verified source]: neither the U.S. nor the Georgia Constitution requires it (marginal deterrence outweighed by truth-seeking costs), and § 17-5-30(b) ("inadmissible … in any trial") does not reach revocation because a revocation hearing is not a "trial." Thackston **overruled Amiss v. State, 135 Ga. App. 784**, to the contrary. Practical consequences:
  - Do not file a motion to suppress in the revocation case expecting exclusion; litigate suppression in the **new criminal case**, and weigh whether to seek a continuance of the revocation until that ruling (a suppression win there does not bind the revocation court, but it shapes the State's proof and the court's view).
  - The Fourth Amendment still governs probationer searches (special-needs reasonableness) — Day v. State, 367 Ga. App. 803 [A]; read the client's search-waiver condition.
  - **Statutory exclusion survives Thackston**: evidence obtained in violation of Georgia's privacy/eavesdropping statutes (§ 16-11-62 et seq.) is inadmissible "in any court of this state" (§ 16-11-67) [A]. Interaction with Thackston not addressed by authority found — argue the statute's plain "any court" text.
  - Due process / fundamental fairness remains a ground to reverse a revocation (e.g., admission rendered unknowing by incorrect information) — Meadows v. Settles, 274 Ga. 858 [A] (habeas relief affirmed). Not a general suppression rule.
- **Collateral estoppel**: a favorable revocation ruling does not bind the State at the criminal trial — State v. Jones, 196 Ga. App. 896 (1990) [A]. Conversely, **anything the client says at revocation can be used at trial** — weigh testimony; consider continuance until the new charge resolves.
- Spousal privilege applies (Geter v. State, 300 Ga. App. 396 (2009)) [A].

## 6. Graduated sanctions (felony) [A — § 42-8-23]
If the court made graduated sanctions a condition, DCS may impose them for non-new-offense violations, with chief-officer approval; the probationer may accept them voluntarily; failure to comply is itself a violation. Use: negotiate a DCS sanction instead of a petition. § 42-8-38(a) cross-references § 42-8-23 [V].

## 7. Defense playbook — revocation hearing (numbered, with gates)

1. **Get the paper** — sentence (all pages), modifications, petition, warrant + affidavit, tolling order, DCS chronological notes, payment ledger, lab reports. *Gate: if the written sentence lacks § 42-8-34.1(a)(2) language, exposure on non-felony violations is capped at 2 years (felony) — confirm before advising.*
2. **Jurisdiction check** — expiration date with valid tolling only. *Gate: expired → move to dismiss.*
3. **Classify each allegation** — general / special / new felony / misdemeanor failure-to-report/pay. Compute the cap for each. *Gate: written exposure memo to client.*
4. **Bond motion** at first appearance (§ 42-8-38(b)).
5. **Discovery** — demand witness list and documents; subpoena the officer, analyst, treatment provider. Identify hearsay-only allegations.
6. **New-charge allegation** — decide: contest now, or seek continuance until the criminal case resolves (Fifth Amendment exposure; no collateral estoppel benefit). Advise client in writing.
7. **Ability-to-pay package** — income, expenses, dependents, disability, recent incarceration; invoke § 42-8-34(e)(3)(C) presumption; request conversion to community service.
8. **Mitigation/alternatives package** — treatment placement, employment letters, housing, PDC/RSAT eligibility issues, proposed modified conditions. The court must consider alternatives (felony general violations; misdemeanor report/pay).
9. **At hearing** — object to hearsay by ground **and obtain a ruling** (§ 24-8-802; Miller); separately invoke due-process confrontation and demand good cause for any absent witness (Grigg); cross on willfulness and actual direction to report/pay/complete; demand proof of each element of any new offense; request specific written findings per allegation and per basis for the amount revoked.
10. **After** — confirm order states grounds and amount within cap; request credit for confinement since violation date (HB 535 — §8; effective date and applicability **QUARANTINED** — advocacy request, not a verified entitlement); calendar the **30-day discretionary application** (§ 5-6-35(a)(5), (d)) — jurisdictional; no out-of-time application (Gable v. State, 290 Ga. 81 (2011)) [A]. **Do not rely on a motion to set aside or reconsideration to extend the clock** — only MNT/arrest/JNOV are listed in § 5-6-35(d) (D14 M-2). File the application within 30 days of the order regardless.

## 8. 2026 change — credit for time served on revocation (HB 535, § 42-8-38(c))

Codified text [V — verbatim via Lexis, July 2026 Code version]: "Regarding any carceral sentence imposed pursuant to a revocation of probation, a person shall be given full credit for time served for each day served in confinement since the date of the commission of the violation in accordance with Code Section 17-10-11, excluding any time tolled in accordance with Code Section 42-8-36." The same subsection keeps the existing rule that time served on probation counts as time served when the original sentence is executed.

> **QUARANTINE (attorney directive, Oct 30, 2026): the effective date and the applicability of this amendment are unresolved** — `data/quarantine.json` Q-HB535-EFFECTIVE-DATE and Q-HB535-APPLICABILITY. Do not state any effective date (July 1, 2026, May 5, 2026, or other) or any applicability rule as verified law, and do not use them to compute, select, or certify anything. The credit may be **requested** as an advocacy position, labeled unresolved, subject to attorney review.

- **Request it (advocacy — not a verified entitlement while quarantined)**: at revocation sentencing, compute days in confinement from the **violation date** (not the arrest-on-warrant date or hearing date), cite § 42-8-38(c) and § 17-10-11, and ask that the order state the credit. Tell the attorney the effective date and applicability are quarantined.
- **Tolled time is excluded** — attack any tolling order (§ 2) to maximize credit.
- **Effective date — QUARANTINED (Q-HB535-EFFECTIVE-DATE; ledger PR-6, RV-7)**. Research history, preserved: on Oct 30, 2026 the § 3(b) text of the **bill as passed** (HB 535/AP) was read as making the § 42-8-38(c) credit amendment effective **July 1, 2026** (with § 3(a)'s May 5, 2026 date covering the trafficking provisions [2026-12-22 note: § 3(a) itself names no date; it makes the Act effective on the Governor's approval, and May 5, 2026 is the approval date the signing record reports]), and the 2026 legislative summary for Act 384 agrees. That entry was earlier labeled "RESOLVED"; the label is withdrawn because the enacted Act as published (Ga. L. 2026, p. 31) and any transitional provisions have not been independently examined and no citator review exists. The earlier advice to "argue May 5" for May 5–June 30 revocations was withdrawn on the strength of that same unconfirmed reading; neither date may be presented as settled — the attorney decides how to frame revocations sentenced May 5–June 30, 2026.
- Applicability question [U — QUARANTINED, Q-HB535-APPLICABILITY]: whether credit applies to confinement days before the effective date in a revocation sentenced after it (text speaks to sentences "imposed," suggesting application at sentencing) — argue full credit, labeled unresolved.
- Legislative history: sponsor described the bill as correcting a Court of Appeals ruling that treated pre-hearing jail time only as probation time.

## 9. Early termination, BID, and shortening supervision

- **Behavioral Incentive Date** — § 17-10-1(a)(1)(B) [V-partial: statutory snippets + Judicial Council felony-probation bench card, July 2024]: required when a defendant with no prior felony conviction is sentenced to probation or ≤ 12 months' imprisonment followed by probation; BID ≤ 3 years from sentence; if omitted, BID is 3 years by operation of law; retroactive. Completed First Offender / conditional discharge sentences are not prior felony convictions. Within 60 days after the BID, if restitution is paid, no revocation in the preceding 24 months (or during the period if BID < 2 years), and no arrest other than nonserious traffic, DCS notifies prosecutor and court and provides a termination order the court **shall execute** unless court or prosecutor requests a hearing within 30 days; hearing within 90 days. Not required for First Offender sentences (Mays v. State, Ga. Ct. App. A18A0434 (2018)) [A].
- **Three-year review / early termination (SB 105, 2021)** — § 42-8-37 [V-partial]: felony probationers who have served 3 years, paid all restitution, have no revocation in the past 24 months, and no arrests other than nonserious traffic offenses get a DCS progress report with recommendation; termination order executed unless hearing requested within 30 days; hearing within 90 days.
- **Defense motion** to terminate or modify at any time under § 42-8-34(g) / § 17-10-1(a)(5) — hearing within 90 days of a petition to shorten active or unsupervised probation (bench card) [V-partial].
- Active-supervision limits: § 17-10-1(a)(2)(A) — active supervision terminates no later than 2 years from commencement unless specially extended/reinstated on notice, hearing, and good cause, with listed exceptions [V-partial — confirm the exception list for the client's offense].
- Treatment-court extension: court may revoke to place in drug/mental-health/veterans/family treatment court; defendant may voluntarily agree to extend the sentence up to 3 years within the statutory maximum. § 42-8-34(g) [V].

## 10. Modification, conditions, and challenges

- Modification any time during the term (§ 42-8-34(g)) — no evidentiary hearing right on a defense motion to modify (Ardeneaux v. State, 225 Ga. App. 461, 484 S.E.2d 74) [A].
- Court cannot increase the sentence on revocation or modification (Turnipseed v. State, 147 Ga. App. 735 (1978)) [A]; additional conditions that protect a victim or serve rehabilitation are generally not "punishment" (Stephens v. State, 289 Ga. 758 (2011); Bell v. State, 323 Ga. App. 751 (2013)) [A].
- Banishment and internet/pornography restrictions: reviewed for reasonable relation to rehabilitation and the offense (Hallford v. State, 289 Ga. App. 350 (2008); Rutledge v. State, 360 Ga. App. 824 (2021)) [A].
- Illegal conditions / sentence longer than law permits → habeas is cognizable (Harvey v. Meadows, 280 Ga. 166 (2006); Terry v. Hamrick, 284 Ga. 24 (2008)) [A].
- Unpaid moneys on revocation: full revocation negates conditions including moneys owed; partial revocation leaves them due. § 42-8-36(b) [V].
- Interstate transfer: Interstate Compact for Adult Offender Supervision (§ 42-9-81) [K].

## 11. Probation-specific adverse authority to confront candidly

- Standard of review is "manifest abuse of discretion" (Nolden; Hunt v. State, 358 Ga. App. 897 (2021)) [V via Nolden]. Win at the hearing; appellate relief is narrow.
- Violation of a special condition re-imposed after a prior revocation can support balance revocation (Bryant v. State, 251 Ga. App. 108 (2001); Jowers v. Washington, 284 Ga. 478 (2008)) [A].
- Admission of failure to pay restitution made a special condition supports full revocation (Polly v. State, 323 Ga. App. 893 (2013)) [A] — counsel the client before any admission.
- Ex post facto: revocation law in effect at revocation applies, measured against law at the offense date for ex post facto purposes (Walker v. Brown, 281 Ga. 468 (2007)) [A].
