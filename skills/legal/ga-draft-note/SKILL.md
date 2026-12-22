---
name: ga-draft-note
description: >
  This skill should be used to scaffold a Georgia scheduling document —
  a Notice of Hearing or the Rule Nisi presented for the judge's
  signature. Triggers include "notice of hearing Georgia", "rule nisi",
  "draft a rule nisi Georgia", "draft a notice of hearing for my
  motion", "set my motion for hearing Georgia", "Georgia hearing notice
  for a motion to compel". Produces the Notice of Hearing / Rule Nisi
  that identifies the underlying motion, the date, time, and place set
  by the court, and the certificate of service, explains how the
  Notice of Hearing pairs with the Rule Nisi the judge signs, and
  drafts the separate "Request for Oral Hearing" that USCR 6.3 requires
  for argument on a summary-judgment motion.
metadata:
  version: "0.3.2"
---

# Draft a Georgia Notice of Hearing / Rule Nisi

> **NOT LEGAL ADVICE.** This skill scaffolds a court document
> as a drafting aid. The user — not the skill — chooses the
> motion type, theory of relief, and strategy. Verify every
> rule, deadline, and citation against current law before
> filing. Pair with substantive review by counsel where stakes
> warrant.

Use this skill in addition to `ga-statewide-format` when a motion
requires a hearing date to be placed on the court's calendar.

**What USCR 6.3 actually says.** In Superior Court (and in State Court,
which uses USCR 6.3), civil motions are decided **without oral
hearing** unless the court orders otherwise; motions for new trial and
for judgment notwithstanding the verdict are the exceptions. Oral
argument on a **summary-judgment** motion is available on a separate
pleading bearing the case caption and titled **"Request for Oral
Hearing,"** filed with the motion or **not later than five days after
the time for response**. For any other motion, a hearing is held only
if the court orders one (a reading of "unless otherwise ordered by the
court"). USCR 6.4 governs motions to compel discovery and
says nothing about hearings; do not cite it for a Rule Nisi or a
hearing date. (Text checked against the official USCR PDF dated
2025-03-06; confirm the current text.)

**Rule Nisi and Notice of Hearing are practice documents.** No USCR
section requires them. Some judges set motions by their own calendar
or notice; others expect a proposed Rule Nisi. Follow the assigned
judge's procedure and any local rule (`ga-schedule-hearing`, the venue
skills). Three documents can be involved:

| Document | Who prepares / signs | Purpose | Authority |
|---|---|---|---|
| **Request for Oral Hearing** | Filer prepares, files and serves | Preserves oral argument on a summary-judgment motion | USCR 6.3 (deadline: with the motion or within 5 days after the response time) |
| **Notice of Hearing** | Filer prepares and serves | Notifies all parties of the date, time, and place of a hearing the court has set | Court or local practice; service under O.C.G.A. § 9-11-5; the motion and notice of hearing must be served at least 5 days before the hearing unless the Civil Practice Act or a court order fixes another period (§ 9-11-6(d)); a summary-judgment motion at least 30 days before (§ 9-11-56(c)) |
| **Rule Nisi** | Filer drafts; **judge signs** | The court's order setting the matter down and directing the parties to appear and show cause | Court or local practice |

The filer commonly prepares the **Rule Nisi** in proposed form and
submits it with the motion; the judge signs it, fixing the date. The
**Notice of Hearing** then transmits that date to the parties with a
certificate of service. (When the matter calls for the judge's signed
ruling rather than a scheduling order, see `ga-draft-order`.)

For an emergency, USCR 6.7 lets the assigned judge, on written notice
and good cause, shorten or waive time limits (not for summary
judgment) or **grant an immediate hearing** on any matter requiring
expedited procedure; the motion must explain the need in detail.

## Request for Oral Hearing scaffold (summary judgment, USCR 6.3)

```
                [Caption — see ga-statewide-format]

                    REQUEST FOR ORAL HEARING

[Movant / Respondent] requests oral hearing on [Party]'s Motion for
Summary Judgment, filed [date], under Uniform Superior Court Rule 6.3.

Respectfully submitted, this ___ day of __________, 20__.

                                        [Signature block as below]

                       CERTIFICATE OF SERVICE
[Date, method, recipients — per O.C.G.A. § 9-11-5]
```

File it as its own pleading, not inside the motion or brief, and file
it no later than five days after the response period ends. Check the
date with `ga-deadlines`.

## Standard Notice of Hearing scaffold

```
                [Caption — see ga-statewide-format,
                 per O.C.G.A. § 9-11-10(a)]

                       NOTICE OF HEARING

TO ALL PARTIES AND THEIR COUNSEL OF RECORD:

PLEASE TAKE NOTICE that [Movant]'s [Motion Title], filed [date], is
set for hearing before the above-styled Court as follows:

  Date:       [Date]
  Time:       [Time]
  Place:      [Courtroom number, courthouse name, county, address]
              [OR remote — platform, meeting ID, and password]
  Before:     The Honorable [Judge Name]
  Length:     [Estimated minutes]

Counsel and parties shall appear [in person / by videoconference] as
directed by the Court.

Respectfully submitted, this ___ day of __________, 20__.

                                        _____________________________
                                        [Name]
                                        [Address]
                                        [City, GA ZIP]
                                        [Phone]
                                        [Email]
                                        Pro Se
                                        [OR: Georgia Bar No. ______]

                       CERTIFICATE OF SERVICE
[Date, method, recipients — per O.C.G.A. § 9-11-5 and
ga-statewide-format]
```

## Proposed Rule Nisi scaffold (for the judge's signature)

```
                [Caption — see ga-statewide-format]

                          RULE NISI

The foregoing [Motion Title] having been filed and presented to the
Court, it is hereby ORDERED that the [opposing party] appear before
the undersigned on the ___ day of __________, 20__, at ____ __.m.,
in [Courtroom ___, courthouse name, county, address], to show cause,
if any there be, why the relief requested in the Motion should not be
granted.

SO ORDERED, this ___ day of __________, 20__.

                                        _____________________________
                                        Judge, [Superior / State] Court
                                        of [County] County
```

> The blanks in the Rule Nisi are filled and the order is signed **by
> the judge or chambers**, not by the filer. The filer submits it in
> proposed form.

## Filing checklist

- [ ] Caption matches the assigned court and county
- [ ] Notice of Hearing identifies the motion by title and filing date
- [ ] Date, time, and place fields present (or marked "to be set by the Court")
- [ ] Proposed Rule Nisi attached for the judge's signature, where the judge uses one
- [ ] Certificate of Service complete (O.C.G.A. § 9-11-5)
- [ ] Motion and notice served at least 5 days before the hearing unless the Act or an order fixes another period (O.C.G.A. § 9-11-6(d)); summary-judgment motion at least 30 days before (§ 9-11-56(c)); date computed with `ga-deadlines`
- [ ] Summary judgment: separate "Request for Oral Hearing" filed with the motion or within 5 days after the response time, if argument is wanted (USCR 6.3)
- [ ] Assigned judge's hearing procedure checked (calendar, notice, or Rule Nisi)
- [ ] Format check passes (`scripts/format-check.py`)
- [ ] Court orders on AI use checked for this court and judge (section below)

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For format: `ga-statewide-format`
- For the underlying motion: `ga-draft-motion`
- For the judge's substantive ruling: `ga-draft-order`
- For the scheduling protocol: `ga-schedule-hearing`
- For hearing preparation: `ga-hearings`
- For the venue overlay: `ga-fulton`, `ga-cobb`, `ga-gwinnett`,
  `ga-state-court`, `ga-magistrate`, `ga-county-courts`,
  `ga-family-court`
- For pre-filing QC: `ga-quality-check`, `ga-fact-check`
- For pro se conventions: `ga-pro-se`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/notice-of-hearing-template.md` — annotated template
- `references/rule-nisi-template.md` — proposed Rule Nisi for signature
