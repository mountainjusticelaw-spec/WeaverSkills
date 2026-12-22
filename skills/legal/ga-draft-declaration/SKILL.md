---
name: ga-draft-declaration
description: >
  This skill should be used to scaffold a Georgia affidavit or
  declaration. Triggers include "draft a Georgia affidavit", "sworn
  declaration Georgia", "draft a supporting affidavit Georgia",
  "notarized affidavit for a Georgia motion", "affidavit in support of
  summary judgment Georgia", "unsworn declaration Georgia", "witness
  is overseas and cannot get to a notary", "affidavit to open a
  default". Produces a sworn affidavit (the Georgia default for
  evidentiary use) or, only where the law permits one, an unsworn
  declaration (Georgia's Uniform Unsworn Declarations Act for a
  declarant outside the United States; 28 U.S.C. § 1746 in federal
  court), with a proper personal-knowledge foundation, numbered
  paragraphs, exhibit references, and the correct jurat or
  declaration language.
metadata:
  version: "0.3.1"
---

# Draft a Georgia Affidavit / Declaration

> **NOT LEGAL ADVICE.** This skill scaffolds a court document
> as a drafting aid. The user — not the skill — is the
> declarant, chooses what facts to swear to, and signs the
> declaration. Verify every rule, deadline, and citation
> against current law before filing. Pair with substantive
> review by counsel where stakes warrant.

Use this skill in addition to `ga-statewide-format` when a filing
requires sworn factual support. Georgia practice **favors a sworn,
notarized affidavit** for evidentiary use (e.g., affidavits supporting
or opposing summary judgment under O.C.G.A. § 9-11-56(e), which must be
made on personal knowledge, set out facts admissible in evidence, and
show affirmatively that the affiant is competent to testify; sworn or
certified copies of papers referred to must be attached or served
with it).

Georgia has **no general unsworn-declaration statute for a declarant
inside the United States.** The state route is narrow:

- **O.C.G.A. § 9-1-1, the Uniform Unsworn Declarations Act** (Ga. L.
  2023, HB 80, effective July 1, 2023). Where Georgia law requires or
  permits a sworn declaration in a court, administrative or arbitral
  proceeding, an unsworn declaration in the statute's form has the
  same effect — **but only for a declarant physically located outside
  the United States, Puerto Rico, the U.S. Virgin Islands, and U.S.
  territories and insular possessions at the time of signing**
  (§ 9-1-1(c)). It does not apply to a deposition, an oath of office,
  an oath the statute requires before a named official other than a
  notary, an oath required under § 9-10-113, an instrument that must
  comply with § 44-2-15, or an oath under § 53-4-24 (§ 9-1-1(d)(2)).
  Knowingly and willfully making a false material statement in one in a
  judicial proceeding is perjury (§ 16-10-70(a)).
- **Federal court:** 28 U.S.C. § 1746.

Earlier versions of this skill cited an "O.C.G.A. § 9-10-111 /
§ 24-1-2 framework." Neither section authorizes an unsworn
declaration: § 9-10-111 requires a defendant to verify the answer when
the complaint is verified, and § 24-1-2 sets when the Evidence Code
applies. Do not cite them for this purpose.

## Affidavit vs. declaration — which to use

| | Affidavit | Unsworn declaration (Georgia, § 9-1-1) | Unsworn declaration (federal, § 1746) |
|---|---|---|---|
| Notarization | Required — "personally appeared … being duly sworn" | None | None |
| Who may use it | Anyone | **Only a declarant physically outside the United States and its territories when signing** | Any declarant, in federal matters, except for a deposition, an oath of office, or an oath required before a specified official other than a notary |
| Closing | Jurat: "Sworn to and subscribed before me this ___ day of ___, 20__." | The statutory form below, including the out-of-country statement, place of signing, printed name and signature | "I declare under penalty of perjury that the foregoing is true and correct." |
| When to use | **Default** for every Georgia state-court evidentiary use by a declarant in the U.S. — summary-judgment affidavits, the sworn showing to open a default (§ 9-11-55(b)), default-judgment proof, most motion support | A Georgia proceeding where a sworn declaration is required or permitted and the declarant is abroad, unless § 9-1-1(d)(2) excludes it or other law precludes it (§ 9-1-1(c)) | Federal court filings |

For a declarant inside the United States in a Georgia state court, use
a **notarized affidavit**. If someone says a specific Georgia statute or
rule accepts an unsworn statement for their filing, ask for the
citation and read it before drafting one; do not supply it from this
skill.

## Required components

1. **Caption** identical to the motion / pleading (O.C.G.A. § 9-11-10(a))
2. **Document title**: e.g.,
   `AFFIDAVIT OF JANE DOE IN SUPPORT OF DEFENDANT'S MOTION FOR SUMMARY JUDGMENT`
3. **Opening recital**: identify the affiant and the basis for
   personal knowledge
4. **Numbered paragraphs** of factual content (O.C.G.A. § 9-11-10(b))
5. **Exhibit references** as needed
6. **Closing**: jurat (affidavit) or penalty-of-perjury verification
   (declaration)
7. **Signature** of the affiant/declarant; notary block for an affidavit

## Standard affidavit scaffold

```
                  [Caption — see ga-statewide-format]

   AFFIDAVIT OF JANE DOE IN SUPPORT OF DEFENDANT'S MOTION FOR
                     SUMMARY JUDGMENT

STATE OF GEORGIA
COUNTY OF __________

PERSONALLY APPEARED before the undersigned officer duly authorized to
administer oaths, Jane Doe, who, being first duly sworn, deposes and
states as follows:

1. I am the Defendant in the above-styled action and am over 18 years
   of age. I make this Affidavit upon my personal knowledge of the
   facts stated herein, and I am competent to testify to them.

2. On [date], Plaintiff served upon me a set of [DOCUMENT TYPE], a
   true and correct copy of which is attached hereto as Exhibit "A".

3. On [date], I [describe the event within personal knowledge]. A
   true and correct copy of [the document] is attached as Exhibit "B".

[...]

FURTHER AFFIANT SAYETH NAUGHT.

                                        _____________________________
                                        Jane Doe, Affiant

Sworn to and subscribed before me
this ___ day of __________, 20__.

_____________________________
Notary Public
My commission expires: __________
                                        [Notary Seal]

                          EXHIBIT LIST

Exhibit "A":   [Description]
Exhibit "B":   [Description]
```

## Unsworn declaration variants

**Georgia state proceeding, declarant outside the United States
(O.C.G.A. § 9-1-1(f)).** The statute requires a form "substantially as
follows"; keep its wording, including the location statement:

```
I declare under penalty of perjury under the law of Georgia that the
foregoing is true and correct, and that I am physically located
outside the geographic boundaries of the United States, Puerto Rico,
the United States Virgin Islands, and any territory or insular
possession subject to the jurisdiction of the United States.

Signed on the ___ day of __________, 20__, at [city or other
location], [state or country].

[Printed name]

_____________________________
[Signature]
```

If Georgia law requires the sworn declaration in a particular medium,
the unsworn declaration must be in the same medium (§ 9-1-1(e)).

**Federal court (28 U.S.C. § 1746).** Replace the jurat with:

```
I declare under penalty of perjury that the foregoing is true and
correct.

Executed on [date].

                                        _____________________________
                                        Jane Doe
```

Section 1746 has a separate form for a declaration signed outside the
United States ("under the laws of the United States of America"); read
the statute and use the matching form.

## Personal-knowledge foundation

Every paragraph must rest on **personal knowledge**; affidavits offered
on summary judgment must so state and set out facts admissible in
evidence (O.C.G.A. § 9-11-56(e)). Common foundation phrases:

- "I am the [role] in this matter and personally [participated in /
  witnessed / received] the events described."
- "I have personal knowledge of the matters stated herein and am
  competent to testify to them."
- "I reviewed the [document type] in the regular course of [my
  business / my personal records] and am familiar with its contents."

A statement made "upon information and belief" is not made on personal
knowledge, so it does not meet § 9-11-56(e) and should not be the only
support for a fact in a summary-judgment affidavit. Prefer attaching the
document and having a witness with personal knowledge authenticate it.
Where a statement on information and belief is still useful (for
example, outside summary judgment), say so and give the basis:

> "Upon information and belief, [fact]. The basis for this belief is
> [my review of the account statement attached as Exhibit "C"]."

## Sworn vs. argued — the cardinal rule

The affidavit's job is to **state facts**; the motion's job is to
**argue law**. Resist the urge to argue in an affidavit. For each
factual paragraph, the motion or brief should cite it as record
support: `(Doe Aff. ¶ 4)`. Run `ga-fact-check` to audit
sworn-vs-argued alignment before filing.

## Exhibits

Reference each exhibit in the relevant paragraph and attach exhibits in
order at the back. Each exhibit needs a cover page labeling it
(`EXHIBIT "A"` centered and bold) and a one-line caption describing it.
Pagination of the affidavit **continues** through the exhibits; see
`ga-statewide-format` for exhibit-handling rules.

## Court orders on AI use

Some Georgia courts and judges have orders on using AI for filings, and the orders differ: one asks for a signed court form, another for a statement above the signature block that names the tool. Some reach proposed orders, evidence, or AI used only to review. Before this paper is filed or goes to chambers:

1. Look for a current order of this court and of the assigned judge: the court's website, the clerk or chambers, and the case docket. If that cannot be done, report the question as open. Finding nothing does not prove that no order exists.
2. Tell the attorney that AI drafted or checked the paper, and list each AI tool and skill used on it.
3. Quote what the order requires, mark where it goes in the paper with "[AI CERTIFICATION: ATTORNEY TO COMPLETE]", and leave it open. The attorney, or a filer without one, decides whether the order applies and completes and signs it. Never fill in, sign or reword a certification.

Orders found so far are listed in the `ga-proposed-order-candor-gate` skill, `references/circuit-ai-orders.md`, when that skill is available. A court missing from that list was not checked.

## Composition

- For format: `ga-statewide-format`
- For the supported motion: `ga-draft-motion`
- For the proposed order: `ga-draft-order`
- For the venue overlay: `ga-fulton`, `ga-cobb`, `ga-gwinnett`,
  `ga-state-court`, `ga-magistrate`, `ga-county-courts`
- For subject matter: `ga-consumer-debt`, `ga-family-law`
- For pre-filing QC: `ga-quality-check`, `ga-fact-check`
- For pro se conventions: `ga-pro-se`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/affidavit-template.md` — annotated notarized-affidavit template
- `references/declaration-template.md` — unsworn-declaration variant
- `references/personal-knowledge.md` — foundation conventions
