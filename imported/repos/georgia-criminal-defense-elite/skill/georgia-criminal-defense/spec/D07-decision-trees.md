# D7 — Decision Trees

Format: numbered branches → **OUTPUT** (artifact/action) with authority tag. `STOP` = missing critical input; ask counsel/record. Tags per ledger.

## T1. Post-judgment vehicle selector
```mermaid
flowchart TD
  A[Judgment entered] --> B{Plea or verdict?}
  B -- Guilty plea --> C{Within 30 days of judgment OR plea term still open?}
  C -- Yes --> D[Plea-withdrawal motion § 17-7-93 — later of 30 days / term end]
  B -- Guilty plea --> E[Discretionary application § 5-6-35 a 5.3 within 30 days — NOT a plain NOA]
  E --> E2[If granted: NOA within 10 days]
  B -- Verdict --> F{Need record/IAC development?}
  F -- Yes --> G[MNT within 30 days § 5-5-40 — no extension]
  F -- No --> H[NOA within 30 days § 5-6-38]
  G --> I[NOA within 30 days of MNT ruling]
  A --> J{Facial non-amendable defect?}
  J -- Yes --> K[Motion in arrest — during term § 17-9-61; shifts NOA trigger]
  A --> L{Original MNT/NOA period expired?}
  L -- Yes --> M[OOT leave § 5-6-39.1 within 100 days; then 30 days after grant — not for applications Burkett]
  A --> N{Punishment law does not allow?}
  N -- Yes --> O[Void-sentence motion — ordinary error is not void]
```
Notes: unresolved whether a timely § 17-7-93 motion extends the (a)(5.3) application period → calendar both [U]. Authorities: ledger P-1..P-8.

## T2. Habeas classification and timeliness
1. Is the client currently restrained by the challenged sentence (custody, probation, other restraint tied to sentence)? No → research mootness/collateral restraint (Hardison) → counsel.
2. Death sentence? Yes → separate death-penalty provisions → STOP for specialist research.
3. Misdemeanor **traffic** conviction (state/county/municipal traffic law)? Yes → **180 days from finality; jurisdictional** (§ 40-13-33) [A]; Commissioner respondent → Fulton.
4. Other misdemeanor → **1 year**; felony → **4 years** (§ 9-14-42(c)) [V].
5. Identify the trigger the claim rests on: (c)(1) finality / (c)(2) impediment removed / (c)(3) new retroactive right / (c)(4) due-diligence discovery. **No "latest of" rule** — if triggers conflict, flag for counsel.
6. Forum: detention county (exclusive); not in custody or held by other sovereign → conviction county.
7. Filing = clerk receipt; **no mailbox rule** (Roberts).
OUTPUT: habeas worksheet (classification, restraint, trigger, deadline tier, forum, respondent).

## T3. Probation revocation exposure (felony vs misdemeanor)
1. Supervision type? Misdemeanor (§ 42-8-100 et seq.) → go to 6. Felony → 2.
2. Sentence still running (with **valid** tolling order)? No → motion to dismiss (Irving) [A].
3. Allegation = new **felony** proven by preponderance (elements, not arrest)? Yes → cap = lesser of balance or statutory max of new felony (§ 42-8-34.1(d)) [V].
4. Allegation = violation of a condition **identified in writing in the sentence** as special (§ 42-8-34.1(a)(2))? Yes → up to balance (§ 42-8-34.1(e)) [V]. Oral pronouncement insufficient (Hodge) [A].
5. Otherwise general (incl. new misdemeanor) → court must consider alternatives; cap = lesser of balance or **2 years** (§ 42-8-34.1(c)) [V]; PDC alternative not capped (Syms) [A].
6. Misdemeanor: failure to report/pay → alternatives + willfulness → **≤ 120 days** (§ 42-8-102(f)(4)(A); Nolden) [V]; other general → ≤ 2 years [V]. Failure to pay as sole basis → no prehearing warrant; written willfulness findings (§ 42-8-102(f)(2)) [V].
7. Evidence overlay: hearsay objection + ruling (§ 24-8-802; Miller) [V/A]; confrontation good cause (Grigg) [A]; exclusionary rule inapplicable (Thackston) but § 16-11-67 applies [A].
8. Credit since violation date (§ 42-8-38(c)) [V text; effective date and applicability QUARANTINED (Q-HB535-EFFECTIVE-DATE, Q-HB535-APPLICABILITY)].
OUTPUT: exposure memo per allegation + hearing plan.

## T4. Other-acts evidence regime
1. Is the prosecution for an offense of sexual assault (§ 24-4-413) or child molestation (§ 24-4-414), and is the other act within the statutory definition? Yes → propensity permitted; **no** non-propensity purpose required; check ≥ 10-day disclosure with statements/summary; Rule 403 per Wilson (need, similarity, remoteness) [A] → 5.
2. Otherwise § 24-4-404(b): identify the State's non-propensity purpose; was **reasonable pretrial notice of general nature** given (no day count; exceptions for surrounding circumstances/motive/prior difficulties)? [A]
3. Olds test: relevance to non-character issue; 403; sufficient proof of the act [K].
4. Intrinsic-evidence claim? Test same-transaction / necessary-to-complete-story; still 403 [K].
5. Request limiting/tailored instruction; get definitive ruling; renew if not definitive; object to charge (§ 17-8-58).
OUTPUT: motion in limine + preservation-log entries.

## T5. DUI chemical testing and refusal
1. Implied-consent notice: correct version (21+/under-21/CMV), verbatim, timely? No → suppress results/refusal [V text].
2. Breath requested? Refusal → **inadmissible** (Elliott) [A]; result → actual-consent/voluntariness not required for breath SIA but notice compliance and instrument foundation required (Olevik; § 40-6-392) [V].
3. Blood/urine? Consent voluntary under totality (Williams) [V] or warrant (scope: De La Paz) [A]. Refusal → **file § 24-4-403 motion first**, then Fourth Amendment/due process (open question — Dias) [V].
4. Field tests: PBT and walk-and-turn / one-leg-stand **refusal** inadmissible (Ammons) [V]; HGN/DRE → § 24-7-702 hearing (Garrison) [V].
5. Independent-test request (reasonable officer *would* understand — Henry) [V] denied without justification → exclude State test [A].
6. ALS: 30 days; hearing vs IIDL (refusal-track IIDL survives acquittal) [V].
OUTPUT: DUI motion set + ALS election memo.

## T6. Immunity (§ 16-3-24.2)
1. Deadly force with a weapon unlawfully possessed? Yes → immunity unavailable; justification analysis only.
2. § 16-3-21(b) disqualifier evidence? Prepare rebuttal.
3. File pretrial (Mitchell: pretrial motion must be decided pretrial; later motions discretionary) [A].
4. Hearing: defendant's preponderance burden (Bunn) [A]; request express findings.
5. Denied → certificate of immediate review within 10 days (§ 5-6-34(b)) or preserve for appeal; justification at trial (State disproves BRD).
OUTPUT: immunity motion, witness plan, proposed order.

## T7. Indictment challenge timing
1. Defect = form/specificity (special)? → must file within 10 days of arraignment (§ 17-7-110) or waived [A].
2. Defect = charges no crime / missing element (general)? → file pretrial; after verdict only via motion in arrest (same term; facial defect) [A], MNT/appeal (preservation), or habeas (§ 9-14-42 periods). **Never "any time."**
3. Limitation defect? → plea in bar pretrial; tolling must be alleged (§ 17-3-2) [K].
OUTPUT: demurrer/plea in bar or post-judgment vehicle per T1.

## T8. Seizure and search screen
1. Encounter tier: consensual → detention (RAS) → arrest (PC)? Identify the moment each tier began (body cam timestamps).
2. Stop extended beyond mission without independent RAS? → Rodriguez [K].
3. Search: warrant (four corners, nexus, staleness, particularity, Franks) or exception (consent scope/voluntariness; SIA/Gant; automobile; inventory policy; exigency).
4. Digital: phone/cloud/location → warrant scope vs data extracted; Carpenter/Riley [K].
5. Georgia overlay: § 17-5-30 written motion with facts; good faith classified per SU-9 (Gary narrowed by Mobley) [A]; independent source per Tatum; inevitable discovery per Mobley; ¶ XVI compelled acts [V via Olevik].
6. Probationer? Search-waiver condition; Thackston at revocation.
OUTPUT: suppression motion with separate federal/state/statutory sections + hearing plan.
