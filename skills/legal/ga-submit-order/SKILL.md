---
name: ga-submit-order
description: >
  This skill should be used after a Georgia hearing, when the judge
  has ruled and a party needs to submit a proposed order for
  signature, or when the court directs a party to draft the order.
  Triggers include "submit a proposed order Georgia", "judge signed
  my order", "transmit order to chambers", "Georgia post-hearing
  order", "draft the order after hearing Georgia". In Georgia an order
  is entered when it is signed by the judge and filed with the clerk
  (O.C.G.A. § 9-11-58(b); a final judgment also needs the civil case
  disposition form). Covers preparing the
  proposed order to conform to the court's oral ruling, transmitting
  it to chambers (e-filing, lead sheet, or Word copy to the staff
  attorney per local practice), circulating to opposing counsel "as to
  form" where required, the certificate of service, and confirming the
  signed and entered order.
metadata:
  version: "0.3.1"
---

# Post-Hearing Order Submission (Georgia)

> **NOT LEGAL ADVICE.** This skill is a procedural and
> drafting aid, not legal advice. Verify current rules,
> deadlines, and venue-specific practices before filing.
> Pair with substantive review by counsel where stakes
> warrant.

Use this skill after a Georgia court hearing when:

1. The judge **ruled from the bench** and directed a party to draft
   the order; or
2. The court issued a ruling and directed the prevailing party to
   submit a proposed order; or
3. The parties **agreed** to a result and need to memorialize it.

## Entry of an order in Georgia — O.C.G.A. § 9-11-58

In Georgia, an order or judgment must be **in writing, signed by the
judge and filed with the clerk** (O.C.G.A. § 9-11-58(a)), and "unless
the court otherwise directs, no judgment shall be effective for any
purpose until the entry of the same" (§ 9-11-58(b)). An oral ruling
from the bench is **not yet a judgment**: it cannot be appealed, and
as a rule it cannot be enforced, until it is written, signed and
filed (*Huffman v. Armenia*, 284 Ga. App. 822 (2007): contempt of an
oral TRO not yet reduced to writing was error). Do not tell a party
that compliance can wait for the new order, though. An existing
written order may already require the conduct, and an oral directive
that carries out that order can support contempt (*Chatfield v.
Adkins-Chatfield*, 282 Ga. 190 (2007)); the court may also direct that
a ruling take effect at once. Check the earlier orders before
advising. The proposed order you submit is not operative until the
judge signs it and it is filed.

**Final judgments: the civil case disposition form.** Under
§ 9-11-58(b), entry of a judgment is the filing of the signed judgment
"with the fully completed civil case disposition form", and "the
entry of the judgment shall not be made by the clerk of the court
until the civil case disposition form is filed." The form (in the
Judicial Council's format) is filed by the **prevailing party**, or by
the **plaintiff** if the case is settled, dismissed or otherwise
disposed of without a prevailing party; it must not disclose the
amount of a sealed or confidential settlement. USCR 36.10 likewise
has the clerk file judgments, settlements and dismissals only with
the form. The requirement does not apply to dispossessory actions
(Title 44, Chapter 7, Article 3). **Have the form ready with any
proposed final judgment** you are asked to prepare.

**Which date starts the clocks.** For appeals, "the filing with the
clerk of a judgment, signed by the judge, constitutes the entry of a
judgment" (O.C.G.A. § 5-6-31), and the general rule is a notice of
appeal within 30 days after entry (§ 5-6-38(a)). Cautions before
counting:

- **Dispossessory judgments: 7 days, not 30.** In a dispossessory
  action the notice of appeal (or petition for review) must be filed
  with the trial court clerk "within seven days after the date the
  judgment was entered" (O.C.G.A. § 44-7-56(b)(1)); see
  `ga-hearings`.
- **A motion for new trial or JNOV moves the 30-day clock only if it
  is a proper vehicle for that ruling.** After a summary judgment it
  is not: "A motion for new trial is not the proper vehicle to obtain
  a re-examination of the grant of a summary judgment and a motion so
  filed has no validity and will not extend the filing date of a
  notice of appeal" (*Debter v. Stephens*, 297 Ga. 652 (2015)). After
  a summary judgment, or any ruling without a trial, count from entry
  of the judgment itself.
- **Some judgments need an application for discretionary appeal**,
  not a notice of appeal (for example, many money judgments of
  $10,000 or less; § 5-6-35).

Verify which route and which period apply before counting. The Court of Appeals has held that
the disposition-form requirement does not move that date: the
§ 9-15-14 fee-motion period ran from the § 5-6-31 filing, not from
the later filing of the form (*Horesh v. DeKinder*, 295 Ga. App. 826
(2009); see also *GMC Group, Inc. v. Harsco Corp.*, 293 Ga. App. 707
(2008)). So, as the conservative counting date, calendar
post-judgment deadlines from the date the signed judgment was filed,
and never wait for the form before counting. Use `ga-deadlines` for the arithmetic.

## Cardinal rule — conform the order to the ruling

The proposed order must reflect **exactly** what the judge ruled. If
the oral ruling is ambiguous:

- **Listen to the record** (court recording or reporter; obtain
  through the clerk).
- **Confer with opposing counsel** on the proper wording.
- **Do not embellish** — if the court did not address a sub-issue, do
  not slip a finding into the order.

## Standard post-hearing workflow

1. **Promptly** (per the court's directive, or within a few days)
   prepare the proposed order in `.docx`. Use `ga-draft-order` for the
   structure. Under the preparer's signature line, type the preparer's
   name, Georgia Bar number (a self-represented party omits it),
   address, telephone, fax and email: USCR 36.4 requires this on "all
   proposed judgments and orders". Keep the judge's signature on a
   page with text of the order; if it must stand alone, that page has
   to identify the parties, case number and document (USCR 36.4). For
   a final judgment, also prepare the civil case disposition form
   (above).
2. **Circulate to opposing counsel "as to form"** where the assigned
   judge's standing order or local practice requires it — opposing
   counsel approves that the language reflects the ruling (not the
   substance) before submission.
3. **Transmit the proposed order to chambers** by the method local
   practice requires: e-file the proposed order, attach a lead sheet,
   and/or email a Word copy to the assigned judge's **staff attorney**
   so chambers can edit and route it for signature.
4. **The judge signs** the order.
5. **The clerk files (enters) the order** under O.C.G.A. § 9-11-58 —
   this is the operative event.
6. **Serve all parties** with a certificate of service under O.C.G.A.
   § 9-11-5; registered e-filers are served through the system, any
   party not on the system by mail or hand delivery.

## Transmittal cover email — Word copy to staff attorney

Copy every other party or counsel of record, by mail if a party has no
email address. Do not send a proposed order to chambers without
copying the other side: judges "shall neither initiate nor consider ex
parte communications by interested parties or their attorneys" (USCR
4.1).

**Before anything is sent.** Transmitting a proposed order to the
court or emailing other parties is an outward communication. A
drafting agent prepares the order, the email and the certificate of
service and presents them for the user's review; it does not send,
file or e-file anything itself. In the owner's office, only the owner
can approve sending or filing each such item; a staff instruction, a
standing or relayed approval, an approval given for a different item,
or silence does not count, and a changed item needs a new approval.

```
To:      [Staff Attorney / Chambers — assigned judge]
CC:      [Every other party or counsel of record]
Subject: Proposed Order — [Case Short Title], Case No. [Number]

Dear [Staff Attorney / Chambers]:

Pursuant to the Court's ruling at the [hearing date] hearing on
[Motion Title], I am submitting the attached proposed Order
reflecting the Court's ruling.

I circulated the proposed Order to [opposing counsel name] on
[date]. [Opposing counsel] [has approved it as to form / objects
on the following grounds: ...].

A Word-format copy is attached; the proposed Order [has been / will
be] e-filed under the case today.

Please let me know if any revisions are required before signature.

Respectfully,
[Name]
[Georgia Bar No. or "Pro Se"]
[Phone]
[Email]
```

## "As to form" approval

Where the judge requires it, opposing counsel signs or initials at
the foot of the proposed order:

```
                                   SO ORDERED, this ____ day of
                                   __________, 20__.

                                   ___________________________
                                   Judge, [Superior / State] Court
                                   [Circuit] Judicial Circuit

Prepared and presented by:

___________________________
[Preparer Name]
Georgia Bar No. ###### [omit if pro se]
[Address]
Tel: [###-###-####]   Fax: [###-###-####]
Email: [address]
Attorney for [Party] [or "Pro Se"]

APPROVED AS TO FORM:

___________________________
[Opposing Counsel Name]
Georgia Bar No. ######
Attorney for [Party]
```

The "Prepared and presented by" block is what USCR 36.4 requires on
every proposed order (name, bar number, address, telephone, fax and
email of the preparer).

"As to form" means opposing counsel agrees the language **reflects
the ruling**, not that opposing counsel agrees with the substance of
the ruling. If opposing counsel objects on substance but agrees on
form, say so explicitly in the transmittal email.

## After the order is entered

Once the judge signs and the clerk files (enters) the order:

1. **Download the entered order** from the e-filing docket.
2. **Verify it matches** the proposed order — judges sometimes
   interlineate changes before signing.
3. **Calendar any deadlines** the order imposes (e.g., "Defendant
   shall serve supplemental responses within 14 days") and note that
   appeal clocks run, and other post-judgment clocks are safest
   counted, from the date the signed order was filed (O.C.G.A.
   § 5-6-31; see "Which date starts the clocks" above).
4. **Serve all parties** with a certificate of service; mail any
   party not on the e-filing system.
5. **Final judgment:** confirm the civil case disposition form was
   filed (if you were the prevailing party, or the plaintiff in a
   settled or dismissed case, it was yours to file); the clerk will not
   enter the judgment without it.
6. **Track compliance** — if the other side does not comply, prepare
   the next step (motion to compel, motion for contempt, motion to
   enforce judgment).

## Special case — orders following a bench trial or evidentiary hearing

Orders after a bench trial or evidentiary hearing typically include
**findings of fact and conclusions of law** under **O.C.G.A.
§ 9-11-52**. Draft them carefully:

- **Findings of fact** — numbered, neutrally stated, each supported
  by record evidence.
- **Conclusions of law** — separately numbered, citing the
  controlling rule or statute.
- **Order / decree** — the actual disposition.

The court is not bound by either party's proposed findings, but
well-drafted findings make it easier for the judge to adopt them.

## Special case — family-law final orders

A final divorce or other domestic order is a Superior Court judgment.
Confirm the order resolves every required issue (equitable division,
support, custody/parenting time, and child support with the worksheet
attached) and that all pre-judgment standing-order filings are on
file before the court enters the decree.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For drafting the proposed order: `ga-draft-order`
- For drafting any accompanying notice: `ga-draft-note`
- For getting the order before the court / chambers channels:
  `ga-fulton`, `ga-cobb`, `ga-gwinnett`
- For hearing prep and the oral ruling itself: `ga-hearings`
- For getting the matter heard in the first place:
  `ga-schedule-hearing`
- For deadlines that run from entry: `ga-deadlines`
- For format: `ga-statewide-format`
- For e-filing the entered order: `ga-file-packet`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/post-hearing-protocol.md` — entry under O.C.G.A.
  § 9-11-58 and chambers transmittal
- `references/proposed-order-transmittal.md` — Word copy / lead sheet
  to staff attorney; "as to form" circulation
- `references/findings-of-fact-conclusions-of-law.md`
