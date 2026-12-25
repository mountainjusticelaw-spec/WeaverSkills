> **Issue guide for counsel.** Use the [Elite review rules](../quality-review.md). Treat every authority and period as a research lead. Historical labels, commands and examples confer no approval. Keep internal notes out of filings.

Before using any remedy or date, distinguish disposition, challenged order, appeal route and separate withdrawal or revocation proceeding under [post-trial review](../modules/post-trial.md). Refer release, credit, remaining balance and expiration computations to counsel.

<!-- Module REV — Claude research agent, research cutoff Oct 30, 2026. Status per proposition in text and ledger rows RV-*. No citator review. Statute text partly from unofficial mirrors — read the official Code before filing. Attorney approval required for every proposition. -->

# 12 — Probation Revocation Defense (REV-01 rebuild)

Research cutoff **Oct 30, 2026**. Tags: `[V]` primary text read this cycle · `[V-tf]` primary opinion read through fetch-tool extraction only (re-read slip before filing) · `[A]` annotation/secondary · `[U]` unverified/conflict. Row IDs → `00-authority-ledger.md` (RV-*, PR-*). No citator run on anything. Labels: **[REQ]** = legally required procedure / rule; **[ADV]** = discretionary advocacy technique.

Reporter-cite caution: Grigg (372 Ga. App. 96), Miller (374 Ga. App. 360), Greathouse (323 Ga. 99) reporter cites were not printed on the texts read — confirm before filing. Grimes 364 Ga. App. 518 and Murphy 370 Ga. App. 738 were confirmed inside later opinions.

---

## 0. Litigation decision tree

```
START: petition / warrant / arrest on probation violation
│
├─ G1 TYPE? felony-DCS (§42-8-20 et seq.) | misdemeanor Art. 6 (§42-8-100 et seq.) | First Offender (§42-8-60) | cond. discharge (§16-13-2)
│      └─ wrong regime's caps/tolling imported? → STOP, re-run with correct regime (M7)
│
├─ G2 JURISDICTION
│   ├─ term expired before petition, after valid tolling only? ── yes → MOTION TO DISMISS (no authority to revoke) [A Irving]
│   ├─ tolling: order entered? affidavit sworn & complete? non est return? custody/availability ended it? ── defect → refer end-date review to counsel
│   ├─ client in Parole Board legal custody now? ── yes → no revocation "effective" (§17-10-1(a)(4)) [V text]
│   ├─ FO: did State seek adjudication during the FO term (no toll)? ── no → discharged by law (§42-8-60(g)) [V text]
│   └─ probation not yet begun? → current §17-10-1(a)(1)(A) permits revocation "even before" — Lombardo argument is weak [V/U]
│
├─ G3 FIRST APPEARANCE: bond (§42-8-38(b)) — but §17-10-1(a)(3)(B) no-bond rule if new felony / terroristic threats / injury misd.
│      → bond must come from judge of court where NEW offense occurred, after hearing + no-threat finding [V text]
│      → counsel: superior-court revocation = circuit PD must represent (§17-12-23(a)(2)) [V]
│
├─ G4 CLASSIFY EACH ALLEGATION → cap
│   ├─ felony general (not new felony) ........ lesser of balance or 2 yrs; alternatives "shall" be considered; served in PDC/jail/alt (§17-10-1(a)(3)(A))
│   ├─ felony special (WRITTEN warning in sentence) ... balance or portion
│   ├─ new felony (proved/admitted) ............ lesser of balance or new-felony max
│   ├─ misd. report/pay ......................... lesser of balance or 120 days; willfulness; pay-only = no prehearing warrant + written findings
│   ├─ misd. other general ...................... lesser of balance or 2 yrs
│   └─ FO / cond. discharge ..................... adjudication possible → any lawful sentence for original offense (credit probation time)
│
├─ G5 PROOF PLAN: for each allegation — who has personal knowledge? hearsay? business-record foundation? lab/chain? elements of new crime?
│      → serve objections list; subpoena; demand witnesses (Grimes/Grigg good-cause trigger)
│
├─ G6 PENDING CRIMINAL CHARGE? → client testimony risk; continuance request [ADV]; exclusionary rule unavailable (Thackston)
│
├─ G7 HEARING: admission? (only with written exposure advice — Meadows v. Settles) | contest
│      → object by ground + get ruling; invoke due-process confrontation separately; move to strike; demand findings per allegation
│
├─ G8 DISPOSITION: alternatives record; cap; place of service; HB 535 credit (effective date and applicability QUARANTINED; § 3(b): § 2 effective 7/1/2026; which sentences it reaches is unresolved); tolled days excluded
│
└─ G9 AFTER ORDER: audit order (template) → discretionary application ≤ 30 days of entry (jurisdictional; enumerate every error)
       → if FO adjudication/resentence and route unclear → application anyway (§5-6-35(j) saves direct-appeal case)
       → void-sentence / over-cap / unfair admission → habeas track (Harvey; Meadows v. Settles)
```

---

## 1. Supervision type (regime separation)

| Type | Statutes | Caps | Tolling | Notes |
|---|---|---|---|---|
| Felony (DCS) | §§ 42-8-20 to -44 | § 42-8-34.1(c)–(e) [V RV-1] | § 42-8-36 (mandatory "shall be tolled" on triggers; runs from court's order) [V RV-3] | Place of service for technical revocations § 17-10-1(a)(3)(A) [V RV-14] |
| Misdemeanor / ordinance (county, municipal, private provider) | §§ 42-8-100 to -109 | § 42-8-102(f)(4): 120 days (report/pay) / 2 yrs (other) [V RV-6] | § 42-8-105 only ("may be tolled"; detailed affidavit) [V RV-4]; § 42-8-36 does not apply (Glover) [A RV-5] | Pay-only: no prehearing warrant; written willfulness findings |
| First Offender | § 42-8-60 et seq. | Adjudication → any sentence authorized for original offense, with probation-time credit [A RV-22] | Per supervising regime | Adjudication provision is § 42-8-60(d) (letter inferred), not "(b)" [V/U RV-21] |
| Conditional discharge | § 16-13-2(a), (c) | Adjudication → "proceed accordingly" [V RV-24] | Per regime | Term ≤ 3 yrs ((a)) / ≤ 5 yrs (addiction-related property crimes) |

**Do-not-import rules [REQ]:** 120-day cap is misdemeanor-only. § 42-8-36 tolling is felony/DCS only. Felony 2-year cap does not cap FO adjudication sentencing (FO defendant is sentenced on the original offense).

---

## 2. Jurisdiction and timing gates

**Trigger:** any petition; any tolling order; FO case near term end; client on parole or in DOC on a split sentence.

**Legal questions:** (1) Was the probated term still running when the petition was filed? (2) Was the term validly tolled? (3) Is the client in Parole Board custody? (4) FO: did the State seek adjudication during the term? (5) Has probation begun?

**Governing law (status):**
- Continuing jurisdiction only "during the term" — § 42-8-34(g) [V RV-20]; misdemeanor § 42-8-102(f)(1) [V RV-6]. Expired term → no revocation: Irving v. State, 367 Ga. App. 814 (2023) [A].
- Felony tolling § 42-8-36(a): triggers = failure to report/appear "may be evidenced by" officer affidavit, or non est / cannot-be-found return; **effective on the date the court enters a tolling order**; ends when the probationer personally reports, is taken into custody **in this state**, or is otherwise available; tolled time not credited [V RV-3]. HB 310 applicability: sentences entered on/after July 1, 2015 [V].
- Misdemeanor tolling § 42-8-105: discretionary; affidavit must state contact efforts; failure-to-report affidavit needs all five averments; officer must not seek tolling if the probationer reports within 10 days of the letter [V RV-4].
- Parole custody: "No revocation of any part of a probated sentence shall be effective while a defendant is in the legal custody of the State Board of Pardons and Paroles." § 17-10-1(a)(4) [V text; letter inferred RV-16]; Hayward v. Danforth, 299 Ga. 261 (2016) [A].
- Pre-commencement revocation: current § 17-10-1(a)(1)(A) authorizes revocation "even before the probationary period has begun, subject to the conditions set out in this subsection" [V RV-12]. Lombardo (2000) said the opposite after the 1992 amendment [A RV-13] — treat as superseded for sentences under current text; identify the amending Act before arguing either way [U].
- FO state inaction: discharge as a matter of law if the State "does not seek to have a first offender adjudicated guilty during the term" and the sentence was not tolled or suspended — § 42-8-60(g) [V text / letter inferred RV-21]. Collins v. State, 338 Ga. App. 886 (2016) (void denial of discharge where State never moved) [A].

**Factual predicates:** sentence date and structure (split? consecutive?), commencement date, every tolling order (date entered, basis, affidavit sworn?), non est return (signed? oath?), custody history (Georgia vs out-of-state; unrelated charges), parole status, petition filing date.

**Deadlines/timing:** petition must be filed before term expiration (as validly extended). FO: State must "seek" adjudication during the term.

**Burdens:** State must show authority to revoke (term running/tolled). Validity of tolling is a legal question on the record.

**Evidence needed:** certified tolling orders, officer affidavit (jurat), warrant return, jail booking records showing Georgia custody, GCIC transmittal.

**Analytical method:** collect the original end date and every claimed tolling event, including reporting and custody. Refer any recomputation to George or a specialist. Any day tolled without a valid order is not tolled. Use the sentence date to pick the statutory version (pre/post July 1, 2015; misdemeanor tolling exists only under § 42-8-105).

**Exceptions:** Cauldwell (1993): arrest on unrelated charges in another county did not end tolling under former (a)(1) [A RV-50] — confirm under current "otherwise available" language. Robson (1997): non est return can toll and support reinstatement even if violations unproven [A].

**State's strongest response:** tolling order was entered; client was "unavailable" though in custody elsewhere; parole status ended before revocation became effective.

**Defense response:** order missing/after expiry; affidavit unsworn (Wilson v. State, 292 Ga. App. 540 (2008), disapproved in part, Sentinel, 296 Ga. 315: give the history, AL-3) [A]; no absconding averment (Campbell, 280 Ga. App. 561 (2006)) [A]; Georgia custody ended tolling by statute; misdemeanor: affidavit omits a § 42-8-105(b) averment or client reported within 10 days.

**Remedies:** dismissal of petition; correction of end date; discharge (FO).

**Preservation:** written motion to dismiss / plea in bar before merits; obtain ruling; attach records.

**Appellate review:** questions of law de novo (Grimes [V RV-35]); via discretionary application.

**Verification status:** statutes V (mirror); case applications A.

**Attorney escalation:** any expired-term or parole-custody issue; any FO case where the State filed after term end.

---

## 3. Exposure — the caps and place of service

**Trigger:** State seeks more than 2 years (felony) / 120 days (misdemeanor report/pay); any "balance" recommendation; any FO/CD revocation.

**Governing law:**
- § 42-8-34.1(c) general (non-new-felony): court "shall consider" alternatives; if not eligible → lesser of balance or 2 years [V RV-1].
- § 42-8-34.1(d) new felony: lesser of balance or statutory max for the new felony; includes qualifying out-of-state offenses [V RV-1].
- § 42-8-34.1(e) special condition: balance or portion — only if § 42-8-34.1(a)(2) warning is **in writing in the sentence** [V RV-1]; oral warning insufficient (Harvey v. Meadows, 280 Ga. 166 (2006)) [V RV-43]; warning in original sentence carries through later modification orders (Jowers, 284 Ga. 478 (2008)) [V RV-44]; Hodge v. State, 368 Ga. App. 839 (2023); Sullivan v. State, 370 Ga. App. 272 (2023) [A].
- § 42-8-102(f)(4)(A)/(B) misdemeanor: 120 days (report/pay) / 2 years (other general) [V RV-6]; applied, Nolden (241 days vacated) [V-tf RV-42].
- **Place of service [REQ]:** time revoked for a violation other than (i) new felony, (ii) special condition, (iii) court-found dangerous injury-causing misdemeanor, or (iv) serious infraction in an alternative facility "shall be served in a probation detention center, probation boot camp, weekend lock up, or confinement in a local jail or detention facility, or other community correctional alternatives" — § 17-10-1(a)(3)(A) [V RV-14]. Governs type of facility, not length (Lawrence, 228 Ga. App. 745 (1997)) [A].
- Stacking: multiple general violations cannot exceed 2 years (Cockrell v. Brown, 263 Ga. 345 (1993)) [A]. New misdemeanor (even violent) = general → 2-year cap (Lawrence; Henley, 317 Ga. App. 776 (2012)) [A].
- FO adjudication: "proceed to sentence … as otherwise provided by law" [V RV-21]; any lawful sentence for the original offense incl. more than the probation originally imposed, with credit for probation time (Austin 1982; Stephens 1980; Franklin 1999) [A RV-22]. Advisement at original sentencing as a precondition [U].
- Treatment-court extension: voluntary, ≤ 3 years, within statutory max — § 42-8-34(g) [V RV-20].

**Factual predicates:** exact written sentence language (every page and attachment), each allegation's category, remaining balance (record its source and verifier or flag as unresolved), Code section of any alleged new offense and its maximum.

**Burdens:** the cap is a limit on authority; State must prove the predicate for a higher cap (new felony elements; special-condition writing).

**Analytical method:** per allegation → category → cap → take the highest cap among **proven** allegations (not the sum). If the order relies on unproven allegations, the remedy is vacatur and remand for penalty on proven ones (Murphy 2024 [V RV-33]; Miller 2025 [V RV-34]).

**State's strongest response:** sentence form has a special-condition box/warning; new felony proven; client admitted.

**Defense response:** quote the sentence; "all conditions special" orally or without the balance warning = general (Harvey); misdemeanor charged but felony found = notice variance (Ponder, 341 Ga. App. 276 (2017)) [A]; new-offense proof lacks elements (Nolden; Klicka).

**Remedies:** cap compliance; vacatur/remand; habeas if over-cap confinement (Harvey) [V].

**Preservation:** object at disposition to any confinement beyond cap, and to state-prison commitment on a technical-only revocation (§ 17-10-1(a)(3)(A)); request written findings stating category and cap.

**Appellate review:** illegal/over-cap sentence = legal question; via application ≤ 30 days; habeas cognizable (Harvey).

**Verification status:** caps V; supporting case lines A except Harvey/Jowers/Murphy/Miller V.

**Attorney escalation:** any FO revocation (unbounded exposure); any special-condition claim; any new-felony theory with a long max.

---

## 4. Arrest, bond, counsel, notice

**Trigger:** arrest on probation warrant; first appearance; new charge pending.

**Governing law:**
- § 42-8-38(a)–(b): warrantless arrest by officer or warrant on affidavit; at first appearance the court may commit, release with or without bail, or dismiss; if not dismissed, hearing "at the earliest possible date"; 10 days' written notice to sentencing court if hearing elsewhere [V RV-9].
- **No-bond rule [REQ]:** probationer charged with a new felony, terroristic threats, or a misdemeanor involving physical injury/attempt "shall not be entitled to bond pending a hearing on the revocation … except by order of a judge of the superior, state, or magistrate court wherein the alleged new offense occurred after a hearing" and a no-threat determination — § 17-10-1 [V text; letter (a)(3)(B) inferred RV-15].
- Evidence rules do not apply to bond proceedings (§ 24-1-2(c)) [V RV-30].
- Counsel: circuit PD "shall provide representation in … A hearing on a revocation of probation in a superior court" — § 17-12-23(a)(2) [V RV-27]. Federal floor: Gagnon case-by-case, presumptive where colorable claim of innocence or complex mitigation [V RV-26]. Old "no right to counsel" cases predate the 2003 Act [A RV-28].
- Misdemeanor pay-only: no prehearing arrest warrant; next available calendar [V RV-6]. Misdemeanor report-only: warrant requires the five-element affidavit [V RV-6].
- Notice: Morrissey (a) written notice of claimed violations [V RV-25]; revocation on ground not alleged = error (Ponder) [A RV-54].

**Defense response / technique [ADV]:** in a new-charge case, file the bond motion in the court of the new offense and request the § 17-10-1 hearing there; in a technical-only case, move for release under § 42-8-38(b) with a supervision plan; in misdemeanor pay-only arrests, move to quash the warrant as unauthorized.

**Preservation:** written bond motion and ruling; written objection to any warrant lacking the affidavit elements.

**Appellate review:** bond rulings are interlocutory — route not analyzed in this module [U]; pursue habeas for unlawful pre-hearing detention only after attorney review.

**Escalation:** detention exceeding the likely revocation exposure; misdemeanor pay-only arrests.

---

## 5. Due process at the hearing

**Trigger:** every contested hearing; every consent/waiver order; every "admission."

**Governing law:**
- Statutory floor [REQ]: no revocation without admission "as alleged" or a hearing where the evidence proves the violation by a preponderance — § 42-8-34.1(b) [V RV-1]. A consent-order waiver of future hearings does not relieve the court of this obligation (Greathouse, S25G0491 (Nov. 18, 2025)) [V RV-2] — the majority did **not** decide constitutional waiver.
- Constitutional floor: Morrissey six requirements incl. written statement of evidence relied on and reasons [V RV-25]; Gagnon [V RV-26]; Georgia: Moore (1979), Rey (1980) [A RV-49].
- Admissions: no Boykin colloquy required, but fundamental fairness — admission induced by a shared mistake about exposure supports habeas relief (Meadows v. Settles, 274 Ga. 858 (2002)) [V RV-45].
- Unsworn statement in mitigation is not evidence (Grigg, citing Bell v. Austin) [V RV-36].
- Negotiated revocation terms: Troupe v. State, 372 Ga. App. 16 (2024) [A].

**Factual predicates:** petition text (verbatim allegations), any consent orders, what the client was told about the balance.

**State's strongest response:** client admitted; consent order waived hearing; findings implicit in "see petition."

**Defense response:** admission must be "as alleged" — narrow any admission to specific allegations in writing; Greathouse for waiver clauses; demand per-allegation written findings (Morrissey (f)); Nolden flagged "see petition" orders [V-tf].

**Remedies:** vacatur; remand for findings; habeas for unknowing admission.

**Preservation:** request findings on the record and in a written proposed order; object to any ground not in the petition.

**Escalation:** any client who wants to admit — written exposure advice first (template).

---

## 6. Evidence rules, hearsay, and confrontation

**Trigger:** State's case rests on a PO relaying others' statements, police reports, lab/instant tests, program discharge forms, or 911 calls.

**Governing law:**
- Rules of evidence apply to probation revocation (§ 24-1-2(b); not in (c) exceptions — parole revocation is) [V RV-30]; Grimes n.3 [V RV-35]; Patrick (2026) [V-tf RV-41].
- § 24-8-802: unobjected hearsay "shall be legal evidence and admissible" [V RV-32]; applied at revocation: Murphy (2024) [V RV-33], Miller (2025) [V RV-34]. Pre-2013 "no probative value even unobjected" line is superseded. Grigg's quotation of Couch ("no probative value") is in an objected posture only [V RV-37].
- § 24-1-103: specific ground; get a definitive ruling; plain error is discretionary and hard (Miller) [V RV-32, RV-34].
- **Due-process confrontation is a separate objection [REQ to trigger]:** "Some specific objection or invocation of the due process right of confrontation" triggers the good-cause inquiry = reasons for not producing the declarant + reliability; State bears reliability burden; trial court must examine both (Grimes; Grigg; Williams v. Lawrence, 273 Ga. 295 (2001)) [V RV-35, RV-36]. Reliability alone is not enough (Grigg declined to adopt federal reliability-only approach).
- Hearsay exceptions are applied strictly: present-sense impression requires near-contemporaneity (Grimes) [V]; business records require a foundation witness familiar with the source agency's record-keeping — a PO cannot lay it for DOC/RSAT forms (Grigg) [V].
- Client statements to PO are admissions (§ 24-8-801(d)(2)); § 24-8-823 corroboration applies only to confessions (Patrick) [V-tf RV-41].
- Drug tests: instant-test result without scientific-reliability foundation lacks probative value (Bowen v. State, 242 Ga. App. 631 (2000)) [A]; Mann (2007) [A].
- Disposition phase: whether § 24-1-2(d) "presentence hearing" hearsay allowance applies — no authority found [U RV-31]; argue Parker (enumerated exceptions only) [A].

**Analytical method:** for each State exhibit/witness → personal knowledge? (§ 24-6-602) → hearsay? → exception + foundation? → testimonial/due-process confrontation objection? → authentication (§ 24-9-901)? → best evidence for recordings (§ 24-10-1002)? Use the objection card.

**State's strongest response:** business-record or PSI exception; reliability of official records; good cause (victim fear, distance, cost); defendant did not object.

**Defense response:** object by ground and get ruling; separately invoke due process confrontation and ask the court to make the good-cause findings on the record; move to strike; argue remaining competent evidence insufficient (Grimes).

**Remedies:** exclusion; reversal where remaining competent evidence is insufficient (Grimes; Grigg) [V].

**Preservation:** contemporaneous objection + ground + ruling; do not elicit the inadmissible matter yourself (Miller best-evidence waiver) [V].

**Appellate review:** evidentiary rulings — abuse of discretion; due-process confrontation — as framed in Grimes/Grigg; unpreserved → plain error (discretionary).

**Escalation:** any case where the State's only witness is the PO.

---

## 7. New-offense violations

**Trigger:** "violate no criminal law" allegation; pending charge; arrest only.

**Governing law:** preponderance (§ 42-8-34.1(b)) [V]; State must present evidence of each element of the alleged offense — arrest or charge alone insufficient (Nolden, A25A2176 (Jan. 29, 2026), citing Klicka, 315 Ga. App. 635, 637–38 (2012)) [V-tf RV-42]; Hunt, 327 Ga. App. 692 (2014) [A]; Murphy affirmed where victim testified to elements [V RV-33]. New-felony cap requires a felony proven by preponderance or admitted (§ 42-8-34.1(d)) [V]. No conviction required (Hinton 1973) [A]. Acquittal later does not undo a revocation (Balkcom v. Parris 1959; Crawford 1983) [A]. Jeopardy does not attach at revocation (Grimes n.1) [V].

**Factual predicates:** the Code section alleged; the State's witnesses' personal knowledge; whether victim/officer will appear.

**Defense response:** element-by-element challenge; possession = more than proximity (Boatner 2011; others) [A]; identification; notice — felony found where misdemeanor alleged (Ponder) [A].

**State's strongest response:** victim/eyewitness testimony; admissions; physical evidence.

**Remedies:** finding of no violation; cap reverts to general (2 yrs felony / misdemeanor caps).

**Preservation:** motion for directed finding on each element at close of State's evidence; request element-specific findings.

**Escalation:** any new-felony theory carrying a max above the balance.

---

## 8. Willfulness, ability to pay, impossibility, program deadlines

**Governing law:**
- Bearden: inquiry into reasons; no automatic revocation where bona fide efforts and inability without fault; alternatives must be considered — but n.9: lack of fault does not necessarily bar revocation in other contexts [V RV-29].
- Felony/misd. hardship presumption and mandatory waiver/modification/conversion on finding (§ 42-8-34(e)(3); § 42-8-102(e)) [V RV-6, RV-20].
- Misdemeanor pay-only: written determination of no bona fide efforts and willfulness or no adequate alternatives [V RV-6].
- "A violation … generally requires some voluntary act" (Patrick 2026) [V-tf RV-41]; Jacobs (2021), Gray (2011) [A].
- No completion deadline in sentence → failure to complete program not a violation with substantial time remaining (Nolden; Marks 2010) [V-tf / A].
- Conditions must be in the sentence with definiteness; later-written conditions not imputable (Guest 1952; Hinton 1973) [A RV-51]; work-release rules unproven without evidence defendant was told (Legere 2009) [A].

**Evidence needed:** income/expense records, benefit letters, disability determination, release date, payment ledger, job-search records; program discharge reason with a competent witness.

**State's strongest response:** client spent money elsewhere; worked but did not pay; walked out of program (Patrick).

**Remedies:** no violation; conversion to community service; waiver/modification.

**Preservation:** proffer hardship evidence; request the express written determination (misdemeanor) and Bearden findings.

---

## 9. Exclusionary rule and statutory exclusion

**Governing law:** exclusionary rule not required at revocation; § 17-5-30(b) limited to "trial" — State v. Thackston, 289 Ga. 412 (2011) [V RV-38] (evidence usable even after suppression and nolle pros in the criminal case). § 16-11-67 ("any court of this state") — text [V]; application at revocation post-Thackston has no authority [U RV-39]. Fourth Amendment reasonableness still governs probationer searches; read any search-waiver condition (Day v. State, 367 Ga. App. 803) [A].

**Defense response [ADV]:** litigate suppression in the criminal case; at revocation attack reliability, chain, and foundation instead; preserve a § 16-11-67 objection by statute and ground where eavesdropping/interception evidence is offered; preserve state-constitutional argument for review if desired (Thackston binding — say so candidly).

**State's strongest response:** Thackston.

**Escalation:** any intercepted-communication evidence.

---

## 10. Pending charges, Fifth Amendment, continuance

**Governing law:** Minnesota v. Murphy, 465 U.S. 420 (1984): State's assertion that invoking the privilege would lead to revocation = classic penalty situation → answers compelled and inadmissible in a criminal prosecution [V RV-40]. Admissions to PO are usable (Patrick) [V-tf]. No Georgia rule granting use immunity for revocation testimony found [U]. Favorable revocation ruling does not bind the State at trial (State v. Jones, 196 Ga. App. 896 (1990)) [A]; Thackston: criminal-case suppression does not bind revocation court [V].

**Technique [ADV]:** (1) advise client in writing before any testimony; (2) move to continue revocation until the criminal case resolves (no right — discretionary); (3) if the court or State conditions anything on client's testimony or answers, make a record of the penalty-situation (Murphy); (4) limit any client testimony to non-incriminating mitigation (employment, treatment) and object to cross beyond scope (§ 24-6-611(b) scope rule not re-verified [U]).

**Escalation:** every case with a pending felony.

---

## 11. Dispositions, credit, modification, termination

**Available dispositions [REQ text]:** revoke, modify, or continue (§ 42-8-38(c)) [V RV-9]; revoke balance or portion (within caps); alternatives (community service, PDC, special alternative incarceration/boot camp, weekend lockup, local jail, community correctional alternatives) (§ 42-8-34.1(c); § 17-10-1(a)(3)(A)) [V]; graduated sanctions where made a condition (§ 42-8-38(a), § 42-8-23) [V/A]; treatment-court extension (§ 42-8-34(g)) [V]; FO: continue without adjudication (Mohammed 1997) [A] or adjudicate [V]; conditional discharge: adjudicate [V].

**Credit [REQ]:** for carceral revocation sentences (effective date and applicability **QUARANTINED**, Q-HB535-EFFECTIVE-DATE / Q-HB535-APPLICABILITY; § 3(b) of the bill as passed: "Section 2 of this Act shall become effective on July 1, 2026." It states no sentencing-date, violation-date or confinement-date rule, so which sentences, violations and confinement periods it reaches is unresolved; request credit as advocacy, labeled unresolved): "full credit for time served for each day served in confinement since the date of the commission of the violation in accordance with Code Section 17-10-11, excluding any time tolled in accordance with Code Section 42-8-36" — § 42-8-38(c) (HB 535 §§ 2, 3(b)) [V RV-7]. Probation time served counts as time served on the original sentence [V]. Applicability to pre-July-1 violations/confinement [U RV-8] — argue text keys on sentence "imposed." Earlier sentences: Dickey vs Penney conflict [A RV-10]. § 17-10-11(b) PDC exclusion of pretrial credit [V RV-11] — watch for State's use when PDC is ordered.

**Moneys:** full revocation negates moneys owed; partial leaves them (felony § 42-8-36(b)) / court determines and may reduce (misdemeanor § 42-8-105) [V].

**Modification/termination:** any time during term (§ 42-8-34(g)) [V]; § 17-10-1(f) one-year window with mandatory notice to prosecutor or order void [V RV-17]; BID (§ 17-10-1(a)(1)(B)) and § 42-8-37(c)–(d) early termination — text read in a mirror version that may be stale; package descriptions conflict [V-version/U RV-18, RV-19]; failure to pay alone does not bar misdemeanor modification/termination (§ 42-8-102(f)(2)(B)) [V].

**Technique [ADV]:** present an alternatives package (bed date, employer letter, housing, treatment plan) so the "shall consider" record is concrete; propose specific modified conditions; request credit calculation in the order; request place-of-service language consistent with § 17-10-1(a)(3)(A).

---

## 12. Appeal

**Route [REQ]:** "Appeals from orders revoking probation" — discretionary application, § 5-6-35(a)(5); file in the appellate court within 30 days of entry; enumerate every error and state jurisdiction; attach the order (and should attach the petition); NOA within 10 days after grant; application = supersedeas to extent NOA is (§ 5-6-35(b)–(h)) [V RV-46]. Review limited to errors enumerated in the application (Zekser via Miller) [V RV-34]. No out-of-time application (Gable) [A RV-53]. MNT tolling from revocation orders: no authority found — do not rely [U RV-47]. FO adjudication/resentence: file application within 30 days; § 5-6-35(j) protects if direct appeal was actually available [V/U RV-48].

**Standard:** "manifest abuse of discretion"; affirm if "some competent evidence" shows violation "in the specific manner charged"; questions of law de novo (Grimes) [V]; findings without evidence reversed and penalty remanded (Murphy; Miller) [V].

**Plain error:** available at the court's discretion; four-prong test; prong 2 (clear/obvious) is the usual failure point (Miller) [V].

## 13. Habeas

**Cognizable:** confinement under a revocation exceeding statutory authority (Harvey) [V RV-43]; revocation resting on a fundamentally unfair admission (Meadows v. Settles) [V RV-45]. **Not a substitute for appeal:** must show the judgment void (Balkcom v. Parris 1959) [A RV-52]. Limitation periods and forum: module 14 (§ 9-14-42(c); H-1..H-4).

---

## 14. Issue matrix (source-linked)

| Code | Issue | Detect from | Law (row) | Status | Remedy |
|---|---|---|---|---|---|
| PROB.JURIS.TERM_EXPIRED | Petition after term end | sentence + tolling orders | § 42-8-34(g); Irving | V/A | Dismiss |
| PROB.TOLLING.DEFECTIVE | No order / unsworn affidavit / Ga. custody | tolling packet | RV-3, RV-4, RV-50 | V/A | Refer computation to counsel and assess dismissal |
| PROB.PAROLE_CUSTODY.NO_EFFECT | Revocation while in Parole Board custody | DOC/parole status | RV-16 | V/A | Vacate |
| PROB.FO.STATE_INACTION_DISCHARGE | FO adjudication not sought during term | FO sentence dates | RV-21 | V/U | Discharge |
| PROB.SPECIAL_CONDITION.NOT_IN_WRITING_2YR_CAP | No written balance warning | sentence form | RV-1, RV-43, RV-44 | V | Cap 2 yrs |
| PROB.MISD.120_DAY_CAP | Misd. report/pay | sentence + petition | RV-6, RV-42 | V | Cap 120 days |
| PROB.PLACE_OF_SERVICE.PDC_JAIL | Technical revocation sent to prison | order | RV-14 | V | Modify order |
| PROB.BOND.NEW_CHARGE_RESTRICTION | No-bond rule; forum | charges | RV-15 | V/U | Bond in new-offense court |
| PROB.COUNSEL.PD_REQUIRED | Uncounseled superior-court revocation | record | RV-27 | V | Vacate/continue |
| PROB.HEARING.WAIVER_INEFFECTIVE | Consent-order prospective waiver | consent order | RV-2 | V | Vacate |
| PROB.HEARSAY.OBJECT_AND_RULING | Unobjected hearsay = evidence | transcript | RV-32–34 | V | Object + ruling |
| PROB.CONFRONTATION.GOOD_CAUSE | No reasons/reliability inquiry | transcript | RV-35, RV-36 | V | Exclude; reverse |
| PROB.BUSINESS_RECORD.FOUNDATION | PO offering another agency's record | exhibits | RV-36 | V | Exclude |
| PROB.NEW_OFFENSE.ARREST_INSUFFICIENT | Arrest/charge only | State proof | RV-42 | V-tf | No violation |
| PROB.FINDINGS.UNPROVEN_GROUNDS | Order lists unproven violations | order | RV-33, RV-34 | V | Vacate/remand |
| PROB.ABILITY_TO_PAY.BEARDEN | Pay violations | ledger/finances | RV-6, RV-29 | V | No revocation/convert |
| PROB.NO_DEADLINE.PROGRAM | Program w/o completion date | sentence | RV-42 | V-tf/A | No violation |
| PROB.EXCLUSIONARY_RULE.THACKSTON | Suppression at revocation | memo/motion | RV-38 | V | (trap) |
| PROB.FIFTH_AMENDMENT.PENDING_CHARGE | Client testimony risk | pending case | RV-40 | V/U | Advise; continue |
| PROB.CREDIT.HB535 | Credit since violation | dates | RV-7, RV-8 | V (text) / U — QUARANTINED (date, applicability) | Credit in order |
| PROB.FO.ADJUDICATION_EXPOSURE | FO resentence to max | FO sentence | RV-21, RV-22 | V/A | Advise; mitigate |
| PROB.APPEAL.DISCRETIONARY_30 | Route/deadline | order date | RV-46–48 | V/U | Application ≤ 30 days |
| PROB.APPEAL.ENUMERATE_ALL | Unenumerated errors not reviewed | application draft | RV-34 | V | Enumerate |
| PROB.HABEAS.OVER_CAP_OR_UNFAIR_ADMISSION | Void/over-cap; mistaken admission | order + transcript | RV-43, RV-45 | V | Habeas |

## 15. Evidence matrix

| Allegation type | State's usual proof | Defense demand | Objection(s) | Authority |
|---|---|---|---|---|
| Failure to report | PO testimony + chrono notes | Reporting instructions in writing; contact log; letters; jail checks | Personal knowledge; business-record foundation for other officers' notes | § 42-8-102(f)(3) (misd.); RV-36 |
| Positive drug test | Instant cup; lab report | Lab confirmation, analyst, chain, cutoff | Foundation/scientific reliability; hearsay; due-process confrontation (analyst) | Bowen [A]; RV-35 |
| Program discharge | Program form via PO | Program witness with knowledge; program rules signed by client | Business-record foundation (Grigg); hearsay; confrontation | RV-36 |
| New offense | Arrest warrant, incident report, officer | Witnesses with personal knowledge of each element | Hearsay; confrontation; elements | RV-42, RV-35 |
| Non-payment | Ledger | Financial affidavit, hardship proof | Willfulness; presumption | RV-6, RV-29 |
| Special condition | Sentence form | Certified sentence, all pages | Writing requirement | RV-1, RV-43 |
| Admission to PO | PO testimony | Circumstances; Miranda/penalty situation facts | Corroboration (if confession); Murphy penalty situation | RV-41, RV-40 |

## 16. Preservation and appellate-review matrix

| Issue | How to preserve [REQ unless noted] | When | Appellate standard | If not preserved |
|---|---|---|---|---|
| Hearsay | Specific objection + ruling (§ 24-1-103(a)) | Contemporaneous | Abuse of discretion | Legal evidence (§ 24-8-802); plain error discretionary, rarely met |
| Due-process confrontation | Separate express invocation; ask for good-cause findings | When evidence offered | Grimes/Grigg framework | Good-cause issue not triggered |
| Business-record foundation | Objection on § 24-8-803(6) foundation | When offered | Abuse of discretion | Waived |
| Sufficiency / elements | Argue at close; request findings | Close of evidence | "Some competent evidence"; reversal if none | Reviewable on application if enumerated |
| Cap / place of service | Objection at disposition; proposed order | Disposition | De novo (legal limit) | Habeas (over-cap) |
| Notice variance | Object to un-pleaded ground | When raised | Reversal (Ponder) [A] | Weak |
| Written findings | Request on record + proposed order | Before ruling | Morrissey (f) | Weak |
| Jurisdiction / tolling | Written motion; ruling | Before merits | De novo | Void-sentence/habeas analysis [U] |
| All errors | **Enumerate in application** (§ 5-6-35(b)) | ≤ 30 days | Review limited to enumerated | Not reviewed (Zekser) |
