# Coverage matrix and module triggers

Load the module file whose trigger matches. Several modules can apply to one request; load each one that does. Status levels measure different things, and tests do not establish legal competence:

`NOT STARTED` → `WORKFLOW IMPLEMENTED` (a written workflow exists) → `FIXTURE-TESTED` (run on synthetic fixtures with recorded results) → `LIVE-SOURCE-EXERCISED` (run against real public sources) → `ATTORNEY-VALIDATED` (George rated the output usable).

| Module | Load when | Status | Evidence, date |
|---|---|---|---|
| [intake](modules/intake.md) | new matter, new client, arrest just happened, "what do we have" | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [bond-bail](modules/bond-bail.md) | client in custody, bond hearing, bond conditions, bond revocation | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [charges-procedure](modules/charges-procedure.md) | indictment or accusation, elements, venue, limitation, demurrer, severance, merger, double jeopardy, speedy trial | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [search-seizure](modules/search-seizure.md) | stop, frisk, arrest, consent, warrant, phone or account search, location data, suppression | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [statements-identification](modules/statements-identification.md) | client statement, interrogation, Miranda, lineup, show-up, photo array | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [discovery-investigation](modules/discovery-investigation.md) | discovery requests, Brady, lost evidence, preservation letters, defense investigation | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [evidence](modules/evidence.md) | admissibility, hearsay, confrontation, other acts, experts, authentication, motions in limine | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [dui](modules/dui.md) | any DUI charge or fact (impairment, per se, refusal, blood, breath, SFST) | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [als](modules/als.md) | DUI arrest with license consequences, DDS notice, "can I still drive," ALS hearing, interlock permit | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [drugs](modules/drugs.md) | possession, intent to distribute, trafficking, lab reports, weights | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [violence](modules/violence.md) | homicide, assault, battery, self-defense, immunity, causation | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [sensitive-cases](modules/sensitive-cases.md) | family violence, sexual offenses, child witnesses, forensic interviews | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [other-offenses](modules/other-offenses.md) | theft, fraud, firearms, gang, attempt, conspiracy, party to a crime | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [pleas](modules/pleas.md) | plea offer, exposure, collateral consequences, client counseling | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [trial](modules/trial.md) | trial prep, voir dire, cross, exhibits, objections, charges, verdict form, directed verdict | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [sentencing](modules/sentencing.md) | sentencing hearing, mitigation, First Offender, conditional discharge, probation revocation, illegal sentence | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [ethics](modules/ethics.md) | confidentiality, represented persons, candor and adverse authority, investigation conduct, hosting client data | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |
| [post-trial](modules/post-trial.md) | motion for new trial, appeal, habeas, ineffective assistance, record restriction | WORKFLOW IMPLEMENTED | file written, 2026-11-13 |

Specialized areas (juvenile transfer, capital, immigration, federal, parole computation) are triage-and-refer only: [referral-boundaries](referral-boundaries.md).

No module has an authority row with all five checks done. On 2026-11-13, identity (check A) was verified by a research tool for the key DUI, ALS, bond, speedy-trial, motion-timing, discovery, identification, expert, post-trial, and precedent rows, and the bond, ALS, and DUI modules were corrected from those sources. That research does not raise any module above WORKFLOW IMPLEMENTED. Every module's authority needs and research status are in [authority-rows](authority-rows.md).

Stage workflows (what to do at each stage, control sheets, worksheets) are a separate layer: [workflows](workflows/README.md). Status: WORKFLOW IMPLEMENTED, file written 2026-12-10, source-reported from a Lexis+ AI notebook with corrections. The element-by-element [attack matrix](attack-matrix.md), carried from ga-criminal-defense-apex, holds research leads only.
