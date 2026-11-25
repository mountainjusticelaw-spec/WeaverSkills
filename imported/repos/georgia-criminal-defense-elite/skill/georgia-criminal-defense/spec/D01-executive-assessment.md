# D1 — Executive Intelligence Assessment

Research cutoff: Oct 29–30, 2026. Status labels used throughout the spec: **VERIFIED** (primary text read), **ANNOTATION** (secondary/citator-tool synthesis), **KNOWN** (stable, not re-verified), **UNVERIFIED**, **PROPOSED** (engineering capability not yet built or tested), **BUILT-TESTED** (implemented and exercised by tests in this package).

Citator disclosure: this system has **no direct LexisNexis/Shepard's access**. Shepard's results come only from attorney-run Lexis Protégé queries pasted into the session; everything else is verified against free official primary sources (Justia annotated Code, legis.ga.gov, appellate court sites, CourtListener). Ledger rows record which.

## 1. Bottom line

A Georgia criminal-defense AI is useful only if it is **right about the few things that end cases** — jurisdictional deadlines, appeal vehicles, preservation, and the current version of a statute — and **honest about everything else**. General-purpose models fail precisely there. This project's own build produced eight concrete error events, each of which would have caused real harm if shipped:

| # | Error event observed during this build | Source of error | Consequence if shipped | Fix built |
|---|---|---|---|---|
| 1 | "180 days" stated as the misdemeanor habeas period generally | Overgeneralized traffic-specific rule (§ 40-13-33) | Non-traffic petitions mis-calendared; traffic petitions jurisdictionally late | Habeas classification STOP in calculator; § 9-14-42(c) text verified |
| 2 | Assumed the "latest" § 9-14-42(c) trigger controls | Import of federal AEDPA "latest of" language | Petition filed late on wrong trigger | Ledger H-1: Georgia text has no "latest of" clause |
| 3 | Calculator treated § 24-4-404(b) notice as "10 days before trial" | Cross-statute contamination from §§ 24-4-413/414 | Wrong exclusion argument; false deadline | Rule removed; 413/414 rule added (E-1..E-5) |
| 4 | Citator tool presented *Barnett* (1990) / *Goodson* (1994) "hearsay has no probative value" as current | Pre-2013 Evidence Code cases; tool didn't flag statutory supersession | Waived hearsay objections at revocation | § 24-8-802 verbatim + Miller v. State, 374 Ga. App. 360 (2025) |
| 5 | Guilty-plea appeal treated as ordinary NOA | 2025 HB 176 created § 5-6-35(a)(5.3) | Jurisdictional dismissal; no out-of-time rescue (Burkett) | Discretionary-application rule + calculator rule |
| 6 | *State v. Dias* first-page conflict: Lexis listing (attorney-supplied) = 321 Ga. 261; official gasupreme.us FINAL COPY header (read Oct 30, 2026) = 321 Ga. 260 | Source conflict | Citation integrity failure in filing | **QUARANTINED: cite as State v. Dias, No. S24A1373 (Ga. 2025) until the Ga. Reports page is confirmed** (earlier "corrected to 261" withdrawn as unconfirmed) |
| 7 | Press reported *Dias* held blood-test refusal admissible | Media mischaracterization | Advising client wrongly | Opinion read: question left open; 403 route |
| 8 | Bill "HB 1075 (2026)" described as enacted felony enhancement | Unconfirmed legislative summary | Overstated exposure in plea advice | Bill text since verified: narrow (Ch. 5/6 misdemeanors, § 17-10-3.2); enactment details [A] pending Ga. Laws 2026 |

## 2. Conventional AI gaps (and the control for each)

| Gap | Why general models fail | Required control |
|---|---|---|
| Version blindness | Train on mixed-era text; can't tell 2012 law from 2025 law | Date-locked statute versions; offense-date vs procedure-date selection (D4) |
| Citation fabrication / page drift | Plausible-looking cites; pin cites guessed | Proposition-level authority DB; quote/pin verification; tags [V]/[A]/[K]/[U] |
| Cross-statute contamination | Similar provisions blended (404(b)/413/414; misdemeanor vs felony probation caps) | Side-by-side regime tables; "do not import" rules; regression tests |
| Superseded-law blindness | Citators flag case history, not statutory supersession | Supersession check in research protocol; Evidence Code 2013 cutoff rule |
| Silent deadline arithmetic | Will compute a date from incomplete inputs | Deterministic calculator with STOP conditions and three output tiers |
| Consensus as truth | Multi-agent agreement mistaken for verification | "Agent agreement is not authority" rule; adversarial auditor with independent inputs |
| Fact laundering | Prior summaries become "facts" | Fresh-review protocol; fact layers with record cites |
| Local-practice invention | Fabricated judge habits and local rules | Court profiles store only written sources; anecdote labeled |
| Overconfidence on science | Treats lab outputs as certainty | Forensic competency specs with uncertainty, validation, and expert-escalation triggers |
| Confidentiality leakage | Client facts in web queries | Query-sanitization rule; matter data never in public repos |

## 3. What "elite" means operationally

1. **Recall of material issues** ≥ 90% on benchmark matters (D10/D14), with every issue source-linked.
2. **Zero** unflagged unverified authority in court-facing output.
3. **Zero** VERIFIED-labeled deadlines computed from unverified inputs.
4. Correct procedural vehicle for every post-judgment scenario in the benchmark set.
5. Calibrated uncertainty: stated confidence matches observed accuracy within 10 points.
6. Attorney escalation on every jurisdictional deadline, waiver decision, client-testimony decision, and plea advice.

## 4. Current state of this package (honest)

- **BUILT-TESTED**: deadline calculator (22 rules, 30 tests); router + 16 reference modules; 7 agents; 5 templates; authority ledger.
- **VERIFIED core**: probation/revocation caps and procedure; DUI/ALS/implied consent; habeas limitation text; hearsay waiver; other-acts notice regimes; immunity burden/timing; guilty-plea appeal route.
- **IN PROGRESS (Vol. 2)**: offense library; forensic statutes; court intelligence seed; benchmark set and scorer; independent adversarial critique.
- **PROPOSED (not built)**: authority database service, citation-graph retrieval, docket monitoring, Clio/Dropbox connectors, multimodal evidence alignment (D9).
