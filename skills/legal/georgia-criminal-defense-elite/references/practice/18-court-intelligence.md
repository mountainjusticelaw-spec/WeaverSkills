> **Issue guide for counsel.** Use the [Elite review rules](../quality-review.md). Treat every authority and period as a research lead. Historical labels, commands and examples confer no approval. Keep internal notes out of filings.

# 18 — Statewide Court Intelligence

Rule: **written sources only.** Each profile field records its source and date. Anecdotal practice is stored separately, labeled ANECDOTAL, and never used as a rule. Unknown fields stay blank — never inferred.

## 1. Statewide structure [V/A]
- **51 judicial circuits, 159 counties** (Judicial Council/AOC 2025 Superior Court Workload Assessment, published Aug. 2026). *Correction: earlier drafts said 50 circuits.*
- Courts with criminal jurisdiction: superior (felonies; misdemeanors), state (misdemeanors; where established), magistrate (warrants, first appearance, certain misdemeanors/ordinances), probate (traffic/misdemeanors in counties without state court), municipal (ordinances, traffic), juvenile (delinquency).
- Terms of superior court: O.C.G.A. § 15-6-3 (statute controls term-limited deadlines; verify each county).
- Uniform rules: USCR, compilation including amendments received through **November 5, 2026** — https://www.gasupreme.gov/wp-content/uploads/2026/11/UNIFORM-SUPERIOR-COURT-RULES-2026_11_05.pdf [A RU-1]. Entries below marked [V] were read in the March 6, 2025 compilation
  - USCR 10.2 opening statements (defense may open after State's opening or after State's evidence; restricted to expected admissible proof or lack of evidence) [V]. **Amended effective November 5, 2026: USCR 4.3 (withdrawal), 10.2 (opening statements), 21, 21.1, 21.3 and 21.5 (limiting access to court files)** [A RU-1]. The defense keeps its choice of when to open. New: a party or nonparty opposing a motion to limit access can require a hearing within 30 days (21.1). USCR 36.19 (digital recording) took effect February 26, 2026 [A RU-2].
  - USCR 31.1 motion timing; 10-day notices (child hearsay; insanity/mental illness/intellectual disability; victim's acts of violence) [V]; 31.3 (similar transactions) **deleted June 4, 2015**; 31.4 competency evaluation; 31.5 insanity/mental-illness notice; 31.6 victim's acts of violence; 31.7 status conference [V].
  - USCR 33 pleas (33.7 voluntariness; 33.8 advisements; 33.9 accuracy; 33.10 intent to reject agreement; 33.12 withdrawal to correct manifest injustice) [V].
- E-filing: § 15-6-11 requires superior courts to **provide** criminal e-filing; mandatory attorney e-filing statute covers **civil** cases — criminal mandates depend on CCDEB rules and local orders [V]. Provider listings (georgiacourts.gov vs State Bar) **conflict** — confirm with each clerk.
- Judicial emergencies: § 38-3-60 et seq. — Chief Justice or circuit chief judge; 30-day orders, max two 30-day extensions (longer in public health emergency per 2021 SB 163); deadlines may be tolled (§ 38-3-62); issuing judge must notify Chief Justice and clerks (§ 38-3-63); local orders appear on georgiacourts.gov assets pages (posting not statutorily required) [A].
- Term significance: term expiration limits jurisdiction to modify sentences/withdraw pleas (Carter v. State, 317 Ga. 322 (2023)) and drives speedy-trial demand timing (Johnson v. State, 300 Ga. 252 (2016)) [A].

## 2. Seeded county profiles (historical examples)
| County | Circuit | Superior terms (§ 15-6-3) [V] | E-filing (superior) — conflicting official listings [A] | Profile status |
|---|---|---|---|---|
| Pickens | Appalachian | 2nd Monday March & September | georgiacourts.gov: eFileGA + PeachCourt (mandatory); State Bar: eFileGA only | Terms verified; local orders not collected |
| Gilmer | Appalachian | 2nd Monday April & October | georgiacourts.gov: PeachCourt (mandatory); State Bar: none listed | Terms verified |
| Fannin | Appalachian | 2nd Monday May & November | georgiacourts.gov: PeachCourt (mandatory); State Bar: none listed | Terms verified |
| Cherokee | Blue Ridge | 2nd Monday January, May & September | georgiacourts.gov: eFileGA mandatory; GreenFiling available | Terms verified |

## 3. Profile schema (for any new county)
```json
{"county": "", "circuit": "", "courts": {"superior": {}, "state": {}, "magistrate": {}, "probate": {}, "juvenile": {}, "municipal": []},
 "terms": {"text": "", "source": "O.C.G.A. § 15-6-3", "verified_on": ""},
 "efiling": {"provider": "", "criminal_mandatory": null, "source": "", "verified_on": ""},
 "standing_orders": [{"title": "", "date": "", "url": "", "summary": ""}],
 "judicial_emergency_orders": [{"date": "", "url": "", "tolling": ""}],
 "calendar_procedures": {"source": ""}, "bond_schedule": {"source": ""},
 "anecdotal": [{"note": "", "reported_by": "", "date": "", "label": "ANECDOTAL — not a rule"}]}
```

## 4. Building a profile for an unfamiliar county
1. § 15-6-3 terms (check the official term calendar and record the source and date).
2. Circuit website + clerk website: standing orders, e-filing, calendars.
3. georgiacourts.gov: judicial emergency orders; court directory.
4. Record only what is written; leave unknowns blank; flag conflicts between official listings.
5. Re-verify each July and on any new emergency order.
