---
name: ga-file-packet
description: >
  This skill should be used when assembling and filing a complete
  Georgia court motion or pleading packet. Triggers include "assemble
  my Georgia filing", "how do I e-file in Georgia", "what do I need to
  file a complaint", "PeachCourt vs Odyssey", "eFileGA", "Georgia
  filing checklist", "file a new civil action in Georgia", "Fulton
  e-filing", "what documents to start a Georgia lawsuit". Identifies
  the filing court and its e-filing platform (Odyssey eFileGA for
  Fulton and Gwinnett, PeachCourt or Tyler for Cobb; the county map at
  georgiacourts.gov/efile-court-records), who must e-file (O.C.G.A.
  § 15-6-11; self-represented parties may file in person), the
  documents a new civil action needs (complaint, summons, civil case
  filing form under § 9-11-3(b), filing fee or § 9-15-2 pauper's
  affidavit, return of service), USCR 36.16 e-filing, service of
  process under § 9-11-4, and for domestic cases the standing orders,
  financial affidavit and Child Support Worksheet. Provides a
  pre-flight checklist.
metadata:
  version: "0.3.3"
---

# Assemble a Georgia Court Filing Packet

> **NOT LEGAL ADVICE.** This skill is a procedural and drafting aid,
> not legal advice. Verify current rules, deadlines, and
> venue-specific practices before filing. Pair with substantive review
> by counsel where stakes warrant.

Use this skill when ready to **submit** a Georgia court filing —
whether starting a new civil action or filing into an existing case.

## Step 1 — Identify the court and its e-filing platform

> **WeaverSkills note (verified 2026-11-17 against court and clerk websites).** Fulton Superior Court assigns civil e-filing to Tyler's Odyssey eFileGA (standing order filed Sept. 2, 2025); the statewide e-file chart lists PeachCourt as also available for Fulton Superior and State. Cobb Superior has used PeachCourt since Oct. 1, 2018 and added Tyler as a second option on July 13, 2026. Gwinnett State and Superior civil e-filing is mandatory through Odyssey eFileGA (Magistrate optional). Where this skill says otherwise, this note controls. Confirm the current platform at georgiacourts.gov/efile-court-records before filing.


**Who must e-file.** O.C.G.A. § 15-6-11(b)(1): on and after
January 1, 2019, pleadings and papers "filed by an attorney" in a
civil case in superior court shall be filed electronically. The
mandate is on attorneys: a filing "made physically at the courthouse
by … an individual who is not an attorney" is excepted
(§ 15-6-11(b)(3)(B)), so a self-represented party may file at the
clerk's office in person even where lawyers must e-file. The statute
requires a public access terminal in the clerk's office only for an
attorney or the attorney's designee filing in person; it is silent on
how the clerk takes a non-attorney's filing, so ask the clerk whether
it takes paper or directs filers to a terminal. A pauper's affidavit
is also outside the mandate (§ 15-6-11(b)(3)(A)(i)). For State and
Magistrate Court, check the clerk's e-filing rules. Electronic filing
mechanics are in **USCR 36.16** ("Electronic Filing") and the court's
own e-filing rules.

The e-filing **platform** is **county-dependent** (per the note
above, as of 2026-11-17):

| County | Platform | Notes |
|---|---|---|
| **Fulton** | Odyssey eFileGA (Tyler) for Superior civil, by standing order of Sept. 2, 2025 | The statewide chart also lists PeachCourt for Fulton Superior and State; confirm before filing |
| **Cobb** | PeachCourt (since Oct. 1, 2018); Tyler added as a second option on July 13, 2026 | Superior civil |
| **Gwinnett** | Odyssey eFileGA (Tyler) | All State and Superior civil; Magistrate optional |

For every other county, check the official map at
**georgiacourts.gov/efile-court-records** before filing — do not assume
PeachCourt or Odyssey covers a given county.

Confirm the **court layer** is right before filing: Superior (general
jurisdiction; exclusive over divorce, equity, title to land,
felonies), State (civil of any amount except the Superior-exclusive
subjects), or Magistrate ($15,000 cap for cases filed through December 31, 2026,
$25,000 for cases filed on or after January 1, 2027, § 15-10-2(a)(5)
as amended by HB 999 (2026), Act 707, §§ 3 and 4(b); garnishment
within the cap; dispossessory under § 15-10-2(a)(6), where the cap
does not limit the rent judgment, *Atlanta J's, Inc. v. Houston Foods,
Inc.*, 237 Ga. App. 415 (1999), decided under the earlier $5,000 cap;
check later treatment before relying on it). See `ga-state-court`, `ga-magistrate`,
and the venue skills.

## Step 2 — Assemble a new civil action

A new civil action filed in Superior or State Court typically needs:

| # | Document | Notes |
|---|----------|-------|
| 1 | **Complaint** | O.C.G.A. § 9-11-10 caption + numbered paragraphs; § 9-11-8 short-and-plain statement |
| 2 | **Summons** | Issued by the clerk; some portals generate it |
| 3 | **Civil case filing form** | Superior and State Court: "the plaintiff shall file the appropriate civil case filing form with the clerk" with the complaint (O.C.G.A. § 9-11-3(b)); an inaccurate form is not a ground to dismiss |
| 4 | **Filing fee** — or **§ 9-15-2 pauper's affidavit** | File the affidavit of indigence **with** the complaint if seeking a fee waiver (see `ga-pro-se`) |
| 5 | **Return of service form** | The sheriff's entry of service, or the affidavit of a private or certified process server (§ 9-11-4(h)) |

Which of these the portal generates (summons, filing form, sheriff's
entry) differs by county and platform; check the portal's prompts and
the clerk's instructions rather than assuming.

## Step 3 — E-filing mechanics (USCR 36.16)

1. Log in to the county's platform (register a free account if needed;
   pro se filers can register).
2. Start a new case (initial filing) or search the existing case by
   number or party name (subsequent filing).
3. Select the **filing/document type** for each component from the
   portal menu.
4. Upload each component as a separate PDF (or let the portal generate
   the auto-forms).
5. Pay the filing fee by card, or attach the **§ 9-15-2 pauper's
   affidavit** for a fee waiver.
6. Submit and keep the portal's confirmation. An e-filed paper is
   "deemed filed as of the time of its receipt by the electronic
   filing service provider" (§ 15-6-11(e), as read by the 2026-12-07
   reviewer). Watch for a clerk's rejection notice and fix and refile
   promptly if one comes.

Signature and format conventions for e-filed papers (for example an
"/s/ Name" signature) are set by USCR 36.16, the e-filing provider's
terms and the court's own e-filing rules; this skill has not checked
their text, so confirm the accepted signature form with the clerk.
A self-represented party filing paper at the counter signs by hand.

## Step 4 — Service of process (O.C.G.A. § 9-11-4)

Filing is **not** service. After the clerk issues the summons:

- **Service of process** of the summons + complaint follows **O.C.G.A.
  § 9-11-4** — personal service (§ 9-11-4(e)), service on a
  registered agent, the methods in § 9-11-4(f) (including publication
  by court order), or a **waiver of service** requested under
  **§ 9-11-4(d)** (the defendant who returns it in time has 60 days
  from the request to answer). § 9-11-4.1 is the
  **certified process server** statute, not waiver.
- **Who serves (§ 9-11-4(c)):** the sheriff of the county where the
  action is brought or where the defendant is found (or a deputy); the
  court's marshal or sheriff; a U.S. citizen specially appointed by
  the court; a non-party at least 18 appointed by the court as a
  process server or permanent process server; or a **certified process
  server** (§ 9-11-4.1). A party does not serve the party's own
  summons.
- **Proof of service within five business days (§ 9-11-4(h)).** The
  sheriff files an entry or certificate; any other server files an
  affidavit stating the date, place and manner of service. If proof is
  not filed within five business days, the defendant's time to answer
  does not start until it is filed.
- **Service of subsequent papers** follows **O.C.G.A. § 9-11-5**;
  e-filing through the portal generally e-serves other registered
  parties, and every paper carries a **certificate of service**.

## Step 5 — Domestic cases: standing orders + required forms

In divorce, custody, and related domestic actions (Superior Court
exclusively):

- **Standing orders.** Many circuits (upstream names Fulton, Cobb, and
  Gwinnett; not re-checked) issue a domestic-relations standing order
  with each new case. These typically restrain asset disposal outside
  the ordinary course, harassment, insurance changes, and removing the
  child, and the court may order a parenting seminar (USCR 24.8).
  Read the order that issues in the case — violation can be contempt.
  See `ga-family-law` and `ga-family-court`.
- **Financial affidavit (USCR 24.2)** — in actions for child support,
  alimony, equitable division, modification, or fees, each party
  **serves** the statewide affidavit on the other at least **5 days
  before any temporary or final hearing** (and before mediation) and
  **files a certificate of service**, not the affidavit; the original
  is handed up at the hearing. Not required where a complete
  settlement agreement or consent order resolves everything but the
  divorce, unless the court orders it. Details in `ga-family-court`.
- **Child Support Worksheet** — where child support is at issue, the
  Georgia Child Support Commission worksheet and schedules are served
  with the financial affidavit (USCR 24.2), or in a settled case
  attached to the proposed final judgment; see `ga-family-law`. A
  local standing order may set earlier exchange dates.

## Pre-flight checklist

| Check | Done |
|-------|------|
| Correct court layer confirmed (Superior / State / Magistrate) | ☐ |
| Correct county e-filing platform identified (map checked) | ☐ |
| All packet documents drafted and reviewed | ☐ |
| `scripts/format-check.py` passes on each `.docx` | ☐ |
| `ga-quality-check` pre-filing review complete | ☐ |
| `ga-fact-check` citation audit complete (high-stakes) | ☐ |
| Complaint + Summons + civil case filing form (§ 9-11-3(b)) ready | ☐ |
| Filing fee available **or** § 9-15-2 pauper's affidavit attached | ☐ |
| Service arranged under § 9-11-4(c) (or waiver requested under § 9-11-4(d)); proof filed within 5 business days (§ 9-11-4(h)) | ☐ |
| Caption matches across all documents (court, county, file number) | ☐ |
| Certificate of service shows method, date, recipients (§ 9-11-5) | ☐ |
| Domestic only: financial affidavit + Child Support Worksheet ready to serve 5 days before any hearing; certificate of service to file (USCR 24.2) | ☐ |
| Domestic only: standing order(s) reviewed | ☐ |
| Court orders on AI use checked for this court and judge (section below) | ☐ |

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For statewide format: `ga-statewide-format`
- For drafting each component: `ga-draft-motion`,
  `ga-draft-declaration`, `ga-draft-order`, `ga-draft-note`
- For pre-filing review: `ga-quality-check`, `ga-fact-check`
- For deadline computation: `ga-deadlines`
- For court-specific filing channels: `ga-fulton`, `ga-cobb`,
  `ga-gwinnett`, `ga-state-court`, `ga-magistrate`, `ga-county-courts`
- For pro se filers and fee waivers: `ga-pro-se`
- For post-filing scheduling: `ga-schedule-hearing`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/efiling-platforms.md` — PeachCourt vs. Odyssey eFileGA
  by county, USCR 36 mechanics
- `references/new-action-components.md` — complaint, summons, case
  initiation/disclosure, fee/pauper's affidavit, entry of service
- `references/service-of-process.md` — O.C.G.A. § 9-11-4 methods,
  § 9-11-4.1 certified process servers, and the return of service
