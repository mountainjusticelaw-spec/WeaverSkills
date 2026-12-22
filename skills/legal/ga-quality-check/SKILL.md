---
name: ga-quality-check
description: >
  This skill should be used to QC, review, or validate a Georgia court
  document before filing. Triggers include "check my Georgia filing",
  "pre-filing review", "is my motion ready to file", "review my
  Georgia document", "validate this Georgia complaint", "audit my
  Georgia packet", "run a quality check on my Georgia filing". Runs a
  two-pass check: (1) format pass — the marketplace format baseline
  via scripts/format-check.py plus the O.C.G.A. § 9-11-10 caption,
  title, numbered paragraphs, signature block (Georgia Bar No. or
  "Pro Se" under § 9-11-11), certificate of service (§ 9-11-5),
  exhibits, and footer pagination; (2) content pass — required-
  component completeness, citation confirmation via ga-fact-check,
  deadline confirmation via ga-deadlines, and confirmation of the
  correct court and venue. Provides a pre-flight checklist.
metadata:
  version: "0.3.1"
---

# Georgia Pre-Filing Quality Check

> **NOT LEGAL ADVICE.** Formatting and quality checks verify the
> surface — they don't tell the user whether the underlying legal
> position is sound. Verify current rules before filing; pair with
> substantive review by counsel where stakes warrant.

Use this skill as the **last step** before filing any Georgia court
document. A format pass and a content pass (Passes 1 to 4 below), then
a pre-flight checklist.

> **WeaverSkills note (2026-11-17).** USCR 6.4 governs motions to compel discovery (see `../ga-law-references/references/court-rules/uniform-superior-court-rules.md`), not the setting of hearings. Do not cite USCR 6.4 as authority for a Rule Nisi or a hearing date. The Rule Nisi is a practice device used with a USCR 6.3 request for oral hearing; USCR 6.3 makes oral argument on summary judgment available on a separate written request filed with the motion or within five days after the response time. Confirm the assigned judge's procedure.

## Pass 1 — Format

For a `.docx` filing, run `scripts/format-check.py` first:

```
python3 scripts/format-check.py path/to/filing.docx
```

The **marketplace format baseline** is: US Letter paper; 1-inch
margins; 12-point body font in Times New Roman, Arial or a similar
serif; black ink only; double-spaced body; a footer with "Page X of Y",
the document title and the case number; and continuous line numbering
down the left margin.

The script checks only part of that baseline. Report each item by
how it was actually checked, never as "verified by the script" when
the script does not look at it:

| Item | What `format-check.py` does |
|---|---|
| Letter paper | FAIL unless 8.5" × 11" (WARN if landscape); reads the first section only |
| Margins | FAIL if any margin is under 1"; reads the first section only, so a later section with narrower margins is not checked |
| Body font size | FAIL if the most common size is under 12 pt; WARN if only some runs are smaller |
| Font family | PASS if any listed font (Times New Roman, Arial and a few serifs) appears anywhere, even if most text uses another font; WARN otherwise, never FAIL; reads only fonts set directly on text, not fonts set by a style |
| Black ink | WARN for up to five distinct color, highlight or shading values; FAIL only above five; reads only color set directly on text, so color that comes from a style (a default Word heading, for example) is not seen |
| Line spacing | FAIL if the most common body spacing is under **1.5**; it does not require double spacing. Paragraphs set to an exact or minimum height are left out of the count, so a mostly single-spaced document with a few double-spaced paragraphs can PASS; a WARN appears only when no paragraph uses ordinary spacing |
| Footer | FAIL without PAGE and NUMPAGES fields and some title text; it does **not** look for the case number |
| Line numbering | **Not checked** |

So after the script runs, check by hand: double spacing (a 1.5-spaced
body, or exact-height single spacing, can pass the script), the font
used for the body text, colors set by styles (headings, for example),
the case number in the footer, line numbering, margins in any later
section, and every WARN line (colored text can pass with only a WARN,
or with a PASS when the color comes from a style).

Resolve any **FAIL** before continuing. Georgia has **no single
statewide pleading-paper rule**; the baseline above is the default,
overridden only by an assigned judge's standing case-management order
(common in Fulton — see `ga-fulton`).

## Pass 1 supplemental — manual format checks (any source)

Whether the source is `.docx`, markdown, or text, verify the
**O.C.G.A. § 9-11-10** caption components manually:

- **Caption** (§ 9-11-10(a)) — name of the court, the county, the
  title of the action, and the file number; the complaint names all
  parties; later pleadings may name the first party on each side plus
  "et al."
- **Designation** of the pleading under § 9-11-7(a) (e.g.,
  "DEFENDANT'S ANSWER," "MOTION TO DISMISS")
- **Title** centered between caption and body
- **Numbered paragraphs** (§ 9-11-10(b)) — sequential, each limited so
  far as practicable to a single set of circumstances; separate counts
  for separate claims or defenses
- **Party designations** — Plaintiff/Defendant in civil actions;
  Petitioner/Respondent in divorce and family matters
- **Signature block** (§ 9-11-11) — name, address, phone, email, and
  the **Georgia Bar No.** for attorneys, or **"Pro Se"** for
  self-represented filers
- **Certificate of Service** (§ 9-11-5) — date, method, and
  recipient(s)
- **Exhibits** — labeled and referenced in the body (exhibits are
  exempt from the body-format rules)

## Pass 2 — Content

### For a motion / brief:

- [ ] **Relief stated clearly** in the opening paragraph
- [ ] **Rule or statute citation** that grants the relief
- [ ] **Numbered factual paragraphs** with record cites (complaint ¶,
      affidavit ¶, exhibit, admission)
- [ ] **Controlling authority applied** to the facts — not just cited
- [ ] **Counter-arguments addressed**
- [ ] **Specific conclusion** — what exactly should the court do?
- [ ] **Proposed order** attached or referenced (Rule Nisi with a
      USCR 6.3 request where a hearing is sought — see `ga-schedule-hearing`)

### For an affidavit / declaration:

- [ ] **Personal-knowledge foundation** in the opening paragraph
- [ ] **Numbered factual paragraphs** — facts only, no argument
- [ ] **Exhibit references** match the attached exhibits
- [ ] **Jurat / sworn-before-notary** clause where an affidavit is
      required; date and place of execution

### For a proposed order:

- [ ] **Caption identical** to the underlying motion
- [ ] **Findings separate from the ordering clause**
- [ ] **Ordering clause mirrors** the motion's prayer for relief
- [ ] **Specific dates / amounts** filled in or bracketed for the
      judge
- [ ] **Judge signature line** at the foot

### For an answer:

- [ ] **Each paragraph of the complaint addressed** (admit / deny /
      lack knowledge — no skipping)
- [ ] **Affirmative defenses pleaded** (statute of limitations,
      payment, etc.)
- [ ] **Compulsory counterclaims** pleaded (O.C.G.A. § 9-11-13(a) —
      same transaction or occurrence)
- [ ] **Prayer for relief** included

## Pass 3 — Citations, deadlines, venue

- **Citations** — run `ga-fact-check` to confirm every O.C.G.A.,
  USCR, and case citation is real, current, and supports the
  proposition stated.
- **Deadlines** — run `ga-deadlines` to confirm the answer (30 days,
  § 9-11-12(a)), discovery-response (30/45 days), summary-judgment
  (served ≥ 30 days before hearing, § 9-11-56), and motion-response
  (USCR 6.2 — 30 days) deadlines are correct.
- **Court / venue** — confirm the filing court is correct
  (Superior vs. State vs. Magistrate, by subject matter and the
  Magistrate cap: $15,000 for cases filed through December 31, 2026,
  $25,000 for cases filed on or after January 1, 2027, O.C.G.A.
  § 15-10-2(a)(5) as amended by HB 999 (2026)) and the venue county is proper. See
  `ga-state-court`, `ga-magistrate`, and the venue skills.

## Pass 4 — Packet consistency

If filing multiple documents (motion + affidavit + proposed order +
certificate of service):

- [ ] **Same caption** across all documents (court, county, file
      number, parties)
- [ ] **Same document title** referenced in the certificate of service
      and the proposed order
- [ ] **Dates align** — certificate-of-service date matches the
      signature date; affidavit "sworn on" date is internally
      consistent
- [ ] **Relief sought matches** between motion prayer and proposed
      order ordering clause (item by item)
- [ ] **All referenced exhibits** are attached

## Pre-flight checklist

| Check | Done |
|-------|------|
| `scripts/format-check.py` passes (no FAIL) | ☐ |
| § 9-11-10 caption: court, county, title, file number | ☐ |
| Title centered; pleading designation present (§ 9-11-7(a)) | ☐ |
| Numbered paragraphs sequential, separate counts | ☐ |
| Signature block: Georgia Bar No. or "Pro Se" (§ 9-11-11) | ☐ |
| Certificate of Service: method, date, recipients (§ 9-11-5) | ☐ |
| Proposed Order / Rule Nisi drafted (if a hearing is sought) | ☐ |
| All exhibits attached and referenced | ☐ |
| Footer pagination ("Page X of Y") present | ☐ |
| Citations confirmed via `ga-fact-check` | ☐ |
| Deadlines confirmed via `ga-deadlines` | ☐ |
| Correct court (Superior/State/Magistrate) and venue confirmed | ☐ |
| Filing fee paid or § 9-15-2 pauper's affidavit attached | ☐ |
| Court orders on AI use checked for this court and judge (section below) | ☐ |

## Common Georgia pre-filing failures

1. **Wrong court** — a matter reserved to Superior Court filed in
   State or Magistrate Court, or a claim over the Magistrate cap filed
   in Magistrate Court ($15,000 if filed through December 31, 2026;
   $25,000 if filed on or after January 1, 2027). A debt or tort suit may go in either State or
   Superior Court (O.C.G.A. § 15-7-4(a)(2)).
2. **Caption omits the file number or county** required by § 9-11-10.
3. **Missing certificate of service** under § 9-11-5.
4. **No proposed Rule Nisi** when a hearing date is needed under USCR
   6.3.
5. **Ignoring an assigned judge's standing case-management order**
   that overrides the default format/procedure (common in Fulton).

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For format generation: `ga-statewide-format`
- For deep citation review: `ga-fact-check`
- For deadline computation: `ga-deadlines`
- For drafting each component: `ga-draft-motion`,
  `ga-draft-declaration`, `ga-draft-order`, `ga-draft-note`
- For court-specific overlay: `ga-fulton`, `ga-cobb`, `ga-gwinnett`,
  `ga-state-court`, `ga-magistrate`, `ga-county-courts`
- For pro se conventions: `ga-pro-se`
- For setting a hearing: `ga-schedule-hearing`
- For the final filing step: `ga-file-packet`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/format-checklist.md` — § 9-11-10 caption and
  marketplace-baseline format checks
- `references/content-checklist.md` — required-component completeness
  by document type
- `references/preflight-checklist.md` — the pre-filing pass and packet
  consistency checks
