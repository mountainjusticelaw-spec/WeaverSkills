---
name: ga-fact-check
description: >
  Use to verify the citations in a Georgia court filing before it is
  filed. Triggers include "check my Georgia citations", "verify this
  O.C.G.A. cite", "is this Georgia case real", "fact-check my brief",
  "Bluebook Georgia citation format", "check the Ga. App. parallel
  cite", "is this O.C.G.A. section still good law", "audit the
  authorities in my Georgia motion". Runs four passes: (1) citation
  verification against canonical Georgia sources; (2) internal
  consistency within a single document (dates, dollar amounts, defined
  terms); (3) packet consistency across motion + affidavit + proposed
  order + certificate of service; (4) sworn-versus-argued consistency
  between affidavit assertions and motion arguments.
metadata:
  version: "0.3.3"
---

# Fact-Check Georgia Court Filings

> **NOT LEGAL ADVICE.** Fact-checking detects citation and
> consistency errors but does not assess legal sufficiency. Verify
> substantive law independently before filing.

Use this skill before any Georgia court filing leaves the desk. It is
the deeper evidentiary-citation pass; it runs four passes.

## Pass 1 — Citation verification

For every rule, statute, regulation, and case citation in the
document, verify four things: (a) the authority **exists** and is
cited accurately; (b) it is **still good law** (not repealed,
superseded, overruled, or distinguished); (c) the **pinpoint** is
correct; and (d) the cited text actually says what the brief claims.

### Georgia citation conventions

Georgia's appellate rules require the **official reporter**. Supreme
Court Rule 22(2): Georgia case citations "must include the case name,
volume, and page number of the official Georgia reporters"; Court of
Appeals Rule 24(d): citations are "by name of the case as well as by
volume, page, and year of the Official Report," and a case not yet
reported is cited by case number and date of decision. Neither rule
requires a South Eastern Reporter parallel; adding one is common
practice, not a rule requirement, so a missing `S.E.2d` parallel is a
WARN at most, never a FAIL. These rules govern appellate briefs; trial
courts generally follow the same form. Georgia is **not** a
public-domain / neutral-citation jurisdiction — there is no
`[YEAR] GA [###]` vendor-neutral cite. House form for a full cite:

- **Supreme Court of Georgia**: official **Georgia Reports** (`Ga.`)
  first, then **South Eastern Reporter** (`S.E.2d`) parallel second.
- **Court of Appeals of Georgia**: official **Georgia Appeals
  Reports** (`Ga. App.`) first, then `S.E.2d` parallel second.
- **Order of a full cite**:
  `Name, Vol. Ga. Page, Vol. S.E.2d Page (year).`
- **With a pincite** (point to the official-reporter page first, then
  the parallel page):
  `261 Ga. 491, 493, 405 S.E.2d 474, 476 (1991).`
- **Not-yet-reported opinions** (no Ga./Ga. App. volume yet): cite by
  case name + docket/case number + the decision date, e.g.
  `Name, No. S21A0001 (Ga. Mar. 1, 2021)`.
- **Statutes**: `O.C.G.A. § 9-11-56` (always the `§`; the official
  code is the Official Code of Georgia Annotated).
- **Court rules**: Uniform Superior Court Rules (`USCR`), Uniform
  State Court Rules, Uniform Magistrate Court Rules — cite by rule
  number, no `§`.
- **Federal statutes**: `15 U.S.C. § 1692g`.

Common errors to flag:

- Dropping the official `Ga.` / `Ga. App.` reporter and citing only
  the `S.E.2d` parallel — Supreme Court Rule 22(2) and Court of
  Appeals Rule 24(d) require the official reporter.
- Confusing the courts: `Ga.` is the Supreme Court, `Ga. App.` is the
  Court of Appeals. A case in `Ga. App.` cited as `Ga.` (or vice
  versa) is a real red flag.
- Inventing a neutral cite (`[YEAR] GA [###]`) — Georgia has none.
- Missing the `§` on an O.C.G.A. citation, or adding a `§` to a USCR
  rule citation (rules take no `§`).
- A pincite that points to the parallel `S.E.2d` page only, with no
  official-reporter pincite.

### Where to verify

The official O.C.G.A. is published by LexisNexis for the State. It is
not off limits: the statutory text was never copyrightable, and the
annotations are not copyrightable either (*Georgia v.
Public.Resource.Org, Inc.*, U.S. Supreme Court, decided April 27,
2020). LexisNexis also offers a free public-access copy of the code;
find the current link from the Georgia General Assembly or a law
library guide rather than from memory. Open sources:

- **O.C.G.A. sections**: Justia (`law.justia.com/codes/georgia/`,
  dated annual editions) and FindLaw (`codes.findlaw.com/ga/`). Each
  page shows its edition date or a "current as of" date; record it, and
  treat a section amended after that date as unverified. The General
  Assembly's yearly session laws, and the Judicial Council/AOC summary
  of enacted legislation, show changes the free code sites have not
  yet picked up.
- **Case law**: **CourtListener** — court IDs `ga` (Supreme Court of
  Georgia) and `gactapp` (Court of Appeals of Georgia). Confirms the
  case exists, the reporter volume/page, and the parties.
- **Case pages**: Justia case pages corroborate parties and
  citations, but **Justia 403s automated fetches** — expect to open
  it manually rather than fetch it programmatically.

For live verification, use a **CourtListener** or **Legal Data
Hunter** connector if this session has one. Neither is bundled with
this skill: upstream shipped them through a shared federal dependency
that WeaverSkills did not import. Confirm the connector responds before
relying on it. Such a connector can confirm a case exists and surface
the reporter citation. It is **not a citator**: finding no negative
history in it does not show that a case is good law. Part (b) of this
pass stays open until a citator (Shepard's, KeyCite) is run, and the
report says so for every case: "Citator not run — attorney must check subsequent treatment."
With no source
available, report the citation as NOT CHECKED (see "Verdicts for
Pass 1").

### Weight and adverse authority

For each Court of Appeals opinion, record the date and the vote line.
Decided on or after August 1, 2020: a published opinion binds when a
majority of the judges fully concur in rationale and judgment. Earlier
panel opinions bind only where all three judges fully concurred; the
rest is physical precedent, persuasive only (Ct. App. R. 33.2(a);
source-reported 2026-12-30, confirm in the court's current rules).
Flag a physical precedent cited as binding as FAIL. If the check turns
up directly adverse controlling authority that the other side has not
disclosed, report it to the attorney at the top: Georgia Rule of
Professional Conduct 3.3 may require disclosing it (attorney decides).

### Georgia citations already checked for existence

The cases below were confirmed to exist at the cited volume and page
(Descrybe index, 2026-11-17). Their **holdings, pinpoints and later
treatment were not checked**; the one-line descriptions are upstream's.
Use the list only to speed Pass 1 when a draft already cites one of
them; never choose an authority because it is on this list, and read
the opinion before relying on it for the stated proposition:

- **Summary judgment** —
  *Lau's Corp., Inc. v. Haskins*, 261 Ga. 491, 405 S.E.2d 474 (1991).
  Celotex-style standard under O.C.G.A. § 9-11-56; movant may point to
  the absence of evidence.
- **Equitable distribution of marital property** —
  *Stokes v. Stokes*, 246 Ga. 765, 273 S.E.2d 169 (1980). Georgia is
  an equitable-distribution (not community-property) state.
- **Credit card account = written contract** —
  *Hill v. American Express*, 289 Ga. App. 576, 657 S.E.2d 547 (2008).
- **Debt-buyer standing / unbroken assignment chain** —
  *Nyankojo v. North Star Capital Acquisition*, 298 Ga. App. 6,
  679 S.E.2d 57 (2009). Go-to for attacking debt-buyer standing.
- **Debt-buyer account-stated / business-records foundation** —
  *Wirth v. CACH, LLC*, 300 Ga. App. 488 (2009); *Rutledge v. Gemini
  Capital Group, LLC*, 327 Ga. App. 454 (2014).
- **Open default — "proper case" prong** —
  *Bowen v. Savoy*, 308 Ga. 204 (2020) (O.C.G.A. § 9-11-55).

*Wirth* (2009) predates the current Evidence Code, which took effect
January 1, 2013; check whether *Wirth* and *Rutledge* applied the
former business-records statute (former § 24-3-14) before citing them
for a foundation rule now governed by § 24-8-803(6) and § 24-9-902(11).

> **Re-verify reporter pincites.** Some reporter pin-cites in
> secondary sources have been flagged for re-verification (notably
> the parallel `S.E.2d` cites associated with the *Hill* /
> American Express line). Before filing, re-verify every reporter
> pincite — especially the parallel `S.E.2d` page — against an
> authenticated database (CourtListener or a paid reporter service),
> not against a secondary summary.

### Red flags — hallucinated / AI-generated citations

Treat any of these as a stop-and-verify signal:

- **A case that cannot be found.** No hit on CourtListener (`ga` /
  `gactapp`) for the party names + reporter cite. AI tools fabricate
  plausible-looking Georgia cites; treat nothing as real until the
  reporter volume/page resolves to the named parties. But one
  database's silence is not proof of fabrication: report the citation
  as NOT FOUND (unsafe to rely on until located) and search by party
  name and in a second source before calling it fabricated (see
  "Verdicts" below).
- **Wrong reporter for the court.** A Supreme Court holding cited to
  `Ga. App.`, or a Court of Appeals decision cited to `Ga.` — the
  court and the official reporter must match.
- **Mismatched parallel cite.** The `Ga.`/`Ga. App.` cite and the
  `S.E.2d` cite resolve to different cases or different years.
- **Repealed / superseded statute sections**:
  - **Garnishment, Title 18, Chapter 4.** The whole former chapter
    (§§ 18-4-1 through 18-4-135) was repealed and replaced by a new
    Chapter 4 (Ga. L. 2016, p. 8, SB 255, effective May 12, 2016). The
    new chapter runs §§ 18-4-1 to 18-4-26 (general provisions),
    18-4-40 to 18-4-43 (continuing garnishment), 18-4-50 to 18-4-55
    (continuing garnishment for support) and 18-4-70 to 18-4-90
    (forms). A cite to old numbering such as § 18-4-110 is a dead
    section; a cite in the reused range (for example § 18-4-4 or
    § 18-4-20) taken from a pre-2016 source may now point to
    different text, so check it against the current chapter.
  - The **pre-2013 Georgia evidence numbering (old Title 24) is
    superseded** by the new Evidence Code (e.g., business records
    moved from former § 24-3-14 to § 24-8-803(6)). Flag any cite to
    the old Title 24 numbering.
- **Invented neutral cite.** Any `[YEAR] GA [###]` style cite is
  fabricated — Georgia has no neutral citation.

## Pass 2 — Internal consistency

Within a single document, verify:

- **Dates**: every date is consistent across all its appearances
  (date of service, date of contract, date of last payment, etc.).
- **Dollar amounts**: every amount is consistent and the totals add
  up (principal + interest + fees + costs = total demanded).
- **Defined terms**: a term defined with `(the "Account")` is used
  consistently throughout — no slipping into "the loan" or "the debt"
  once defined.
- **Party names**: each party named consistently (no switching among
  "Plaintiff", "Plaintiff Smith", and "Smith").
- **Cross-references**: every "see paragraph X" or "see Exhibit Y"
  resolves to something that exists at the cited location.
- **Numbered paragraphs**: sequential, with no gaps or duplicates.

## Pass 3 — Packet consistency

Across the multi-document filing packet (motion + affidavit + proposed
order + certificate of service):

- **Caption identical** in every document: court name, county, case
  number, and party names must match exactly.
- **Document title** matches in the certificate of service and the
  proposed order's title bar.
- **Dates** align: the certificate of service date matches the
  signature date on the motion; the affidavit's "sworn to" date
  aligns with when it was executed before the notary.
- **Relief sought** matches: the motion's prayer ("WHEREFORE,
  [movant] respectfully requests ____") must mirror the proposed
  order's ordering language ("IT IS HEREBY ORDERED that ____").
- **Exhibits** referenced in the motion are listed in the affidavit
  and physically attached.
- **Filing path**: confirm the destination court's e-filing route is
  consistent across the packet (the same county clerk / portal).

## Pass 4 — Sworn vs. argued

Compare what is **sworn** in the supporting affidavit against what is
**argued** in the motion or brief:

- Every **factual assertion** in the argument should be either
  (a) supported by a citation to an affidavit paragraph,
  (b) admitted in the pleadings, or (c) a matter of judicial notice.
- Identify any factual claim in the motion that is **not** supported
  by the affidavit — that gap must be fixed before filing.
- Identify any factual claim in the affidavit that is **not used** in
  the motion — decide whether it belongs there at all.
- Verify the affidavit's **personal-knowledge foundation** — flag any
  paragraph that begins "I believe" or "I understand" without a stated
  basis. Summary-judgment affidavits "shall be made on personal
  knowledge" and show the affiant competent to testify (O.C.G.A.
  § 9-11-56(e)).

## Verdicts for Pass 1

A citation check can fail two ways: letting a fabricated authority
through, and accusing a real one of being fabricated because one
source lacks it. Grade each authority so the two stay apart:

| Verdict | Means | Report as |
|---|---|---|
| EXISTS | Opened in a primary or reliable source; name, court, volume/page, year and any quoted text match | PASS (existence only) — LEAD until an attorney reads it for the proposition and a citator is run |
| MISMATCH | The cite resolves, but to a different case, year, court or pinpoint, or the quotation is not verbatim | FAIL — show what the source actually holds so it can be fixed |
| NOT FOUND | Searched in at least one source and by party name; no match | FAIL — unsafe to rely on until located; not proof of fabrication |
| OUTSIDE COVERAGE | The source used does not cover that court, period or document type | WARN — not checked; name the source that would answer |
| NOT CHECKED | No source available in the session, or the check was skipped | WARN — list it; never report it as passed |

EXISTS is not the firm's VERIFIED status (`ga-research-standards`), and
this skill never assigns VERIFIED. An authority graded MISMATCH, NOT
FOUND, OUTSIDE COVERAGE or NOT CHECKED stays out of paste-ready text
until it is resolved.

The verdict scheme follows the graded-verdict design of the MIT-licensed
`uk-citation-verification` skill (Matei Clej), rewritten here for
Georgia sources.

## Output format

When invoked on a packet, produce a structured report:

```
FACT-CHECK REPORT — [Document title / Case number]

Pass 1 (Citations)
  PASS  O.C.G.A. § 9-11-56                 — EXISTS; correct subsection
  WARN  Hill v. American Express,          — re-verify S.E.2d parallel
        289 Ga. App. 576, 657 S.E.2d 547     pincite against an
        (2008)                               authenticated database
  FAIL  O.C.G.A. § 18-4-112                — REPEALED (pre-2016
                                             garnishment numbering)
  FAIL  Smith v. Jones, 300 Ga. 12         — NOT FOUND on CourtListener
                                             (court ga) by cite or party
                                             name; unsafe until located

Pass 2 (Internal consistency)
  PASS  Defined terms used consistently
  WARN  Paragraph numbering jumps from 6 to 8

Pass 3 (Packet consistency)
  PASS  Caption matches across motion, affidavit, proposed order
  FAIL  Motion seeks $4,500 in fees; Proposed Order awards $4,000

Pass 4 (Sworn vs. argued)
  FAIL  Motion ¶ 3 asserts "Plaintiff sent a 30-day notice"; no
        corresponding affidavit paragraph

Summary: 3 PASS / 2 WARN / 4 FAIL — DO NOT FILE until 4 FAILs resolved.
Citations graded PASS exist; they are not confirmed as good law.
Citator not run — attorney must check subsequent treatment.
```

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- `ga-quality-check` — the lighter pre-filing format-and-content pass;
  this skill is the deeper evidentiary-citation pass.
- `ga-draft-motion` — when a fact-check turns up a missing or bad
  authority, re-draft the affected section.
- `ga-consumer-debt` — for verifying the debt-buyer / written-contract
  anchors (*Nyankojo*, *Wirth*, *Rutledge*, *Hill*) in a collection
  matter.
- `ga-family-law` — for verifying the equitable-distribution anchor
  (*Stokes*) and custody / support statutory cites.
- `ga-law-references` — the canonical Georgia corpora (court rules,
  O.C.G.A. statutes, and the shared federal symlinks) to verify cites
  against.
