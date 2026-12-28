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
  court hears a given matter, the Cobb caption variants, the two Cobb
  domestic standing orders that attach automatically at filing, the
  Domestic Relations Financial Affidavit deadlines, and Cobb's
  e-filing platforms (PeachCourt; a second option reported in 2026
  was not confirmed on the clerk's page on 2026-12-03; confirm before
  filing). Layer on top of
  `ga-statewide-format`.
metadata:
  version: "0.3.3"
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
confirming which e-filing platform the Cobb court accepts (PeachCourt
historically; see the note below), and that in domestic cases the **domestic standing order is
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
- **Dispossessory** (eviction) — the civil cap does **not** apply
  to a dispossessory money judgment.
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
  employee.
- A losing party gets a **de novo appeal** to the State or Superior
  Court (O.C.G.A. § 15-10-41(b)).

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

## E-filing — PeachCourt (confirm current options)

> **WeaverSkills note (verified 2026-11-17 against court and clerk websites).** Fulton Superior Court assigns civil e-filing to Tyler's Odyssey eFileGA (standing order filed Sept. 2, 2025); the statewide e-file chart lists PeachCourt as also available for Fulton Superior and State. Cobb Superior has used PeachCourt since Oct. 1, 2018 and added Tyler as a second option on July 13, 2026. Gwinnett State and Superior civil e-filing is mandatory through Odyssey eFileGA (Magistrate optional). Where this skill says otherwise, this note controls, except for the Cobb platform list, which the 2026-12-03 re-check below leaves open. Confirm the current platform at georgiacourts.gov/efile-court-records before filing.
>
> **Re-checked 2026-12-03.** The clerk's civil e-filing page (https://superiorcourtclerk.cobbcounty.gov/courts/civil-e-filing/) named only PeachCourt ("We have partnered with PeachCourt to bring Superior Court eFiling to Cobb County"), described e-filing as mandatory "for any case that was initiated as an e-filed case," and said "Any member of the Georgia State Bar can register at no cost." The Tyler option was not found on that page, and the page does not say whether self-represented filers may register. Treat the platform list and pro se e-filing below as open until confirmed with the clerk.


Cobb County has filed through **PeachCourt**, while many other
Georgia counties use Odyssey eFileGA. **Do not assume either one** —
confirm the platforms the Cobb court currently accepts before
preparing an upload.

- **Superior Court** civil e-filing has been **mandatory since
  October 1, 2018** (upstream statement; the clerk's page read on
  2026-12-03 says mandatory "for any case that was initiated as an
  e-filed case").
- **State Court** e-filing is also **mandatory** (the statewide chart
  read on 2026-12-03 lists Cobb State Court as mandatory).
- **Pro se** litigants **may** e-file through PeachCourt (upstream
  statement; the clerk's page checked 2026-12-03 names only State Bar
  members as registrants, so confirm with the clerk).

PeachCourt **auto-generates** several documents at filing rather than
requiring the filer to supply them:

- the **Case Initiation Form**,
- the **Disclosure Statement**,
- the **Summons**, and
- the **Sheriff's Entry of Service**.

Critically, in a domestic case PeachCourt **auto-attaches the
domestic standing order at the moment of filing** — see the next
section.

## The two Cobb domestic standing orders (a notable trap)

> **WeaverSkills note (checked 2026-12-03).** The 15-day and 10-day
> affidavit deadlines, the 30-days-after-judgment seminar deadline,
> and the $50 fee below are upstream statements of Cobb standing-order
> terms. They are not in Uniform Superior Court Rule 24.2 or 24.8 and
> were not found in the Cobb divorce-with-children packet read on
> 2026-12-03 (https://zen.cobbcountyga.gov/images/documents/superior-court-admin/FamilyLawForms/Divorce_With_Children/UPDATEDDivorceWithMinorChildrenPacket.pdf,
> revision 2/2017; the last pages of the packet were not read).
> USCR 24.2 itself requires each party to **serve** the financial
> affidavit (and, with child support, the worksheet and schedules)
> **at least 5 days** before a temporary or final hearing and before
> mediation or other ADR, serve amendments at least 5 days before
> final hearing or trial, and serve notice of a temporary hearing at
> least 15 days before it unless the court orders otherwise. (Judgment:
> the upstream "15 days" may come from that notice rule.) USCR 24.8
> lets a circuit establish a parenting seminar; attendance and waiver
> for good cause are by court order, a participant fee is allowed with
> a waiver procedure for indigent parties, and a final decree may issue
> before the seminar is completed. Quote the current Cobb
> standing order before stating any Cobb-specific deadline or fee;
> rule text is in `../ga-law-references/references/court-rules/uniform-superior-court-rules.md`.

Cobb attaches **two** standing orders in domestic-relations cases.
Both bind the parties as soon as the case is filed — there is no
separate hearing or service step that triggers them, and a filer
unfamiliar with Cobb can violate them without realizing they exist.

### 1. Domestic Relations Standing Order & Rule Nisi

Automatically restrains both parties, from filing, from:

- **removing a child from Georgia for more than one week** —
  **note this is NARROW**: it is a one-week out-of-state-removal
  restraint, **not** a flat anti-relocation clause;
- **harassing** the other party;
- **disposing of assets**, except **in the ordinary course of
  business or for an emergency / necessities**;
- **changing insurance** coverage;
- **disconnecting utilities**; and
- **interfering with the other party's mail**.

It also requires, as part of the domestic case:

- a **Domestic Relations Financial Affidavit (DRFA)** (form under
  **USCR 24.2**), plus a **Child Support Worksheet**, which upstream
  says the Cobb order requires **at least 15 days before the hearing**
  and **updated at least 10 days before** (unverified; see the note
  above); and
- attendance at the divorcing-parents seminar (see the second order).

**Violating the standing order is punishable as contempt.**

### 2. Co-Parenting Seminar Standing Order (program authorized by USCR 24.8)

- Upstream says the parties must **complete the co-parenting /
  divorcing-parents seminar within 30 days of the final judgment**
  (unverified; see the note above and B-158).
- Upstream says there is a **$50 fee**, which is **waivable**
  (unverified; USCR 24.8(D) allows a fee with a waiver procedure for
  indigent parties but sets no amount).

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
   (selling property, changing insurance, taking a child out of state
   for a trip) can become contempt the instant the case is filed.
2. **There are TWO standing orders**, not one — the Domestic
   Relations Standing Order & Rule Nisi *and* the Co-Parenting Seminar
   Standing Order.
3. **The financial-affidavit deadlines may be tighter than the
   statewide rule** — upstream says DRFA + Child Support Worksheet at
   least **15 days** before the hearing, updated at least **10 days**
   before, against USCR 24.2's 5-day service rule. Confirm against the
   current Cobb order.
4. **The child-removal clause is NARROW** — it restrains taking a
   child out of Georgia for more than a week; it is not a blanket bar
   on relocation, and should not be paraphrased as one.
5. **Confirm the Cobb e-filing platform before preparing a packet.**
   PeachCourt is Cobb's long-standing platform and, per upstream,
   auto-generates the case-initiation paperwork and auto-attaches the
   standing order; a second option was reported in 2026 (see the
   e-filing note). Do not assume another county's platform.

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
- `ga-deadlines` — time computation (the Cobb 15-day/10-day DRFA
  windows are unverified; see the standing-order note)

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/cobb-superior-local-practice.md` — Superior Court bench,
  random domestic assignment, local practices, addresses to verify
- `references/cobb-standing-orders.md` — full text/summary of the two
  domestic standing orders and the DRFA / Child Support Worksheet
  deadlines
- `references/cobb-efiling-peachcourt.md` — PeachCourt workflows,
  auto-generated documents, pro se e-filing
- `references/cobb-magistrate-small-claims.md` — small-claims cap,
  dispossessory, continuing garnishment, FiFa / GED recording
