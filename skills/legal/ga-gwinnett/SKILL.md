---
name: ga-gwinnett
description: >
  This skill should be used when drafting or filing documents in any
  Gwinnett County trial court — the Superior Court of Gwinnett County
  (Gwinnett Judicial Circuit), the State Court of Gwinnett County, the
  Magistrate Court of Gwinnett County, or Gwinnett's Metro Atlanta
  Business Case Division enrollment. Triggers include "file in
  Gwinnett County", "Gwinnett County Superior Court", "Lawrenceville
  court", "Gwinnett Judicial Circuit", "Gwinnett State Court",
  "Gwinnett magistrate", "Odyssey eFileGA Gwinnett", and "75 Langley
  Drive". Covers which Gwinnett court has jurisdiction, the Civil
  Action File No. caption, the Odyssey eFileGA e-filing posture (NOT
  PeachCourt), the mandatory ADR program, transfers between courts
  under the statewide Uniform Transfer Rules, magistrate post-judgment
  discovery, and the domestic standing order. Layers on top of
  `ga-statewide-format`.
metadata:
  version: "0.3.3"
---

# Gwinnett County Trial Courts (Gwinnett Judicial Circuit)

> **NOT LEGAL ADVICE.** These notes describe the venue's
> procedural mechanics as a drafting aid, not legal advice.
> Local rules and judge-specific practices change; verify
> with the clerk and the current local rules before relying
> on anything here.

Use this skill in addition to `ga-statewide-format` whenever the case
is in a Gwinnett County trial court. The **Gwinnett Judicial Circuit**
is a single-county circuit (Gwinnett County only), seated at **75
Langley Drive, Lawrenceville, Georgia** (*verify the current
address*). Pick the right court first — Georgia splits trial
jurisdiction mainly by **subject matter**, and Magistrate Court also
has a civil cap (O.C.G.A. § 15-10-2(a)(5)): $15,000 for cases filed
through December 31, 2026, $25,000 for cases filed on or after
January 1, 2027 (HB 999 (2026), Act 707, §§ 3 and 4(b)).

## Which Gwinnett court

- **Superior Court of Gwinnett County** — general-jurisdiction trial
  court for the Gwinnett Judicial Circuit; reported at roughly 11
  judges sitting in Divisions 1 through 11 (*verify judge count
  against the current bench*). **Exclusive** over divorce, equity,
  title to land, and felonies (O.C.G.A. §§ 15-6-1, 15-6-8). Court
  **terms** convene the first Monday in March, June, and December and
  the second Monday in September (O.C.G.A. § 15-6-3).
- **State Court of Gwinnett County** — reported at roughly 7 judges
  (*verify against the current bench*). Civil jurisdiction of **any
  amount** with no dollar ceiling (O.C.G.A. § 15-7-4), except the
  superior-exclusive subjects. Most debt-collection and tort suits are
  filed here.
- **Magistrate Court of Gwinnett County** — one of Georgia's busiest
  magistrate courts, reported at roughly 21 judges (*verify against
  the current bench*). Civil cap of **$15,000** for cases filed
  through December 31, 2026 and **$25,000** for cases filed on or after
  January 1, 2027 (O.C.G.A. § 15-10-2(a)(5), as amended by HB 999); dispossessory and distress proceedings come under
  (a)(6). Paragraph (6) states no dollar cap, but whether the (a)(5)
  cap limits a rent judgment is unsettled: plan as if it does (see
  `ga-magistrate`). **Post-judgment discovery** in
  magistrate court has **no dollar trigger**: the judgment creditor may
  use the statutory post-judgment interrogatories (O.C.G.A.
  § 15-10-50) and, notwithstanding § 15-10-42, the discovery tools of
  O.C.G.A. § 9-11-69 (§ 15-10-50(g)). Pretrial discovery, by
  contrast, needs the court's permission (Uniform Magistrate Court
  Rule 40).
- **Business docket** — Gwinnett adopted Atlanta Judicial Circuit
  Rule 1004 in July 2016 (effective July 14, 2016) to send cases to
  the **Metro Atlanta Business Case Division (MABCD)**; it was then
  reported as the first county to opt in and the only one to include
  both its State and Superior courts. That second point is **out of
  date**: the State Court of Fulton County joined in January 2020.
  Fulton's current MABCD pages do not mention Gwinnett, so confirm
  with the clerk that Gwinnett still participates before moving to
  transfer. Under Rule 1004, cases come in by transfer approved by a
  judges' committee: enumerated business case types, or others with
  relief valued at about $1,000,000 (Fulton's page says "at least one
  million dollars"; the 2016 Rule 1004 text says "exceeds
  $1,000,000"; read the current rule). Fulton's page excludes personal
  injury, wrongful death, employment discrimination and low-dollar
  consumer class actions unless all parties consent. MABCD is distinct
  from the
  Georgia State-wide Business Court (O.C.G.A. § 15-5A-3).

## Caption

Name the specific court and "STATE OF GEORGIA" in the caption, with
the county in the court line (O.C.G.A. § 9-11-10(a)).

```
SUPERIOR COURT OF GWINNETT COUNTY
STATE OF GEORGIA

[PLAINTIFF NAME],
                              Plaintiff,
v.                                          Civil Action File No. __________

[DEFENDANT NAME],
                              Defendant.

                         [TITLE OF PLEADING]
```

For the State Court, substitute the court line with **"STATE COURT OF
GWINNETT COUNTY / STATE OF GEORGIA"**. The Georgia case-number
designation is **"Civil Action File No. ____"**; the number is
assigned by the clerk at filing — do not invent or guess it. Party
designations are Plaintiff/Defendant in civil actions and
Petitioner/Respondent in divorce and family matters.

## E-filing — Odyssey eFileGA (NOT PeachCourt)

Gwinnett civil filings run through **Odyssey eFileGA** (the Tyler
Odyssey portal) — **not PeachCourt**. Flag this clearly: a filer who
defaults to the PeachCourt portal will be at the wrong gateway for
Gwinnett. The courts' site makes e-filing **mandatory** for State and
Superior civil cases and **optional** in the Magistrate Court
(checked 2026-11-17). The statutory mandate binds **attorneys**
(O.C.G.A. §§ 15-6-11(b)(1), 15-7-5); a person who is not an attorney
may file in person at the courthouse (§ 15-6-11(b)(3)), so ask the
clerk how it takes a self-represented party's filing. Confirm the
current portal entry point and document codes with the Clerk of
Superior Court before filing.

## Mandatory ADR + transfers between courts

- **Mandatory ADR program** — Gwinnett operates a court-annexed
  alternative-dispute-resolution program; civil cases are routinely
  ordered to ADR. Check the current ADR order and timing for the case.
- **Transfers between courts** — the "Transfer Rules" page on the
  Gwinnett courts' site reproduces the **statewide Uniform Transfer
  Rules (T-1 to T-13)**, not Gwinnett-specific rules. They implement
  Ga. Const. art. VI, § I, para. VIII (a case filed in a court that
  lacks jurisdiction or venue is transferred, not dismissed) and apply
  to superior, state, probate, magistrate and juvenile courts; USCR
  19.1 repeats the procedure for superior courts. Use them when, for
  example, a State Court case turns out to involve a
  superior-exclusive subject. **Costs trap:** after a transfer order
  the clerk sends the plaintiff (or counsel) a cost bill, and the
  plaintiff must pay the accrued costs within **20 days of mailing or
  delivery of the cost bill**, or the case **automatically stands
  dismissed** without
  prejudice (Uniform Transfer Rules T-10(a) and T-11; USCR 19.1(F),
  (G); T-11 does not apply in magistrate courts).
- **Standing orders by document number** — Gwinnett publishes its
  standing orders by document number; cite the operative document
  number in filings that reference them.

## Domestic standing order + child-support computation

When a domestic case is filed, a **domestic standing order**
auto-attaches and binds both parties on filing/service, and Gwinnett
separately issues a **Child Support Computation Procedures** order
governing the worksheet and supporting documentation. Read the
operative orders in the case and route domestic mechanics through
`ga-family-court`. Judge counts, division assignments, and the
courthouse address change; treat any specific count or address here as
**verify-against-current**.

## Composition

- `ga-statewide-format` — format baseline (O.C.G.A. § 9-11-10 + USCR)
- `ga-state-court` — State Court of Gwinnett County practice
- `ga-magistrate` — Magistrate Court cap ($15,000, or $25,000 for cases filed from January 1, 2027) / dispossessory mechanics
- `ga-family-court` — divorce, equity, and the domestic standing order
- `ga-consumer-debt` — debt-collection subject-matter bundle
- `ga-first-30-days` — answer, defenses, counterclaims
- `ga-file-packet` — assemble and preflight the filing packet
- `ga-schedule-hearing` — setting hearings and rule nisi
- `ga-deadlines` — time computation and Georgia holidays

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/gwinnett-courts-jurisdiction.md` — court-by-court
  jurisdiction split, terms of court, and where to file
- `references/gwinnett-efiling.md` — Odyssey eFileGA workflows and
  document codes (NOT PeachCourt)
- `references/gwinnett-transfer-and-adr.md` — Superior Court Transfer
  Rules and the mandatory ADR program
- `references/gwinnett-standing-orders.md` — standing orders by
  document number, the domestic standing order, and the Child Support
  Computation Procedures order
