---
name: ga-law-references
description: >
  Matter-neutral reference hub for Georgia civil practice. Indexes the
  Georgia reference corpus — Uniform Court Rules (USCR + Uniform State
  Court Rules + Uniform Magistrate Court Rules + Supreme Court & Court
  of Appeals rules) and the O.C.G.A. chapters most used in civil,
  consumer, and family matters (Title 9 Civil Practice Act +
  limitations, Title 24 Evidence, Title 10 FBPA, Title 18 garnishment,
  Title 44 landlord-tenant + exemptions, Title 19 domestic relations,
  Title 15 courts, Title 11 UCC). Federal law is not included.
  Triggers include "Georgia statute reference", "O.C.G.A.
  text", "look up O.C.G.A. §", "Georgia court rules", "USCR", "Uniform
  Superior Court Rule", "Georgia Civil Practice Act", "Georgia
  evidence rule", "Georgia statute of limitations", "look up Georgia
  case law", "what's the Georgia rule on X". Every other ga- skill
  cites into this corpus for rule numbers, statute sections, and case
  authorities.
metadata:
  version: "0.3.3"
---

# Georgia Law References

> **NOT LEGAL ADVICE.** This skill is a procedural and reference aid,
> not legal advice. Verify current rules, deadlines, and citations
> against the authoritative source before relying on anything here.
> Pair with substantive review by counsel where stakes warrant.

> **Federal law is not included in this package.** Upstream described
> `federal-debt-laws/`, `federal-bankruptcy/` and `ucc-model/` links into a
> `claude-legal-federal-laws` dependency; neither the links nor that dependency
> exist in this repository (WeaverSkills check, 2026-12-10). Use a separate,
> current source for federal statutes and the model UCC.

This is the **matter-neutral reference hub** for Georgia civil
practice. It is a pointer index: it tells the other `ga-` skills
where the rule text, statute text, and case authorities live, and
gives a curated topic map of the key Georgia authorities. It does
**not** reproduce statutory text — read the cited section in the
corpus or at an open source before relying on it.

## Corpus layout

```
references/
├── court-rules/            # Verbatim Georgia court-rule corpus:
│                           #   Uniform Superior Court Rules (USCR)
│                           #   Uniform State Court Rules
│                           #   Uniform Magistrate Court Rules
│                           #   Supreme Court of Georgia rules
│                           #   Court of Appeals rules
└── ga-statutes-debt/       # O.C.G.A. chapters most used in civil,
│                           #   consumer, and family practice
│                           #   (slug retains the legacy "-debt"
│                           #   suffix for path stability; scope is
                            #   full civil + family — see below)
```

Only these two directories exist. Federal text is not included; use a
separate source for it.

### O.C.G.A. chapters carried in `ga-statutes-debt/`

| O.C.G.A. | Subject |
|----------|---------|
| Title 9, Ch. 11 | **Civil Practice Act** (pleadings, motions, discovery, judgments) |
| Title 9, Ch. 3 | **Limitation of actions** (statutes of limitation) |
| Title 24 | **Georgia Evidence Code** (2013 FRE-modeled) |
| Title 10, Ch. 1 | **Fair Business Practices Act** (FBPA, Art. 15 Pt. 2) |
| Title 7, Ch. 3 | **Georgia Industrial / Installment Loan Act** |
| Title 18, Ch. 4 | **Garnishment** (post-2016 renumbered chapter) |
| Title 44, Ch. 7 | **Landlord and tenant** (dispossessory + security deposits) |
| Title 44, Ch. 13 | **Debtor's exemptions** (homestead / personalty) |
| Title 19 | **Domestic relations** (divorce, support, custody, family violence) |
| Title 15 | **Courts** (jurisdiction, terms, court organization) |
| Title 11 | **Uniform Commercial Code** (Georgia enactment) |

## Curated authority index by topic

Chapter-level pointers only — read the section in the corpus or at an
open source for the operative text.

### Courts and jurisdiction (Title 15)

- **O.C.G.A. § 15-6-8** — Superior Court (general jurisdiction;
  exclusive over divorce, equity, title to land, felonies).
- **O.C.G.A. § 15-7-4** — State Court (limited jurisdiction;
  civil actions of **any amount** except the superior-exclusive
  classes — most debt and tort suits sit here).
- **O.C.G.A. § 15-10-2** — Magistrate Court (civil jurisdiction
  capped in (a)(5) at **$15,000** for actions filed through
  December 31, 2026 and **$25,000** for actions filed on or after
  January 1, 2027 (HB 999 (2026), Act 707, §§ 3 and 4(b); the
  `title-15-courts.md` snapshot, current to March 2024, still shows
  $15,000), with no prejudgment attachment;
  dispossessory and distress warrants in (a)(6)).
- **O.C.G.A. § 15-10-41** — no jury trials in magistrate court; appeal
  **de novo** to State or Superior Court under Title 5, Ch. 3; no
  appeal from a default judgment (petition for review instead).
- **O.C.G.A. § 15-10-43** — magistrate answer due **30 days** after
  service, written or oral; default opened within 15 days on answer
  and costs.

### Civil Practice Act (O.C.G.A. Title 9, Ch. 11)

- **§ 9-11-4** — process; summons and service (methods of personal
  service in § 9-11-4(e); **waiver of service** on request in
  § 9-11-4(d), with the answer then due 60 days after the request was
  sent).
- **§ 9-11-4.1** — **certified process servers**; it is **not** a
  waiver or mail-service statute. Service by publication is
  § 9-11-4(f)(1).
- **§ 9-11-12** — defenses and objections; **answer due 30 days**
  (§ 9-11-12(a)); 12(b)(6) motion to dismiss.
- **§ 9-11-33 / 9-11-34 / 9-11-36** — interrogatories (50-cap
  incl. subparts), requests for production, requests for admission
  (deemed admitted if no timely response).
- **§ 9-11-55** — default judgment (open as of right within 15 days
  on payment of costs; thereafter, and only "before final judgment,"
  on the (b) showing under oath with a meritorious defense).
- **§ 9-11-60** — set aside a judgment: (d) lack of jurisdiction;
  fraud, accident or mistake; nonamendable defect on the face of the
  record. A judgment void for lack of jurisdiction may be attacked at
  any time; other grounds within three years ((f)).
- **§ 9-11-56** — summary judgment (motion served ≥ 30 days before
  hearing).

### Evidence (O.C.G.A. Title 24)

- **§ 24-8-803(6)** — business-records hearsay exception (the
  debt-buyer / records-foundation workhorse).
- **§ 24-9-902(11)** — self-authentication of certified domestic
  business records (custodian affidavit + notice to adverse parties).

### Statutes of limitation (O.C.G.A. Title 9, Ch. 3)

- **§ 9-3-24** — written / simple contract = **6 years**.
- **§ 9-3-25** — open account / oral / implied contract = **4 years**.
- **§ 9-3-26** — catch-all contract limitation = **4 years**.
- **§ 9-3-33** — injury to the person = **2 years** (defamation
  = 1 year; loss of consortium = 4 years).

### Consumer / debt (Title 10, Title 7)

- **§ 10-1-390 et seq.** — Fair Business Practices Act (FBPA);
  prohibition on unfair / deceptive consumer-marketplace acts.
- **§ 10-1-399** — FBPA private remedy: actual damages, treble
  damages for intentional violation, attorney fees, and the
  **30-day pre-suit written demand** (§ 10-1-399(b)).
- Title 7, Ch. 3 — Installment Loan Act (loans of $3,000 or less;
  read the chapter for licensing and rate limits).

### Garnishment (Title 18, Ch. 4)

- **§ 18-4-4** — what is garnishable and the **garnishment period**
  (financial institution, other than a continuing or support
  garnishment: day of service plus 5 days; continuing:
  1,095 days; continuing for support: while employed and until the
  arrearage is retired; others: 29 days).
- **§ 18-4-5** — wage-garnishment limit: lesser of 25% of disposable
  earnings (15% for private student loan judgments) or the amount over
  $217.50 a week.
- **§ 18-4-6** — exempt property: retirement funds until distributed
  (then only to the § 18-4-5 extent), and the Attorney General's
  posted exemption list. Federal benefits are protected by federal law
  (42 U.S.C. § 407; 31 C.F.R. Part 212), not by a list in § 18-4-6,
  with exceptions for child support and alimony (42 U.S.C. § 659;
  31 C.F.R. § 212.4; not read 2026-12-09).
- **§ 18-4-10** — garnishee's answer (not in the snapshot; FindLaw
  2024: 30 to 45 days after service, 5 to 15 days for a financial
  institution in a non-continuing garnishment).
- **§ 18-4-15** — defendant's claim: file before judgment, a
  disbursement order or distribution; hearing within 10 days.
- **§ 18-4-20** — no claim or traverse within 20 days after the
  garnishee's answer: money paid to the plaintiff (not in the
  snapshot).
- Continuing garnishment: §§ 18-4-40 to 18-4-43; for support,
  §§ 18-4-50 to 18-4-55 (50% cap, § 18-4-53).

### Exemptions (Title 44, Ch. 13)

- **§ 44-13-1** — the exemption from levy and sale **outside
  bankruptcy**: $5,000 of any property, or $21,500 for the debtor's
  primary residence.
- **§ 44-13-100** — the **bankruptcy-only** exemption list (residence,
  benefits, retirement, vehicle, household goods, jewelry, wildcard,
  tools), "in lieu of" § 44-13-1 "for purposes of bankruptcy"; Georgia
  has **opted out** of the federal bankruptcy exemptions
  (§ 44-13-100(b)). Do not use this list against a levy or
  garnishment outside bankruptcy. **The bundled text is out of date:**
  HB 1024 (2026), Act 480, raised the (a)(1) residence amounts to
  $50,000 and $100,000 from July 1, 2026 (the March 2024 snapshot shows
  $21,500 and $43,000). Subsection (c) extends the article to intestate
  insolvent estates with a living widow or child.

### Family law (Title 19)

- **§ 19-5-3** — grounds for divorce (12 fault + no-fault
  "irretrievably broken").
- **§ 19-6-15** — child support (income-shares model; BCSO table).
  The corpus copy is a FindLaw snapshot marked current as of March 28,
  2024; `references/ga-statutes-debt/README.md` reports a revision
  effective 1/1/2026. Verify the current text before use.
- **§ 19-9-3** — custody (best-interests standard; child election at
  14+).
- **§ 19-13-1 et seq.** — Family Violence Act (definition,
  protective orders).

### Landlord-tenant (Title 44, Ch. 7)

- **§ 44-7-50** — demand for possession + sworn dispossessory
  affidavit (precondition to a dispossessory).
- **§ 44-7-51** — summons and service; **answer due 7 days** from
  actual service (§ 44-7-51(b)).
- **§ 44-7-55** — judgment and writ of possession.
- **§ 44-7-56** — appeal or petition for review: copy filed with the
  trial court clerk **within 7 days** after the judgment was entered;
  rent into the registry to stay in possession.

### Key cases (general civil + family)

Cite with the official reporter and the S.E.2d parallel (Georgia
still uses the official `Ga.` / `Ga. App.` reporters — there is no
public-domain neutral citation).

- **Lau's Corp., Inc. v. Haskins, 261 Ga. 491, 405 S.E.2d 474
  (1991)** — Celotex-style summary judgment; movant may point to the
  absence of evidence (governs § 9-11-56).
- **Stokes v. Stokes, 246 Ga. 765, 273 S.E.2d 169 (1980)** —
  Georgia is an equitable-distribution (not community-property)
  state for marital property.
- **Hill v. American Express, 289 Ga. App. 576, 657 S.E.2d 547
  (2008)** — credit-card debt is a written contract (6-year
  limitation under § 9-3-24).
- **Nyankojo v. North Star Capital Acquisition, 298 Ga. App. 6, 679
  S.E.2d 57 (2009)** — debt-buyer must prove an unbroken chain of
  assignment (the go-to for attacking debt-buyer standing).
- **Bowen v. Savoy, 308 Ga. 204, 839 S.E.2d 546 (2020)** — the
  "proper case" prong of § 9-11-55(b) needs no reasonable
  explanation.

## Citation conventions

- **Cases**: `Lau's Corp. v. Haskins, 261 Ga. 491, 405 S.E.2d 474
  (1991)` (Supreme Court); `Nyankojo v. North Star Capital
  Acquisition, 298 Ga. App. 6, 679 S.E.2d 57 (2009)` (Court of
  Appeals). Official `Ga.` / `Ga. App.` reporters plus the `S.E.2d`
  regional parallel — Georgia has not adopted a public-domain neutral
  citation, so always supply the reporter cite.
- **Statutes**: `O.C.G.A. § 9-11-56` (always with `§`; subsections
  `O.C.G.A. § 10-1-399(b)`).
- **Court rules**: `USCR 6.2` (Uniform Superior Court Rules); name
  the rule set for the others (e.g., "Uniform Magistrate Court Rule
  __", "Supreme Court of Georgia Rule __").
- **Federal**: `15 U.S.C. § 1692g(b)`; `12 C.F.R. § 1006.34`.

## Online sources

> **WeaverSkills note (verified 2026-11-17 against court and clerk websites).** Fulton Superior Court assigns civil e-filing to Tyler's Odyssey eFileGA (standing order filed Sept. 2, 2025); the statewide e-file chart lists PeachCourt as also available for Fulton Superior and State. Cobb Superior has used PeachCourt since Oct. 1, 2018 and added Tyler as a second option on July 13, 2026. Gwinnett State and Superior civil e-filing is mandatory through Odyssey eFileGA (Magistrate optional). Where this skill says otherwise, this note controls. Confirm the current platform at georgiacourts.gov/efile-court-records before filing.


Open verification sources (Georgia has no free official statute-HTML
site; the official LexisNexis O.C.G.A. is paywalled and copyrighted,
so it is **not** scraped):

- **Statutes (O.C.G.A.)**:
  - FindLaw — `codes.findlaw.com/ga/` (current, scrapeable; primary
    open mirror for the puller).
  - Justia — `law.justia.com/codes/georgia/` (corroborating mirror;
    note Justia **403s automated fetch**, so it is a fallback/manual
    source, not the automated puller's target).
  - `ga.elaws.us/ocga/{title-chapter-section}` (usable but can lag;
    confirm currency against FindLaw).
- **Court rules**: `georgiacourts.gov` (and `assets.georgiacourts.gov`
  for dated USCR / Uniform Magistrate Court Rule PDFs); Council of
  Superior Court Judges at `cscj.georgiacourts.gov`; Supreme Court
  rules at `gasupreme.us/rules/`; Court of Appeals rules at
  `gaappeals.gov/court-rules/`.
- **Opinions**: `gasupreme.us/opinions/`, `gaappeals.gov/opinion-search/`,
  and CourtListener (court IDs **`ga`** = Supreme Court of Georgia,
  **`gactapp`** = Court of Appeals of Georgia).
- **County e-filing portals**: PeachCourt (`peachcourt.com`; Cobb
  among others) and Odyssey eFileGA
  (`efilega.tylertech.cloud`; Fulton and many others); county-to-portal
  map at `georgiacourts.gov/efile-court-records/`.

## Legal data APIs

- **CourtListener / Legal Data Hunter MCP servers** — not bundled
  with this package (upstream named a `claude-legal-federal-laws`
  dependency that is not in this repository); use them for live
  case-law lookup only where the session has them. Use court IDs `ga` and `gactapp` to scope to
  Georgia. These are the runtime path for "look up Georgia case law"
  — the snapshotted corpus carries statute and rule text, not the full
  opinion set.
- **Puller URL patterns** (for refresh scripts that upstream planned
  but never shipped; no `pull_georgia_*.py` exists in this package):
  - Statutes — `pull_georgia_statutes.py` (to be added): FindLaw
    (`codes.findlaw.com/ga/`), with Justia / `ga.elaws.us` as mirrors.
  - Court rules — `pull_georgia_rules.py` (to be added):
    `georgiacourts.gov` / `assets.georgiacourts.gov` PDFs plus the
    appellate-court rule pages.

## Composition

Every other `ga-` skill cites **into this corpus** for rule numbers,
statute sections, and case authorities rather than restating the law
itself. In particular:

- **`ga-fact-check`** — verifies the citations a draft relies on
  against this corpus (and the live MCP lookup for cases).
- **`ga-statewide-format`** — the pleading-form baseline
  (O.C.G.A. § 9-11-10 + the Uniform Court Rules indexed here).
- **`ga-deadlines`** — time computation (§ 1-3-1 / § 9-11-6) and the
  § 1-4-1 holiday set; this hub holds the limitation periods it pairs
  with.
- **`ga-consumer-debt`** — the FBPA, Installment Loan Act,
  garnishment, exemption, and SOL pointers above (federal law is not
  included here).
- **`ga-family-law`** — the Title 19 domestic-relations pointers.

For the specific filing court, see the venue skills (`ga-fulton`,
`ga-cobb`, `ga-gwinnett`, `ga-county-courts`); for pro se conventions,
`ga-pro-se`.

## References

> **WeaverSkills note (revised 2026-12-10).** Of the paths upstream listed, `references/court-rules/` and `references/ga-statutes-debt/` exist in this package; the federal paths do not. Do not say you consulted a missing file.


- `references/court-rules/` — verbatim Georgia court-rule corpus
  (USCR, Uniform State Court Rules, Uniform Magistrate Court Rules,
  Supreme Court & Court of Appeals rules): per-rule snapshots from the
  courtrules.net mirror, plus UMCR 31 and 40 from the official
  georgiacourts.gov PDF; each rule names its source URL.
- `references/ga-statutes-debt/` — O.C.G.A. chapters most relevant to
  civil, consumer, and family practice: snapshots from FindLaw, each
  section dated and with its source URL.
