> **Issue guide for counsel.** Use the [Elite review rules](../quality-review.md). Treat every authority and period as a research lead. Historical labels, commands and examples confer no approval. Keep internal notes out of filings.

<!-- Module EVD-01 — Claude research agent, research cutoff Oct 30, 2026. Ledger rows EV-*. Statute text from a 2020-current code mirror cross-checked against a 2026 compilation and 2024–2026 SCOGA quotations — read the official Code before filing. No citator review. Attorney approval required. -->

# 08A — Georgia Evidence Mastery (Title 24) — EVD-01

Operational module for admissibility fights in Georgia criminal trials and hearings. **Research cutoff Oct. 30, 2026.** Tags follow the ledger: `[V]` primary text read this cycle; `[A]` secondary, or quoted inside another opinion; `[K]` known, not re-verified; `[U]` unverified. Authority IDs `EV-nn` are in `00-authority-ledger.md`. No citator was run.

**Statute-version warning (read first).** Statutory text was read from a full-text O.C.G.A. mirror whose history lines run through 2020. It matches a 2026 third-party compilation word for word. For § 24-7-702 it matches the enrolled HB 478. Several sections are also quoted verbatim in 2024–2026 SCOGA opinions. An **official 2026 O.C.G.A. was not read**, so pull the official text before quoting a statute in a filing. Known post-2020 changes: § 24-7-702 (HB 478, eff. 7/1/2022); § 24-7-707 repealed (same Act); **new § 24-8-827** (HB 218, 2024); §§ 24-5-510 and -511 (seen only in the compilation).

**LEGALLY REQUIRED vs DISCRETIONARY.** Every procedure line is labeled **[REQ]** (rule, statute or holding requires it) or **[ADV]** (advocacy technique, counsel's judgment).

---

## 0. How Georgia reads its Evidence Code

| Situation | Precedent to use | Status |
|---|---|---|
| The Georgia rule is materially identical to a Federal Rule | Federal appellate decisions (SCOTUS, circuits; 11th Cir. on conflicts) **until a Georgia appellate court decides the issue**; this displaces contrary pre-2013 Georgia cases even when the old Code used the same words | [V] Almanza, 304 Ga. 553 (2018) (EV-01) |
| Georgia rule with no federal analogue, retained from the old Code (e.g., § 24-8-824 confessions; § 24-4-412 rape shield) | Old Georgia case law | [V] Almanza; Burns, 306 Ga. 117 (2019) (rape shield not federal) |
| Trial date | 2013 Code applies to trials on/after 1/1/2013 (Olds n.5) | [V] |
| Open question | Whether federal decisions issued after 2011 count (Almanza n.2, non-delegation) | [V] EV-63 |

**Georgia-specific departures to watch (do not import the FRE blindly):**
- § 24-8-801(d)(1)(A) has **no oath requirement**. A testifying witness's prior inconsistent statement is substantive evidence (EV-27).
- § 24-8-801(d)(2)(D) excludes "any agent of the state in a criminal proceeding" (EV-30).
- § 24-8-802 makes unobjected hearsay "legal evidence" (EV-37).
- § 24-4-404(b) notice has **no day count**. §§ 413/414/417/418 require **10 days** (EV-14, EV-16, EV-19).
- § 24-6-609(a)(1) uses a different balance for the accused: probative value must **outweigh** prejudice (EV-24).
- § 24-9-923 contains the silent-witness rule (EV-52).
- § 24-8-820 child hearsay requires the child to testify (EV-38).
- § 24-8-827 is a new hearsay rule for incapacitated adults (EV-39).
- § 24-4-412 is not the federal rule. It requires a defense motion **3 days before trial** (EV-20).

---

## 1. Preservation engine (§§ 24-1-103, -104, -105, -106) — the backbone

**Trigger.** Any offer, objection, motion in limine, suppression ruling, proffer, mistrial motion, or limiting-instruction request.

**Governing law.**
- **[V]** § 24-1-103(a): error requires a substantial right **and** a timely, specific objection (or an offer of proof for excluded evidence). A **definitive ruling on the record, at or before trial**, need not be renewed (EV-02).
- A pretrial **suppression denial** is definitive, so no renewal is needed (Carrillo, 321 Ga. 453 (2025)) [V] (EV-03).
- A **different ground on appeal** is not preserved and gets plain error only (Pittman, 318 Ga. 819 (2024); Watkins, 320 Ga. 862 (2025), citing White, 305 Ga. 111, 113 n.2 — ground first raised in the MNT) [V] (EV-04).
- If the opponent **violates** a definitive in-limine ruling, object contemporaneously (Williams v. Harvey, as quoted in Pittman) [A].
- **Mistrial:** move at the first opportunity. If the court gives a curative instruction, **renew** the motion and get a definitive ruling, or the issue is waived (Bates, 317 Ga. 809, 818 (2023), as quoted in Battle, 324 Ga. 710 (2026)) [V/A] (EV-08).
- **[V]** § 24-1-104: the court decides preliminary questions by a **preponderance**, free of evidence rules except privilege. Conditional relevance (104(b)) asks whether a jury **could reasonably find** the fact. Confession hearings are always held outside the jury (EV-09).
- **[V]** § 24-1-105: a limiting instruction is **mandatory "upon request"**. Ask for it, or there is nothing to complain about. § 24-1-106 / § 24-8-822: completeness (EV-10).
- **[V]** **Plain-error scope is limited** to: death-penalty sentencing; § 17-8-57 judicial comment; § 17-8-58(b) charge; § 24-1-103(d) evidentiary rulings (Robinson, 322 Ga. 279 (2025)) (EV-05). The test has four prongs, judged by the **law at the time of appellate review** (Watkins; Profet) (EV-06). Prospective-only statutes stay prospective even on plain error, so Daubert does not reach pre-7/1/2022 trials (Profet, 322 Ga. 731 (2025)) (EV-07).
- SB 174 (2025), which would have adopted general plain-error review, **did not pass** [V text/A status] (EV-60).

**Burdens.** The proponent establishes preliminary facts by a preponderance (104(a)). Authentication and conditional facts: "sufficient to support a finding" (104(b), 901(a)). On appeal, the appellant shows error and harm. Nonconstitutional harmless error asks whether it is "highly probable that the error did not contribute to the verdict," on a de novo weighing (Garrison, quoting Jivens) [V].

**Analytical method (every objection).**
1. **[REQ]** Object **when the evidence is offered** (or on a motion to strike immediately after).
2. **[REQ]** State the **specific ground**: rule number plus the theory. Add the constitutional ground (Sixth Amendment / Ga. Const. art. I, § I, ¶ XIV [K]) **separately**. A hearsay objection does not preserve Confrontation, and vice versa (EV-04 logic).
3. **[REQ]** Get a **ruling**. If the court reserves or says "we'll see," it is **not definitive**, so renew at trial.
4. **[REQ]** If evidence is excluded, make an **offer of proof** (Q&A form if the court directs, 103(b)) or confirm the substance is apparent on the record.
5. **[REQ]** Request a limiting instruction (105) when evidence comes in for one purpose.
6. **[REQ]** For curative instructions after a mistrial motion: object to the sufficiency, **renew** the mistrial motion, and get a ruling.
7. **[ADV]** Use written motions in limine with proposed orders for every foreseeable fight. Ask the court to state on the record that the ruling is "definitive."

**Exceptions / traps.**
- "I objected pretrial" does **not** cover a ruling that was tentative.
- An objection to the "foundation" alone may not preserve a Daubert attack. State "§ 24-7-702 / Daubert — reliability," as Garrison did (EV-48).
- Pretrial-motion timing: § 17-7-110 (10 days after arraignment) [A — ledger P-6]. Whether motions in limine are "pretrial motions" under § 17-7-110 was **not verified [U]**. **[ADV]** File early or get a scheduling order.

**State's strongest response.** "Different ground / general objection / waived by failure to renew after curative instruction / unobjected hearsay is legal evidence."
**Defense response.** Point to the transcript page where the specific ground was stated and the definitive ruling made (Garrison: context can suffice).

**Appellate review.** Abuse of discretion for admission and exclusion. De novo for legal questions; misapplying the legal standard is an abuse (Harris, 316 Ga. 272). Plain error for unpreserved issues within scope. Ineffective assistance (IAC) is the fallback for counsel's failures.

---

## 2. Relevance and Rule 403 (§§ 24-4-401–403)

- **[V]** "Any tendency." The 403 test is **unfair** prejudice that **substantially** outweighs probative value. A court cannot exclude merely because evidence is "highly prejudicial" or "bad character" (State v. Harris, 316 Ga. 272 (2023), which vacated an exclusion order) (EV-11, EV-12). Under SCOGA's formulation, 403 exclusion is an "extraordinary remedy," used "sparingly" (Olds) [V].
- **[V] Probative value is relative** (Olds). It turns on the strength of the logical link, marginal worth over other proof, and **need**. A **defense stipulation** can reduce need (Olds n.16).
- **[ADV]** For the defense: build the record on need (the fact is undisputed or proved by other evidence), on weak proof of the other act, on remoteness, and on "trial within a trial" confusion. For the State: weigh each factor in writing so the record supports exclusion under the correct standard.

---

## 3. Other-acts evidence — three regimes plus intrinsic

| | § 24-4-404(b) | Intrinsic | §§ 24-4-413 / -414 | § 24-4-417 (DUI) / -418 (gang) |
|---|---|---|---|---|
| Propensity use | **Barred** | n/a (not "other acts") | **Allowed** "for any matter to which it is relevant" | 417: limited purposes; 418: any relevant matter |
| Test | Olds 3-part [V] | Same transaction / complete the story / inextricably intertwined + **403** [V] | Definitions + 403 (Wilson; McCullum) [V] | Statutory triggers + 403 [K for 403] |
| Notice | Reasonable, before trial, of the "general nature"; **no day count**; none for circumstances immediately surrounding the crime, motive, prior difficulties [V] | None [V] (Williams n.3) | **≥ 10 days** with statements/summary [V] | **≥ 10 days** with statements/summary [V] |
| Limiting instruction | On request (§ 24-1-105) [V] | On request if limited use | Tailored; object to over-breadth [ADV] | 417: purpose-limited [ADV] |

**404(b) (Olds) [V] (EV-13):**
1. Relevant to a non-character issue (401).
2. Passes 403.
3. Enough proof for a jury to find by a preponderance that the defendant did the act.

"Bent of mind"/"course of conduct" are **not** proper purposes [V]. A not-guilty plea makes intent relevant, but the **need** analysis cuts against admission where intent is not genuinely contested [V].

**Intrinsic (Williams, 302 Ga. 474, 485; Harris, 316 Ga. 272) [V] (EV-15):** must still pass 403. A State relabel of extrinsic acts as "intrinsic" avoids notice and the purpose requirement. **[ADV]** Force the State to elect a label on the record, and argue that remote, separate episodes are not "linked in time and circumstances."

**413/414 [V] (EV-16–18):** 403 applies. Prior molestation evidence is "naturally" but generally not "unfairly" prejudicial (Wilson). **E-4 resolved:** SCOGA applied 403 to Rule 413 evidence (McCullum n.13; McWilliams). The defense needs a **specific** 403 showing: weak proof, dissimilarity, remoteness, low need, confusion. **[REQ]** Check that both the charged offense and the prior fit the statutory definitions in (d) (they include attempts and conspiracies).

**Deadlines.** 413/414/417/418: ≥ 10 days before trial (State) [V]. 404(b): no fixed count [V]. The calculator must not compute one (ledger E-5).

**Preservation.** **[REQ]** Make a written objection with a ruling. If the ruling is definitive, no renewal is needed. Request the limiting instruction. Object to the jury charge after it is given (§ 17-8-58) [K].

**Appellate review.** Abuse of discretion (Olds; Harris).

---

## 4. Rape shield and prior false accusations (§ 24-4-412; Burns; Gallegos-Munoz)

**Trigger.** A prosecution for a listed sex offense, where the defense wants evidence of the complainant's sexual history **or** of prior accusations.

| Question | Rule | Status |
|---|---|---|
| Covered offenses | Rape, agg. assault w/ intent to rape, § 16-5-46 trafficking, sodomy/agg. sodomy, statutory rape, child molestation/agg., keeping a place of prostitution, pimping, pandering, incest, sexual battery/agg. | [V] EV-20 |
| What is barred | Past sexual behavior, incl. marital history, dress, reputation for promiscuity, nonchastity, "sexual mores" | [V] |
| Exceptions (b) | (1) another source of semen/injury/physical evidence; (2) conduct **with the defendant** supporting a reasonable belief in consent; (3) offered by the prosecutor; (4) **constitutionally required** | [V] |
| **Procedure (c) [REQ]** | **Motion** specifically describing the evidence and its purpose, **≥ 3 days before trial** unless the court sets another date for good cause; then an **in camera hearing** before admission | [V] |
| Prior **false accusations** | Not "sexual behavior," so 412 does not bar them. **No "reasonable probability of falsity" threshold** under the 2013 Code. Use ordinary rules (401–403, 104 gatekeeping) | [V] EV-21 |

**Deadline computation warning.** For periods under 7 days, § 1-3-1(d)(3) excludes intermediate weekends and holidays (ledger C-1 [V]). Whether it applies to a **backward** count ("three days before trial") is **not verified [U]**. **[ADV]** File at least a week early and calendar the conservative date.

**State's strongest response.** The evidence is sexual behavior dressed up as "false accusation." It is irrelevant, confusing, or a trial within a trial (403). The accusation was not proven false.
**Defense response.** Gallegos-Munoz eliminated the threshold. 104(b) asks only whether a jury could reasonably find the conditional fact. 403 must be balanced under the correct standard. Exception (b)(4) covers constitutionally compelled evidence (confrontation and a complete defense). **[REQ]** Preserve the constitutional ground at trial (Peavy: raised first on appeal = not preserved).

---

## 5. Character evidence (§§ 24-4-404(a), -405)

- **[V]** The accused may offer a pertinent trait of his own, which opens rebuttal. Offering a **victim's** trait under (a)(2) opens the **same trait of the accused** (a)(1). In a homicide, the State may show the victim's peacefulness to rebut first-aggressor evidence (EV-22).
- **[V]** **Method:** reputation or opinion (405(a)). Specific acts come in only where character is an essential element, or when the accused testifies to his own character (405(b)). On cross, the court may permit inquiry into specific acts (405(c)) — **[ADV]** prepare character witnesses for "have you heard."
- **[V] Self-defense and the victim's violence (State v. Postell, 325 Ga. 10 (2026); Wood, 320 Ga. 466 (2024)) (EV-23):**
  - The victim's violent character comes in by **reputation/opinion** to show the victim was the aggressor.
  - **Specific acts are not admissible under 405(b)**, because violent character is not an essential element.
  - **Specific violent acts the defendant knew about** are admissible under **404(b)** to show the defendant's state of mind and the reasonableness of his fear. The precondition is actual knowledge at the time.
  - Excluding them as "character," or under 403 on that record, was an abuse. The grant of a new trial was affirmed.
- **Notice:** USCR 31.6 (victim's acts of violence), per ledger/calculator `uscr_31_notices`. Whether 31.6 still applies after the 2013 Code and Postell is **[U]**. **[ADV]** Serve notice anyway.

---

## 6. Impeachment protocol (§§ 24-6-607–613, 620–622; 24-8-806) — summary

Full step-by-step protocol: `assets/templates/evd-impeachment-protocol.md`.

| Method | Rule | Key limits | Status |
|---|---|---|---|
| Any party, including the calling party | § 607 | — | [V] |
| Bias / interest / relationship | §§ 608(b) (bias may be shown extrinsically), 622 ("may always be proved"), 611(b) "thorough and sifting" cross | Confrontation-based cross on bias [K] | [V] |
| Character for truthfulness | § 608(a) | Opinion/reputation only. Truthful character only after an attack | [V] |
| Specific untruthful acts | § 608(b) | **No extrinsic proof**; cross only, in the court's discretion | [V] |
| Prior convictions | § 609 | (a)(1) felony: witness → 403; **accused → probative must outweigh prejudice**. (a)(2) dishonesty/false statement → any grade. **(b) 10 years from conviction or release, whichever is later** → specific-facts finding + "substantially outweighs" + **advance written notice**, **even for crimen falsi** (Anderson). No first-offender discharge; no nolo; juvenile generally out | [V] EV-24, 25 |
| Prior inconsistent statement | § 613(a)–(b) | Need not show it to the witness first (show counsel on request). Extrinsic proof only after an opportunity to explain/deny **unless** a party admission or § 806 applies. **Substantive** use if the witness testifies (801(d)(1)(A)) | [V] EV-26, 27 |
| Prior consistent statement (rehab) | § 613(c) | Must logically rebut the attack. Not after a general 608/609 attack. **Must predate** the motive/fabrication | [V] EV-28 |
| Contradiction | § 621 | — | [V] |
| Hearsay declarant | § 806 | Impeach as if testifying; no 613(b) foundation needed | [V] EV-36 |
| Refreshing writings | § 612 | Adverse party gets the writing. In criminal cases, a prosecution refusal → strike testimony or mistrial | [V] |
| Bolstering bar | § 620; Brown, 302 Ga. 454, 460–61 | No witness, even an expert, may vouch for another witness's truthfulness | [V] EV-29 |

**State's strongest response (609 against the accused).** "The prior is probative of credibility, and the defendant put his credibility at issue."
**Defense response.** The accused-specific balance in (a)(1) requires probative value to **outweigh** prejudice. Argue similarity to the charged crime (propensity risk), the age of the conviction, and how central credibility is. **[REQ]** Demand **written notice** for any conviction over 10 years old (609(b)).

---

## 7. Hearsay — definitions, exclusions, exceptions

Full flowchart: `assets/templates/evd-hearsay-decision-tree.md`.

**Definitions [V] (EV-30).** A "statement" is an assertion, or nonverbal conduct intended as one. Hearsay is offered **for the truth**. Non-truth purposes (effect on the listener, verbal acts, context) are not hearsay. **[ADV]** Demand that the State identify the non-truth purpose, and request a limiting instruction (105). Watch for "explaining the officer's conduct" being used as a conduit for accusatory content. Mardell shows the Court accepting context/redirect purposes on plain error (EV-43).

**Exclusions (801(d)) [V].**
- (1)(A) prior inconsistent/consistent statement of a testifying witness: **substantive**, no oath requirement.
- (1)(B) limited impeachment use of a non-testifying declarant's other statements.
- (1)(C) identification by a testifying witness.
- (2) admissions: own, adoptive, authorized, agent (**not State agents**), coconspirator (incl. concealment; content alone insufficient).

**Key 803 exceptions (availability immaterial) [V] (EV-31–33).**

| Exception | Foundation the proponent must lay | Defense attack |
|---|---|---|
| (1) Present sense impression | Describes an event perceived; made while perceiving or **immediately** after | Gap in time; narrative rather than description |
| (2) Excited utterance | Startling event; made under its stress (totality; need not be contemporaneous — Coston: 20 min, visibly shaken) | Time lapse; calm demeanor; reflective narrative; police questioning |
| (3) State of mind | Then-existing state | No "memory or belief to prove the fact remembered"; no belief about **another's** intent |
| (4) Medical | Made for diagnosis or treatment; reasonably pertinent (identity of a child abuser can qualify — Almanza) | Forensic, not treatment, purpose; identity not pertinent |
| (5) Recorded recollection | Insufficient present memory; made/adopted when fresh; accurate | Read only; not an exhibit unless the adverse party offers it |
| (6) Business records | At or near the time; person with knowledge and a business duty; regular course; regular practice; custodian, **or** a 902(11) certificate **with written notice** | "Lack of trustworthiness" proviso; opinions/diagnoses subject to Ch. 7; police reports go only under (8) |
| (8) Public records | Activities; matters observed under duty | **(8)(B) excludes police observations against the accused**; (8)(C) findings only against the State in criminal cases |
| (22) Prior felony judgment | Felony; after trial or a guilty plea (not nolo) | State may not use judgments against third persons except for impeachment |

**804 (declarant unavailable) [V] (EV-34).** Unavailability: privilege, refusal, lack of memory, death/illness, absence despite process **or other reasonable means**. Unavailability procured by the proponent does not count.
- (b)(1) former testimony: opportunity **and similar motive**.
- (b)(2) dying declaration: homicide or civil only.
- (b)(3) against interest: in criminal cases the **corroborating circumstances clearly indicate trustworthiness**, a hurdle for **defense**-offered third-party confessions. The relaying witness's credibility is not the test (Murphy, 2026).
- (b)(5) forfeiture: a **preponderance** that the defendant engaged in or acquiesced in wrongdoing **intended to**, and that did, procure unavailability (Morrell, as quoted; Hendrix).

**807 residual [V] (EV-35).** Trustworthiness equivalent to the enumerated exceptions, judged on the statement's content. It must be more probative than other reasonably procurable evidence. **[REQ] Advance notice with particulars and the declarant's name and address.** It is to be used "very rarely."

**805, 806 [V].** Each layer of hearsay within hearsay needs its own exception. A declarant is impeachable under 806.

**Waiver [V] (EV-37).** Unobjected hearsay is "legal evidence" (§ 24-8-802). **[REQ]** Object every time and get a ruling.

---

## 8. Child and incapacitated-adult hearsay; statements of the accused

- **[V] § 24-8-820 (EV-38):** child **under 16**. The statement describes sexual contact or physical abuse (on the child, or on another in the child's presence). Requirements: pretrial **notice** (USCR 31.1, 10 days [V per C-9]); **the child testifies** (unless the defense forfeits or waives); the hearer is subject to cross. **No reliability finding** in the current text. Applies to proceedings commenced on/after **April 18, 2019**. **[ADV]** Even without a reliability finding, attack through cross of the hearer and interviewer (suggestive technique, multiple interviews), 403 cumulativeness, and the bolstering bar (no "she was credible / showed no signs of coaching" opinions — Brown; module 17 C-10 adverse COA line).
- **[V] § 24-8-827 (HB 218, 2024) (EV-39):** declarant **17+ and "mentally incapacitated"** (defined), describing nonconsensual sexual contact or physical abuse. Requirements: pretrial notice; declarant testifies (unless forfeited/waived); hearer cross-examinable. **Effective date [U]** (no section in the Act; the default is presumably July 1, 2024). **[ADV]** Contest "mentally incapacitated" as a § 24-1-104(a) preliminary question (preponderance), and contest competency (§ 24-6-601).
- **Confessions:** § 24-8-824 voluntariness, the § 24-8-825 collateral-benefit rule, and the § 24-1-104(c) hearing outside the jury → **module 19** (SI-1). § 24-8-822: the whole admission and connected conversation (completeness) [V].

---

## 9. Confrontation

Full analysis tree: `assets/templates/evd-confrontation-analysis-tree.md`.

**Governing law.**
- **[V]** Two elements, both required: **testimonial** (primary purpose to create evidence for prosecution) **and hearsay** (offered for truth) (Gines, 324 Ga. 46, 70–72 (2026)) (EV-40).
- **[V]** Smith v. Arizona decided only the "for truth" element. It is **not** a bright-line rule against all substitute experts (Gines). Statements in an autopsy report are not established as testimonial in Georgia (Gines).
- **[V]** A surrogate analyst relaying an absent analyst's results was plain error, and the drug counts were reversed (Watkins, 320 Ga. 862 (2025)) (EV-41).
- **[V]** Most unpreserved Smith claims fail on prejudice (Felton). There is no violation where the expert gives an independent opinion and the report is not admitted (Johns) (EV-42).
- **[V]** A **verified TPO petition** is "quintessentially testimonial" (Mardell, Oct. 27, 2026; Brown, 288 Ga. 404). Statements to **friends or family** right after a shooting are generally not testimonial (Welsch, 2026) (EV-43, EV-44).
- **[V]** **Carrier business records** are non-testimonial (Gialenios) (EV-45).
- **[A]** Ongoing emergency (Davis). Forfeiture by wrongdoing forfeits the right (Davis, as quoted in Evans). Hemphill (opening the door) [K].
- **[V]** **§ 35-3-154.1** notice-and-demand: a **written objection ≥ 10 days before trial**, or risk forfeiting the analyst's live testimony; if the analyst is unavailable after an objection, a continuance is mandatory (ledger C-5) → module 17.

**Procedure.**
1. **[REQ]** Make a written § 35-3-154.1 objection ≥ 10 days before trial for every State-lab report.
2. **[REQ]** At trial, object on **both** hearsay and Confrontation grounds, separately, and get a ruling.
3. **[ADV]** Move in limine to bar any substitute witness from relaying the absent analyst's notes or results. Demand that the State identify what the testifying expert personally did.

**State's strongest response.** "Not testimonial" (no certification; autopsy; peer review). "Not for truth" (basis only — foreclosed by Smith on the truth element). "Independent opinion" (Johns). "Opened the door." "Harmless or plain-error prong 3."
**Appellate review.** Preserved: de novo on the constitutional question, then harmless beyond a reasonable doubt [K]. Unpreserved: plain error, with "current law" governing (Watkins).

---

## 10. Experts (§§ 24-7-701–705; Daubert)

**Governing law.**
- **[V]** Current § 24-7-702 applies in **all proceedings**: helpfulness, sufficient facts, reliable method, reliable application. The court is the **gatekeeper**, and the **proponent bears the burden** on qualification, reliability and helpfulness. Helpfulness is a higher bar than 402 (Peavy, 324 Ga. 295, 300 (2026)) (EV-47, EV-49).
- **[V]** **Applicability:** motions, hearings or trials **commenced on/after July 1, 2022** (HB 478 § 3). Earlier trials use former § 24-7-707/Harper, even on plain-error appeal (Profet) (EV-07).
- **[V]** **Hearing:** a pretrial hearing is discretionary ("may"). The **deadline** to finish by the final pretrial conference applies **only in civil proceedings**. In criminal cases timing is set by the scheduling order **[REQ to comply with any order]** (EV-47).
- **[V]** Preservation: object specifically on Daubert/702 grounds and get a definitive ruling (Garrison). A Daubert objection without a State proffer on reliability, met by a summary overruling, was **not harmless** and the case was remanded (EV-48).
- **[V]** § 24-7-701(a)(3): lay opinion cannot rest on specialized knowledge. § 24-7-703: inadmissible basis facts are not disclosed unless helpfulness **substantially outweighs** prejudice. **§ 24-7-704(b): no expert opinion on whether the accused had the mental state or condition that is an element or defense.** § 24-7-705: cross on the underlying data (EV-51).
- **[V]** Daubert is a double-edged sword: **defense** experts face the same burden (Peavy affirmed exclusion of a defense use-of-force expert for lack of helpfulness).

**Factual predicates to collect.** CV and testimony list; method; validation studies and error rates; lab SOPs and accreditation; bench notes; proficiency tests; data files; the chain of reasoning from data to opinion; and whether the witness is relaying another analyst's work (→ §9).

**Defense response pattern.**
- **[ADV]** File a Daubert motion naming each challenged opinion, each 702(b) prong, and the factor failures, and request a hearing outside the jury (§ 24-1-104(a), (c)).
- **[ADV]** In the alternative, ask to limit the opinion's scope (e.g., "consistent with" rather than "match"; no statistical certainty without a basis).
- **[REQ]** At trial, renew any objection the court left undecided.

Elements and checklist: `assets/templates/evd-expert-challenge-checklist.md`. Court-facing motion: `assets/templates/evd-daubert-motion.md`.

**State's strongest response.** "Experience-based expert (Kumho)." "Generally accepted (HGN/ballistics)." "Goes to weight." "The defense didn't proffer contrary science." "The objection wasn't specific."
**Appellate review.** Abuse of discretion (Peavy; Garrison). Applying the wrong standard → vacatur and remand (Garrison).

---

## 11. Authentication and best evidence (§§ 24-9-901, -902, -923; 24-10-1001 et seq.)

Courtroom foundation scripts: `assets/templates/evd-authentication-foundation-scripts.md`.

- **[V] Standard:** "evidence sufficient to support a finding." Once there is a **prima facie** showing, authenticity goes to the jury (Nicholson; Williams 2026; Dorsey 2026) (EV-52–54).
- **[V] Texts/screenshots (Pierce):** two questions — which device, and who used it. Circumstantial proof suffices: the number tied to the defendant, self-identification, content consistent with the testimony. A photo of a phone screen is a **duplicate** of an original (best evidence satisfied absent a genuine accuracy dispute) (EV-53).
- **[V] Social media:** distinctive characteristics such as name/nicknames, biography, friends, IP location, self-identification, a phone number, or a handle matching an Apple ID plus a timing/location fit. Screenshots can be authenticated by an investigator familiar with the person (Dorsey) (EV-54).
- **[V] Video/photos:** a witness with knowledge testifies to a "fair and accurate" depiction (901(b)(1)) **or** the **silent-witness** route (923(c)): competent evidence of reliability plus a **contemporaneous date/time stamp**. A stamp inaccuracy goes to weight (Mitchell). 923(c) needs no unavailability (Shells). Jail calls: a system custodian testifies (Blash) (EV-55).
- **[V] Business records:** a custodian or a 902(11) certificate **plus written notice and availability for inspection sufficiently in advance**. A defense win on the 902(11) notice is **not appealable** by the State (State v. Cook, Oct. 14, 2026), but the State may still authenticate through a live witness (EV-56). An unpreserved 902(11) objection gets plain error only (Jennings) (EV-57).
- **[V] Handwriting comparison specimens:** furnished **≥ 10 days before trial** (901(b)(3)).
- **[V] Best evidence (EV-58):** the original is required to prove contents. A duplicate is fine unless there is a genuine question about authenticity or unfairness. 1004 excuses the original. **1006 summaries require the underlying data to be available.** 1008 jury questions.

**Defense attack points [ADV].**
- Authorship is not ownership (shared phones and accounts).
- Missing extraction report, hash, or tool/version.
- Screenshots versus native data.
- Deleted or partial threads (§ 24-1-106 completeness).
- Time-zone and timestamp drift.
- Who generated an export (the provider or a third-party tool).
- Hearsay layers: a provider certificate authenticates the record, not the truth of a user's statements. Admissions require authorship.
- Confrontation is not implicated by the business record itself (Gialenios).

---

## 12. Privileges (brief)

- **[V]** § 24-5-501 list (EV-59).
- **[V]** § 24-5-503: a spouse is **competent but not compellable**. Exceptions: crime against a child under 18 (only as to the specific act charged), crime against the spouse, damage to spousal property, pre-marriage crime against the current spouse.
- **[V]** § 24-1-104(a): the privilege rules bind even at preliminary hearings.
- **[A]** New §§ 24-5-510 (peer counselor) and 24-5-511 (victim-centered practice / victim-offender dialogue) were seen only in the compiler → verify before use.
- Psychotherapist records of a complainant: **[U]** procedure for in camera review was not verified this cycle → module 06.

---

## 13. Litigation decision tree (ASCII)

```
EVIDENCE OFFERED / ANTICIPATED
│
├─0 Pretrial? → written MIL / notice demand / §35-3-154.1 objection (10d) / §24-4-412 motion (3d)
│               → hearing (§24-1-104) → get DEFINITIVE ruling on record [REQ]
│
├─1 Relevant? (401)  no → exclude (402)
├─2 Is it a STATEMENT offered for TRUTH? ───────── yes → §7 hearsay tree → §9 confrontation tree
├─3 Other acts / character?
│      ├ propensity statute (413/414/417/418)? → 10-day notice? definitions? → 403 (Wilson)
│      ├ intrinsic? (same transaction / story / intertwined) → 403
│      ├ 404(b): Olds 1-2-3 + notice (no day count) → limiting instruction on request
│      └ character method: 405(a) rep/opinion; victim self-defense → Postell split
├─4 Sex-offense complainant history? → §24-4-412 (motion 3d + in camera) | prior false accusation → Gallegos-Munoz
├─5 Opinion? lay (701) vs expert (702: helpfulness/facts/method/application; proponent burden) → Daubert hearing
│      └ credibility vouching? → §24-6-620 bar (Brown) | mental-state element? → §24-7-704(b) bar
├─6 Exhibit? authentication (901/902/923) → best evidence (1002–1004) → completeness (106/822)
├─7 Impeachment? 607–613, 609 table, 806 for hearsay declarants
├─8 Privilege? (501/503)
└─9 Still admissible? → 403 (UNFAIR prejudice substantially outweighs) → limiting instruction (105)
   PRESERVE: specific ground + ruling + offer of proof + renew if non-definitive + renew mistrial after curative
```

---

## 14. Source-linked issue and evidence matrix

Full admissibility matrix (foundation → objection → response → ruling → preservation): `assets/templates/evd-admissibility-matrix.md`.

| Issue code | Trigger | Evidence needed | Law (ID) |
|---|---|---|---|
| EVID.PRESERVE.SPECIFIC_GROUND | Objection ground ≠ appellate ground | Transcript of objection and ruling | EV-02, EV-04 |
| EVID.PRESERVE.MISTRIAL_RENEW | Curative instruction given | Transcript after the instruction | EV-08 |
| EVID.PLAIN_ERROR.SCOPE | Unpreserved claim outside the four categories | Record of non-objection | EV-05 |
| EVID.404B.OLDS | Other-acts offer | Notice; proof of the prior act; State's purpose; dispute status | EV-13, EV-14 |
| EVID.404B.INTRINSIC_RELABEL | State calls it intrinsic | Timeline linking the acts | EV-15, EV-12 |
| EVID.413.403_BALANCE / EVID.414.403_WILSON | Propensity offer | Prior-act proof, dates, similarity, need | EV-17, EV-18 |
| EVID.414.LATE_DISCLOSURE | Disclosure under 10 days | Service dates | EV-16 |
| EVID.412.MOTION_3_DAYS | Defense sexual-history evidence | Motion and proffer | EV-20 |
| EVID.412.PRIOR_FALSE_ACCUSATION | Complainant's prior accusations | Proof of falsity (records, recantation) | EV-21 |
| EVID.CHAR.VICTIM_VIOLENCE_POSTELL | Self-defense with known prior acts | Defendant's knowledge source; reputation witnesses | EV-23 |
| EVID.609.TEN_YEAR_NOTICE / ACCUSED_BALANCE | Prior-conviction impeachment | Certified conviction; release date; notice | EV-24, EV-25 |
| EVID.613C.PRIOR_CONSISTENT_TIMING | State rehabilitation | Date the motive arose versus the statement date | EV-28 |
| EVID.BOLSTERING.CREDIBILITY_OPINION | Officer/interviewer vouching | Transcript | EV-29 |
| EVID.HEARSAY.OBJECT_OR_WAIVE | Any hearsay | — | EV-37 |
| EVID.HEARSAY.EXCITED_UTTERANCE_STRESS | 803(2) offer | Timeline; body-cam demeanor | EV-32 |
| EVID.HEARSAY.RESIDUAL_807_NOTICE | 807 offer | Notice contents | EV-35 |
| EVID.HEARSAY.FORFEITURE_INTENT | 804(b)(5) offer | Evidence of intent to silence | EV-34 |
| EVID.HEARSAY.MEDICAL_PURPOSE | 803(4) (forensic interview / SANE) | Who requested the exam, its purpose, treatment provided | EV-33 |
| EVID.CHILD_HEARSAY.CHILD_TESTIFIES | 820 offer | Notice; child's availability | EV-38 |
| EVID.HEARSAY.827_INCAPACITY | 827 offer | Capacity evidence | EV-39 |
| CONF.TESTIMONIAL_TWO_ELEMENT | Out-of-court accusatory statement | Purpose/context; truth use | EV-40, EV-43 |
| CONF.SUBSTITUTE_ANALYST_SMITH | Surrogate analyst | Lab packet; who tested | EV-41, EV-42 |
| FOR.LAB_REPORT_OBJECTION_35-3-154.1 | State-lab report | Service date; trial date | C-5 |
| EVID.EXPERT.DAUBERT_DATE | Expert in a trial commenced before or after 7/1/2022 | Commencement date | EV-07, EV-47 |
| EVID.EXPERT.DAUBERT_CHALLENGE | Any expert | Discovery listed in §10 | EV-47–50 |
| EVID.EXPERT.LAY_OPINION_DISGUISED | Officer "lay" opinion using specialized knowledge | Transcript; training basis | EV-51 |
| EVID.EXPERT.704B_MENTAL_STATE | Expert on intent/insanity element | Report | EV-51 |
| EVID.AUTH.TEXT_AUTHORSHIP / SOCIAL_MEDIA | Digital messages | Extraction; subscriber; account data | EV-53, EV-54 |
| EVID.AUTH.SILENT_WITNESS_923C | Surveillance video | System and timestamp evidence | EV-55 |
| EVID.AUTH.902_11_NOTICE | Certified records | Notice date; certificate | EV-52, EV-56 |
| EVID.COMPLETENESS.106_822 | Partial statement/recording | Full recording | EV-10 |

---

## 15. Preservation and appellate-review matrix

| Event | Required act [REQ] | If omitted | Standard on appeal |
|---|---|---|---|
| Evidence offered | Specific objection + ruling | 802 waiver for hearsay; plain error for others | Abuse of discretion / plain error |
| Pretrial definitive ruling | None more (do not need to renew) | — | Abuse of discretion |
| Tentative/reserved ruling | Renew at trial | Plain error only | — |
| Opponent violates an in-limine order | Contemporaneous objection | Not preserved | — |
| Evidence excluded | Offer of proof (Q&A if directed) | No review of exclusion | Abuse of discretion |
| Limited-purpose evidence | Request a § 24-1-105 instruction | No error in failing to give it [K] | — |
| Improper remark → mistrial motion | Move at once; after a curative instruction, renew + get a ruling | Waived (Bates/Battle) | Abuse of discretion |
| Jury charge | Object after the charge (§ 17-8-58) [K] | Plain error (§ 17-8-58(b)) | Plain error 4-prong |
| Constitutional ground (Confrontation, complete defense) | State it separately at trial | Not preserved / plain error (Peavy; Mardell) | De novo + harmlessness [K] |
| Daubert | Motion or objection naming 702/Daubert + ruling | Plain error; Harper/707 if trial pre-7/1/2022 (Profet) | Abuse of discretion; wrong standard → remand |
| § 35-3-154.1 report | Written objection ≥ 10 days before trial | Report admissible as prima facie evidence; confrontation forfeiture risk | — |
| State appeal of evidence order | (State) § 5-7-1(a)(5) certificate and timing | 902(11) notice order not appealable (Cook) | — |

---

## 16. Verification status and attorney escalation

- **PRIMARY_TEXT_READ:** EV-01–EV-38, EV-40–EV-45, EV-47–EV-58, EV-63 (statutes from the mirror plus 2026 compiler match).
- **SECONDARY:** SCOTUS confrontation cases (as quoted); Bates, Morrell, Hendrix, Gates, Kelly, Herrera-Bustamante (as quoted); SB 174 status; §§ 24-5-510/-511.
- **NOT_VERIFIED:** § 24-8-827 effective date. § 1-3-1(d)(3) backward counting for the 412 motion. Motions in limine under § 17-7-110. USCR 31.6 post-Postell. Ga. Const. ¶ XIV analysis. Hemphill. Harmless-error standard for preserved Confrontation errors in current SCOGA terms.
- **Escalate to counsel:** any plan to rely on a 2026 slip opinion (reconsideration may alter it); any 412/820/827 hearing; any Daubert motion on HGN/DRE, CAST/drive-test, toolmark, latent print, or CSAAS (no Georgia Daubert ruling located for these); any choice to forgo a § 35-3-154.1 objection (strategic waiver of the analyst's live testimony must be the client's informed decision); any decision to open the door (§ 24-4-404(a)(1) victim trait → accused trait).
