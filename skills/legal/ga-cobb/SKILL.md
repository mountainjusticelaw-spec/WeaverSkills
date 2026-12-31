---
name: ga-cobb
description: >
  This skill should be used when drafting or filing documents in any
  Cobb County, Georgia court — the Superior Court of Cobb County (Cobb
  Judicial Circuit), the State Court of Cobb County, the Cobb County
  Magistrate Court, or Cobb Probate/Juvenile. Triggers include "file
  in Cobb County", "Cobb County Superior Court", "Cobb State Court debt
  suit", "Cobb domestic standing order", "Marietta court", "Cobb
  magistrate small claims", "PeachCourt Cobb", "Cobb divorce", "Cobb
  dispossessory", or "Cobb continuing garnishment". Covers which Cobb
  court hears a given matter, the Cobb caption variants, the Cobb
  Domestic Relations Standing Order and the Co-Parenting Seminar
  standing order, the financial affidavit and worksheet filing
  deadlines, and Cobb's e-filing platforms (PeachCourt, and Tyler's
  eFileGA in Superior Court as announced for July 13, 2026; confirm
  before filing). Layer on top of
  `ga-statewide-format`.
metadata:
  version: "0.4.1"
---

# Cobb County courts (Marietta, Georgia)

> **NOT LEGAL ADVICE.** These notes describe the venue's procedural
> mechanics as a drafting aid, not legal advice. Local rules,
> standing orders, judge counts, and addresses change; verify with
> the clerk and the current court pages before relying on anything
> here.

Use this skill in addition to `ga-statewide-format` when the matter is
in a **Cobb County** court. Cobb County is a single-county circuit —
the **Cobb Judicial Circuit** covers only Cobb County. Marietta is the
county seat, and all four trial courts sit there.

The single most important Cobb-specific facts to get right are: (1)
choosing the correct Cobb court for the subject matter, and (2)
confirming which e-filing platforms the Cobb court accepts (PeachCourt,
and in Superior Court also Tyler's eFileGA as announced; see the note below), and that in domestic cases the **domestic standing order is
already in force the moment the case is filed**.

## The four Cobb trial courts

### Superior Court of Cobb County

- **70 Haynes Street, Marietta, GA 30090**; 11 Superior Court judges
  (verify the current bench against the court page — judge counts
  change with each legislative add-on and election).
- General-jurisdiction court with **exclusive** jurisdiction over
  divorce, equity, title to land, and felonies (Ga. Const. art. VI,
  § IV; O.C.G.A. § 15-6-8). Powers are catalogued at O.C.G.A.
  § 15-6-8; the circuit/judgeship statute is O.C.G.A. § 15-6-1.
- Domestic-relations cases are assigned **randomly** among the judges
  — there is **no named family division** in Cobb. Whatever judge
  draws the case sets the schedule, so identify the assigned judge
  early and check that judge's individual practices.

### State Court of Cobb County

- **12 East Park Square, Marietta, GA 30090**; 12 State Court judges
  (verify against the current court page).
- Limited-jurisdiction court under O.C.G.A. § 15-7-4. Its **Civil
  Division hears civil actions of ANY amount — there is no dollar
  ceiling** — plus misdemeanors and traffic. It **cannot** hear
  equity, divorce, title, or felonies (those are Superior-exclusive).
- Because the Superior/State split in Georgia is by **subject matter,
  not dollar amount**, the State Court is the **principal forum for
  Cobb debt-collection and tort suits**. A money judgment with no
  equitable component normally belongs here, however large.

### Cobb County Magistrate Court

- **32 Waddell Street, Marietta, GA 30090**.
- **Small claims** up to **$15,000** for cases filed through
  December 31, 2026, and up to **$25,000** for cases filed on or after
  January 1, 2027 (O.C.G.A. § 15-10-2(a)(5), as amended by HB 999
  (2026), Act 707, §§ 3 and 4(b)).
- **Dispossessory** (eviction) — § 15-10-2(a)(6) states no dollar
  limit, but whether the paragraph (5) cap limits a rent judgment is unsettled
  (*Smith v. Bell*, 346 Ga. App. 152 (2018), against *Atlanta J's,
  Inc. v. Houston Foods, Inc.*, 237 Ga. App. 415 (1999)). Plan as if it
  does: when rent and charges exceed the cap, file for possession and
  the money together in State or Superior Court. Do not split the case.
  Both sides and *Setlock*: `ga-magistrate`. LEAD.
  Citator not run — attorney must check subsequent treatment.
- **Continuing garnishment** — a garnishment runs for **1,095 days**
  once issued.
- A writ of **fieri facias (FiFa)** issues on default (or after **10
  days** if the case is contested) and is recorded on the **Superior
  Court General Execution Docket (GED)** to become a lien.
- Procedure is **informal** (O.C.G.A. §§ 15-10-40 to 15-10-53) — the
  Civil Practice Act does not apply except as O.C.G.A. § 15-10-42
  provides, but the rules of evidence do apply (O.C.G.A. § 24-1-2(b);
  see `ga-hearings`), parties may
  appear pro se, and a corporation may appear through an officer or
  full-time employee who proves that status (UMCR 31; `ga-magistrate`).
- A losing party gets **de novo review** in the State or Superior
  Court (O.C.G.A. § 15-10-41(b)): 30 days (§ 5-3-7(b)), but **7 days
  from entry in a dispossessory case** (§ 44-7-56(b)(1)). A default
  judgment has no appeal, only a petition for review
  (§ 15-10-41(b)(2)).

### Probate and Juvenile

- **Probate Court** — wills, estates, guardianship/conservatorship,
  involuntary commitment, and the issuance of **marriage licenses and
  weapons-carry licenses**.
- **Juvenile Court** — delinquency, children-in-need-of-services,
  dependency, and termination of parental rights (under 18).

## Caption — Cobb variants

For a Superior Court matter:

```
              SUPERIOR COURT OF COBB COUNTY
                    STATE OF GEORGIA

[PLAINTIFF / PETITIONER NAME],          )
                                        )
        Plaintiff,                      )   Civil Action
                                        )   File No. ____________
   v.                                   )
                                        )
[DEFENDANT / RESPONDENT NAME],          )
                                        )
        Defendant.                      )

                  [TITLE OF DOCUMENT]
```

For a State Court matter, the heading reads **"STATE COURT OF COBB
COUNTY / STATE OF GEORGIA"**; everything else is the same.

- The file-number line is **"Civil Action File No. ____"** — left
  blank for the clerk / PeachCourt to assign at filing; do not invent
  a number.
- Party designations: **Plaintiff / Defendant** in ordinary civil
  cases; **Petitioner / Respondent** in divorce and other domestic
  matters.
- For the page setup (US Letter, 1" margins, 12-pt serif,
  double-spacing, line numbering, footer), follow
  `ga-statewide-format`; these are house defaults, not statutory
  requirements. O.C.G.A. § 9-11-10(a) governs only the caption
  (court and county, title of the action, file number, and the
  pleading's designation).

## E-filing — PeachCourt and Tyler eFileGA (confirm current options)

> **WeaverSkills note (checked 2026-12-29).** The Superior Court
> Clerk's Courts page (https://superiorcourtclerk.cobbcounty.gov/courts/)
> and the county's news release of July 7, 2026
> (https://www.cobbcounty.gov/news/cobb-superior-court-clerks-office-e-file-update)
> say that from **July 13, 2026** "attorneys, judges, legal agencies,
> and self-represented litigants will have a choice of using either
> PeachCourt or Tyler as an e-filing vendor"; Tyler's platform is
> eFileGA and charges "a one-time fee of $25 per party per case." Both
> are announcements written before that date; a Daily Report article of
> July 16, 2026 is headed as saying lawyers can now file through both
> (Source-reported, search result only). The
> clerk's separate Civil E-Filing page still describes PeachCourt only,
> and its FAQ says "Any member of the Georgia State Bar can register
> at no cost"; the statewide chart at georgiacourts.gov/efile-court-records
> (read the same day) still lists only PeachCourt for Cobb Superior and
> Cobb State Court. Nothing read shows Tyler for **State Court**.
> Confirm the platform for the specific Cobb court before filing.

- **Who must e-file.** On and after January 1, 2019, civil filings by
  an **attorney** in superior court and in state court must be made
  electronically (O.C.G.A. §§ 15-6-11(b)(1) and 15-7-5(b)(1), from
  SB 407 (2018); the clerk's Courts page says the same). The mandate
  does not reach a filing made at the courthouse by "an individual who
  is not an attorney," a pauper's affidavit, or sealed filings
  (§§ 15-6-11(b)(3), 15-7-5(b)(3)).
- **Self-represented filers** may e-file through either vendor in
  Superior Court (as the county's July 2026 announcement describes) or file on paper
  at the clerk's office. Registration rules are each vendor's; check
  them before relying on e-filing for a deadline.
- **State Court** e-filing is listed as **mandatory** through PeachCourt
  on the statewide chart (read 2026-12-29).
- **Fees.** An e-filing provider's one-time fee may not exceed $30 per
  filer, per party (§ 15-6-11(b)(2)(A)(i)).

PeachCourt **auto-generates** several documents at filing rather than
requiring the filer to supply them (the clerk's Civil E-Filing page,
read 2026-12-29):

- the **Case Initiation Form**,
- the **Disclosure Statement**,
- the **Summons**, and
- the **Sheriff's Entry of Service**.

In a domestic case PeachCourt also includes **the standing order** at
filing (same page). Whether a Tyler filing attaches it was not found in
the sources read; when filing through Tyler, confirm that the standing
order is attached and served.

## The Cobb domestic standing orders (a notable trap)

> **WeaverSkills note (read 2026-12-29).** This section follows the two
> orders on the county's site: the **Domestic Relations Standing
> Order**, revised March 9, 2022
> (https://assets.cobbcounty.gov/files/2022-03/SCA-Forms-Domestic-Relations-Standing-Order-030922.pdf;
> the date is from the file name and the search index's title for the
> file; the one-page text read carries no date and an unsigned "SO
> ORDERED" line), and the **Standing Order Establishing the Co-Parenting Seminar**,
> signed July 1, 2024 and "Revised as of 5.14.24"
> (https://assets.cobbcounty.gov/files/2024-11/CPS%20Standing%20Order%202024.pdf).
> Upstream described an older version (a 15-day affidavit deadline, a
> one-week child-removal limit); a copy of an older Cobb order hosted
> elsewhere also says 15 days. Whether the March 2022 revision is the
> one now attached at filing was not confirmed with the court; quote the
> order served in the case, not this summary, and confirm with Court
> Administration (ADR Office 770-528-1812) when it matters.

The order text does not say when it takes effect. Upstream says the
domestic standing order binds from filing, and PeachCourt includes it
with the filing (clerk's page), so treat the filer as bound from filing
and the other party as bound and notified on service; the seminar order
says the court notifies defendants "at the time of service." A filer
unfamiliar with Cobb can violate it without realizing it exists.

### 1. Domestic Relations Standing Order (revised March 9, 2022)

It binds the parties and "their agents, employees and all other persons
acting in concert with the Parties":

- **Child removal** (only "if this case involves a question of child
  custody (excluding contempt actions)"): no removing the child from
  Georgia except by agreement or court order. Exceptions: a vacation or
  family trip **inside the United States** of **no more than 14 days**,
  with **30 days' advance notice** to the other party and an itinerary
  showing where the child will spend each night; and customary
  activities such as camp, sporting events and other extracurricular
  activities.
- **No act, attempt or threat** that "injures, maltreats, vilifies,
  molests, or harasses" the other party or the children, or that may be
  found to be threats, harassment or stalking, and no act violating
  other civil or criminal laws.
- **No disposing of property** (selling, encumbering, contracting to
  sell, or removing it from the court's jurisdiction) without the
  court's permission, "except in the ordinary course of business or
  except in an emergency which has been created by the other Party."
- **No disconnecting the other party's utilities, no changing or
  cancelling insurance** that protects the parties, the children or
  property, and **no interfering with the other party's mail**.
- **Co-Parenting Seminar**: "You must attend" (see the second order for
  who and when).
- **Family Law Workshop**: a party who is or becomes self-represented
  must attend it **within 45 days** (the order does not say from which
  event; count from filing, or from becoming self-represented, until the
  ADR Office at 770-528-1812 says otherwise).
- **Guardian ad litem**: where one is appointed, counsel may not
  communicate with the children about the litigation without the
  guardian's written consent.
- **Filings with the clerk**: the financial affidavit (USCR 24.2) where
  the case involves child support, alimony, property division, debt or
  contempt of such an order, and the child support worksheet and
  schedules where it involves child support or custody, each **filed at
  least 5 days before** the hearing, mediation or other ADR proceeding;
  updated versions, **filed and served at least 5 days before** the next
  one, after a change in circumstances; and copies of the prior orders
  attached to the initial pleading in a contempt or modification action.
- **Documents to bring to each hearing**: current income records,
  including the latest paystub and three years of tax returns, W-2s and
  1099s; and, with child support, proof of the children's insurance cost
  and insurance cards.
- **Redaction**: all but the last four digits of Social Security,
  taxpayer identification and financial account numbers, and all of a
  date of birth but the year.
- **Notice** that the court may rely on evidence from a temporary
  hearing in its final custody decision (*Pace v. Pace*, 287 Ga. 899
  (2010), as cited in the order).

Failure to comply may be sanctioned or punished as contempt.

USCR 24.2 itself requires each party to **serve** the financial
affidavit (and, with child support, the worksheet and schedules) at
least 5 days before a temporary or final hearing and before mediation or
other ADR, and requires notice of a temporary hearing at least 15 days
before it unless the court orders otherwise; rule text is in
`../ga-law-references/references/court-rules/uniform-superior-court-rules.md`.
The Cobb order adds **filing with the clerk** on the same 5-day
schedule. A period under seven days excludes intermediate Saturdays,
Sundays and legal holidays (O.C.G.A. § 1-3-1(d)(3)); count it with
`ga-deadlines`.

### 2. Standing Order Establishing the Co-Parenting Seminar (USCR 24.8)

- **Who**: all parties in domestic relations actions **involving the
  interests of minor children** (divorce, separate maintenance,
  legitimation, paternity, change of custody or visitation, among
  others), except domestic violence and contempt actions.
- **When**: within a reasonable time after service on the original
  defendant, and **before the action is finalized**; a party who has not
  completed it "shall be ordered to complete it within 30 days of entry
  of the final judgment or order." A non-moving or responding party's
  failure does not delay the case.
- **Waiver or substitute**: the assigned judge may waive it for good
  cause, or accept a program of similar educational value with written
  verification.
- **Fee**: **$50.00**, paid before attending; the ADR Office may waive
  it on an application showing income under the Federal Poverty
  Guidelines or other circumstances, and a denial may be appealed to the
  assigned judge.
- **Format**: a workshop of no more than four hours, conducted
  virtually; registration required. The ADR Office files the
  certificate of completion with the clerk.
- **Non-completion**: the judge may act under USCR 24.8; a willful
  failure may be punished as contempt.

There is **no business court in Cobb** — Cobb operates accountability
courts (e.g., drug/mental-health courts) but does not participate in a
business-case division. A qualifying commercial case may still belong
in the **Georgia State-wide Business Court** (O.C.G.A. ch. 15-5A:
§ 15-5A-3 sets its authority and § 15-5A-4 how a claim comes before
it, both as amended by HB 1185 (2026), Act 460). The act applies to
claims and proceedings initiated on or after July 1, 2026 (Section 21).
It adds "internal entity claims" (defined in new § 14-1-1) to the
court's authority. Such a claim cannot be transferred out on a
defendant's objection, and the business court may not send it back or
refuse it, when the entity's governing documents require the business
court, or the entity is a public company, a private company making a
Regulation A tier-two offering or a Regulation D sale, or an entity made
up only of accredited investors (§ 15-5A-4(a)(1)(B), (b)); if filed in superior or state court, such a
claim comes in by removal under new (a)(4), to which the periods below
do not apply. For other claims, the period to remove a pending
case by agreement of all parties goes from 60 days to one year after
filing, and the period for a petition to transfer after service of the
initial pleading from 60 to 90 days, with 15 days (formerly 30) to
object; the 60-day period after a later paper, and its 30-day
objection, are unchanged. New (c) requires the superior or state court
to certify a transfer or removal on receiving the business court's
order. Read the enrolled act before advising on that route.

## Cobb traps for non-Cobb filers

1. **The domestic standing order is already in force at filing.** It
   binds both parties immediately — conduct that is fine pre-filing
   (selling property, changing insurance, and in a custody case taking
   a child out of Georgia other than on a trip inside the United States
   of no more than 14 days with 30 days' notice and an itinerary) can
   become contempt once the order binds.
2. **There are TWO standing orders**, not one — the Domestic
   Relations Standing Order *and* the Co-Parenting Seminar standing
   order (the second only where minor children are involved).
3. **The Cobb order adds filing to the 5-day rule** — the financial
   affidavit and child support worksheet must be **filed with the
   clerk**, not only served, at least 5 days before the hearing,
   mediation or ADR proceeding (March 2022 revision). Do not use the
   15-day and 10-day figures found in older copies.
4. **The child-removal clause is a bar with exceptions, not a
   one-week rule** — in a custody case no child leaves Georgia without
   agreement or an order, except a trip inside the United States of up
   to 14 days on 30 days' notice with an itinerary, and customary
   activities. Paraphrase it exactly.
5. **A self-represented party must attend the Family Law Workshop
   within 45 days.** Calendar it at intake, counting from filing.
6. **Confirm the Cobb e-filing platform before preparing a packet.**
   Superior Court takes PeachCourt and, as announced for July 13, 2026,
   Tyler's eFileGA (the statewide chart still lists only PeachCourt for
   both Cobb Superior and Cobb State Court).
   PeachCourt auto-generates the case-initiation paperwork and includes
   the standing order; confirm the standing order is attached when
   filing through Tyler. Do not assume another county's platform.

## Composition

- `ga-statewide-format` — page setup, caption baseline, line numbering
- `ga-state-court` — civil-any-amount practice (the principal Cobb
  forum for debt/tort)
- `ga-magistrate` — small claims, dispossessory, garnishment mechanics
- `ga-family-court` — divorce/domestic drafting and the DRFA
- `ga-consumer-debt` — debt-collection subject-matter content
- `ga-first-30-days` — answer, defenses, counterclaims
- `ga-file-packet` — assembling and preflighting a Cobb filing
- `ga-schedule-hearing` — Rule Nisi and hearing-setting mechanics
- `ga-deadlines` — time computation (the Cobb 5-day filing deadline,
  the 45-day Family Law Workshop and the 30-day seminar order)

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/cobb-superior-local-practice.md` — Superior Court bench,
  random domestic assignment, local practices, addresses to verify
- `references/cobb-standing-orders.md` — full text/summary of the two
  domestic standing orders and the DRFA / Child Support Worksheet
  deadlines (not shipped; this SKILL.md summarizes the orders read on
  2026-12-29)
- `references/cobb-efiling-peachcourt.md` — PeachCourt workflows,
  auto-generated documents, pro se e-filing
- `references/cobb-magistrate-small-claims.md` — small-claims cap,
  dispossessory, continuing garnishment, FiFa / GED recording
