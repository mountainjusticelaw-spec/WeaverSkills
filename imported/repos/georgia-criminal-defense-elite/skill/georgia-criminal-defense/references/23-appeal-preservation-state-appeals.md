<!-- Module APL — Claude research agent, research cutoff Oct 30, 2026. Status per proposition in text and ledger rows AP-*. No citator review. Statute text partly from unofficial mirrors — read the official Code before filing. Attorney approval required for every proposition. -->

# 21 — Win on Appeal and Defend a Favorable Outcome (APL-01, APL-02)

Load this module when you are (a) building a trial record that will survive appeal, (b) choosing post-verdict vehicles, or (c) the State has appealed, or may appeal, a ruling you won.

**Status tags**:
- **[V]** I read primary text this cycle (ledger AP-*).
- **[A]** Secondary source only.
- **[K]** Stable rule, not re-verified this cycle.
- **[U]** Unverified. Never use it court-facing.

**Labels**:
- **REQUIRED** means legally required to preserve or to invoke jurisdiction.
- **ADVOCACY** means a discretionary technique.

Related modules:
- Deadlines: `14-post-conviction.md`, `scripts/ga_deadlines.py`
- Routes: `scripts/appeal_routes.py`
- Tables: `templates/preservation-ledger.md` replaces `preservation-log.md`

> **Two corrections to the existing package**
> 1. **Charge objections**: § 17-8-58(a) requires objection "before the jury retires to deliberate," not "before the verdict" [V AP-02].
> 2. **Murder jurisdiction**: SCOGA has no *direct* constitutional appellate jurisdiction over non-death-penalty murder cases (Hart, 2025). It hears them by certiorari under the Thornton transfer order. Eight Justices announced that this practice ends for cases docketed from July 1, 2027 [V AP-23, AP-24].

---

## PART A — APL-01: WIN ON APPEAL

### A.0 Per-issue triage — required in every appellate or post-verdict answer
*(Added 2026-10-30, Phase 2D. Output checklist only: it consolidates rules already stated in A.1–A.3 and recorded in the ledger. No new legal proposition, and no tag upgraded. The cited ledger rows were reported read by an earlier session and were not re-inspected in Phase 2D — provenance is NOT_INSPECTED.)*

For **each** issue, state all of the following, in this order:

1. **Category.** One of:
   - evidentiary ruling;
   - jury charge or failure to charge;
   - judge's expression of opinion;
   - closing argument;
   - juror qualification or bias;
   - jury list;
   - mistrial / curative instruction;
   - sentencing — void sentence, merger, or discretionary modification;
   - other.
2. **Ordinary preservation.** Apply the five gates in A.1. Name the gate that failed:
   - a timely objection is missing;
   - the ground is not specific, or a different ground is argued on appeal — plain error only [V/A EV-04; V AP-06];
   - a reserved or tentative ruling was not renewed [V AP-01];
   - an exclusion lacks a proffer;
   - a mistrial motion was not renewed after the curative instruction [V AP-09];
   - a charge objection was not made before the jury retired [V AP-02].
3. **If not preserved, say expressly whether plain error is available.** Georgia plain-error review is **limited to**:
   - the sentencing phase of a death-penalty trial;
   - judicial expression of opinion (§ 17-8-57);
   - jury charges (§ 17-8-58(b));
   - evidentiary rulings in trials after January 1, 2013 (§ 24-1-103(d)).

   Courts will not extend it to other claims [V AP-03; V EV-05]. **State this limit in the answer**, then apply the four prongs [V AP-05]. Plain error is **not** available for closing argument [V AP-04], for juror bias or removal [V AP-12], or for jury-list challenges [V AP-13].
4. **If outside plain error:** no direct review. Route the issue through ineffective assistance, raised at the earliest practicable moment — with new counsel, in the amended MNT [V AP-08] — or through habeas.
5. **Keep sentencing errors separate** (module 11 § 6):
   - merger attacks the conviction and is not subject to general waiver [V/A AP-17];
   - a void sentence can be challenged by motion to vacate [K];
   - discretionary modification follows § 17-10-1(f) [V text / U currency — RV-17].
6. **Standard / harm — match the standard to preservation:**
   - preserved nonconstitutional error — the State shows it is "highly probable" the error did not contribute [V AP-10];
   - preserved constitutional error (e.g., an objected-to confrontation violation) — the State must prove harmlessness beyond a reasonable doubt [V AP-11];
   - **unpreserved** error reviewed for plain error, including an unpreserved constitutional/confrontation claim — the **defendant** bears the burden on all four prongs; prong 3 asks whether the error likely affected the outcome [V AP-05]. Do **not** apply the State's beyond-a-reasonable-doubt burden to an unpreserved claim.
7. **Do not accept a prior summary's "all preserved."** Check each gate against the record.

Suggested output row:

| Issue | Category | Preserved? (failed gate) | Plain error available? (category limit) | Standard / harm | Vehicle | Authority + tag |
|---|---|---|---|---|---|---|

### A.1 The five preservation gates (apply to every issue)

| Gate | REQUIRED content | Authority |
|---|---|---|
| 1. Timely objection or motion | Made when the error is apparent: before the jury is sworn (Batson, juror qualification, array), contemporaneously (evidence, argument), or before the jury retires (charge) | § 24-1-103(a)(1) [V AP-01]; § 17-8-58(a) [V AP-02]; Sparks [V AP-15]; Coleman [V AP-12, AP-13] |
| 2. Specific ground, every ground | State each ground: U.S. Const., Ga. Const., statute, rule. A ground not stated is reviewed for plain error at best; a limine motion preserves only its own ground | § 24-1-103(a)(1) [V]; Henderson n.3 / Madera [V AP-06] |
| 3. Ruling on the record | Get a ruling. If the court reserves, renew. A **definitive** ruling need not be renewed | § 24-1-103(a) last sentence [V AP-01] |
| 4. Proffer (exclusion) | Make an offer of proof unless the substance is apparent from context. The court must allow it, in Q&A form if directed | § 24-1-103(a)(2), (b) [V AP-01] |
| 5. Follow-through | Mistrial: move promptly; after a curative instruction, **renew and get a definitive ruling**. Ask for a curative instruction; without the request, plain error only | Robinson / Bates [V AP-09]; Henderson / Wynn [V AP-07] |

**Definitive vs. tentative**: § 24-1-103(a) does not define "definitive." ADVOCACY: ask, on the record, "Is the Court's ruling definitive for purposes of § 24-1-103(a)?" If the answer is anything but yes, renew when the evidence is offered. Case law on what counts as definitive was not located [gap G-3].

### A.2 Harm and review standards

| Error type | Who bears the burden, and the test | Authority |
|---|---|---|
| Preserved nonconstitutional | State must show "it is **highly probable** that the error did not contribute to the verdict" | Hilton, 322 Ga. 166 (2025) / Pounds, 320 Ga. 288, 294 [V AP-10] |
| Preserved constitutional | State must prove **beyond a reasonable doubt** that the error did not contribute to the verdict ("overwhelming evidence" is the usual route) | Head, 319 Ga. 267 (2024) / Jones, 314 Ga. 605, 616 [V AP-11] |
| Unpreserved, in a plain-error category | Defendant must show all 4 prongs. Prong 3 means the error likely affected the outcome | Henderson / Render [V AP-05] |
| Unpreserved, outside plain error | **No review.** Route through IAC (if new counsel, in the MNT) or habeas | Miller / Keller [V AP-03]; Gates [V AP-04] |
| IAC | Strickland: deficient performance plus a reasonable probability of a different result | Strickland [K]; Henderson Div. 3 (waiver) [V AP-08] |
| General grounds (§§ 5-5-20, -21) | Trial court only. Appellate courts check only that discretion was exercised under the correct standard, and presume it was | Norwood, 323 Ga. 182 (2025) [V AP-20] |
| Cumulative error | Requires ≥ 2 errors that together denied a fundamentally fair trial | Coleman / Lane [V AP-14] |
| Structural error | Automatic reversal [K]. List and Georgia treatment not re-verified | [K — gap G-6] |

### A.3 Plain-error scope in Georgia [V AP-03]

Plain-error review **exists only** for:
1. The sentencing phase of a death-penalty trial.
2. A judge's expression of opinion (§ 17-8-57).
3. Jury charges (§ 17-8-58(b)).
4. Evidentiary rulings in trials after Jan. 1, 2013 (§ 24-1-103(d)), including constitutional evidentiary claims such as confrontation and Doyle (Henderson; ledger C-6 Watkins). An **unpreserved confrontation claim is reviewed for plain error** — Mardell v. State, No. S26A0674 (Ga. Oct. 27, 2026), slip op. 12 (citing Denson, 307 Ga. 545, 547) [V PE-2]; do not call this route "unverified."

SCOGA "will not extend plain-error analysis to other claims of error" without legislation (Miller, quoting Keller).

**No plain error** has been confirmed for:
- Closing argument (Gates [V AP-04])
- Juror-removal or juror-bias claims (Coleman / McCabe [V AP-12])
- Jury-list challenges (Coleman [V AP-13])
- Juror-communication handling (Miller [V])
- **Non-capital sentencing.** Not listed, so none, but void sentences and merger are separate (A.4-9).

### A.4 Issue-class contracts

Each block uses the contract fields:
- **Trig**: trigger
- **Q**: legal questions
- **Law**: governing law, with status
- **Pred**: factual predicates
- **Time**: deadlines and timing
- **Burden**
- **Evid**: evidence needed
- **Method**: analytical method
- **Exc**: exceptions
- **State**: the State's strongest response
- **Def**: the defense response
- **Rem**: remedies
- **Pres**: preservation
- **App**: appellate route and standard
- **Ver**: verification status
- **Esc**: attorney escalation

#### A.4-1 Suppression (Fourth Amendment, statements, identification)
- **Trig**: evidence or a statement derived from a search, seizure, or interrogation.
- **Q**: was there a written motion stating every ground? Was the ruling made pretrial? Did the trial evidence go beyond the hearing record?
- **Law**: § 17-5-30 (written motion) [K]. Review standard: Franklin / Hughes [V AP-32].
- **Pred**: what the hearing record shows, what was found expressly, and what video exists.
- **Time**: § 17-7-110 deadline (10 days after arraignment unless extended) [ledger P-6, A].
- **Burden**: the State, for warrantless searches and for voluntariness [K; Franklin cites Hinton for voluntariness, V].
- **Evid**: transcript of the hearing; video/audio exhibits **tendered into the record**; a written order with express findings.
- **Method**: map each ground to a finding.
- **Exc**: a new ground at trial that the motion did not raise (Henderson n.3 [V]).
- **State**: harmless error; good faith (Georgia has no good-faith exception — module 07); inevitable discovery.
- **Def**: argue each ground separately; obtain findings on disputed facts.
- **Rem**: suppression; derivative suppression.
- **Pres**:
  - REQUIRED: a written motion naming every ground (federal and Georgia constitutions, statute) and a ruling.
  - Denial: § 24-1-103(a) says a definitive pretrial ruling need not be renewed. ADVOCACY: renew briefly at trial and object to each item of fruit.
  - A **new theory** at trial needs its own objection (Doyle vs. Miranda, Henderson).
- **App**: post-conviction direct appeal. The court defers to findings and construes the record for the judgment, and reviews law de novo; the third Hughes principle limits review to disputed facts expressly found [V AP-32].
- **Ver**: V (review standard); K (§ 17-5-30 mechanics).
- **Esc**: whether to testify at the hearing; whether to put an exhibit in the record.

#### A.4-2 Motions in limine and definitive rulings
- **Trig**: anticipated State evidence (404(b), 403, hearsay, experts) or a defense proffer at risk of exclusion.
- **Law**: § 24-1-103(a) last sentence [V].
- **Pres**:
  - REQUIRED: a ruling on the record, and an offer of proof for excluded defense evidence.
  - If the ruling is "reserved," "tentative," or "we'll see at trial," it is **not definitive**: renew contemporaneously.
  - A limine motion preserves only the ground it argued [V AP-06].
  - If the State's evidence at trial exceeds the scope of the ruling, object again.
  - ADVOCACY: ask for a limiting instruction in writing; ask for continuing-objection status in specific terms. Continuing-objection doctrine is unverified [gap G-4].
- **State**: the ruling was conditional; the defense opened the door.
- **App**: abuse of discretion for evidentiary rulings [K]; harm under A.2.

#### A.4-3 Evidentiary objections (trial)
- **Pres**: REQUIRED: a timely objection or motion to strike stating the specific ground (§ 24-1-103(a)(1)), and a ruling. For exclusion, a proffer (§ 24-1-103(a)(2)).
- **ADVOCACY**: state the constitutional ground separately ("and under the Sixth Amendment Confrontation Clause and Ga. Const. art. I, § I, ¶ XIV" [K for the paragraph number]). An objection under the Evidence Code alone risks plain-error-only review of the constitutional claim (Henderson [V]).
- **App**: abuse of discretion [K]. Harm: nonconstitutional "highly probable" (AP-10); constitutional BRD (AP-11).
- **Unobjected**: plain error under § 24-1-103(d) [V].

#### A.4-4 Confrontation
- **Trig**: testimonial hearsay; a surrogate analyst; a forensic report; prior testimony of an "unavailable" witness.
- **Law**: Crawford; Smith v. Arizona [ledger C-6 V]. The proponent of § 24-8-804 hearsay bears the burden to prove unavailability (Hamilton, as cited in Head [V]).
- **Pres**: REQUIRED: object on Confrontation Clause grounds specifically. A hearsay objection alone is not enough to preserve the constitutional claim beyond plain error (Henderson pattern [V]). Lab-report notice and demand under § 35-3-154.1 is a separate deadline (module 17).
- **Harm**: BRD, State's burden (Head [V]).
- **Unobjected**: plain error (Watkins [ledger C-6]; Watkins overruled in part on the hearsay-only theory by Gines, 324 Ga. 46 (2026) — PE-1; Mardell, S26A0674 (2026) applies plain error to an unpreserved confrontation claim — PE-2).

#### A.4-5 Jury selection: Batson, for-cause, array, juror misconduct
- **Batson**:
  - REQUIRED: raise it **before the jurors are sworn** (Sparks [V AP-15]).
  - ADVOCACY: build the record. Strike sheet, juror race and gender as reflected in the record, the State's reasons verbatim, comparative-juror analysis, and a request for findings at each Batson step [K].
- **For-cause**:
  - REQUIRED: move to strike for cause, get a ruling, and (ADVOCACY) exhaust peremptories.
  - On appeal, harm is **not presumed** when you peremptorily strike the juror. You must show that an unqualified juror actually served (Willis [A AP-16]).
  - ADVOCACY: object on the record to every juror you would have struck with the peremptory you were forced to spend.
- **Seated-juror bias**: if you did not strike or object at impanelment, the claim is waived, with no plain error (Coleman [V AP-12]).
- **Array / jury list**: challenge when the jury is "put upon" the defendant. An MNT is too late, and there is no plain error (Coleman [V AP-13]).
- **Mid-trial juror issues**: ask for an inquiry or hearing (Remmer-type) before agreeing to substitute a juror. Otherwise the claim is unpreserved and there is no plain error (Miller [V]).

#### A.4-6 Jury charges
- **Pres**:
  - REQUIRED: object to any portion of the charge, or to a failure to charge, **with specific grounds, before the jury retires to deliberate**, outside the jury's presence (§ 17-8-58(a) [V]). Otherwise, plain error only (§ 17-8-58(b) [V]).
  - ADVOCACY: written requests to charge, filed before the charge conference [K — USCR 10.3 timing not re-verified, gap G-5]. Get a ruling on each. After the charge, **renew** each refused request and each objection by number before deliberations. A pre-charge conference objection alone is risky; renew after the charge [K practice].
- **State**: the charge as a whole was correct; any error was harmless (Hilton: an omitted voluntary-manslaughter charge was harmless where evidence of passion was weak [V]).
- **App**: de novo / whether the charge as a whole is correct [K]. Harm: "highly probable" (nonconstitutional) [V AP-10].

#### A.4-7 Prosecutorial argument and misconduct
- **Pres**:
  - REQUIRED: a contemporaneous objection plus a **motion for mistrial at the earliest opportunity**.
  - If the court gives a curative instruction or rebuke, **renew the mistrial motion after the instruction and obtain a definitive ruling** (Robinson [V AP-09]).
  - Ask for a curative instruction (Henderson [V AP-07]).
- **Unobjected closing argument**: **no plain-error review** (Gates [V AP-04]). The remaining vehicle is IAC, raised in the MNT if counsel has changed (Henderson [V AP-08]).
- **Pretrial ADVOCACY**: a motion in limine on anticipated argument themes (e.g., comment on silence: Doyle is a constitutional evidentiary or argument issue; object at both evidence and argument stages).
- **App**: denial of mistrial is reviewed for abuse of discretion [K].

#### A.4-8 Directed verdict and sufficiency
- **Law**:
  - § 17-9-1 (directed verdict) [K].
  - Under § 5-6-36(a), the judgment on the verdict is itself "an adjudication … as to the sufficiency of the evidence … affording a basis for review on appeal without further ruling" [V AP-19]. So a directed-verdict motion is **not REQUIRED** to obtain Jackson v. Virginia review. It is ADVOCACY: it forces the State's theory onto the record, and a grant is an acquittal (AP-36).
- **Caution**: SCOGA no longer reviews sufficiency **sua sponte** in non-death cases (from the Dec. 2020 term; Miller n.2 [V AP-18]). Enumerate sufficiency expressly.
- **Standard**: Jackson v. Virginia, with evidence viewed in favor of the verdict [K; cited in Miller V].
- **Remedy**: reversal with retrial barred (§ 16-1-8(d)(2): not barred after reversal "unless … there was a finding that the evidence did not authorize the verdict" [V AP-34]).

#### A.4-9 Sentencing and merger
- **Merger**:
  - SCOGA corrects merger errors **sua sponte** (Miller [V]).
  - Merged convictions are void; merger is not subject to general waiver and may be raised first in habeas (Crickmar / Nazario [A AP-17]).
  - ADVOCACY: still object at sentencing, with a count-by-count merger table (module 04/11).
- **Void sentence** (exceeds the maximum, unauthorized): correctable at any time by motion (ledger, module 14 §6 [K]).
- **Non-void sentencing error** in a non-capital case: object at sentencing. Plain error is unavailable (outside the AP-03 categories). The remaining vehicles are MNT or appeal, or IAC.
- **App**: direct appeal (after trial); a plea-judgment sentence goes by discretionary application (§ 5-6-35(a)(5.3), ledger P-7).

#### A.4-10 Ineffective assistance (IAC)
- **REQUIRED timing**: raise it "at the earliest practicable moment." That is the MNT stage once trial counsel no longer represents the defendant.
  - **Every** IAC theory must be pleaded in the amended MNT and developed at the hearing.
  - A different theory first raised on appeal is waived.
  - A later change of counsel does not revive omitted claims (Henderson [V AP-08]).
  - The Johnson exception (trial counsel handled the whole MNT stage, and new counsel arrived only on appeal) gets a remand request, and is narrow.
- **Evid**:
  - Trial counsel's testimony at the MNT hearing (strategy is presumed unless rebutted [K]).
  - The proffered evidence or witness that should have been used.
  - An expert, if needed.
- **ADVOCACY**:
  - Calendar a "conflict check": trial counsel cannot argue their own ineffectiveness.
  - The defense must move for new or conflict counsel before the amended MNT deadline (the MNT may be amended until the ruling: ledger P-3 [A]).
- **App**: Strickland (mixed question; findings deferred to, law de novo [K]).

### A.5 Preservation and appellate-review matrix

| Class | Objection or motion (REQUIRED) | When | Proffer | Renewal | Posttrial vehicle | Unpreserved → | Review standard |
|---|---|---|---|---|---|---|---|
| Suppression | Written motion, all grounds | Per § 17-7-110 | Hearing record, exhibits tendered | Not if definitive; new theory needs a new objection | Direct appeal; MNT optional | Plain error (evidence) | Findings deferred; law de novo [V] |
| Limine | Motion + ruling | Pretrial | Offer of proof if excluded | Renew if not definitive | Direct appeal | Plain error (evidence) | Abuse of discretion [K] |
| Trial evidence | Specific-ground objection | Contemporaneous | Offer of proof | — | Direct appeal | Plain error (evidence) | Abuse of discretion [K]; harm AP-10/11 |
| Confrontation | 6th Amend. objection | Contemporaneous | — | — | Direct appeal | Plain error | BRD harm [V] |
| Batson | Batson motion | Before jury sworn | Strike data | — | Direct appeal | Waived [V] | Clear error on the step-3 finding [K] |
| For-cause / seated juror | Motion to strike; objection at impanelment | Voir dire | — | — | Direct appeal | Waived, no plain error [V] | Abuse of discretion [K]; Willis harm [A] |
| Jury array | Challenge to array/list | When jury "put upon" | Statistics, records | — | Direct appeal | Waived, no plain error [V] | — |
| Charge | Specific objection | Before jury retires | Written request | Renew after charge (ADVOCACY) | Direct appeal | Plain error § 17-8-58(b) [V] | Charge as a whole [K] |
| Argument | Objection + mistrial motion | Earliest opportunity | — | Renew after curative + definitive ruling [V] | Direct appeal; IAC | **No plain error** [V]; IAC | Abuse of discretion [K] |
| Directed verdict / sufficiency | Optional motion (ADVOCACY) | Close of State's case / all evidence | — | — | Appeal (no motion needed) [V] | Still reviewable (§ 5-6-36(a)) | Jackson [K] |
| Merger / void sentence | Objection (ADVOCACY) | Sentencing | Count table | — | Appeal; motion to vacate; habeas | Not waived [A] | De novo [K] |
| Non-void sentencing | Objection | Sentencing | — | — | Appeal / MNT | No plain error (non-capital) [V-inference from AP-03] | Abuse of discretion [K] |
| IAC | Raise in MNT (new counsel) | Earliest practicable moment | Hearing evidence | — | MNT → appeal | Waived [V] | Strickland [K] |
| General grounds | MNT §§ 5-5-20/21 | MNT | — | — | MNT only | Not reviewable on appeal [V] | Discretion presumed [V] |

### A.6 Motion for new trial: what MUST vs. MAY go in

| Item | MUST be in the MNT? | Why |
|---|---|---|
| IAC (once trial counsel is off the case) | **MUST**, every theory | Henderson [V AP-08] |
| Extra-record matters: newly discovered evidence, juror misconduct discovered after verdict, Brady discovered post-trial | **MUST** go by MNT or other procedure so it becomes part of the record | § 5-6-36(a) [V AP-19] |
| General grounds (13th juror) | **MUST** if you want that relief. No appellate review otherwise | Norwood [V AP-20] |
| Preserved trial errors | MAY. A direct appeal reaches them without an MNT | § 5-6-36(a) [V] |
| Sufficiency | MAY. Reviewable without a ruling | § 5-6-36(a) [V] |
| Jury-array challenge first raised post-verdict | Too late, waived | Coleman [V AP-13] |

**Timing**:
- MNT within 30 days of entry of judgment; no extension of that period.
- The MNT may be amended until the ruling. After a substantial amendment the State gets 10 days (ledger P-3 [A]; HB 176 amended § 5-5-40 — text in ledger H176-1).
- A timely MNT moves the NOA deadline to 30 days after the disposition order (§ 5-6-38(a) [V AP-21]).

**Transcript**: the appellant must secure the transcript (§ 5-6-41) [K, gap G-8]. ADVOCACY: order it immediately; file the MNT within 30 days anyway (an MNT on the general grounds alone preserves the vehicle); amend after the transcript arrives.

### A.7 Post-verdict decision tree

```
JUDGMENT ENTERED (date = T; verify entry/filing date, not oral pronouncement)
│
├─ Was the judgment on a GUILTY PLEA?
│     YES → module 14 §4: discretionary application ≤30 days (P-7); plea withdrawal ≤ later of 30 days/term (P-1);
│            NO out-of-time application (V-7). STOP this tree.
│
├─ Is the judgment FINAL? (all counts disposed, or dead-docketed counts per § 5-6-34(a)(1) as amended — V-9 [A])
│     NO → interlocutory route only (certificate 10 days, § 5-6-34(b)); escalate.
│
├─ Who represents the defendant after verdict?
│     TRIAL COUNSEL → conflict check; if any IAC concern exists, move for new/conflict counsel NOW
│                     (IAC must be raised at the earliest practicable moment — AP-08).
│     NEW COUNSEL   → MNT is MANDATORY in practice: every IAC theory must go in the amended MNT.
│
├─ Any of: IAC · newly discovered evidence · juror misconduct · post-trial Brady · general grounds?
│     YES → FILE MNT ≤ T+30 (no extension). Order transcript. Amend after transcript; hearing; ruling (R).
│           NOA ≤ R+30 (§ 5-6-38(a)). Motion in arrest (term-limited, P-5) also shifts the clock.
│     NO  → Choose: (a) MNT first (develops record; gives trial court a chance; shifts clock), or
│                   (b) direct NOA ≤ T+30 (faster; all preserved record errors + sufficiency reviewable).
│           Default ADVOCACY: file MNT (cheap insurance; amendable) unless speed outweighs.
│
├─ Deadline already missed?
│     MNT/NOA → § 5-6-39.1 leave ≤ 100 days after original period expired; if granted, file ≤30 days (P-2, V-6).
│     Discretionary application → NO out-of-time route (V-7); habeas.
│     Two gates: leave granted ≠ appellate jurisdiction (Charles).
│
├─ WHICH COURT? (NOA names the court — § 5-6-37 [K])
│     Death sentence imposed / death notice timely given → SCOGA (¶ III(8)) [V].
│     Constitutionality of a statute drawn in question and ruled on below → SCOGA exclusive (¶ II(1)) [V text; K for "ruled on below"].
│     Non-death murder: docketed BEFORE July 1, 2027 → SCOGA (certiorari via Thornton transfer order; Hart) [V AP-23].
│                       docketed ON/AFTER July 1, 2027 → expected COA, pending SCOGA implementing order (Coleman conc.;
│                       n.8 says "after") [V AP-24] → STOP: check for the order; designate per order; if none, escalate.
│     Everything else (non-murder felonies, misdemeanors) → Court of Appeals [K; § 15-3-3.1 (a)(6) as reproduced, A].
│
└─ After appellate decision: reconsideration (Rule deadlines [K]); certiorari to SCOGA from COA (¶ V);
      habeas clock (§ 9-14-42(c), H-1) runs from finality.
```

### A.8 Issue and evidence matrix (APL-01)

| Issue | Evidence the record must contain | Source to pull | Linked authority |
|---|---|---|---|
| Limine ruling scope | Written order or transcript showing "definitive" | Hearing transcript, order | AP-01 |
| Excluded defense evidence | Offer of proof (Q&A or summary), exhibit marked for ID | Trial transcript; exhibit list | AP-01 |
| Batson | Venire list with race/sex reflected on the record, strike sheet, State's reasons, comparative answers | Voir dire transcript; jury questionnaires | AP-15 |
| For-cause harm | The challenged juror's answers, the ruling, peremptory use, identity of seated jurors | Voir dire transcript; strike sheet | AP-16 |
| Charge error | Written requests (filed, stamped), charge-conference rulings, post-charge objections | Clerk record; transcript | AP-02 |
| Argument | Objection, mistrial motion, curative instruction, renewed motion, ruling | Closing transcript | AP-09, AP-04 |
| IAC | Trial counsel testimony; the missing evidence; expert | MNT hearing | AP-08 |
| General grounds | Trial court's order reciting the §§ 5-5-20/21 standard and exercise of discretion | MNT order | AP-20 |
| Merger | Indictment counts, verdict form, sentence sheet, facts showing a single act | Final disposition | AP-17 |

---

## PART B — APL-02: DEFEND A FAVORABLE OUTCOME

### B.1 State appeal map, § 5-7-1(a) [V AP-25, AP-26]

| ¶ | Order the State may appeal | Jeopardy / timing limit in text | NOA deadline | Certificate of immediate review? | Status |
|---|---|---|---|---|---|
| (1) | Setting aside or dismissing an indictment, accusation, delinquency petition (rule 14), **or any count**. Includes immunity grants (Yapo, ledger I-4) and statutory speedy-trial discharge (module 20 J-17) | none stated | 30 days (§ 5-6-38 via § 5-7-4; Wheeler) | **No** (§ 5-7-2(b)) | V |
| (2) | Arresting judgment of conviction "upon legal grounds" | post-verdict by nature | 30 days | Only if non-final [A] | V |
| (3) | Sustaining a plea or motion in bar | "when the defendant has not been put in jeopardy" | 30 days | Only if non-final [A] | V |
| (4) | Suppressing or excluding **illegally seized** evidence, or excluding **alcohol/drug test** results | Motion **made and ruled on before** jury impaneled or jeopardy, whichever is first | **30 days** (not 2) | **No** | V (Franklin is an (a)(4) appeal) |
| (5) | Excluding **any other** State evidence | Motion filed **≥ 30 days before trial** and ruled on before impaneling or jeopardy | **2 days** + prosecutor's **certification filed before or with the NOA**. Both jurisdictional | **No** | V (Wheeler) |
| (6) | Order where the court lacks jurisdiction or that is "otherwise void" (e.g., a void, illegally lenient sentence) | — | 30 days | Only if non-final [A] | V text |
| (7) | Superior-court transfer to juvenile court (§ 15-11-560; § 17-7-50.1(b)). The State's appeal right is § 5-7-1 text; the underlying juvenile transfer law is subject to module 13's operational disablement (SKILL.md rule 14) — verify §§ 15-11-560 / 17-7-50.1 from primary text before advising | — | 30 days | **No** | V |
| (8) | **Granting an MNT** or extraordinary MNT | — | 30 days | Deemed final (§ 5-7-2(c)) [A] | V text |
| (9) | Denying the State's motion to recuse or disqualify a judge | Ruled on before jeopardy | 30 days | Likely needed (non-final) [A] | V text |
| (10) | Orders under § 17-10-6.2(c) (sentencing departure) | — | 30 days | [A] | V text |
| (11) | Order reducing a gang-act mandatory minimum under § 16-15-4(k) | Offenses on or after 7/1/2023 | 30 days | [A] | V (bill) / A (enactment) |

**Universe rule**: an appeal outside § 5-7-1(a) leaves the appellate court **without jurisdiction** (Wheeler, quoting Outen and Evans [V AP-27]). REQUIRED defense move: a motion to dismiss the State's appeal, filed in the appellate court [K mechanics].

### B.2 When a State appeal is PROHIBITED

1. **Jury verdict of not guilty.** There is no § 5-7-1(a) paragraph for it (AP-27). Double jeopardy also bars retrial: Ga. Const. art. I, § I, ¶ XVIII [V AP-22]; § 16-1-8(a)(1) [V AP-34]; Fifth Amendment.
2. **Directed verdict or judgment of acquittal** (§ 17-9-1). It is an acquittal even if based on a legal error about the elements (Evans v. Michigan [V AP-36]). It is not in § 5-7-1(a), and (a)(3) is limited to rulings "when the defendant has not been put in jeopardy."
3. **Midtrial acquittal on one count.** After the defense puts on evidence, it is final unless reconsideration was "plainly established" by pre-existing rule (Smith v. Massachusetts [V AP-35]). Georgia rule on reconsideration of § 17-9-1 rulings: none found [gap G-10]. Treat it as final.
4. **Suppression or exclusion ruled after the jury is impaneled** or jeopardy attaches: outside (a)(4) and (a)(5) by their text [V].
5. **(a)(5) exclusion on a motion filed fewer than 30 days before trial.** Outside (a)(5) [V text]. Check (a)(4) only if the evidence was "illegally seized" or is an alcohol/drug test.
6. **Sentence the State dislikes but that is lawful.** Not appealable unless void ((a)(6)) or within (a)(10)/(a)(11) [V text].
7. **Reversal on evidentiary insufficiency.** Retrial barred (§ 16-1-8(d)(2) [V]).

### B.3 Jurisdictionally uncertain situations: flag, research, escalate

| Situation | Why uncertain | Defense move |
|---|---|---|
| Immunity grant appealed under (a)(3) instead of (a)(1) | Yapo uses (a)(1) [V I-4]; module 09:28 suggests (a)(3) [U]. The paragraph matters for the certificate (§ 5-7-2(b) exempts (a)(1)) | Argue the paragraph the State invoked; if (a)(3) and non-final without a certificate, move to dismiss |
| "Exclusion" order that is really a suppression order (or the reverse) | (a)(4) vs. (a)(5): the 2-day and certification rules apply only to (a)(5) | Characterize the order precisely in the trial-court order and in the response |
| Order excluding evidence on a **defense** limine motion filed < 30 days before trial | (a)(5) unavailable; (a)(4) only if illegally seized | Move to dismiss the appeal |
| Order granting a new trial on some counts only | (a)(8) text covers "granting a motion for new trial"; finality of partial grants unclear | Research; escalate |
| Suppression ruling made at a hearing after the jury was selected but before it was sworn | "Impaneling" vs. jeopardy (jury sworn) | Research when impaneling occurs [gap G-11] |
| Sentence modification orders | (a)(6) "void," (a)(10), and (a)(11) are narrow | Make the State identify its paragraph |
| Murder-case State appeals docketed on or after 7/1/2027 | Court routing change (AP-24) | Check for the SCOGA order; respond in the court where docketed |
| Defendant cross-appeal survival if the State's appeal is dismissed | Not researched [U AP-39] | File a protective independent appeal if the ruling is independently appealable |

### B.4 Build a findings-rich record before the State appeals (Hughes / Franklin) [V AP-32, AP-33]

**Why**: on appeal, the court accepts express findings unless clearly erroneous, construes the record in favor of the judgment, and **generally limits itself to disputed facts expressly found**. Undisputed facts, including those shown definitively by video, the appellate court may notice itself. Law is reviewed de novo, and Franklin was reversed because the wrong legal test was applied.

**REQUIRED vs. ADVOCACY**:
1. ADVOCACY: **request written findings of fact and conclusions of law** on every disputed fact (template: `templates/favorable-order-findings-request.md`). No statute requiring findings on a suppression ruling was located [gap G-12]. Ask anyway.
2. ADVOCACY: ask for **credibility findings by name**: "The Court does not credit Officer X's testimony that …"
3. ADVOCACY: ask the court to rule on **each independent ground** (e.g., no reasonable suspicion for the stop, AND unlawful prolongation, AND consent tainted). An alternative holding survives reversal of one ground.
4. ADVOCACY: ask the court to **apply the correct legal test expressly** and cite it. Franklin: voluntariness requires coercive police conduct (Connelly) [V AP-33]. A finding framed around a non-legal factor invites reversal.
5. REQUIRED for review: put the **video and audio in the record** (tendered and admitted at the hearing). The appellate court may decide undisputed video facts itself. Make sure the findings address what the video does and does not show, and note limits such as angle, audio gaps, and timestamps.
6. ADVOCACY: propose an order. Include exhibit numbers and transcript cites for each finding.
7. ADVOCACY: identify any **State concession** on the record (Hughes n.4 concept: facts conceded become undisputed [V as quoted]).

### B.5 State-appeal response decision tree

```
STATE FILES NOA (date = N) FROM ORDER (date = O)
│
├─ 1. Identify § 5-7-1(a) paragraph the State relies on. None fits? → MOTION TO DISMISS (Wheeler/Outen) [V].
│
├─ 2. Timeliness
│     (a)(5): N ≤ O+2 days AND certification filed ≤ N? Either fails → MOTION TO DISMISS (jurisdictional) [V].
│     all other ¶¶: N ≤ O+30 (§ 5-6-38 via § 5-7-4)? Late → MOTION TO DISMISS [V].
│     (also check § 5-6-38 roll-forward for weekends/holidays — calculator)
│
├─ 3. Jeopardy limits — (a)(3), (a)(4), (a)(5), (a)(9): ruled on before impaneling/jeopardy? No → MOTION TO DISMISS [V text].
│
├─ 4. Certificate — non-final order outside § 5-7-2(b) exemptions and no certificate within 10 days?
│     → MOTION TO DISMISS [A — verify § 5-7-2(a) text].
│
├─ 5. Client liberty — move for reasonable bail pending appeal (§ 5-7-5) [V]; bail amount reviewable by direct
│     application to appellate court [V]. Death-punishable cases excluded.
│
├─ 6. Cross-appeal (§ 5-7-1(b)) — ≤ 15 days from service of State's NOA (civil rule, § 5-6-38(a)) [V text].
│     Use for adverse rulings you want reviewed (e.g., denied alternative suppression grounds). Survival
│     if State's appeal dismissed = [U] → if ruling independently appealable, consider separate protective filing.
│
├─ 7. Record — designate/supplement: hearing transcript, video exhibits, order with findings. Missing findings? 
│     Consider asking trial court to supplement findings before record transmitted [U — authority to do so not verified].
│
├─ 8. Merits brief — (i) standard of review (findings + credibility deference; Hughes third principle);
│     (ii) correct legal test applied; (iii) alternative grounds; (iv) State's waiver of arguments not raised below [K].
│
└─ 9. Speedy-trial / custody consequences of the State's appeal — research (§ 17-7-170 interplay) [gap G-13].
```

### B.6 Contract: State appeal of a suppression grant (most common APL-02 posture)
- **Trig**: the trial court grants a defense motion to suppress before trial.
- **Q**: Is this (a)(4) or (a)(5)? Was it timely? Were jeopardy limits met? Do the findings support the order under the correct test? Are there alternative grounds?
- **Law**:
  - § 5-7-1(a)(4), (a)(5) [V]; § 5-7-2(b) [V via Wheeler n.5]; § 5-7-4 timing [V as quoted].
  - Franklin / Hughes [V].
  - § 5-7-5 bail [V].
- **Pred**: order date; NOA date; certification date (for (a)(5)); motion filing date relative to trial; whether jeopardy had attached; findings.
- **Time**:
  - (a)(4): NOA ≤ 30 days.
  - (a)(5): NOA ≤ 2 days, with certification before or with the NOA.
  - Defense cross-appeal ≤ 15 days after service.
- **Burden**:
  - At the trial court, the State bears the burden for warrantless searches and for voluntariness [K / Franklin V].
  - On appeal, the State must show clear error in the findings or legal error.
- **Evid**: hearing transcript; admitted video; the written order.
- **Method**: separate (1) disputed facts found, (2) undisputed facts (video), (3) legal conclusions; defend each layer under its standard.
- **Exc**: undisputed video can override findings that contradict it (Hughes n.5 concept [V as quoted]).
- **State**: the trial court applied the wrong test (Franklin); the video contradicts the findings; the issue is a legal question reviewed de novo.
- **Def**: the findings rest on credibility; there is an alternative ground; the State's appellate argument was not raised below [K]; jurisdictional defects.
- **Rem**: affirmance; dismissal of the appeal; bail.
- **Pres**: findings request; exhibits in the record; ruling on each ground.
- **App**:
  - Court: SCOGA for murder cases docketed before 7/1/2027 (Franklin was a SCOGA murder (a)(4) appeal); otherwise COA [K].
  - Standard: Franklin / Hughes.
- **Ver**: V (statute text, Wheeler, Franklin); A (§ 5-7-2(a) and (c) wording); U ("right for any reason," cross-appeal survival).
- **Esc**: whether to cross-appeal; whether to seek bail; whether to waive speedy-trial arguments.

### B.7 Issue and evidence matrix (APL-02)

| Issue | Evidence | Authority |
|---|---|---|
| Untimely State NOA | Clerk-stamped order and NOA dates; certification filing time | AP-28, AP-29 |
| Outside § 5-7-1(a) | The order's actual operative effect (dismissal? exclusion? acquittal?) | AP-25, AP-27 |
| Post-jeopardy ruling | Time the jury was impaneled or sworn; time of the ruling | AP-25 (a)(4)/(5) text |
| Acquittal / DJ | Directed-verdict order; transcript; whether the defense had presented evidence | AP-34–AP-36 |
| Findings support | Order; transcript cites; video timestamps | AP-32 |
| Correct legal test | Order's statement of the test | AP-33 |
| Bail | Custody status; offense class (death-punishable?) | AP-31 |

---

## C. Verification status (summary)

- **PRIMARY_TEXT_READ**:
  - Statutes: §§ 24-1-103, 17-8-58, 5-6-36(a), 5-6-38(a), 5-7-1 (2021 text + 2023 bill), 5-7-5, 16-1-8(a),(d).
  - Ga. Const. art. I, § I, ¶ XVIII; art. VI, § VI, ¶¶ II, III, V.
  - SCOGA: Miller (2020); Gates (2016); Henderson (2025); Robinson (2026); Hilton (2025); Head (2024); Coleman (2026, majority + concurrences); Norwood (2025); Wheeler (2020); Franklin (2024); Sparks (1987).
  - SCOTUS: Smith v. Massachusetts (2005); Evans v. Michigan (2013).
- **SECONDARY**: Willis (mirror); Crickmar/Nazario (news summary); § 5-7-2 (a)/(c) wording; § 15-3-3.1; enactment of (a)(11).
- **NOT_VERIFIED**: "State v. Tate, 295 Ga. 287"; right-for-any-reason; cross-appeal survival; continuing objections; USCR 10.3 timing; § 5-6-41 transcript duties; Georgia reconsideration of directed verdicts.

## D. Sources actually retrieved
- https://www.gasupreme.us/wp-content/uploads/2020/08/s20a0943.pdf (Miller)
- https://law.justia.com/cases/georgia/supreme-court/2016/s15a1407.html (Gates)
- https://www.gasupreme.us/wp-content/uploads/2025/08/s25a0849.pdf (Henderson)
- https://www.gasupreme.us/wp-content/uploads/2026/03/s26a0282.pdf (Robinson)
- https://www.gasupreme.us/wp-content/uploads/2025/07/s25a0755.pdf (Hilton)
- https://www.gasupreme.us/wp-content/uploads/2024/06/s24a0263.pdf (Head)
- https://www.gasupreme.us/wp-content/uploads/2026/08/s26a0859.pdf (Coleman)
- https://www.gasupreme.us/wp-content/uploads/2025/12/s25a1383.pdf (Norwood)
- https://www.gasupreme.us/wp-content/uploads/2020/10/s20a0758.pdf (Wheeler)
- https://cases.justia.com/georgia/supreme-court/2024-s23a0842.pdf (Franklin)
- https://law.justia.com/cases/georgia/supreme-court/1987/44010-1.html (Sparks)
- https://syfert.com/c/Ga./304/686/ (Willis — mirror)
- Statutes:
  - https://law.counselstack.com/statute/ga/24-1-103 ; …/17-8-58 ; …/5-6-36 ; …/5-6-38 ; …/5-7-1
  - https://law.justia.com/codes/georgia/2021/title-5/chapter-7/section-5-7-1/ ; …/section-5-7-5/ ; https://law.justia.com/codes/georgia/2021/title-16/chapter-1/section-16-1-8/
- SB 44 (2023) substitute: https://www.legis.ga.gov/api/legislation/document/20232024/217820
- Ga. Const. copy: https://Gcdd.org/images/public_policy/2016/gaconstitution.pdf
- https://law.resource.org/pub/us/case/reporter/US/543/543.US.462.03-8661.html (Smith); https://www.law.cornell.edu/supremecourt/text/11-1327 (Evans)
