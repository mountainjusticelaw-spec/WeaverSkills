---
name: ga-fulton
description: >
  This skill should be used when drafting or filing documents in any
  Fulton County trial court — the Superior Court of Fulton County
  (Atlanta Judicial Circuit), the State Court of Fulton County, the
  Magistrate Court of Fulton County, or the Metro Atlanta Business
  Case Division. Triggers include "file in Fulton County", "Fulton
  County Superior Court", "Atlanta Judicial Circuit", "Fulton State
  Court", "Fulton magistrate", "Fulton business case division",
  "Atlanta court e-file", "eFileGA", and "PeachCourt". Covers which
  Fulton court has jurisdiction, the Civil Action File No. caption,
  which e-filing systems each Fulton court uses and who must e-file,
  the Metro Atlanta Business Case Division's entry rules, the Family
  Division Automatic Domestic Standing Order, and the per-judge Civil
  Standing Case Management Orders. Layers on top of
  `ga-statewide-format`.
metadata:
  version: "0.3.3"
---

# Fulton County Trial Courts (Atlanta Judicial Circuit)

> **NOT LEGAL ADVICE.** These notes describe the venue's
> procedural mechanics as a drafting aid, not legal advice.
> Local rules and judge-specific practices change; verify
> with the clerk and the current local rules before relying
> on anything here.

Use this skill in addition to `ga-statewide-format` whenever the case
is in a Fulton County trial court. The **Atlanta Judicial Circuit** is
a single-county circuit (Fulton County only). Pick the right court
first — Georgia splits trial jurisdiction mainly by **subject
matter**, and Magistrate Court also has a civil cap (O.C.G.A.
§ 15-10-2(a)(5)): $15,000 for cases filed through December 31, 2026,
$25,000 for cases filed on or after January 1, 2027 (HB 999 (2026),
Act 707, §§ 3 and 4(b)).

## Which Fulton court

- **Superior Court of Fulton County** — general-jurisdiction trial
  court for the Atlanta Judicial Circuit; the largest superior bench
  in Georgia (reported at roughly 20 judges — *verify judge count
  against the current bench*). Organized into General Civil, Family,
  Criminal, and Business Case divisions. **Exclusive** over divorce,
  equity, title to land, and felonies (O.C.G.A. §§ 15-6-1, 15-6-8;
  Ga. Const. art. VI). Hears all civil matters not committed
  exclusively elsewhere.
- **State Court of Fulton County** — created by Ga. L. 1976 p. 3023,
  consolidating the now-defunct Civil Court and Criminal Court of
  Fulton County (the old Civil Court of Fulton County is historical;
  cite only for legacy matters). Reported at roughly 10 judges
  (*verify against the current bench*). Civil jurisdiction of **any
  amount** with no dollar ceiling (O.C.G.A. § 15-7-4), except the
  superior-exclusive subjects. Most debt-collection and tort suits
  are filed here.
- **Magistrate Court of Fulton County** — civil cap of **$15,000** for cases
  filed through December 31, 2026 and **$25,000** for cases filed on or
  after January 1, 2027 (O.C.G.A. § 15-10-2(a)(5), as amended by HB 999), plus dispossessory and distress
  proceedings under (a)(6). Paragraph (6) states no dollar cap, but
  whether the (a)(5) cap limits a rent judgment is unsettled: plan as
  if it does (see `ga-magistrate`). The court's
  landlord and tenant pamphlets say it **requires e-filing** through
  Odyssey eFileGA and that the clerk's office (Suite TG-100) has public
  access terminals for e-filing free of charge. Whether it still takes
  paper from a self-represented party was not confirmed; ask the clerk
  before relying on paper. (Magistrate e-filing rests on the court's
  own rules under O.C.G.A. § 15-10-53, not the attorney mandate in
  § 15-6-11.)
- **Metro Atlanta Business Case Division (MABCD)** — a business
  docket established in 2005 in the Superior Court; the State Court of
  Fulton County joined in January 2020. Cases enter only by
  **transfer**: a party's motion (or a joint motion) or the assigned
  judge's request, then a vote of a committee of Fulton Superior and
  State judges under Atlanta Judicial Circuit Rule 1004; opposition is
  due within 20 days and the court lists a $1,000 transfer fee. Case
  types the rule enumerates qualify on subject matter; any other case
  needs relief valued at about **$1,000,000** (Fulton's page says "at
  least one million dollars"; the Rule 1004 text posted by Gwinnett in
  2016 says "exceeds $1,000,000"; read the current rule). The page
  excludes personal injury, wrongful death, employment discrimination
  and low-dollar consumer class actions unless all parties consent.
  This is
  **distinct** from the Georgia State-wide Business Court (O.C.G.A.
  § 15-5A-3): it hears only the claim types listed in (a)(1)(A); equity
  claims qualify regardless of amount, and where damages are requested
  the amount in controversy must be at least $1,000,000 for claims
  involving commercial real property or $500,000 for other claims.
  Do not conflate the two.

## Caption

Name the specific court and "STATE OF GEORGIA" in the caption, with
the county in the court line (O.C.G.A. § 9-11-10(a)).

```
SUPERIOR COURT OF FULTON COUNTY
STATE OF GEORGIA

[PLAINTIFF NAME],
                              Plaintiff,
v.                                          Civil Action File No. __________

[DEFENDANT NAME],
                              Defendant.

                         [TITLE OF PLEADING]
```

For the State Court, substitute the court line with **"STATE COURT OF
FULTON COUNTY / STATE OF GEORGIA"**. The Georgia case-number
designation is **"Civil Action File No. ____"**; the number is
assigned by the clerk at filing — do not invent or guess it. Party
designations are Plaintiff/Defendant in civil actions and
Petitioner/Respondent in divorce and family matters.

## E-filing — which system, and who must use it

> **WeaverSkills note (checked 2026-12-08 against the georgiacourts.gov e-file chart and Fulton's court pages; first checked 2026-11-17).** The chart and the courts change; confirm the current platform at georgiacourts.gov before filing.

- **Superior Court:** the court's own e-file page names Tyler's
  **Odyssey eFileGA** ("Electronic filing is mandatory in all CIVIL
  CASES"; standing order filed Sept. 2, 2025). The statewide chart
  also lists **PeachCourt** for Fulton Superior. PeachCourt is a
  separate system run by GreenCourt Legal Technologies with the
  Council of Superior Court Clerks; it is **not** built on Tyler
  Odyssey.
- **State Court:** Odyssey eFileGA (the chart lists no PeachCourt
  option).
- **Magistrate Court:** Odyssey eFileGA, with free public access
  terminals in the clerk's office (see "Which Fulton court").

**Who must e-file.** The statute binds **attorneys**: from January
1, 2019, pleadings an attorney files in a superior or state court civil
case must be e-filed (O.C.G.A. §§ 15-6-11(b)(1), 15-7-5, as amended by
SB 407, Ga. L. 2018, p. 550). The exceptions in § 15-6-11(b)(3)
include pauper's affidavits and filings made in person at the
courthouse by a person who is not an attorney; ask the clerk how it
takes a self-represented party's filing (paper or a public terminal).
Magistrate courts are outside § 15-6-11; their e-filing rests on
§ 15-10-53 and the court's own requirements. Confirm document codes
with the clerk before filing.

## Family Division — Automatic Domestic Standing Order

The Superior Court operates a dedicated **Family Division**. When a
domestic case is filed, an **Automatic Domestic Standing Order**
attaches and binds both parties on filing/service (typically
restraining dissipation of assets, changes to insurance, harassment,
and removal of children, among other terms). Read the operative
standing order in the case and route domestic mechanics through
`ga-family-court`.

## TRAP — per-judge Civil Standing Case Management Orders

Fulton Superior judges issue **individual Civil Standing Case
Management Orders** that govern motion practice, conferral, courtesy
copies, and scheduling for cases on that judge's calendar. These
control alongside — and sometimes tighten — the Uniform Superior Court
Rules. **Always read the assigned judge's standing order**, not just
the USCR, before drafting motions or setting anything. Judge counts,
division assignments, and addresses change; treat any specific count
or address here as **verify-against-current**.

## Composition

- `ga-statewide-format` — format baseline (O.C.G.A. § 9-11-10 + USCR)
- `ga-state-court` — State Court of Fulton County practice
- `ga-magistrate` — Magistrate Court cap ($15,000, or $25,000 for cases filed from January 1, 2027) / dispossessory mechanics
- `ga-family-court` — divorce, equity, and the domestic standing order
- `ga-consumer-debt` — debt-collection subject-matter bundle
- `ga-first-30-days` — answer, defenses, counterclaims
- `ga-file-packet` — assemble and preflight the filing packet
- `ga-schedule-hearing` — setting hearings and rule nisi
- `ga-deadlines` — time computation and Georgia holidays

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/fulton-courts-jurisdiction.md` — court-by-court
  jurisdiction split and where to file
- `references/fulton-efiling.md` — eFileGA / PeachCourt workflows and
  document codes
- `references/fulton-standing-orders.md` — per-judge Civil Standing
  Case Management Orders and the Family Division Automatic Domestic
  Standing Order
- `references/mabcd-business-case-division.md` — Metro Atlanta Business
  Case Division intake and transfer
