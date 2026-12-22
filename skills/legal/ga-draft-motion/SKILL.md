---
name: ga-draft-motion
description: >
  This skill should be used to scaffold a Georgia civil motion with
  its supporting brief. Triggers include "draft a Georgia motion",
  "write a motion to dismiss Georgia", "draft a Georgia motion to
  compel", "draft a motion for summary judgment Georgia", "draft a
  motion to set aside default Georgia", "draft a motion under O.C.G.A.
  § 9-11-56". Produces a motion plus supporting brief in the Georgia
  format, applying the pro-se drafting framework (clear relief, cite
  the rule or statute, state supporting facts, conclude with the
  signature block and required certificate of service). Composes with
  `ga-statewide-format` for the format baseline, `ga-draft-declaration`
  for sworn facts, `ga-draft-order` for the proposed order, and the
  relevant venue and subject-matter skills.
metadata:
  version: "0.3.2"
---

# Draft a Georgia Motion

> **NOT LEGAL ADVICE.** This skill scaffolds a court document
> as a drafting aid. The user — not the skill — chooses the
> motion type, theory of relief, and strategy. Verify every
> rule, deadline, and citation against current law before
> filing. Pair with substantive review by counsel where stakes
> warrant.

Use this skill to produce a motion plus supporting brief in Georgia
format. Georgia motion practice is governed by the Civil Practice Act
(O.C.G.A. Title 9, Ch. 11), the rule under which the motion is filed
(e.g., O.C.G.A. § 9-11-12(b)(6), § 9-11-56, § 9-11-37(a),
§ 9-11-55(b)), and the Uniform Superior Court Rules (USCR 6 governs
motion practice; the parallel Uniform State Court Rules apply in State
Court). Rule text below was checked against the official Uniform
Superior Court Rules PDF dated 2025-03-06 and the firm's rule snapshot
in `../ga-law-references/references/court-rules/`; confirm the current
text and the assigned judge's standing orders before filing.

## Motion practice under USCR 6

| Rule | What it requires |
|---|---|
| USCR 6.1 | Every pretrial motion (unless consented to by all parties) must include or be accompanied by **citations of supporting authorities** and, where unstipulated facts are relied on, **supporting affidavits or citations to the record**. A party who e-files a motion or response must **e-mail** the opposing parties and the assigned judge (or designee) contemporaneously, and no later than 24 hours after e-filing |
| USCR 6.2 | Response due **30 days after service** of the motion, unless the judge orders otherwise or law provides otherwise. **State Court Rule 6.2:** 30 days or the hearing date, whichever is sooner |
| USCR 6.3 | Motions are **decided without oral hearing** unless the court orders otherwise (motions for new trial and j.n.o.v. excepted). Oral argument on **summary judgment** is available on a separate pleading captioned in the case and titled **"Request for Oral Hearing,"** filed with the motion or **not later than five days after the time for response**. For other motions, a hearing is held only if the court orders one (a reading of "unless otherwise ordered by the court") |
| USCR 6.4 | Motions to compel: quote verbatim or attach each request at issue, state the objection or response claimed insufficient and the grounds, and give the reasons; before filing, **confer in good faith** and file a statement certifying the conference and that it failed (also applies to motions to quash and for protective order) |
| USCR 6.5 | Summary judgment: annex to the notice of motion a **separate, short and concise statement of each theory of recovery and of each material fact** as to which the movant contends there is no genuine issue. The response must include a separate statement of each material fact claimed to be genuinely disputed |
| USCR 6.6 | File summary-judgment motions early enough not to delay trial |
| USCR 6.7 | Emergency motions: on written notice and good cause the judge may shorten or waive time limits (not for summary judgment) or grant an immediate hearing on any matter requiring expedited procedure; the motion must explain in detail why |
| O.C.G.A. § 9-11-56(c) | Summary-judgment motion served **at least 30 days before the hearing** |

A **Rule Nisi** or **Notice of Hearing** is a practice document, not a
USCR 6 requirement; use one when the court or local practice calls for
it (see `ga-draft-note`, `ga-schedule-hearing`).

## Standard motion structure

```
                    [Caption — see ga-statewide-format,
                     per O.C.G.A. § 9-11-10(a): court, county,
                     title of action, file number, designation]

           [DOCUMENT TITLE IN ALL CAPS, e.g.,
       DEFENDANT'S MOTION TO DISMISS UNDER O.C.G.A. § 9-11-12(b)(6)]

COMES NOW [Movant], the [Plaintiff / Defendant] in the above-styled
action, [appearing pro se / by and through undersigned counsel], and
respectfully moves this Court for [specific relief], and in support
shows the Court as follows:

                       I. INTRODUCTION

[1-2 paragraph summary of the case, the relief sought, and the
grounds in headline form.]

                  II. STATEMENT OF FACTS

[Numbered factual paragraphs, each stating a single material fact
with a citation to the record — Affidavit ¶ X, Complaint ¶ X,
Exhibit X, or an admission in the pleadings.]

                       III. ARGUMENT AND CITATION OF AUTHORITY

A. [Headline of first argument]

[Lead with the rule or statute; state the controlling standard;
apply it to the facts; cite Georgia authority — Supreme Court of
Georgia and Court of Appeals of Georgia decisions.]

B. [Headline of second argument]

[...]

                       IV. CONCLUSION (PRAYER FOR RELIEF)

WHEREFORE, [Movant] respectfully prays that this Court [grant the
motion / grant the relief sought] and enter the attached proposed
Order.

Respectfully submitted, this ___ day of __________, 20__.

                                        _____________________________
                                        [Name]
                                        [Address]
                                        [City, GA ZIP]
                                        [Phone]
                                        [Email]
                                        Pro Se
                                        [OR: Georgia Bar No. ______,
                                         Attorney for ____  —
                                         O.C.G.A. § 9-11-11]

                   CERTIFICATE OF SERVICE
[Date, method, recipients — per O.C.G.A. § 9-11-5 and
ga-statewide-format]
```

## Signature and certificate requirements

- **Signature** — every motion must be signed (O.C.G.A. § 9-11-11). A
  pro se filer signs and adds name, address, phone, and email with the
  designation **Pro Se**. An attorney adds the **Georgia Bar No.**
- **Certificate of service** — subsequent papers are served and the
  service certified under O.C.G.A. § 9-11-5; place the certificate of
  service at the foot of the motion.
- **Request for Oral Hearing / Rule Nisi / Notice of Hearing** — on
  summary judgment, argument requires a separate "Request for Oral
  Hearing" (USCR 6.3). A Rule Nisi or Notice of Hearing is used where
  the court or local practice calls for one (see `ga-draft-note`).
- **Format defaults** — line numbering down the left margin and a
  footer "Page X of Y" are house defaults applied through
  `ga-statewide-format`; the Civil Practice Act and the Uniform Rules
  do not require line numbering.

## Common motion types

| Motion | Authority | Notes |
|---|---|---|
| Motion to Dismiss | O.C.G.A. § 9-11-12(b)(6) | Failure to state a claim |
| Motion for Summary Judgment | O.C.G.A. § 9-11-56; USCR 6.5 | Served at least 30 days before hearing; annex the USCR 6.5 statement of material facts; supporting affidavits must meet § 9-11-56(e) (`ga-draft-declaration`); *Lau's Corp. v. Haskins*, 261 Ga. 491 (1991) (movant may point to absence of evidence) |
| Motion to Compel | O.C.G.A. § 9-11-37(a); USCR 6.4 | Quote or attach each request and response at issue; certify the good-faith conference (USCR 6.4(B)) |
| Motion to Open Default (before final judgment) | O.C.G.A. § 9-11-55(b) | Open as of right within 15 days of default by filing defenses and paying costs (§ 9-11-55(a)); after that, the court's discretion for providential cause, excusable neglect, or a proper case, on a showing **made under oath** that sets up a meritorious defense, offers to plead instanter, and announces ready to proceed to trial. Draft the sworn showing with `ga-draft-declaration` |
| Motion to Set Aside a Default **Judgment** | O.C.G.A. § 9-11-60 | Different rule from § 9-11-55(b), which applies only before final judgment. See `ga-consumer-debt` for the routes after a final default judgment |
| Motion for Protective Order | O.C.G.A. § 9-11-26(c); USCR 6.4(B) | Discovery-shielding; the USCR 6.4(B) conference and certificate apply |
| Motion to Amend | O.C.G.A. § 9-11-15 | As of right before entry of the pretrial order |

## Argument structure — the pro-se drafting framework

1. **State the relief clearly** in the opening sentence.
2. **Cite the rule or statute** that grants the court power to award it.
3. **State the facts** that satisfy each element of the standard.
4. **Apply controlling Georgia case law** to those facts.
5. **Conclude** with the specific order sought.

A motion that hides the relief, buries the statute citation, or omits
a clear element-by-element factual showing is the kind of filing the
court will struggle to engage with.

## Filing checklist

- [ ] Caption matches the assigned court and county (O.C.G.A. § 9-11-10(a))
- [ ] Title in ALL CAPS centered between caption and body
- [ ] Citations of authority and record support included (USCR 6.1)
- [ ] Summary judgment: USCR 6.5 statement of material facts annexed; "Request for Oral Hearing" filed with the motion or within 5 days after the response time if argument is wanted (USCR 6.3)
- [ ] Discovery motion: USCR 6.4(B) conference certificate attached
- [ ] After e-filing: e-mail to opposing parties and the judge or designee within 24 hours (USCR 6.1)
- [ ] All cited rules and statutes correct (run `ga-fact-check`)
- [ ] Affirmative defenses and counter-arguments addressed
- [ ] Signature block complete (Pro Se / Georgia Bar No.)
- [ ] Certificate of Service complete (O.C.G.A. § 9-11-5)
- [ ] Rule Nisi / Notice of Hearing prepared if the court or local practice calls for one
- [ ] Proposed Order drafted as a **separate** document (`ga-draft-order`)
- [ ] Supporting Affidavit(s) drafted (`ga-draft-declaration`)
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
- For the supporting affidavit/declaration: `ga-draft-declaration`
- For the proposed order: `ga-draft-order`
- For setting the hearing: `ga-schedule-hearing`, `ga-draft-note`
- For the venue overlay: `ga-fulton`, `ga-cobb`, `ga-gwinnett`,
  `ga-state-court`, `ga-magistrate`, `ga-county-courts`,
  `ga-family-court`
- For subject matter: `ga-consumer-debt`, `ga-family-law`
- For pre-filing QC: `ga-quality-check`, `ga-fact-check`
- For deadline math: `ga-deadlines`
- For pro se conventions: `ga-pro-se`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/motion-template.md` — annotated template
- `references/uscr-6-motion-practice.md` — USCR 6 motion-practice notes
- `references/argument-structure.md` — pro-se drafting framework applied
