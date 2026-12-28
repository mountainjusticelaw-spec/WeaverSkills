---
name: ga-magistrate
description: >
  Use for any Georgia Magistrate Court matter — the small-claims and
  limited-jurisdiction civil court with statement-of-claim practice and
  simplified procedure. Civil jurisdiction is capped (verify
  the current O.C.G.A. § 15-10-2(a)(5) cap); dispossessory (eviction),
  garnishment, and attachment within the cap are also heard. Triggers:
  "Georgia small claims", "Magistrate Court Georgia", "magistrate court
  statement of claim", "answer a magistrate suit", "sued for under the
  cap in Georgia", "appeal magistrate de novo", "dispossessory warrant",
  "garnishment magistrate court", "can a company sue me in magistrate
  court", "small claims jurisdictional limit Georgia". KEY POINTS:
  simplified pleading and discovery, but the evidence rules apply
  (§ 24-1-2); 30-day written or oral answer (§ 15-10-43); entities
  appear through a designated officer or employee (UMCR 31); appeal
  DE NOVO to State or Superior Court, none from a default judgment.
  Layers on top of `ga-statewide-format`.
metadata:
  version: "0.3.3"
---

# Georgia Magistrate Court (Small Claims) — O.C.G.A. § 15-10-2

> **NOT LEGAL ADVICE.** These notes describe the venue's procedural
> mechanics as a drafting aid, not legal advice. Magistrate Court
> rules, county practices, and the jurisdictional cap change; verify
> with the Magistrate Court clerk and the current Uniform Magistrate
> Court Rules before relying on anything here. A default or a missed de
> novo appeal deadline has real, fast consequences — respond promptly
> and consider consulting a licensed Georgia attorney or a legal-aid
> clinic.

Use this skill in addition to `ga-statewide-format` when the matter is
in a Georgia **Magistrate Court** — the small-claims, limited-
jurisdiction civil court that sits in **every county**. It is built to
be usable by self-represented parties: pleadings are simple, the
procedure is simplified, and the dollar stakes are capped.

## Jurisdiction and the dollar cap

Magistrate Court civil jurisdiction is set by **O.C.G.A. § 15-10-2**.
The core grants the bundle cares about:

- **Civil claims up to the statutory cap (O.C.G.A. § 15-10-2(a)(5))**
  — "the amount demanded or the value of the property claimed does not
  exceed $15,000.00" (text current to March 2024 in the firm's
  snapshot). **HB 999 (2026), Act 707, § 3 raises the figure to
  $25,000.00, and § 4(b) applies it "to any actions filed on or after"
  January 1, 2027.** Use the filing date: $15,000 for a statement of
  claim filed through December 31, 2026, $25,000 for one filed on or
  after January 1, 2027. The snapshot does not yet show the change;
  confirm the published Code text when it appears.
- **Dispossessory and distress-warrant proceedings (O.C.G.A.
  § 15-10-2(a)(6))** — paragraph (6) states no dollar limit, and a
  judgment against the tenant is "for all rents due and for any other
  claim relating to the dispute" (§ 44-7-55(a)). **Whether the
  paragraph (5) cap limits the landlord's rent judgment is unsettled.
  Plan as if it does: when rent, fees and other charges exceed the
  cap, file for possession and the money together in State or Superior
  Court.**
  - *Cap applies:* *Smith v. Bell*, 346 Ga. App. 152 (2018), says the
    paragraph (5) limit "also applies to claims brought in magistrate
    court pursuant to OCGA § 15-10-2 (6)" and treats *Atlanta J's* as
    implicitly overruled by *Setlock v. Setlock*, 286 Ga. 384 (2010).
    On that reading, a magistrate rent judgment above the cap may be
    void.
  - *Cap does not apply:* *Atlanta J's, Inc. v. Houston Foods, Inc.*,
    237 Ga. App. 415 (1999), held that a magistrate court could enter
    judgment for all amounts due under a lease "regardless of whether
    such amounts exceeded" the cap, then $5,000. *Smith* and *Setlock*
    decided an occupant's own claims, not a landlord's rent claim. No
    later decision applying the cap to rent was found.
  - **Do not split the case.** In *Atlanta J's* the landlord took only
    possession in magistrate court and sued for the rent elsewhere. Res
    judicata barred the rent claim, because the landlord could have
    raised it in the dispossessory case (at 419; pin not checked
    against the reporter).
  - *One example:* in *Tate v. Habif*, No. A23A0461 (Ga. Ct. App. Apr.
    4, 2023), the landlord sought $28,941 in past-due rent and the
    magistrate court awarded $15,000. The passages read do not say why,
    and the appeal turned on the tenant's claims.

  These opinions were read in part, through a research connector, on
  2026-12-22. No citator was run: check later treatment before relying
  on any of them. See `ga-county-courts` for county variations in
  dispossessory practice.
- **Garnishment and attachment within the cap** (§ 15-10-2(a)(5)),
  "provided that no prejudgment attachment may be granted."

A claim **above** the § 15-10-2(a)(5) cap belongs in **State Court** (any
amount, see `ga-state-court`) or **Superior Court**.

## Informal procedure (O.C.G.A. §§ 15-10-40 to 15-10-53)

Magistrate Court **procedure** is simplified. Civil procedure is set by
**O.C.G.A. §§ 15-10-40 to 15-10-53** and the **Uniform Magistrate
Court Rules**:

- **Pleading and discovery are simplified, evidence is not.** The case
  starts with a **statement of claim**, not a formal CPA complaint
  (below), and pretrial discovery needs the court's permission
  (Uniform Magistrate Court Rule 40; post-judgment discovery under
  § 9-11-69 is allowed by § 15-10-50(g)). But the **rules of evidence
  apply**: O.C.G.A. § 24-1-2(b) applies them to nonjury fact-finding
  in any court, and the exceptions in § 24-1-2(c) and (d) do not
  include magistrate civil trials (*Parker v. State*, 296 Ga. 586
  (2015)). Hearsay objections, authentication and the
  business-records foundation (§ 24-8-803(6)) all matter.
- **There are no jury trials** in magistrate court (§ 15-10-41(a)).
- **Parties often appear pro se**; the process is designed so they can.
- **An entity may appear through a designated agent, not only a
  lawyer.** A corporation, sole proprietorship, partnership or
  unincorporated association may designate an officer or full-time
  employee as its agent; the agent shows that status by sworn
  affidavit or supporting documents (Uniform Magistrate Court Rule 31,
  which reads "Any officer or full-time employee" in the Council of
  Magistrate Court Judges' PDF dated 2022-05-06 on georgiacourts.gov;
  an older unofficial copy reads "Any full-time officer or employee";
  confirm the current official rule before relying on a part-time
  officer). A hired non-employee cannot
  appear for the entity.

Do **not** import a State-Court motion form, a § 9-11-56
summary-judgment timeline, or formal CPA discovery into a Magistrate
case as if it controlled — check whether the statute or the Uniform
Magistrate Court Rules provide for the mechanic first. Because the
evidence rules apply, a debt-buyer plaintiff still has to prove the
account and its **chain of title** with admissible evidence; object
when it offers unauthenticated records or a witness with no personal
knowledge (see `ga-consumer-debt`).

## Statement-of-claim practice and the answer

- **Commencement** — the plaintiff files a short **statement of
  claim** describing the demand; the clerk issues a summons and the
  defendant is served.
- **Answer** — "An answer to the claim shall be filed with the court
  or orally presented to the judge or clerk of the court within 30
  days" of service, to avoid a default (O.C.G.A. § 15-10-43); an oral
  answer is reduced to writing. A **dispossessory** answer is due in 7
  days, not 30 (§ 44-7-51(b); see `ga-first-30-days`). A general denial
  puts the plaintiff to its proof.
- **Default** — a defendant in default "may open the default upon
  filing an answer and upon payment of costs within 15 days of
  default" (§ 15-10-43(d)). After that, and "at any time before final
  judgment," the court may open the default on payment of costs for
  providential cause, excusable neglect or a proper case, on a showing
  under oath that sets up a meritorious defense (§ 15-10-43(f)). After
  judgment, the magistrate court "may grant relief from a judgment
  under the same circumstances as the state court," on written motion
  (§ 15-10-43(g)). A default judgment **cannot be appealed** to a
  higher court; review there is only by petition for review
  (§ 15-10-41(b)(2)). Act before the deadline. See `ga-first-30-days`
  for the answer framework.

## DE NOVO appeal to State or Superior Court

A party who loses in Magistrate Court has a **de novo** appeal — a
**brand-new trial** in the higher court, not a record-review appeal:

- **General civil appeal (O.C.G.A. § 15-10-41(b)(1))** — appeal is
  **de novo** to the **State Court** of the county or the **Superior
  Court**, under Chapter 3 of Title 5 (enacted in 2022, effective July
  1, 2023; Source-reported): file within **30 days after the judgment
  is filed or recorded, whichever occurs first** (§ 5-3-7(b)(2); where
  the court has no clerk, 30 days after it is signed and notice given
  to all parties, (b)(1)) and serve the parties and the
  magistrate court within 5 days after filing (§ 5-3-7(g), (h); by
  their text these govern a petition for review, and a request for
  review titled a notice of appeal is treated as one, § 5-3-3(9),
  Source-reported).
- **No appeal from a default judgment** or from a dismissal for the
  plaintiff's nonappearance; review is by **petition for review** to
  the State or Superior Court (§ 15-10-41(b)(2)), on the same clock.
  A 2024 act (SB 450, 2024 Ga. Laws 424, effective April 22, 2024)
  amended § 15-10-41 so that, after a reversal on review, the
  magistrate court keeps jurisdiction to hear the merits de novo
  (Source-reported; read the current text before filing).
- **Dispossessory appeals (O.C.G.A. § 44-7-56)** — **7 days from the
  date the judgment was entered**, and within those 7 days a copy of
  the petition for review or notice of appeal must also be filed with
  the magistrate clerk (§ 44-7-56(b)(1)). A tenant who wants to stay
  in possession must pay the rent found due, and future rent, into the
  registry of the **reviewing** State or Superior Court
  (§ 44-7-56(b)(3), (4)). (The 2024 act's change to the trial court's
  registry concerns appeals to the Court of Appeals or Supreme Court,
  per the Judicial Council's 2024 Legislative Update; Source-reported.)
  Missing these forfeits the appeal and
  possession. `ga-hearings` carries the same appeal rules.

On a de novo appeal the case is tried anew in the destination court as
if it had originated there — the destination court and its full CPA
procedure live in `ga-state-court` (or, for superior-exclusive
subjects, the Superior Court via `ga-county-courts`).

## Caption — Magistrate Court variant

```
                  MAGISTRATE COURT OF [COUNTY] COUNTY
                          STATE OF GEORGIA

[PLAINTIFF],                        )
                                    )
        Plaintiff,                  )   Civil Action File No. _________
                                    )
v.                                  )
                                    )
[DEFENDANT],                        )
                                    )
        Defendant.                  )

              STATEMENT OF CLAIM / [DOCUMENT TITLE]
```

Most Magistrate Courts supply a fill-in **statement-of-claim** form;
when drafting a free-form paper, the caption reads **"MAGISTRATE COURT
OF [COUNTY] COUNTY / STATE OF GEORGIA"** with a **"Civil Action File
No. ____"**. See `ga-statewide-format` for the pleading-paper
baseline and the pro se signature block; the magistrate form may
supersede the full formal layout — confirm with the clerk.

**Agent behavior:** before drafting, confirm (1) the claim falls
**within the current § 15-10-2(a)(5) cap** (or is a dispossessory or
distress matter under (a)(6); if its rent and charges exceed the cap,
raise State or Superior Court first, as explained under "Jurisdiction
and the dollar cap"), (2) the **answer deadline** (30 days,
§ 15-10-43; 7 days for dispossessory) and the **appeal window** (30
days after the judgment is filed or recorded, whichever is first,
§ 5-3-7(b); 7 days from
entry for dispossessory, § 44-7-56(b)(1); none from a default
judgment, § 15-10-41(b)(2)), (3) whether the county supplies a
**statement-of-claim form** (an oral answer is allowed everywhere,
§ 15-10-43(c)), and
(4) the county's **e-filing posture** (Magistrate e-filing is often
optional — see `ga-county-courts`). Treat the Uniform Magistrate Court
Rules as the controlling rule set and do not assume full CPA procedure
applies.

## Composition

- For statewide format and the Georgia caption: `ga-statewide-format`
- For the destination of a de novo appeal (civil-any-amount forum):
  `ga-state-court`
- For per-county Magistrate practice, dispossessory variations, and
  e-filing posture: `ga-county-courts`
- For the answer / general denial and default avoidance:
  `ga-first-30-days`
- For consumer-debt defenses (chain of title, account-stated, SOL):
  `ga-consumer-debt`
- For deadline computation and Georgia legal holidays: `ga-deadlines`
- For assembling and filing a packet: `ga-file-packet`
- For citation verification: `ga-fact-check`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/magistrate-jurisdiction.md` — O.C.G.A. § 15-10-2 grants,
  the § 15-10-2(5) civil cap, and § 15-10-2(6) dispossessory
- `references/informal-procedure.md` — O.C.G.A. §§ 15-10-40 to
  15-10-53 informal procedure, statement-of-claim practice, and entity
  appearance through an officer or agent
- `references/de-novo-appeal.md` — O.C.G.A. § 15-10-41(b) de novo
  appeal and § 44-7-56 dispossessory appeals
