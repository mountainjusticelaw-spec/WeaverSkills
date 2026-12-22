---
name: ga-first-30-days
description: >
  This skill should be used when a Georgia defendant has just been
  served with a civil complaint, summons, or dispossessory affidavit.
  Triggers include "I got served in Georgia", "answer a Georgia
  complaint", "I was sued in Georgia", "30 days to respond", "open a
  default Georgia", "Georgia default judgment", "motion to dismiss
  Georgia", "12(b)(6) Georgia", "affirmative defenses Georgia",
  "counterclaim", "compulsory counterclaim Georgia", "Georgia
  dispossessory answer". Covers the 30-day answer window under
  O.C.G.A. § 9-11-12(a), the § 9-11-55 default regime and the 15-day
  open-as-of-right cure window, the § 9-11-12(b) motion-to-dismiss
  triage and the 2025 rule that a § 9-11-12 motion changes the answer
  date, the 60-day answer after a waiver of service or service by
  publication, § 9-11-8(c) affirmative defenses, § 9-11-13(a)
  compulsory counterclaims, and § 9-11-15(a) amendment.
metadata:
  version: "0.3.3"
---

# Georgia — First 30 Days After Service

> **NOT LEGAL ADVICE.** Time is short. This skill helps a defendant
> sketch a response and surface the most important deadlines, but
> consult a licensed Georgia attorney about substantive defenses when
> possible. Verify current rules and venue practice before filing.

Use this skill when the defendant has **just been served** with a
civil complaint, petition, or dispossessory affidavit. It frames the
window in which a Georgia defendant must answer, move to dismiss, or
risk default under the Georgia Civil Practice Act (O.C.G.A. Title 9,
Chapter 11).

## The two clocks a pro se defendant must not miss

1. **The 30-day answer clock.** Under O.C.G.A. § 9-11-12(a)(1), the
   answer is due **within 30 days after service of the summons and
   complaint**, unless a statute provides otherwise. Check which start
   date applies:
   - **Waiver of service.** A defendant who timely returns a requested
     waiver has until **60 days after the date the request was sent**
     (90 if addressed outside the United States) (§ 9-11-4(d)(5)).
   - **Service by publication.** The notice commands an answer
     **within 60 days of the date of the order for service by
     publication**; personal service outside Georgia in lieu of
     publication gives 30 days from that service (§ 9-11-4(f)(1)(C)).
   - **Late proof of service.** If the server does not file proof of
     service within five business days, the time to answer does not
     begin to run until the proof is filed (§ 9-11-4(h)). Do not rely
     on this without checking the docket date of the return.
   - **A § 9-11-12 motion (State and Superior Court).** Since SB 68
     (Ga. L. 2025, p. 19, effective April 21, 2025), serving a motion
     under § 9-11-12 changes the answer date unless the court sets a
     different time (§ 9-11-12(a)(2); see "Motion to dismiss and the
     answer date" below). Not confirmed for a Magistrate Court
     statement of claim (§ 15-10-43(c)) or a dispossessory answer
     (§ 44-7-51(b)): in those cases file the answer on time.
2. **The 15-day open-default cure clock.** If no timely answer is
   filed, the case goes into default automatically; O.C.G.A.
   § 9-11-55(a) lets a defendant **open the default as of right within
   15 days** of the day of default by filing defenses and paying costs.
   Miss both and the only path before final judgment is the much
   harder § 9-11-55(b) motion; after final judgment it is § 9-11-60.

Compute exact dates with `ga-deadlines` / `case-calendar.py` — time
runs under O.C.G.A. § 1-3-1(d)(3) (as incorporated by § 9-11-6(a)):
first day excluded, last day counted, roll forward off a weekend or
§ 1-4-1 legal holiday.

## The clock by document

| Document served | Response | Authority |
|---|---|---|
| Summons & civil complaint | **30 days** to answer | O.C.G.A. § 9-11-12(a) |
| Summons & complaint, waiver of service returned in time | **60 days** after the waiver request was sent | O.C.G.A. § 9-11-4(d)(5) |
| Service by publication | **60 days** from the order for publication | O.C.G.A. § 9-11-4(f)(1)(C) |
| § 9-11-12 motion denied or deferred to trial (State and Superior Court only; see below) | **15 days** after notice of the court's action, unless the court sets a different time | O.C.G.A. § 9-11-12(a)(2)(A) (2025) |
| Motion for more definite statement granted (State and Superior Court only) | **15 days** after the more definite statement is served | O.C.G.A. § 9-11-12(a)(2)(B) (2025) |
| Amended complaint | response optional; if the court orders one, **15 days** after service of the amended pleading unless the order says otherwise | O.C.G.A. § 9-11-15(a) |
| Dispossessory (eviction) affidavit | **7 days** to answer | O.C.G.A. § 44-7-51(b) |
| Magistrate Court statement of claim | **30 days** after service; written, or oral to the judge or clerk, who writes it down | O.C.G.A. § 15-10-43(c) |

> ⚠ **Dispossessory is the short fuse.** An eviction answer is due in
> **7 days** under O.C.G.A. § 44-7-51(b), not 30. If the seventh day
> falls on a weekend or holiday it rolls to the next business day.
> See `ga-magistrate`.

## Triage by court

- **State Court** is the usual debt-collection forum (civil actions of
  any amount, no dollar ceiling; see `ga-state-court`). The full
  30-day CPA answer regime applies.
- **Superior Court** handles general civil plus the subjects reserved
  to it (equity, title to land, divorce). Same 30-day answer.
- **Magistrate Court** (civil cap $15,000 for cases filed through
  December 31, 2026, $25,000 for cases filed on or after January 1,
  2027, § 15-10-2(a)(5) as amended by HB 999 (2026)) runs an **informal**
  procedure under O.C.G.A. §§ 15-10-40 to 15-10-53 — the Civil Practice
  Act does not apply except as O.C.G.A. § 15-10-42 provides, but the
  rules of evidence do apply (O.C.G.A. § 24-1-2(b)). The answer is
  still due **within 30 days after service** of the statement of claim, in writing or orally to
  the judge or clerk; a defendant who waits for a court date is in
  default (§ 15-10-43(c)). A losing party may appeal **de novo** to State or
  Superior Court under O.C.G.A. § 15-10-41(b). See `ga-magistrate`.
- **Dispossessory** (Magistrate Court eviction) — the 7-day answer of
  O.C.G.A. § 44-7-51(b) controls.

## Day-by-day playbook

### Days 0-3 — read the complaint and check service

- **Read every numbered paragraph.** Note who is suing, on what
  claims, for what relief, and identify each alleged contract,
  account, or event.
- **Note the court, county, and civil-action file number** — they go
  on every paper (O.C.G.A. § 9-11-10(a)).
- **Check how service happened.** Personal service, service on an
  agent, or one of the § 9-11-4(f) methods (including publication)?
  Defective service is a live defense under O.C.G.A.
  § 9-11-12(b)(4)-(5) (see below).

### Days 3-10 — choose the response path

A defendant has three principal paths:

1. **Answer** — admit, deny, or plead lack of knowledge as to each
   numbered paragraph; assert affirmative defenses; assert any
   counterclaims.
2. **Motion to dismiss** under O.C.G.A. § 9-11-12(b) — tests the
   pleading without answering on the merits.
3. **Both** — certain § 9-11-12(b) defenses may be raised *in* the
   answer rather than by separate motion.

### Motion to dismiss and the answer date

> ⚠ **The rule changed in 2025.** Before SB 68, a Georgia motion to
> dismiss did **not** extend the 30-day answer deadline: in *Bowen v.
> Savoy*, 308 Ga. 204 (2020), defendants who moved to dismiss but did
> not answer within 30 days were in default, and *Frasure v. Calhoun*,
> 221 Ga. App. 272 (1996), held a late motion "did not keep the case
> from being in default." Since April 21, 2025, § 9-11-12(a)(2) says:
> "Unless the court sets a different time, serving a motion under this
> Code section alters the time for serving an answer"; if the motion
> is denied or deferred to trial, the answer is due 15 days after
> notice of the court's action.

- The motion must be one **under § 9-11-12** and must itself be
  served within the 30 days; a late motion does not help.
- **Courts.** The rule is written for answers under § 9-11-12 in
  State and Superior Court. Magistrate Court (§ 15-10-43(c): answer
  within 30 days "to avoid a default") and dispossessory cases
  (§ 44-7-51(b): 7 days) have their own answer statutes, and this
  skill has not confirmed that the 2025 change reaches them. A
  defendant there should file the answer itself on time, even with a
  motion pending.
- **Older cases.** The firm's reference
  `../elite-georgia-civil-litigation-strategist/references/current-law-changes.md`
  records that SB 68
  § 9(b) applies this change to pending cases, but that a default which
  had already ripened before April 21, 2025 with only a motion on file
  is not cured and must be opened under § 9-11-55 (Source-reported;
  not re-read for this skill). Read the Act's § 9(b) before relying on
  it in an older case.
- Older cases and treatises that say "a motion to dismiss does not
  extend the time to answer" describe the pre-2025 statute.
- **Trade-off.** Filing an answer inside the 30 days removes any
  argument about default, and the answer can be amended later
  (§ 9-11-15(a)). But a motion to dismiss filed before an answer
  stays discovery until the ruling, and "if a defendant files an
  answer before the ruling of the court on such motion, the stay …
  shall immediately terminate with respect to such defendant"
  (§ 9-11-12(j)(1), 2025 text). A self-represented defendant who is
  unsure should answer on time; one who wants the stay should serve
  the § 9-11-12 motion within the 30 days and calendar the 15-day
  answer after the ruling.

### O.C.G.A. § 9-11-12(b) defenses — when to move to dismiss

Section 9-11-12(b) lists defenses that may be raised by motion:

- **§ 9-11-12(b)(1)** lack of subject-matter jurisdiction
- **§ 9-11-12(b)(2)** lack of personal jurisdiction
- **§ 9-11-12(b)(3)** improper venue
- **§ 9-11-12(b)(4)** insufficiency of process
- **§ 9-11-12(b)(5)** insufficiency of service of process
- **§ 9-11-12(b)(6)** failure to state a claim upon which relief can
  be granted (the most common pre-answer motion)
- **§ 9-11-12(b)(7)** failure to join an indispensable party

> ⚠ **Defense waiver.** The disfavored-defense defenses — lack of
> personal jurisdiction, improper venue, insufficiency of process,
> and insufficiency of service of process — are **waived** if not
> raised in the answer or by a § 9-11-12 motion (O.C.G.A.
> § 9-11-12(h)). Failure to state a claim and lack of
> subject-matter jurisdiction survive longer.

### Days 10-30 — draft the answer (or motion)

#### Answer structure

```
                      ANSWER, AFFIRMATIVE DEFENSES,
                          AND COUNTERCLAIM

Defendant [Name], pro se, answers Plaintiff's Complaint as follows:

                              ANSWER

1. Defendant denies the allegations of Paragraph 1.

2. Defendant is without knowledge or information sufficient to form a
   belief as to the truth of the allegations of Paragraph 2 and
   therefore denies them.

3. Defendant admits the allegations of Paragraph 3.

[...]

                       AFFIRMATIVE DEFENSES

FIRST DEFENSE. The Complaint fails to state a claim upon which relief
can be granted. O.C.G.A. § 9-11-12(b)(6).

SECOND DEFENSE. Plaintiff's claims are barred in whole or in part by
the applicable statute of limitation.

[...]

                            COUNTERCLAIM

[If asserting a counterclaim, plead it as a separate complaint-style
block with numbered factual allegations and named claims.]

                              PRAYER

WHEREFORE, Defendant prays that the Complaint be dismissed, that
Defendant recover costs, and that the Court grant such further relief
as is just.
```

#### Affirmative defenses — O.C.G.A. § 9-11-8(c)

Plead every affirmative defense that may apply; an unpleaded
affirmative defense is generally waived. Section 9-11-8(c) names,
among others:

- Accord and satisfaction
- Arbitration and award
- Discharge in bankruptcy
- Duress
- Estoppel
- Failure of consideration
- Fraud
- Illegality
- Laches
- License
- Payment
- Release
- Res judicata
- Statute of frauds
- **Statute of limitation** (see chart below)
- Waiver

For the debt-buyer affirmative-defense list (standing / chain of
title, account-stated and meeting-of-the-minds defects,
business-records foundation under O.C.G.A. § 24-8-803(6)), see
`ga-consumer-debt`.

### Statute of limitation — Georgia quick chart

| Claim | SOL | Authority |
|---|---|---|
| Written / simple contract | **6 years** | O.C.G.A. § 9-3-24 |
| Open account, oral or implied contract | **4 years** | O.C.G.A. § 9-3-25 |
| Catch-all contract | **4 years** | O.C.G.A. § 9-3-26 |
| Personal injury to the person | **2 years** | O.C.G.A. § 9-3-33 |
| Defamation / injury to reputation | **1 year** | O.C.G.A. § 9-3-33 |
| Trespass / damage to realty | **4 years** | O.C.G.A. § 9-3-30 |
| Injury to / conversion of personalty | **4 years** | O.C.G.A. §§ 9-3-31, 9-3-32 |

Credit-card debt is generally treated as a **written contract**
(6 years, O.C.G.A. § 9-3-24) where the card was used under a written
cardmember agreement. If a debt buyer cannot produce the written
agreement and pleads open account or account stated, the **4-year**
period of O.C.G.A. § 9-3-25 may apply — a foundation gap worth
pressing. A new promise to pay must be **in writing** (O.C.G.A.
§ 9-3-110); part payment supported by written evidence can revive the
period (O.C.G.A. § 9-3-112). Fraud tolls accrual until discovery
(O.C.G.A. § 9-3-96). See `ga-consumer-debt`.

### Counterclaims — O.C.G.A. § 9-11-13

- **Compulsory counterclaim (§ 9-11-13(a)).** Any claim the defendant
  has against the plaintiff **arising out of the same transaction or
  occurrence** must be raised at the time of the answer **or it is
  waived**. Do not assume a related claim "isn't part of this case."
- **Permissive counterclaim (§ 9-11-13(b)).** An unrelated claim may
  be raised but is not required.
- A pro se defendant should plead **all known counterclaims** with
  the answer.

### Amendment as of right — O.C.G.A. § 9-11-15(a)

A party may amend a pleading **as a matter of course at any time
before entry of a pretrial order** under O.C.G.A. § 9-11-15(a). After
the pretrial order, amendment requires leave of court or the
opposing party's written consent. This generous window means a
hurried initial answer can usually be corrected — but the answer
must still be **filed on time** to avoid default.

## The default regime — O.C.G.A. § 9-11-55

This is the heart of the "first 30 days" stakes:

- **Automatic default.** If no answer is filed within the time
  required (30 days, or the longer periods above), the case is
  **automatically in default** unless the time was extended as
  provided by law (O.C.G.A. § 9-11-55(a)).
- **Judgment after the 15 days.** If the case is still in default
  after the 15 days, the plaintiff may take judgment as if every item
  of the complaint were supported by proper evidence, **except** in an
  ex delicto action or one for unliquidated damages, where the
  plaintiff must prove the amount of damages and the defendant may put
  in evidence on damages. An open account counts as liquidated. A
  defaulting defendant who put damages in issue by a pleading may
  demand a jury on damages (§ 9-11-55(a)).
- **Open as of right — the 15-day cure (§ 9-11-55(a)).** The default
  **may be opened as a matter of right** by filing an answer and
  **paying costs** within **15 days** of the day of default. This is
  the single most important escape valve for a defendant who missed
  the answer date.
- **After the 15 days, before final judgment — § 9-11-55(b).** Once
  the cure window closes, and **only until final judgment**, the
  default may be opened only on motion showing one of three
  grounds — **providential cause**, **excusable neglect**, or a
  **proper case** — and only if the movant also satisfies **four
  conditions**: a meritorious defense, a showing under oath, the
  offer to plead instanter, and an announcement of readiness to proceed
  with trial (payment of costs is also required). *Bowen v. Savoy*,
  308 Ga. 204 (2020), held that the "proper case" ground does not
  require the defendant to give a reasonable excuse for the late
  answer; the court weighs all the facts.
- **After final judgment.** § 9-11-55(b) no longer applies; relief is
  a motion to set aside under § 9-11-60 on its narrower grounds. See
  `ga-post-judgment`.

> ⚠ **Calendar both clocks the moment you are served.** Day 30 for the
> answer (or the 60-day date after a waiver or publication); 15 days
> after the day of default for the open-as-of-right deadline if the
> answer slips. Use `ga-deadlines`, and recompute if a § 9-11-12
> motion is filed or the return of service was filed late.

## Filing the answer or motion

- **File** in the court named in the caption (State, Superior, or
  Magistrate) by the deadline, with the civil-action file number.
- **E-file or file in person** — attorneys must e-file civil papers in
  superior court (O.C.G.A. § 15-6-11(b)(1)); a self-represented party
  may file in person at the clerk's office (§ 15-6-11(b)(3)(B); ask
  whether the clerk takes paper or uses a public terminal) or e-file
  through the county's platform. See `ga-file-packet` and the venue
  skill (`ga-fulton`, `ga-cobb`, `ga-gwinnett`, `ga-county-courts`).
- **Pay the answer filing fee** or apply for a pauper's affidavit /
  fee waiver.
- **Serve** every subsequent paper on all parties under O.C.G.A.
  § 9-11-5 and include a **certificate of service**.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For format baseline: `ga-statewide-format`
- For deadline arithmetic: `ga-deadlines`
- For drafting the answer / motion to dismiss: `ga-draft-motion`
- For the usual debt forum and informal answer practice:
  `ga-state-court`, `ga-magistrate`
- For matter-specific defenses (debt-buyer): `ga-consumer-debt`
- For verifying citations before filing: `ga-fact-check`
- After judgment (opening default, garnishment, exemptions):
  `ga-post-judgment`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/answer-template.md` — full answer / affirmative-defense
  / counterclaim scaffold under the Georgia CPA
- `references/default-and-open-default.md` — the § 9-11-55 timeline,
  the 15-day open-as-of-right cure, and the § 9-11-55(b) four
  conditions (with *Bowen v. Savoy*, 308 Ga. 204 (2020))
- `references/motion-to-dismiss-12b.md` — § 9-11-12(b) defense triage
  and waiver map
