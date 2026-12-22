# D2 — Hierarchical Competency Taxonomy

Depth levels: **L1** recognize (spot and flag) · **L2** analyze (apply rule to facts, cite) · **L3** execute (draft, compute, argue, preserve) · **L4** expert (handles adverse authority, novel issues, scientific nuance). Priority: **P0** case-ending/jurisdictional · **P1** dispositive or exposure-changing · **P2** leverage/quality · **P3** enrichment.
**Maturity (adopted from the parallel vLex Vincent Vol. I design):** D0 identified only · D1 primary authority retrieved and checked · D2 versions, exceptions, contrary authority, remedies, preservation developed (attorney-reviewed use) · D3 adversarial benchmarks passed + maintenance controls · D4 performance audited over time. **No domain has earned D3/D4 yet** — benchmarks exist (19 matters) but no system run has been graded.

Status: module where implemented; ✔ = verified core present; ◐ = partial/K-level; ○ = planned (Vol. 2 / roadmap).

| ID | Domain → competency | Target depth | Priority | Module | Status | Counsel must intervene when |
|---|---|---|---|---|---|---|
| **1** | **Procedure & deadlines** | | | | | |
| 1.1 | Time computation (§ 1-3-1), holidays, closures, judicial emergencies | L3 | P0 | 03, calc | ◐ | Any VERIFIED-tier deadline; any emergency order |
| 1.2 | Pretrial motion clock (§ 17-7-110), arraignment/waiver triggers | L3 | P0 | 03, 04 | ◐ | Waiver-of-arraignment trigger ambiguity |
| 1.3 | Discovery election & reciprocal duties (Ch. 16) | L3 | P1 | 06 | ◐ | Opt-in decision |
| 1.4 | Speedy trial — statutory (terms) & constitutional | L3 | P0 | 05, calc | ◐ | Filing a demand (waiver risks) |
| 1.5 | Post-judgment vehicles (MNT, arrest, plea withdrawal, OOT leave, applications) | L4 | P0 | 14, calc | ✔ | Every post-judgment filing choice |
| 1.6 | Habeas limitation, forum, custody | L4 | P0 | 14, calc | ✔ | Every habeas filing |
| 1.7 | Court terms & local orders | L2 | P0 | 18 (Vol 2) | ○ | Unknown terms → STOP |
| **2** | **Charging instrument** | | | | | |
| 2.1 | General vs special demurrer; § 17-7-54 sufficiency | L4 | P0 | 04 | ✔ | Waiver of special demurrer |
| 2.2 | Limitations & tolling pleading (§ 17-3-1, -2) | L3 | P0 | 04 | ◐ | — |
| 2.3 | Venue, duplicity, multiplicity, variance | L3 | P1 | 04 | ◐ | — |
| 2.4 | Merger & double jeopardy (Drinkard; § 16-1-7) | L4 | P1 | 04, 16 | ◐ | — |
| 2.5 | Enhancement pleading (recidivist grouping § 17-10-7) | L3 | P1 | 04, 11 | ◐ | Plea exposure advice |
| **3** | **Liberty & bond** | | | | | |
| 3.1 | Bond standards, SB 63 restrictions, conditions | L3 | P1 | 05 | ◐ | — |
| 3.2 | Commitment hearing strategy | L3 | P2 | 05 | ◐ | — |
| **4** | **Constitutional suppression** | | | | | |
| 4.1 | Seizure tiers, stop duration (Rodriguez) | L4 | P1 | 07 | ◐ | — |
| 4.2 | Warrants (four corners, Franks, particularity, digital scope) | L4 | P1 | 07 | ◐ | — |
| 4.3 | Georgia-only grounds (¶ XVI acts; Gary warrant-reliance bar as narrowed by Mobley — SU-9) | L4 | P1 | 07, 10 | ◐ | — |
| 4.4 | Statements (Miranda, § 24-8-824 hope of benefit, juveniles — rule 14) | L4 | P1 | 07 | ◐ | — |
| 4.5 | Identification (Biggers; Georgia lineup statute) | L3 | P1 | 07, 17 | ◐ | — |
| **5** | **Disclosure** | | | | | |
| 5.1 | Brady/Giglio/Napue, Kyles | L3 | P1 | 06 | ◐ | — |
| 5.2 | Lost/destroyed evidence; preservation letters | L3 | P1 | 06 | ◐ | — |
| **6** | **Evidence** | | | | | |
| 6.1 | Hearsay & § 24-8-802 waiver rule | L4 | P0 | 08 | ✔ | — |
| 6.2 | Confrontation (Crawford → Smith v. Arizona) | L4 | P1 | 08, 17 | ◐ | — |
| 6.3 | Other acts: 404(b) vs 413/414 regimes; Wilson 403 | L4 | P1 | 08 | ✔ | — |
| 6.4 | Child hearsay, forensic interviews, bolstering, rape shield | L4 | P1 | 08, 17 | ◐ | — |
| 6.5 | Experts — § 24-7-702 Daubert (Garrison) | L4 | P1 | 08, 17 | ✔ | Retaining defense expert |
| 6.6 | Digital authentication, extraction, location data | L4 | P1 | 08, 17 | ◐ | Retaining forensic examiner |
| **7** | **Defenses** | | | | | |
| 7.1 | Justification & immunity (Bunn, Mitchell, Faison) | L4 | P1 | 09 | ✔ | Client testimony at immunity hearing |
| 7.2 | Competency, insanity, GBMI | L3 | P1 | 09 | ◐ | Every competency question |
| 7.3 | Entrapment, accident, mistake, alibi | L3 | P2 | 09 | ◐ | — |
| **8** | **Offense knowledge** (elements, LIOs, merger, penalties, amendment history) | L4 | P1 | 16 (Vol 2) | ○ | — |
| **9** | **DUI / traffic** | L4 | P1 | 10 | ✔ | ALS vs IIDL election |
| **10** | **Forensic science** (toxicology, breath, DNA, prints, firearms, reconstruction, EDR, pathology, digital, video/audio, AI-generated media, memory/eyewitness) | L2 (L4 = expert-assisted) | P1 | 17 (Vol 2) | ○ | Any opinion beyond L2 → expert |
| **11** | **Trial advocacy** (voir dire limits, Batson, openings per USCR 10.2, cross scripts, objections, directed verdict, charges) | L3 | P1 | 08, templates | ◐ | All live strategy calls |
| **12** | **Sentencing & collateral** (recidivism, SVF, sex-offense splits, First Offender, conditional discharge, immigration, registration, firearms) | L4 | P1 | 11 | ◐ | Immigration advice → immigration counsel |
| **13** | **Probation & revocation** | L4 | P0 | 12 | ✔ | Admissions; testimony with pending charge |
| **14** | **Juvenile** (jurisdiction, SB 440, transfer, competency) — module 13 DISABLED (SKILL.md rule 14) | L3 | P1 | 13 (disabled) | ◐ | Transfer hearings |
| **15** | **Appellate** (routes, standards of review, preservation, enumerations) | L4 | P0 | 14, templates | ✔ | Vehicle selection |
| **16** | **Record relief** (§ 35-3-37, First Offender retroactive, pardons) | L3 | P2 | 14 | ◐ | — |
| **17** | **Fact investigation** (timeline reconstruction, witness reliability, gap detection) | L4 | P1 | agents, D6 | ◐ | Investigator tasks |
| **18** | **Research & citation integrity** | L4 | P0 | 02, 00 | ✔ | Any [U] in court-facing work |
| **19** | **Drafting** (motions, briefs, orders, client letters in attorney's voice) | L3 | P1 | templates, D8 | ◐ | Filing signature |
| **20** | **Confidentiality & security** | L3 | P0 | SKILL §0, D9 | ◐ | Any external transmission |
