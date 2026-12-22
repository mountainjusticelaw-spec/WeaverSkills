# Stage workflows (Layer 3)

Load this when the task is about *where a case stands* and what has to happen next: a checklist for a stage, a control sheet, a worksheet, or the next step after an event. Topic analysis still comes from the [modules](../coverage-matrix.md); these files say when to use each one.

> **Source and status.** These files are a converted, corrected copy of a "Georgia Criminal-Law Workflow Notebook" that Lexis+ AI Protégé produced and the owner pasted on 2026-12-10 (the third revision, with Part X, juvenile delinquency, Part XI, navigation, and deadline citations added at sections 30.4, 62.2, 72.1 and 75.1–75.6 and in Appendices A, J and L; those additions are marked *Notebook revision 3*). Evidence label: **source-reported**. Lexis showed its sources as "verified by Shepard's citation check". That check was not repeated here, and it does not stand for the five checks in [authority-verification](../authority-verification.md). Status: WORKFLOW IMPLEMENTED (file written, 2026-12-10); not fixture-tested; legal accuracy not evaluated.

## How the layers fit

| Layer | What it holds | Where |
|---|---|---|
| 1. Standards | Labels, verification, deadline states, filing gate | firm skill `ga-research-standards`; [authority-verification](../authority-verification.md); [deadlines](../deadlines.md); [output-contracts](../output-contracts.md) |
| 2. Hub | Decision engine, response modes, non-negotiables | [SKILL.md](../../SKILL.md); [decision-engine](../decision-engine.md) |
| 3. Stage workflows | What to do at each stage of a case | this folder |
| 4. Tools and gates | Specialist analyzers and firm gates | [skill-routing](../skill-routing.md) |

## Stage map

| Stage | Workflow file | Topic modules | Tools and gates |
|---|---|---|---|
| Set-up, four-pass method, case control, elements, merger, defenses | [01-administration](01-administration.md) (sections 1–8) | [intake](../modules/intake.md), [charges-procedure](../modules/charges-procedure.md), [other-offenses](../modules/other-offenses.md), [violence](../modules/violence.md) | `ga-research-standards` |
| Investigation, search, arrest, custody clocks, commitment hearing | [02-investigation-arrest](02-investigation-arrest.md) (9–15) | [search-seizure](../modules/search-seizure.md), [discovery-investigation](../modules/discovery-investigation.md) | ga-search-warrant-analyzer, ga-arrest-warrant-evaluator, ga-constitutional-issue-spotter |
| Charging, venue, first appearance, bail, arraignment, immigration inquiry, competency | [03-charging-initial](03-charging-initial.md) (16–23) | [charges-procedure](../modules/charges-procedure.md), [bond-bail](../modules/bond-bail.md), [pleas](../modules/pleas.md) | ga-indictment-review; [referral-boundaries](../referral-boundaries.md) for immigration and competency |
| Deadlines, discovery, Brady, motions, statements and identification, speedy trial, continuances, pleas, trial readiness | [04-pretrial](04-pretrial.md) (24–33) | [discovery-investigation](../modules/discovery-investigation.md), [statements-identification](../modules/statements-identification.md), [evidence](../modules/evidence.md), [pleas](../modules/pleas.md) | `ga-criminal-deadline-sentinel`, ga-statement-consistency-check, ga-404b-evidence-analyzer, [filing_gate.py](../../scripts/filing_gate.py), `ga-proposed-order-candor-gate` |
| Trial, from jury selection to verdict and mistrial | [05-trial](05-trial.md) (34–44) | [trial](../modules/trial.md), [evidence](../modules/evidence.md) | ga-statement-consistency-check |
| Sentencing and disposition | [06-sentencing](06-sentencing.md) (45–54) | [sentencing](../modules/sentencing.md), [pleas](../modules/pleas.md) | `ga-statute-authority-ledger` for range statutes; parole and credit arithmetic are referrals |
| Title 40 traffic, DUI, licence, ALS | [07-traffic-dui](07-traffic-dui.md) (55–62) | [dui](../modules/dui.md), [als](../modules/als.md) | ga-field-sobriety-evaluator; crash and vehicle-data specialists |
| Probation and revocation | [08-probation](08-probation.md) (63–69) | [sentencing](../modules/sentencing.md) | `ga-criminal-deadline-sentinel` |
| Plea withdrawal, new trial, appeal, sentence correction, habeas, file closure | [09-post-judgment](09-post-judgment.md) (70–76) | [post-trial](../modules/post-trial.md) | `ga-criminal-deadline-sentinel` |
| Juvenile delinquency (Title 15) | [10-juvenile](10-juvenile.md) (77–84) | [intake](../modules/intake.md) | [referral-boundaries](../referral-boundaries.md): issue-spotting and referral only |
| Which section next, by event | [11-navigation](11-navigation.md) (85–86) | — | — |
| Fill-in worksheets, the deadline audit, quick reference, related-deadline register, stage intake and per-deadline checklist | [worksheets](worksheets.md) (Appendices A–T) | — | `ga-criminal-deadline-sentinel` for Appendices A, L, N, Q and S |

Names in `code` are firm skills in the WeaverSkills repository; the other ga-* names are specialist skills installed in the owner's account. Neither kind is bundled in this package. When one is not available, say so and do the step by hand under the same rules.

## Rules that apply to every file here

1. The workflows organize work. They never upgrade an authority check, a deadline's state or a document's status.
2. A statute summary in these files is a research lead until its row in [authority-rows](../authority-rows.md) shows the checks the use needs.
3. "File", "serve", "notify" and "transmit" in a checklist mean *prepare for the attorney*. Nothing leaves the firm without the owner's approval of that specific item.
4. A period of days in a checklist is source-reported. Dates are computed under [deadlines](../deadlines.md) and stay *Proposed* until a named person verifies them.
5. Checklists written for the State (sections 16, 26.4 and 39.2) are used to anticipate the State's position.

## Corrections

Changes from the Lexis text, each marked **[Correction]** where it appears:

| Where | Change | Why | Evidence label |
|---|---|---|---|
| 2.1, "Act" pass | "File, serve, disclose…" became "prepare … for the attorney" | Non-negotiables in SKILL.md; firm decision 0038 | Verified against the firm rules |
| 7.4 | Added the successive-prosecution bar, O.C.G.A. § 16-1-7(b) | The Lexis text covers former jeopardy but not the statutory single-prosecution bar | Lead, UNVERIFIED (from memory) |
| 14.4 (new) | Added warrantless-arrest presentation, O.C.G.A. § 17-4-62 | The Lexis text covers only arrests under a warrant (§ 17-4-26) | Lead, UNVERIFIED (from memory) |
| 16, 26.4, 39.2 | Marked as the State's side | This is a defense skill | Judgment |
| 20.2 | Pointed to AR-BOND-01 to 04 | The Lexis paragraph covers only sureties | Verified against authority-rows (identity PASS 2026-11-13) |
| 21.3 | Cross-checked with AR-PROC-04 | Same ten-day rule | Verified against authority-rows (identity PASS 2026-11-13) |
| 24, Part IX, Part X, Appendices A and L | Deadline routing note | Deadline rules in [deadlines](../deadlines.md) | Verified against the package rules |
| 30.3 | "Serve every required prosecuting official" became service on the prosecutor and the assigned judge | AR-PROC-02 summary of § 17-7-170 | Verified against authority-rows (identity PASS 2026-11-13) |
| 62 | Added the 30-day ALS request clock | The Lexis text gives no period | Verified against authority-rows AR-ALS-01 (identity PASS 2026-11-13) |
| Part X | Referral-boundary note | Juvenile matters are outside core coverage | Verified against [referral-boundaries](../referral-boundaries.md) |
| 30.4, 62.2, 72.1, 75.1–75.6; Appendices A, J, L | Deadline paragraphs and citations from the notebook's third revision, marked *Notebook revision 3* | The user supplied the third revision; the converted files lacked it | Source-reported: Lexis text with its own Shepard's note, not checked here |
| 70.1, 72.1, Appendices O.3, R, T.7 and T.8 | Added the application required to appeal from a guilty plea, and the time to move to withdraw one | The Lexis text gives only the notice of appeal and no withdrawal period; H.B. 176 (2025) changed both | Source-reported 2026-12-16 (AR-POST-08, AR-POST-09) |
| Appendix O (new) | Deadline and currentness audit from a fourth Lexis response | It names which hard-coded periods need a trigger and a version check; the notebook's "Current Through" header is not carried, because the audit itself says currentness is not established | Source-reported |
| Appendix O.8 (new) | Fifth response: calendaring rules, current-through protocol, register rows for state habeas, federal criminal appeal and federal habeas appeal | Lexis was asked to integrate the audit into the sections but reissued the appendix instead | Source-reported |
| 14.1, 14.4, 21.3, 30.4, 62.2, 72.1, 74.1, 75.1, 78.2, 79.1, 83.1 | "Verification flags" line under each heading | The integration the fifth response did not do: each deadline paragraph now carries its Appendix O flags at the point of use | Judgment, applying Appendix O |
| Appendices P and S (new) | Quick reference (sixth response) and per-deadline checklist (seventh, with eighth and ninth additions), condensed | Desk tools for the Appendix O controls | Source-reported |
| Appendix Q (new) | Consolidated related-deadline register (eighth response), with three register flags | Tracks dependent deadlines in one matter | Source-reported |
| Appendix R (new) | Stage-specific deadline intake (ninth response), rewritten for Georgia | Lexis framed it for federal court and dropped terms of court; the prompts now point to this notebook's Georgia sections and authority rows, with federal items kept only as an overlay | Source-reported structure; Georgia mapping is judgment |
| Appendix T (new); 14.4, 30.4, R.2, R.4 | Georgia forum, court-term and trigger controls (tenth response): presentation under Unif. Super. Ct. R. 26.1, capital demands under § 17-7-171, Rule 31.1 trial notices, notice-of-appeal contents under § 5-6-37, an event-to-deadline cross-check and seven flags; notes at the sections they touch | The tenth response revised the checklist for Georgia state proceedings; its one case citation (immunity-motion timing) is not carried | Source-reported; rule and statute texts are leads until verified (B-183) |
| 45.1, 46.1, 50.1, 65.3, 66.3, 66.4, 68.1, 68.3, 68.5, 69.5, 73.4 | Commands to calculate confinement credit, remaining sentence, release, reporting, incentive, halfway, completion and probation-expiration dates became: collect the records, refer the computation to George or a specialist, and record who computed and who verified it. 68.5 records figures as asserted or found | Sentence-credit and release arithmetic is a referral under [deadlines](../deadlines.md) rule 5 and [referral-boundaries](../referral-boundaries.md); the Lexis text contradicted both (technical audit on PR #118, finding WS118-02) | Verified against the package rules |

Not carried from the Lexis session: the case citations in its first, shorter answer (for example *Smallwood*, *McNeely*, *Riley*, *Grube*, *Lamberson*, *Dickerson*). They could not be checked here because both case-law research connectors were unavailable on 2026-12-10, so they appear nowhere in this package. Re-check them before use.

Conversion: plain text to Markdown by a script (headings, bullets and tables); wording otherwise unchanged. Section numbers match the Lexis notebook, so its navigation guide (Part XI) still works.
