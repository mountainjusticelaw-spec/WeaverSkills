---
name: ga-draft-order
description: >
  This skill should be used to scaffold a Georgia proposed order for a
  judge's signature. Triggers include "proposed order Georgia", "draft
  an order for the judge", "draft a Georgia proposed order", "proposed
  order granting motion to compel Georgia", "default judgment order
  Georgia", "draft an order on summary judgment Georgia". Produces a
  proposed order with the caption replicated, recitals and findings,
  numbered "IT IS HEREBY ORDERED" decretal paragraphs mirroring the
  relief sought in the underlying motion, and a judge-signature line;
  flags that a judgment is entered only when the signed judgment is
  filed with the completed civil case disposition form (O.C.G.A.
  § 9-11-58(b)), and covers the default-judgment, summary-judgment
  and appealability language a Georgia order needs.
metadata:
  version: "0.3.2"
---

# Draft a Georgia Proposed Order

> **NOT LEGAL ADVICE.** This skill scaffolds a court document
> as a drafting aid. The user — not the skill — chooses the
> findings, the relief, and the form of the order. Only a
> judge signs an order; this skill prepares the proposed form
> for the judge's consideration. Verify every rule, deadline,
> and citation against current law before filing. Pair with
> substantive review by counsel where stakes warrant.

Use this skill in addition to `ga-statewide-format` when a motion or
stipulation calls for a **proposed order** the judge can sign. The
proposed order replicates the caption (O.C.G.A. § 9-11-10(a)), recites
the matter before the court, states the findings, and sets out the
decretal paragraphs. A judgment is entered only when it is **signed by
the judge and filed with the clerk together with the fully completed
civil case disposition form** (O.C.G.A. § 9-11-58(b)); the clerk does
not enter it until the form is filed.

## Cardinal rule — the proposed order mirrors the motion

The order's relief should **mirror exactly** the relief requested in
the motion. Two failure modes:

- **Over-reaching**: ordering something the motion did not request —
  judges strike or modify these.
- **Under-reaching**: omitting something the motion requested.

Cross-check the prayer for relief in the motion (`WHEREFORE…`) against
the order's decretal paragraphs (`IT IS HEREBY ORDERED…`) one item at a
time.

## Standard proposed-order structure

```
                [Caption — exactly matching the motion,
                 per O.C.G.A. § 9-11-10(a)]

           [DOCUMENT TITLE: ORDER ON DEFENDANT'S
              MOTION TO COMPEL DISCOVERY]

This matter comes before the Court on [Movant]'s [Motion Title] (the
"Motion"), filed [date]. The Court, having reviewed the Motion, any
response and reply, the supporting affidavits and exhibits, and the
record, FINDS as follows:

1. [Finding 1 — e.g., "Defendant timely served Plaintiff with its
   First Interrogatories and Requests for Production on [date]."]

2. [Finding 2 — e.g., "Plaintiff did not timely respond to
   Interrogatories Nos. 3, 5, and 7 or Requests for Production Nos. 2
   and 8 within the time allowed by O.C.G.A. § 9-11-33 and § 9-11-34."]

3. [Finding 3 — additional findings as needed.]

The Court CONCLUDES that good cause exists to grant the Motion.

IT IS HEREBY ORDERED that:

(a) [Movant]'s Motion to Compel Discovery is GRANTED.

(b) Plaintiff shall serve, within [14] days of entry of this Order,
    full and complete responses to Defendant's Interrogatories Nos. 3,
    5, and 7 and Requests for Production Nos. 2 and 8, without
    objection.

(c) [Only if the motion asked for them: Plaintiff shall pay Defendant
    $______ as the reasonable expenses, including attorney's fees,
    incurred in obtaining this Order (O.C.G.A. § 9-11-37(a)(4)(A)).]

(d) [Additional decretal paragraphs as needed.]

SO ORDERED, this ___ day of __________, 20__.

                                        _____________________________
                                        Judge, [Superior / State] Court
                                        of [County] County
```

## Findings vs. ordering — keep them separate

Georgia judges expect a clear separation between **factual findings**
(numbered, neutrally stated) and the **decretal paragraphs** (the
lettered or numbered list of specific commands). Conflating the two
makes it harder for the judge to delete a finding without invalidating
a command.

Findings are a drafting choice on motions, not a requirement: O.C.G.A.
§ 9-11-52 (findings of fact and conclusions of law) does not apply to
motions except as provided in § 9-11-41(b) (§ 9-11-52(b)). On a
summary-judgment motion, do not have the court "find" facts that are
disputed; see the next section.

## Summary-judgment order

Summary judgment turns on whether the record shows **no genuine issue
as to any material fact** and that the movant is entitled to judgment
as a matter of law (O.C.G.A. § 9-11-56(c)). The proposed order should
say that, issue by issue, rather than resolve a factual dispute:

```
The Court, having considered the Motion, the response, the statements
of material facts filed under USCR 6.5, and the record, CONCLUDES that
there is no genuine issue as to any material fact on [Count I /
the issue of liability] and that [Movant] is entitled to judgment as a
matter of law on [that count / issue]. O.C.G.A. § 9-11-56(c).

IT IS HEREBY ORDERED that [Movant]'s Motion for Summary Judgment is
GRANTED as to [Count I] [and DENIED as to Count II].
```

- **Partial grant.** Where judgment is not rendered on the whole case,
  § 9-11-56(d) has the court specify the facts that appear without
  substantial controversy; list them as such, not as "findings."
- **Fewer than all claims or parties.** A final judgment on fewer than
  all claims or parties requires "an express determination that there
  is no just reason for delay" and "an express direction for the entry
  of judgment" (§ 9-11-54(b)). Put both in the decretal paragraphs if
  the motion asked for a final judgment on part of the case.
- **Appeal.** An order granting summary judgment on any issue or as to
  any party is subject to review by appeal; an order denying it is
  reviewable under § 5-6-34(b) (§ 9-11-56(h)). A § 5-6-34(b)
  certificate of immediate review must be entered **within ten days of
  entry of the order**, and the application to the appellate court is
  due within ten days after the certificate is granted. A party who
  wants interlocutory review should ask for the certificate in, or
  promptly after, the proposed order; calendar both ten-day periods
  with `ga-deadlines`.

## Default judgment order

A case not answered in time is in default automatically; the defendant
may open it as of right within 15 days by filing defenses and paying
costs. Only **after** that 15-day period may the plaintiff take a
default judgment (O.C.G.A. § 9-11-55(a)). Three points decide what the
order may say:

- **Liquidated or unliquidated.** On a liquidated claim (an open
  account counts as liquidated), judgment is entered as if every
  allegation were proved. If the action is ex delicto or the damages
  are unliquidated, the plaintiff must **introduce evidence of the
  damages** before the court, and the defendant may contest them; if
  the defaulting defendant placed damages in issue by a pleading,
  either party may demand a jury trial on damages (§ 9-11-55(a)). Do not let the proposed order award an
  unliquidated sum on the pleadings alone.
- **Servicemembers Civil Relief Act.** Before entering judgment for a
  plaintiff against a defendant who has not appeared, the court must
  require an affidavit stating whether the defendant is in military
  service (50 U.S.C. § 3931(b)(1)). File it with the motion and recite
  it.
- **Opening is not the same as setting aside.** Before final judgment
  a default is opened under § 9-11-55(b); once judgment is entered, the
  remedy is a motion to set aside under § 9-11-60 (see
  `ga-draft-motion`).

```
This matter comes before the Court on Plaintiff's motion for default
judgment. The Court FINDS:

1. Defendant was served with the Summons and Complaint on [date] per
   the return of service filed [date].

2. Defendant failed to answer within the time allowed by O.C.G.A.
   § 9-11-12(a); the case became in default under O.C.G.A.
   § 9-11-55(a), and the default was not opened within the 15 days
   that followed.

3. Plaintiff filed an affidavit under 50 U.S.C. § 3931(b)(1) stating
   [that Defendant is not in military service] [that Plaintiff is
   unable to determine whether Defendant is in military service].
   [A statement under penalty of perjury may serve, § 3931(b)(4). If
   the defendant is in service, the court may not enter judgment until
   it appoints an attorney for the defendant, § 3931(b)(2).]

4. [Liquidated claim:] Plaintiff is entitled to judgment in the amount
   of $______, consisting of [principal $____; interest $____; costs
   $____].
   [Unliquidated or ex delicto claim:] Having heard evidence on
   damages on [date], the Court finds that Plaintiff's damages are
   $______.

IT IS HEREBY ORDERED that judgment is entered in favor of Plaintiff
and against Defendant in the amount of $______.
```

## Entry, signature, and effect — O.C.G.A. § 9-11-58

- **Only a judge signs and enters an order.** The filer submits the
  order in proposed form; the judge fills any remaining blanks, may
  strike portions the Court declines to grant, signs, and the clerk
  files it.
- Entry is the filing of the signed judgment **with the fully completed
  civil case disposition form**, and, unless the court otherwise
  directs, no judgment is effective for any purpose until entered; the
  clerk will not enter the judgment until the form is filed, and the form is filed by the prevailing
  party (or by the plaintiff if the case is settled or dismissed)
  (O.C.G.A. § 9-11-58(b)). Have the form ready with the proposed final
  judgment. Deadlines that run from "entry of judgment" run from that
  filing date, not the date the proposed order was submitted.
- The signature line should name the court and county:
  `Judge, [Superior / State] Court of [County] County`.

## Filing checklist

- [ ] Caption replicates the motion's caption exactly
- [ ] Findings are numbered, neutral, and separate from the decretal paragraphs
- [ ] Decretal paragraphs mirror the motion's prayer item-by-item
- [ ] Signature line names the court and county; dated blank left for the judge
- [ ] No relief beyond what the motion requested; expenses under § 9-11-37(a)(4) only if requested
- [ ] Summary-judgment order states "no genuine issue as to any material fact" rather than finding disputed facts; § 9-11-54(b) language if a partial final judgment is sought
- [ ] Default judgment: 15-day opening period expired; damages evidence for an unliquidated or ex delicto claim; 50 U.S.C. § 3931 military-service affidavit filed
- [ ] Final judgment: civil case disposition form completed for filing (§ 9-11-58(b))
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
- For the supporting motion: `ga-draft-motion`
- For the supporting affidavit: `ga-draft-declaration`
- For the post-hearing signed-order workflow: `ga-submit-order`
- For the venue overlay: `ga-fulton`, `ga-cobb`, `ga-gwinnett`,
  `ga-state-court`, `ga-magistrate`, `ga-county-courts`,
  `ga-family-court`
- For post-judgment specifics: `ga-post-judgment`
- For family-law decrees: `ga-family-law`
- For pre-filing QC: `ga-quality-check`, `ga-fact-check`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/proposed-order-template.md` — annotated template
- `references/default-judgment-order.md` — default-judgment findings variant
- `references/findings-vs-order.md` — separation conventions
