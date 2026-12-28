> **Issue guide for counsel.** Use the [Elite review rules](../quality-review.md). Treat every authority and period as a research lead. Historical labels, commands and examples confer no approval. Keep internal notes out of filings.

<!-- Module TRL — Claude research agent, research cutoff Oct 30, 2026. Status per proposition in text and ledger rows TR-*. No citator review. Statute text partly from unofficial mirrors — read the official Code before filing. Attorney approval required for every proposition. -->

# NN — Trial Victory Strategy (TRL-01) and Trial Advocacy (TRI-02)

Statewide Georgia superior/state court jury trials. Research cutoff Oct 30, 2026. Authority IDs `TR-n` are in `00-authority-ledger.md`. Tags: `[V]` primary text read this cycle · `[A]` secondary/annotation · `[K]` stable, not re-read · `[U]` unverified — never court-facing.

**Two labels used throughout — never blur them**
- **[REQ]** = legally required procedure. Skipping it forfeits a right, waives review, or is error.
- **[DISC]** = discretionary advocacy technique. A judgment call; reasons stated; no outcome promised.

**Ground rules for this module**
1. The proof audit tests the **State's** proof. It never assumes the client's account is true. Defense theories are hypotheses to be tested against the record, not facts.
2. Every "acquittal theory" below is a **legal sufficiency** theory or a **reasonable-doubt** theme — say which. Sufficiency → directed verdict / appeal. Reasonable doubt → jury.
3. No win rates. No predictions about a named judge.
4. Courtroom mode: one-line objection or motion first (§ D), analysis second.

---

## PART A — TRL-01 TRIAL VICTORY STRATEGY (evidence-driven defense system)

### A.0 Workflow (run in order; each step has a gate)
| # | Step | Output | Gate (do not proceed until) |
|---|---|---|---|
| 1 | Lock the charging language per count (verbatim) and the statute **in force on the offense date** | `assets/templates/trl-element-proof-audit.md` header | Statute version confirmed (`16-offense-library.md`, confirm dated primary text) |
| 2 | Break each count into elements, incl. definitional elements, mens rea, **venue**, date/limitation, identity | Element rows | Every element traces to statute text, not a pattern charge alone |
| 3 | For each element: State's evidence → source/layer → admissibility risk → sufficiency gap → defense evidence → alternative explanations tested | Proof-audit rows | Each State item has a source cite (page:line, exhibit, timestamp) or is marked UNKNOWN |
| 4 | Flag special sufficiency rules triggered (circumstantial-only; accomplice-only; confession-only; venue; identity) | A.2 flags | Trigger facts recorded with layer |
| 5 | Score and rank weaknesses (A.3) | Ranked list | Steelman written for each top item |
| 6 | Select theory of defense (A.4) | Theory memo for counsel | Client-decision items routed to counsel (testify? concede any element?) |
| 7 | Build the courtroom execution plan (A.5) and preservation log | Phase plan + `assets/templates/preservation-log.md` | Every planned objection/motion has a ground and a timing |

### A.1 Element-by-element proof audit — method
For **each element** answer, in this order:
1. **What exactly must be proved?** Statute text in force on offense date + any definitional section + indictment's own averments (if the State pleaded a specific manner/means, note variance risk → `04-charging-instrument.md`).
2. **What is the State's evidence?** List each item: witness/exhibit, what it proves, fact layer (ESTABLISHED / ALLEGED / INFERRED / DISPUTED / UNKNOWN), source cite.
3. **Admissibility risk per item.** Can it come in? Hearsay, confrontation, foundation/authentication, § 24-7-702, 404(b)/413/414, statements (voluntariness, Miranda), suppression. Cross-ref `08-evidence-trial.md`, `07-suppression.md`, `19-…`. **Rule:** run the sufficiency analysis twice — (a) with all State evidence; (b) with the items you expect to exclude removed. A gap that opens only in (b) depends on winning the evidentiary motion — make that motion first.
4. **Sufficiency gap.** After (3), does any rational juror get to BRD on this element (TR-1)? If the State's proof of this element is **wholly circumstantial**, separately ask the § 24-14-6 question (TR-2, TR-3). If it rests on an accomplice → TR-6/TR-7. On a confession → TR-11/TR-12.
5. **Defense evidence** that bears on this element (own witnesses, cross-admissions, documents, expert). Mark what is admissible, by whom, and at what cost (opens doors? subjects client to cross?).
6. **Alternative explanations — tested against the record.** For each alternative: (a) state it neutrally; (b) list record facts that support it; (c) list record facts that contradict it; (d) classify: *reasonable on this record* / *speculative* / *refuted*. Only (a)–(c)-supported alternatives may be argued as "reasonable hypotheses" (TR-3 — speculative ones are not reasonable).
7. **Disposition:** element is *(i) legally insufficient now*, *(ii) insufficient if motion X granted*, *(iii) sufficient but contestable → reasonable-doubt theme*, *(iv) effectively uncontested → consider not contesting (DISC; client consent where it touches the plea or concession)*.

### A.2 Legally sufficient dismissal / acquittal theories

#### A.2.1 Constitutional sufficiency (Jackson)
| Field | Content |
|---|---|
| Trigger | Any element where the State's admissible evidence, viewed most favorably to the State, still leaves a rational juror short of BRD |
| Governing law | Jackson v. Virginia, 443 U.S. 307, 319 (1979) [V TR-1]; same standard governs denial of directed verdict [V TR-15] |
| Analytical method | Take every State inference as true; credibility and conflicts go to the State. The argument must show a **missing** link, not a weak one |
| State's strongest response | "Conflicts and credibility are for the jury"; any reasonable inference supports the verdict |
| Defense response | Identify the element with **no** evidence (not disputed evidence); cite page:line of the absence; distinguish inference from speculation |
| Remedy | Directed verdict of acquittal on count/offense (§ 17-9-1) [V TR-14]; post-verdict MNT/appeal |
| Preservation | [REQ-practice] Move for DV at close of State's case **and** close of all evidence, element-specifically. Whether a DV motion is strictly required to raise sufficiency on appeal: [U TR-43] — never rely on that |
| Appellate review | Same standard as sufficiency — Jackson, evidence viewed in the light most favorable to the verdict (TR-15); "de novo" label not verified [K]. **SCOGA no longer reviews sufficiency sua sponte in non-death murder appeals** (Dec. 2020 term onward) — enumerate it [V TR-5] |
| Verification | V |

#### A.2.2 Georgia circumstantial-evidence rule (§ 24-14-6) — a separate, statutory sufficiency ground
| Field | Content |
|---|---|
| Trigger | Conviction on a count would rest **only** on circumstantial evidence (no direct evidence — e.g., no eyewitness to the act, no admission/confession that is direct evidence of the element) |
| Legal questions | (1) Is the State's proof of guilt wholly circumstantial? (2) Is there a **reasonable** hypothesis consistent with innocence that the proved facts do not exclude? |
| Governing law | § 24-14-6 [V TR-2]; only reasonable hypotheses, not every conceivable one; reasonableness and exclusion are jury questions, disturbed only if insupportable as a matter of law [V TR-3] |
| **Critical practice point** | **Raise § 24-14-6 by name, separately from Jackson, in the DV motion, MNT, and appellate brief.** In Fuller v. State (Ga. June 24, 2025) the majority declined to consider it because only Jackson was raised (n.5); the Chief Justice (concurring) said the statute is not applied sua sponte and the claim "may well have succeeded"; three dissenters agreed it likely would have [V TR-4 — footnote + concurrence, not a majority waiver holding] |
| Evidence needed | Record-based alternative hypothesis (A.1 step 6): facts supporting it, facts the State offered that fail to exclude it |
| State's strongest response | Hypothesis is speculative; jury rejected it; some direct evidence exists (admission, eyewitness), so § 24-14-6 is not triggered at all |
| Defense response | Show the hypothesis arises from the State's own evidence; show no direct evidence on the contested element; frame it per element, not globally |
| Remedy | DV (§ 17-9-1); reversal on appeal |
| Appellate review | Jury's resolution stands unless insupportable as a matter of law (TR-3) |
| Verification | V; "admission = direct evidence removes § 24-14-6" line of cases **not read this cycle** [U] |

#### A.2.3 Accomplice corroboration (§ 24-14-8)
| Field | Content |
|---|---|
| Trigger | Felony; a witness implicating the defendant is or may be an accomplice; little or no independent evidence of identity/participation |
| Governing law | § 24-14-8 text [V TR-6]. Corroboration must connect defendant to the crime or justify an inference of guilt, and corroborate **identity and participation**; may be slight and circumstantial; need not independently suffice [V TR-7] |
| Adverse law | Accomplice status is a **jury question** where evidence could support either finding; if the jury could find non-accomplice, corroboration not required to sustain the verdict; a pleading co-defendant is not an accomplice as a matter of law [V TR-8]. Defendant's own statements can corroborate [V TR-7 (Bowdery slip 12–14)] |
| Analytical method | (1) Build the record that the witness is an accomplice (participation, plea, charges, benefits). (2) Strip out the accomplice's testimony and everything that merely repeats it. (3) What independent evidence of identity + participation remains? Note: another accomplice's testimony and the defendant's statements are separate questions — research before relying |
| Remedy | DV if nothing independent remains; **charge request** on accomplice corroboration in every accomplice case [REQ to preserve] |
| Preservation | Written request (USCR 10.3) + post-charge objection if omitted (§ 17-8-58) [REQ]. Omission was plain error where nearly all incriminating evidence came from the accomplice [V TR-9]; not where corroboration was "substantial and consistent" [V TR-10] |
| Verification | V |

#### A.2.4 Confession corroboration (§ 24-8-823)
| Field | Content |
|---|---|
| Trigger | The only evidence of guilt, or of the corpus of the offense, is the defendant's own confession |
| Governing law | § 24-8-823 [V TR-11]; corroboration "in any particular" suffices; jury need not find guilt from evidence wholly independent of the confession [V TR-12] |
| Reality check | The quantum is low. This theory wins only where **nothing** outside the confession corroborates it. Do not oversell it (trap) |
| Defense response | Inventory every confession detail; mark which are independently confirmed; attack voluntariness/admissibility first (`19-…`) — exclusion is the stronger route |
| Remedy | DV; charge request on § 24-8-823 caution language [K — pattern charge text not verified] |

#### A.2.5 Venue
| Field | Content |
|---|---|
| Trigger | No witness or exhibit places the act in the county of trial; county-line, transit, digital, or multi-county facts |
| Governing law | Venue is a jurisdictional fact the State must prove BRD whenever in issue; NG plea puts it in issue; § 17-2-2 special rules incl. (h); jurors' local knowledge cannot supply it [V TR-13]. **But the jury may infer venue from proximity:** Worthen v. State, 304 Ga. 862 (2019), overruled Division 3 of Jones v. State, 272 Ga. 900 (2000), and the cases following it, so evidence that a place near the scene is in the county can be enough [A AL-2] |
| **Key limit** | Appellate reversal for failure to prove venue **is no bar to retrial** [V TR-13]. Value = leverage and trial-level DV, not a guaranteed end of the case. Effect of a **trial-court** DV on venue for jeopardy purposes: [U] |
| Strategy | [DISC] Raising venue before the State rests invites a fix; raising it at DV may invite a motion to reopen (reopening law [U TR-43]). Decide timing deliberately; never forgo the DV ground |
| Remedy / preservation | DV ground stated specifically; request venue charge (SCOGA has "strongly urge[d]" one — TR-13). Do not rest the ground on "no witness named the county" alone when a nearby place was placed in the county (AL-2) |

#### A.2.6 Identity
| Field | Content |
|---|---|
| Trigger | Identity contested; single eyewitness; cross-racial/stranger ID; suggestive procedure; digital attribution (phone ≠ person) |
| Law | Jackson [V]; § 24-14-6 if identity proof is wholly circumstantial [V]; ID suppression/due process and §§ 17-20-1–3 policies → `19-…` (ID-1, C-7) |
| Method | Separate "a crime occurred" from "this defendant did it." Audit each identity link (eyewitness, video, DNA/prints, phone, statements) through A.1 steps 3–6 |
| Note | Single-witness identification can be legally sufficient (§ 24-14-8 first sentence [V TR-6]) — weakness is usually a jury argument, not a DV ground, unless the witness's ID is excluded |

#### A.2.7 Other count-level dispositive theories (route, don't duplicate)
Defective indictment / general demurrer / limitation / merger / LIO → `04-charging-instrument.md`, `16-offense-library.md`. Immunity / justification → `20-…`, `09-…`. Suppression → `07`, `19`.

### A.3 Weakness prioritization (internal scoring — DISC)
Score each weakness 0–3 on each axis; rank by total, ties broken by **Dispositive** then **Preservation cost**.
| Axis | 0 | 3 |
|---|---|---|
| Dispositive power | Theme only | Legal insufficiency of an element now (A.1 disposition i) |
| Record strength | Depends on client testimony | Proven by State's own witnesses/exhibits |
| Legal certainty | [U] authority | [V] binding SCOGA holding |
| Cost to raise | Opens doors / requires client to testify | Raised by motion or cross without cost |
| Preservation cost | Needs a step we may not be able to take | Preserved by standard motion/objection |
**Rule:** a top-ranked item must have (i) a written steelman (State's best response) and (ii) a fallback if it fails.

### A.4 Theory-of-defense selection (no presumed facts)
1. **Inventory candidate theories** from the audit, not from the client narrative alone: (a) State cannot prove element X (insufficiency); (b) reasonable doubt on element X (credibility/reliability); (c) affirmative defense (justification, accident, etc. → `09`); (d) lesser-offense theory; (e) identity; (f) procedural/legal bar.
2. **Gate each theory** — it survives only if: supported by admissible evidence we can actually present or elicit; consistent with what the jury will hear (including impeachment exposure); does not require the client to testify **unless** counsel and client have made that decision; does not contradict another theory we must keep.
3. **Compatibility check.** Inconsistent theories (e.g., "not there" + "self-defense") damage credibility. Choose primary + compatible fallback (often: State failed to prove X; even if X, lesser offense). Lesser-offense and affirmative-defense choices can affect the charge request strategy (B.6) — decide before the charge conference.
4. **Client-decision items** (route to counsel; client decides after advice): whether to testify; whether to request lesser-included charges [K — allocation of this decision not verified]; any concession of an element.
5. **Write the theory in one sentence** that a juror could repeat. Every witness chapter, exhibit, and argument must serve it — or be cut.

### A.5 Courtroom execution plan (phase timeline)
| Phase | Required [REQ] | Discretionary [DISC] |
|---|---|---|
| Pretrial (≥ 2 weeks) | Motions in limine with written rulings; USCR/§ 17-16 notices; § 35-3-154.1 lab objection (≥ 10 days) (`17`, C-5); requests to charge ready for **commencement of trial** (USCR 10.3, TR-28) | Juror questionnaire request; theory memo; witness chapters (`assets/templates/trl-cross-chapter-planner.md`) |
| Jury selection | Individual voir dire right invoked (§ 15-12-133); cause challenges with grounds on record; Batson/McCollum record (B.1–B.2) | Question bank (`assets/templates/trl-voir-dire-question-bank.md`); strike sheet |
| Opening | Choose timing under USCR 10.2 and state the choice on the record (B.3) | Content: expected admissible proof or **lack of evidence** only |
| State's case | Contemporaneous objections with grounds; get rulings; proffers; limiting instructions on request | Cross chapters; impeachment sequences |
| Close of State's case | DV motion, element- and count-specific, incl. § 24-14-6, venue, corroboration grounds (B.5) | Whether to present a defense case |
| Defense case | Colloquy on right to testify/not testify [K] | Witness order; exhibit plan |
| Close of evidence | Renew DV (B.5); charge conference — court states proposed action before argument (§ 5-5-24(b), TR-27) | Final charge requests for unanticipated points (USCR 10.3) |
| Closing | Object to improper argument **contemporaneously**; mistrial motion; renew after curative instruction (B.7) | Theme, structure, rebuttal anticipation (State concludes — TR-31) |
| Charge | **Object after the charge, before the jury retires**, to every error and omission (§ 17-8-58, TR-26) | — |
| Verdict | Review verdict form before it goes out; poll on request [K] | — |

### A.6 Litigation decision tree (trial)
```
START: count N
 ├─ Statute/version locked? ── no → STOP: resolve (16, authority_db)
 ├─ For each element: admissible State evidence exists?
 │    ├─ none → DV ground (Jackson) ─────────────────────────────┐
 │    ├─ only via contestable evidence → MIL/suppression first;   │
 │    │   re-run audit assuming exclusion                          │
 │    └─ yes → wholly circumstantial?                             │
 │         ├─ yes → § 24-14-6 ground: record-based reasonable     │
 │         │        hypothesis? yes → DV ground (name statute)    │
 │         └─ no (direct evidence) → reasonable-doubt theme       │
 ├─ Felony + accomplice is only witness to identity/participation?│
 │    ├─ independent slight corroboration? no → DV ground          │
 │    └─ always → accomplice-corroboration charge request + object │
 ├─ Confession is only evidence? → anything corroborates "in any  │
 │    particular"? no → DV ground; yes → voluntariness/admission  │
 ├─ Venue evidence for county of trial? no → DV ground (retrial   │
 │    possible after appellate reversal — leverage)               │
 └─ DV denied ─► defense case? (client testifies? counsel+client) │
        └─► renew DV at close of all evidence ◄───────────────────┘
              └─► charge conference → requests/objections → closing
                     → object after charge (§ 17-8-58) → verdict form check
```

---

## PART B — TRI-02 TRIAL ADVOCACY

### B.1 Voir dire and challenges for cause
| Field | Content |
|---|---|
| Trigger | Every jury trial |
| Legal questions | Scope of counsel's examination; statutory disqualifications; when cause excusal is mandatory; harm when a cause challenge is wrongly denied |
| Governing law | **[REQ]** § 15-12-133: individual examination of each prospective juror in criminal cases before challenge, after the court's usual questions; scope = interest, opinion on which party should prevail, relationships, any inclination/leaning/bias re subject matter, counsel, parties, and religious/social/fraternal connections [V TR-16]. § 15-12-163(b) status objections; court hears evidence immediately [V TR-17]. § 15-12-164(a) statutory questions; (b) evidence that answers untrue; (d) **court "shall" excuse a juror substantially impaired in ability to be fair and impartial on the totality of answers; juror's self-assessment "not determinative"** [V TR-18]. Disqualify if juror cannot set aside a prior opinion and decide on evidence and charge; cause rulings discretionary [V TR-20]. Limits on hypothetical / "commitment" questions: [U — Georgia cases not read this cycle] |
| Factual predicates | The juror's own words. Record every answer verbatim; reporter must capture individual voir dire (bench conferences included) |
| Timing | Challenges before the juror is accepted; follow local strike procedure [K] |
| Burden | Movant shows the ground; § 15-12-164(b) allows evidence on untrue answers |
| Analytical method | For each problematic juror: (1) quote the bias statement; (2) ask open follow-ups (avoid leading the juror into "rehabilitation"); (3) argue § 15-12-164(d) totality; (4) point out that a bare "I can be fair" is not determinative |
| Exceptions | Court's discretion; rehabilitation by court/State |
| State's strongest response | Juror was rehabilitated; equivocal answers are within discretion; any error harmless under Willis |
| Defense response | Totality under (d); specific statements unrebutted; rehabilitation consisted of leading assent |
| Remedies | Excusal for cause; additional strikes [U — no authority read]; on appeal, new trial only if an unqualified challenged juror **served** [V TR-20] |
| Preservation | **[REQ]** Specific cause motion, grounds stated, ruling obtained. After Willis, harm requires that a **challenged** juror who was unqualified actually sat on the 12. **[DISC/Ethics]** Never deliberately seat a juror you believe is biased to "build" an issue; instead, if strikes run out, state on the record that peremptories are exhausted, identify each challenged juror who remains, and renew the cause challenge before the jury is sworn |
| Appellate review | Abuse of discretion on cause ruling [V TR-20]; harm per Willis |
| Verification | V (statutes 2021/2022 text; currency to 2025 not confirmed) |
| Escalation | Juror concealment discovered mid-trial or post-verdict → counsel immediately (MNT ground; record preservation) |

### B.2 Peremptory strikes, Batson / J.E.B. / McCollum
| Field | Content |
|---|---|
| Trigger | Any strike pattern by either side touching race or gender |
| Governing law | § 15-12-165: 9 felony / same for State; 15 each where death sought [V TR-19]; multi-defendant/alternates/misdemeanor numbers [U]. McCollum (defense strikes) and J.E.B. (gender) [V TR-22]. Three-step framework, step-two minimal, burden of persuasion on opponent, clear-error review, reseating as remedy [V TR-21] |
| Factual predicates | Race/gender of every venire member, every strike by both sides, seated jurors, and the stated reasons — **on the record** |
| Analytical method (opponent) | Step 1 numbers + pattern + questions asked/not asked; step 3 side-by-side comparison of struck vs. seated jurors with similar answers, reason's case-relatedness, shifting reasons |
| Analytical method (defending own strikes — McCollum) | **[DISC but essential]** Write a contemporaneous, specific, case-related, juror-specific reason for **every** defense strike before exercising it; a vague reason survives step 2 but loses credibility at step 3 (TR-21) |
| State's strongest response | Facially neutral reason; no comparator; deference |
| Remedies | Disallow strike / reseat juror (Byrd) [V]; new trial on appeal for erroneous denial [K — remedy-on-appeal law not read this cycle] |
| Preservation | **[REQ]** Raise before the jury is sworn / venire excused [K — timing rule not re-read]; respond at step 3 with comparisons; obtain an explicit step-3 ruling |
| Appellate review | Clear error on trial court's findings [V TR-21] |
| Verification | V (framework); timing [K] |

### B.3 Opening statements
| Field | Content |
|---|---|
| Governing law | **[REQ]** USCR 10.2 (as amended effective November 5, 2026, RU-1): defense may open immediately after the State's opening **or** after the State's evidence; the court may limit each side's time; restricted to expected proof by legally admissible evidence **or the lack of evidence** [V TR-23]. Refusing to honor the defense's timing choice is error — O'Kelley (death-penalty sentencing phase; error held **harmless**) [V TR-24]. State's opening limited to expected proof by legally admissible evidence [V TR-23] |
| Preservation | State the election on the record; if refused, object and make a short proffer of what the opening would have said [DISC — proffer helps harm analysis] |
| Remedy | Error but harmless-error review applies (TR-24) — do not tell a client the refusal "wins" anything |
| [DISC] Timing choice | Reserving keeps options open (testify? call witnesses?) and avoids promising evidence; opening first frames the State's witnesses for cross. Never promise evidence you may not present — USCR 10.2 limits openings to expected admissible proof |
| State's opening | Object to argument, inadmissible matters, and any reference to excluded evidence; request curative instruction; consider mistrial (B.7 preservation rules apply) [REQ to preserve] |
| Verification | V; amendment history of 10.2 [U] |

### B.4 Direct, cross, impeachment, exhibits, objections
| Field | Content |
|---|---|
| Governing law | § 24-6-611(a) court control; **(b) cross "on any matter relevant to any issue in the proceeding"** and "thorough and sifting cross-examination" as of right — Georgia's cross is **not limited to the scope of direct** [V TR-25]; (c) leading on direct only as necessary; leading ordinarily allowed on cross; leading permitted with hostile, adverse, or adverse-identified witnesses [V TR-25]. Confrontation → `08` §2 |
| Impeachment (cross-ref EVD) | Prior inconsistent statements § 24-6-613; convictions § 24-6-609; bias/motive; character for truthfulness § 24-6-608 [K — EVD module verifies] |
| [DISC] Impeachment sequence (prior inconsistent statement) | (1) Commit: lock today's testimony in the witness's words. (2) Credit: when, where, to whom, purpose, recorded/signed, closer in time. (3) Confront: read the prior statement verbatim; ask only "Did I read that correctly?" Foundation details and extrinsic-evidence conditions → § 24-6-613 [K]. Stop; do not ask "why." |
| [DISC] Cross chapters | One chapter = one fact goal; short leading questions; each answer already proven by a document/recording/prior statement (`assets/templates/trl-cross-chapter-planner.md`) |
| Exhibits | Foundations, authentication § 24-9-901, self-authentication/certification, best evidence, business records, digital → **EVD module** [K here] |
| Objections | **[REQ]** Contemporaneous, specific ground, ruling obtained; unobjected hearsay is "legal evidence" (§ 24-8-802, ledger PR-12 [V]); proffer excluded defense evidence; request limiting instruction (§ 24-1-105) [K]; renew if a pretrial ruling was not definitive [K] |
| State's strongest response | Door opened; harmless; cumulative |
| Appellate review | Evidentiary rulings: abuse of discretion; unpreserved evidentiary error: plain error (§ 24-1-103(d)) [K — see TR-34 discussion of § 24-1-103(d)] |

### B.5 Motion for directed verdict of acquittal
| Field | Content |
|---|---|
| Trigger | Close of State's evidence; close of all evidence |
| Governing law | § 17-9-1(a): no conflict in evidence and evidence + reasonable inferences **demands** acquittal on an offense or count → court may direct acquittal and proceed on remaining counts; (b) motion at close of State's evidence or of all evidence; defendant may then present evidence as if no motion made; denial does not waive jury; grant effective without jury assent [V TR-14]. Review = Jackson sufficiency [V TR-15] |
| Timing | [REQ-practice] Outside the jury's presence, at close of State's case and renewed at close of all evidence. Whether presenting a defense case narrows appellate review to the whole record: [U TR-43] — assume the whole record will be reviewed |
| Content | **Count by count, element by element.** Name every ground separately: (1) Jackson; (2) **§ 24-14-6** (Fuller); (3) venue (Twitty); (4) § 24-14-8 accomplice corroboration; (5) § 24-8-823 confession corroboration; (6) identity; (7) any definitional element |
| State's strongest response | Conflicts exist → jury question; any inference suffices; corroboration "slight" |
| Defense response | Point to absence (page:line), not to conflicts; for § 24-14-6, articulate the record-based hypothesis |
| Remedies | DV of acquittal on count/lesser; if denied, preserved sufficiency claim. Jeopardy effect of a granted DV: [K — federal double-jeopardy law not re-read]; venue-based DV effect [U] |
| Appellate review | Same as sufficiency review under Jackson (TR-15); § 24-14-6 jury finding disturbed only if insupportable as a matter of law (TR-3) |
| Template | `assets/templates/trl-directed-verdict-motion-script.md` (court-facing, clean) |

### B.6 Jury charges and verdict forms
| Field | Content |
|---|---|
| Governing law | **[REQ]** USCR 10.3: numbered requests, separate sheets, duplicate, **at commencement of trial** unless pretrial order; additional requests for unanticipated points [V TR-28]. § 5-5-24(b) (all cases): written requests; copies to opposing counsel; **court must state its proposed action before closing argument**; charge after argument; requests filed with clerk [V TR-27]. **§ 5-5-24(a) objection rule does not apply in criminal cases** — § 17-8-58 governs: specific objection and grounds to any portion of the charge **or failure to charge**, before the jury retires, outside jury's presence; otherwise plain error only [V TR-26, TR-27] |
| **Preservation trap** | A written request that the court refused or omitted is **not enough**: object after the charge. In Alvarez the defense requested the justification-burden charge, the court omitted it, counsel did not object → plain-error review only [V TR-29]. Plain-error test: Kelly four prongs [V TR-40] |
| Lesser offenses | Requested voluntary-manslaughter charge required on **slight evidence**; refusal reviewed for harmlessness [V TR-30]. General LIO rule (no evidence of only the lesser → no charge) and "unrequested LIO ≠ plain error" [U TR-42]. LIO/merger elements → `16-offense-library.md` |
| Defense-theory charges | Affirmative defense with evidentiary support + correct written request → refusal is error; State's burden to disprove justification BRD must be charged when justification is raised (Alvarez, citing Bishop) [V TR-29]. "Sole defense must be charged even without request" (Tarvestad) [U TR-41] — always request in writing anyway |
| Corroboration / special charges | Accomplice corroboration whenever an accomplice testifies (TR-9/TR-10); venue BRD (TR-13); circumstantial-evidence charge [K — pattern text not verified]; confession caution [K]; identity/eyewitness [K]; impeachment; witness credibility; 404(b) limiting [K] |
| Verdict form | [REQ-practice] Review before it goes to the jury; object under § 17-8-58 to any form that omits "not guilty," misstates elements, or omits special findings needed for enhancement [U — Georgia verdict-form authority not read]; polling right [K] |
| Appellate review | Preserved charge error: whether charge as a whole was erroneous/harmful [K]; unpreserved: plain error (Kelly) [V TR-40] |
| Template | `assets/templates/trl-jury-charge-request-checklist.md` |

### B.7 Closing argument
| Field | Content |
|---|---|
| Governing law | § 17-8-71: State opens and concludes; defense closes before State's concluding argument [V TR-31]. § 17-8-73: one hour per side (non-capital felony), two hours capital [V TR-32]. § 17-8-75: court must prevent statements of prejudicial matters not in evidence; on objection, rebuke and curative instruction; mistrial discretionary if prosecutor is the offender [V TR-33] |
| Improper argument — categories | (1) Comment on defendant's failure to testify — Griffin [V TR-37]; § 24-5-506 [V TR-38]. (2) Golden rule — asking jurors to place themselves in the victim's position [V TR-39]. (3) Facts not in evidence (§ 17-8-75) — but reasonable inferences are allowed [V TR-36]. (4) Burden-shifting — but arguing that the defense failed to rebut or explain the State's evidence is **not** burden-shifting when tied to the State's burden [V TR-36 — adverse]. (5) Misstatement of law; personal opinion on guilt/credibility; appeals to prejudice; comment on excluded evidence; comment on post-arrest silence (`19`) [K — specific Georgia authority not re-read] |
| **Preservation** | **[REQ]** Object **contemporaneously**; state the ground; request curative instruction **and** move for mistrial at the earliest opportunity; **if a curative instruction is given, renew the mistrial motion and get a definitive ruling** [V TR-35]. **Unobjected closing argument is not reviewable even for plain error** in non-capital cases [V TR-34] — the only later vehicle is ineffective assistance |
| State's strongest response | Wide latitude; inference from evidence; invited response to defense argument; curative instruction cured it |
| Defense response | Quote the words; tie to the category; explain why an instruction cannot cure (e.g., comment on silence) |
| [DISC] Defense closing | Theory sentence; element-by-element "what's missing"; § 24-14-6 reasonable hypothesis (only record-based); pre-empt the State's concluding argument because the defense cannot respond (TR-31) |
| Appellate review | Trial court's rulings on argument objections: abuse of discretion [V TR-36]; mistrial denial: abuse of discretion [K] |
| Template | `assets/templates/trl-closing-argument-objection-card.md` |

---

## PART C — MATRICES

### C.1 Issue matrix (source-linked)
| Issue code | Trigger | Law (tag) | Remedy | Preservation | Priority |
|---|---|---|---|---|---|
| TRIAL.SUFFICIENCY.JACKSON_ELEMENT_GAP | No admissible evidence of an element | TR-1, TR-15 [V] | DV / reversal | DV both times; enumerate (TR-5) | P1 |
| TRIAL.SUFFICIENCY.CIRCUMSTANTIAL_24-14-6_NOT_RAISED | Wholly circumstantial case; only Jackson argued | TR-2–TR-4 [V] | DV / reversal | Name § 24-14-6 in DV, MNT, brief | P1 |
| TRIAL.CORROBORATION.ACCOMPLICE_ONLY | Felony; accomplice sole identity witness | TR-6–TR-8 [V] | DV; charge | Request + post-charge objection | P1 |
| TRIAL.CHARGE.ACCOMPLICE_OMITTED | No accomplice charge | TR-9, TR-10 [V] | New trial (plain error if dominant) | § 17-8-58 objection | P1 |
| TRIAL.CORROBORATION.CONFESSION_ONLY | Only a confession | TR-11, TR-12 [V] | DV | DV ground | P2 |
| TRIAL.DIRECTED_VERDICT.VENUE (existing) / CHG.VENUE.PROOF_BRD (existing) | No county evidence | TR-13 [V] | DV; reversal (retrial allowed) | DV + venue charge | P1 |
| TRIAL.JURY.CAUSE_DENIED_WILLIS_HARM | Cause challenge denied | TR-18, TR-20 [V] | New trial only if challenged unqualified juror served | Motion, grounds, ruling; renew before swearing | P2 |
| TRIAL.JURY.BATSON_MCCOLLUM_RECORD | Strike pattern | TR-21, TR-22 [V] | Reseat / new trial | Record race/gender; step-3 ruling | P1 |
| TRIAL.OPENING.RULE_10_2_TIMING | Court refuses reserved opening | TR-23, TR-24 [V] | Error; harmless review | Object + proffer | P2 |
| TRIAL.CHARGE.REQUEST_WITHOUT_OBJECTION | Requested charge omitted, no post-charge objection | TR-26, TR-29 [V] | Plain error only | Object before jury retires | P1 |
| TRIAL.CHARGE.LESSER_SLIGHT_EVIDENCE | Requested lesser refused | TR-30 [V] | New trial if harmful | Written request + objection | P1 |
| TRIAL.CLOSING.UNOBJECTED_NO_PLAIN_ERROR | Improper argument, no objection | TR-34 [V] | None on direct appeal; IAC only | Contemporaneous objection | P1 |
| TRIAL.CLOSING.MISTRIAL_NOT_RENEWED | Curative instruction given; mistrial not renewed | TR-35 [V] | Unpreserved | Renew + definitive ruling | P1 |
| TRIAL.CLOSING.FAILURE_TO_TESTIFY_COMMENT | Comment on silence at trial | TR-37, TR-38 [V] | Mistrial / reversal | Object + mistrial + renew | P1 |
| TRIAL.CROSS.SCOPE_611B | Court limits cross to scope of direct | TR-25 [V] | Error; confrontation overlay | Proffer questions | P2 |

### C.2 Evidence matrix (what to collect per issue)
| Issue | Evidence to gather / record | Source |
|---|---|---|
| Jackson / § 24-14-6 | Element-by-element index of State evidence with page:line; list of what no witness said | Transcript, exhibits, discovery |
| Accomplice | Plea deals, charging status, benefit letters, proffers, phone records linking/not linking defendant, independent ID evidence | DA file, Giglio disclosures (`20`) |
| Confession | Recording, transcript, every detail vs. independent evidence | Interview video; CAD; scene reports |
| Venue | Addresses, GIS/parcel data, officer jurisdiction, mile markers, tower/GPS location | Tax/GIS records; CAD; reports |
| Voir dire | Verbatim answers; questionnaires; strike sheets; race/gender list | Court reporter; clerk |
| Opening/closing | Verbatim argument (ensure the reporter records openings and closings) [DISC — request on record] | Court reporter |
| Charges | Filed requests with clerk file-stamp; charge-conference transcript; final charge as given | Clerk (§ 5-5-24(b) filing) |

### C.3 Preservation and appellate-review matrix
| Event | Required step [REQ] | If omitted | Appellate standard | Source |
|---|---|---|---|---|
| Cause challenge denied | Motion + grounds + ruling; renew before jury sworn | Likely waived | Abuse of discretion; harm only if unqualified challenged juror served | TR-20 |
| Batson/McCollum | Timely objection; three-step record; ruling | Waived [K] | Clear error | TR-21 |
| Opening timing | Election on record; objection | Waived [K] | Error → harmless analysis | TR-24 |
| Evidentiary ruling | Contemporaneous specific objection; proffer | Plain error only (§ 24-1-103(d)) [K] | Abuse of discretion | 08 |
| Sufficiency | DV at close of State + all evidence; name § 24-14-6 separately | Jackson may still be raised [U]; § 24-14-6 not considered unless raised | Jackson / insupportable as matter of law | TR-1, TR-3–TR-5, TR-15 |
| Requested charge refused/omitted | **Post-charge objection** before jury retires | Plain error only | Kelly four prongs | TR-26, TR-29, TR-40 |
| Erroneous charge given | Same | Plain error only | Kelly | TR-26 |
| Improper closing | Contemporaneous objection + mistrial; renew after curative | **No review** (non-capital) | Abuse of discretion | TR-34, TR-35 |
| Improper testimony / mistrial | Mistrial at earliest opportunity; renew after curative | Unpreserved | Abuse of discretion [K] | TR-35 |
| Verdict form | § 17-8-58 objection | Plain error only [K] | — | TR-26 |

---

## PART D — COURTROOM ONE-LINERS (say this first)
- **Cause:** "Defense challenges Juror __ for cause. She stated '[quote].' On the totality of her answers she is substantially impaired in her ability to be fair and impartial, O.C.G.A. § 15-12-164(d); her statement that she can be fair is not determinative."
- **Strikes exhausted:** "For the record, the defense has exhausted its peremptory strikes. Jurors __ and __, whom we challenged for cause, remain on the panel. We renew those challenges."
- **Batson (State strikes):** "Defense objects under Batson and J.E.B. The State has struck __ of __ [group] jurors. We ask the Court to require race- and gender-neutral reasons for each and to rule at step three."
- **Opening election:** "Pursuant to Uniform Superior Court Rule 10.2, the defense elects to make its opening statement at the close of the State's evidence."
- **Cross limited:** "Your Honor, O.C.G.A. § 24-6-611(b) permits cross-examination on any matter relevant to any issue in the proceeding. We proffer the following questions: …"
- **DV:** "Defendant moves for a directed verdict of acquittal on Count __ under O.C.G.A. § 17-9-1: no evidence of [element]; the evidence is wholly circumstantial and does not exclude every other reasonable hypothesis under O.C.G.A. § 24-14-6; and venue in __ County is not proved beyond a reasonable doubt."
- **Charge objection:** "Defendant objects to the failure to give Request No. __ [accomplice corroboration / justification burden / lesser offense]; it is a correct statement of law, adjusted to the evidence, and supported by [evidence]. We also object to [portion] because [ground]. These objections are made under O.C.G.A. § 17-8-58 before the jury retires."
- **Closing — silence:** "Objection. That is a comment on the defendant's decision not to testify. Fifth Amendment; O.C.G.A. § 24-5-506. We move for a mistrial."
- **After curative instruction:** "Thank you, Your Honor. The instruction cannot cure the harm; the defense renews its motion for mistrial and asks for a ruling."
- **Golden rule:** "Objection — golden-rule argument; it asks the jurors to put themselves in the alleged victim's place. Move for curative instruction and mistrial."
- **Facts not in evidence:** "Objection — facts not in evidence, O.C.G.A. § 17-8-75. Ask the Court to rebuke counsel and instruct the jury; move for mistrial."

## Verification block
- V: TR-1–TR-40 (see ledger rows; statute currency to 2025/2026 official Code unconfirmed for Justia-2021/2022 reads).
- U: TR-41 (Tarvestad), TR-42 (general LIO rule; Lewis 2025), TR-43 (DV-as-prerequisite; whole-record review; reopening), multi-defendant strikes, verdict-form authority, hypothetical-question limits in voir dire, venue-DV jeopardy effect.
- K (re-verify before filing): impeachment statutes (EVD), § 24-1-105 limiting instruction, § 24-1-103(d), polling, Batson timing, mistrial standard of review.

## Attorney escalation (any of these → counsel decides)
Client testifying; conceding any element; requesting or waiving lesser-offense charges; deliberately reserving venue; any juror-misconduct discovery; any choice not to object for strategic reasons (record a reason — TR-34 makes unobjected argument unreviewable).
