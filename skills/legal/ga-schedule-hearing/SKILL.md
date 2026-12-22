---
name: ga-schedule-hearing
description: >
  This skill should be used when the user needs to get a motion heard
  in a Georgia court. Triggers include "set a hearing in Georgia",
  "rule nisi", "notice of hearing Georgia", "get my motion on the
  calendar", "schedule a hearing in Georgia", "reserve a hearing date
  Georgia". In Georgia, a party requests oral argument under USCR 6.3
  and the court sets the hearing by signing a Rule Nisi (a proposed
  order setting the date and time). This skill drafts
  the Rule Nisi and the Notice of Hearing, explains coordinating with
  the assigned judge's staff attorney or calendar clerk, covers
  service and e-filing of the rule nisi through PeachCourt or Odyssey
  eFileGA, and addresses family-case calendaring through the assigned
  division.
metadata:
  version: "0.3.1"
---

# Set a Hearing (Georgia)

> **NOT LEGAL ADVICE.** This skill is a procedural and
> drafting aid, not legal advice. Verify current rules,
> deadlines, and venue-specific practices before filing.
> Pair with substantive review by counsel where stakes
> warrant.

In Georgia civil practice, a hearing on a motion is obtained through
the **Rule Nisi** mechanism. A party requests oral argument under
**USCR 6.3**, and the court sets the hearing by signing a **Rule
Nisi** — a practice device: a proposed order, prepared by the movant
and presented to chambers, that fixes the date and time the judge
will hear the matter. This skill drafts that Rule Nisi and the
accompanying **Notice of Hearing**.

**A hearing is not automatic.** USCR 6.3: "Unless otherwise ordered by
the court, all motions in civil actions, including those for summary
judgment, shall be decided by the court without oral hearing, except
motions for new trial and motions for judgment notwithstanding the
verdict." Apart from motions for new trial and motions for judgment
notwithstanding the verdict, which the rule excepts, USCR 6.3 gives a
right to oral argument only on summary judgment, and only on a
separate pleading titled "Request for Oral Hearing" filed with the
motion or not later than five days after the time for response. For
other motions, unless a statute or the court's order requires a
hearing for that kind of motion (check before telling the user there
is none), the request asks the court to exercise its discretion; tell
the user the judge may rule on the papers without signing a Rule
Nisi. (Rule text: the USCR copy in
`../ga-law-references/references/court-rules/uniform-superior-court-rules.md`.)

> **WeaverSkills note (2026-11-17).** USCR 6.4 governs motions to compel discovery (see `../ga-law-references/references/court-rules/uniform-superior-court-rules.md`), not the setting of hearings. Do not cite USCR 6.4 as authority for a Rule Nisi or a hearing date. The Rule Nisi is a practice device used with a USCR 6.3 request for oral hearing; USCR 6.3 makes oral argument on summary judgment available on a separate written request filed with the motion or within five days after the response time. Confirm the assigned judge's procedure.

## The Rule Nisi — Georgia's hearing-setting device

A **Rule Nisi** ("rule unless") is a short proposed order. The movant
drafts it with a blank date/time, sends it to the assigned judge's
chambers, and the judge signs it with the date the court is available.
The signed Rule Nisi is then served on all parties and tells everyone
when and where to appear.

| Step | What happens |
|---|---|
| 1. File the motion | Stated with particularity under USCR 6.1 |
| 2. Request oral argument | Under USCR 6.3: for summary judgment, a timely separate "Request for Oral Hearing" makes oral argument a matter of right; for other motions the court decides whether to hear argument, unless a statute or order requires a hearing |
| 3. Draft the Rule Nisi | Proposed order setting hearing date/time/place; leave date/time blank or propose dates |
| 4. Coordinate with chambers | Get an available date from the judge's staff attorney / calendar clerk |
| 5. Judge signs the Rule Nisi | The court sets the hearing date |
| 6. Serve and file | Serve the signed Rule Nisi + Notice of Hearing on all parties; e-file; check the notice periods below before accepting a date |

## Notice periods — check before accepting a date

A date from chambers is only usable if the notice rules can still be
met. Count each period with `ga-deadlines` (O.C.G.A. § 1-3-1(d)(3)).

| What | Period | Source |
|---|---|---|
| Written motion and notice of its hearing | Served **not later than 5 days** before the hearing, unless the CPA or a court order fixes a different period | O.C.G.A. § 9-11-6(d) |
| Summary-judgment motion | Served **at least 30 days** before the hearing | O.C.G.A. § 9-11-56(c) |
| Temporary hearing in a domestic case | Notice of the date served on the adverse party **at least 15 days** before, unless the court orders otherwise | USCR 24.2 |
| Domestic financial affidavit (and child-support worksheet) | Served **at least 5 days** before any temporary or final hearing on support, alimony, property division or fees; in emergency actions, on or before the hearing date or as the court orders; not required where a complete separation agreement or consent order resolves all issues but divorce, unless the court orders | USCR 24.2 |

Serve the motion and the notice by a method § 9-11-5 allows.
If the date chambers offers is too close to meet a period, ask for a
later date or an order shortening time; do not serve late and hope.

## Coordinating with chambers

Hearing dates come from the **assigned judge's** chambers, not from a
self-service docket. Contact the judge's **staff attorney** or
**calendar clerk** to obtain an available date before finalizing the
Rule Nisi. Practice varies by judge and county:

- Some chambers want the proposed Rule Nisi emailed in Word so the
  staff attorney can insert the date and route it for signature.
- Some divisions publish a standing motions calendar and assign you a
  slot.
- In Fulton, check the assigned judge's **Civil Standing Case
  Management Order** for the chambers contact and the preferred
  method of requesting a setting.

**Agent behavior**: when drafting the request, fetch the assigned
judge's current chambers contact (staff attorney / calendar clerk)
from the county Superior or State Court website. **Do not cache or
guess chambers contacts** — they change at judicial rotation.

## Rule Nisi template

```
                          [Caption]

                          RULE NISI

The above-styled matter coming before the Court on [Movant]'s
[Motion Title], filed [date],

IT IS HEREBY ORDERED that a hearing on said Motion shall be held
before the Honorable [Judge Name] on the ____ day of __________,
20__, at ____ __.m., in Courtroom ____, [Courthouse Name and
Address], [City], Georgia.

All parties shall appear and show cause why the relief requested
should not be granted.

SO ORDERED, this ____ day of __________, 20__.

                                   ___________________________
                                   Judge, [Superior / State] Court
                                   [Circuit] Judicial Circuit
```

## Notice of Hearing template

After the judge signs the Rule Nisi, serve a **Notice of Hearing**
(Georgia terminology) on all parties:

```
                          [Caption]

                       NOTICE OF HEARING

TO: [All parties / counsel of record]

PLEASE TAKE NOTICE that [Movant]'s [Motion Title] is scheduled for
hearing before the Honorable [Judge Name] on [date] at [time] in
Courtroom [###], [Courthouse Name and Address], pursuant to the
Rule Nisi entered by the Court on [date].

This ____ day of __________, 20__.

                                   [Signature block]
                                   [Name]
                                   [Georgia Bar No. or "Pro Se"]
                                   [Address / Phone / Email]

                  [Certificate of Service]
```

## Service of the Rule Nisi and Notice

The signed Rule Nisi and the Notice of Hearing are subsequent papers
served under **O.C.G.A. § 9-11-5** with a **certificate of service**
at the foot. Registered e-filers are served through the e-filing
system; any party not on the e-filing system must be served by the
method the rules allow (mail, hand delivery). Confirm every party
receives actual notice of the date.

## E-filing the Rule Nisi

> **WeaverSkills note (verified 2026-11-17 against court and clerk websites).** Fulton Superior Court assigns civil e-filing to Tyler's Odyssey eFileGA (standing order filed Sept. 2, 2025); the statewide e-file chart lists PeachCourt as also available for Fulton Superior and State. Cobb Superior has used PeachCourt since Oct. 1, 2018 and added Tyler as a second option on July 13, 2026. Gwinnett State and Superior civil e-filing is mandatory through Odyssey eFileGA (Magistrate optional). Where this skill says otherwise, this note controls. Confirm the current platform at georgiacourts.gov/efile-court-records before filing.


Attorneys must e-file civil filings in superior court (O.C.G.A.
§ 15-6-11(b)(1)); a filer who is not an attorney may still file on
paper at the courthouse (§ 15-6-11(b)(3)(B)). Check the State Court
and county rule for the court in question. The e-filing platform is
county-dependent: use the platforms in the note above and confirm the
county's system at georgiacourts.gov/efile-court-records. Upload the
proposed Rule Nisi for chambers' signature per local practice, then
file the signed Rule Nisi and the Notice of Hearing under the case.

## Family-case calendaring

In divorce and other domestic matters (heard exclusively in Superior
Court), the case is assigned to a division and calendaring runs
through that **assigned division**. In Fulton, that is the dedicated
Family Division. Before the hearing, confirm the Domestic Relations
Financial Affidavit and, where child support is at issue, the Child
Support Worksheet were served on the other party at least 5 days
before the hearing (USCR 24.2, as captured in
`../ga-law-references/references/court-rules/uniform-superior-court-rules.md`),
and that notice of a temporary hearing date was served at least 15
days before it (USCR 24.2, unless the court orders otherwise), and
check the domestic standing order for any filing requirement.
Without them the court may decline to reach the merits. Verify the
current rule. Temporary
hearings in family cases are commonly set by Rule Nisi the same way.

## Hearing-length estimation guidance

These are rough planning estimates from the upstream package, not a
rule or a measured figure (Estimate); chambers' own time slots control.

| Motion type | Typical length |
|---|---|
| Motion to dismiss (O.C.G.A. § 9-11-12(b)(6)) | 30-60 min |
| Motion for summary judgment (O.C.G.A. § 9-11-56) | 60-90 min |
| Motion to compel (O.C.G.A. § 9-11-37) | 30 min |
| Motion to open default (O.C.G.A. § 9-11-55) | 30-60 min |
| Temporary hearing (family) | 30-90 min |
| Final hearing — uncontested divorce | 5-15 min |
| Permanent/final hearing — contested family | Half-day to full day |

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For drafting the underlying motion: `ga-draft-motion`
- For the Rule Nisi and the Notice of Hearing as orders/notices:
  `ga-draft-order`, `ga-draft-note`
- For hearing-day prep and protocol: `ga-hearings`
- For court-specific scheduling channels and e-filing system:
  `ga-fulton`, `ga-cobb`, `ga-gwinnett`
- For deadlines and timing: `ga-deadlines`
- For format: `ga-statewide-format`
- For assembling and filing the packet: `ga-file-packet`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/rule-nisi-template.md`
- `references/notice-of-hearing-template.md`
- `references/chambers-coordination.md` — staff-attorney / calendar-
  clerk contact and per-county e-filing
