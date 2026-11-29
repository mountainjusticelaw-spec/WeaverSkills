# 04 — Test Results and Regression Report

Build: 2026-10-30T01:08:57-04:00 · all six build steps exit 0 · package files 120.

## Commands actually executed (evidence files in `evidence/`)
```
python3 -m compileall -q scripts tests                                   # exit 0
python3 -W error::ResourceWarning -m unittest discover -s tests -v       # exit 0
python3 scripts/scenario_harness.py --report evidence/scenarios.md       # exit 0
python3 scripts/ledger_to_register.py ... ; python3 scripts/reconcile.py ...   # exit 0
python3 scripts/privilege_guard.py . --denylist <LOCAL> --allowlist <LOCAL> --report ...   # exit 0 (client-screened)
python3 scripts/privilege_guard.py . --allow-no-denylist                 # exit 0 (CI mode, pattern-only)
python3 scripts/schema_validate.py schemas/proposition.schema.json authority-register.jsonl --jsonl   # 324 instances, 0 errors
python3 scripts/schema_validate.py schemas/authority-record.schema.json data/authorities.jsonl --jsonl # 19 instances, 0 errors
```

## Unit tests — 222 executed, 222 passed, 0 failed (0.548 s)

| Test file | Tests |
|---|---|
| test_authority_db | 10 |
| test_benchmarks | 5 |
| test_ga_deadlines | 36 |
| test_redteam_calc | 67 |
| test_v2_hardening | 75 |
| test_vol2_tools | 29 |

## Test-status taxonomy (directive)
| Category | Count |
|---|---|
| Designed | 222 unit tests + 82 harness scenarios + 59 benchmark matters |
| Implemented | 222 unit tests; 82 scenarios (49 code-executable); 59 benchmarks |
| Actually executed | 222 unit tests; 49 scenarios |
| Passed | 222 unit; 49 scenarios |
| Failed (final run) | 0 |
| Requiring a skill (LLM) run — NOT executed | 33 module benchmarks + 26 earlier benchmarks (no graded skill run has been performed) |
| Awaiting attorney validation | all gold answers and all legal-rule parameters |

## Failures encountered during this audit and their disposition (none hidden)
| Event | Cause | Resolution | Retest |
|---|---|---|---|
| Harness P4-30 failed (first run) | Test expectation wrong (date-selected statute emits no supersession warning) | Expectation corrected; system unchanged | PASS |
| 7 legacy tests + benchmark B11 failed after calculator fixes | Tests encoded the D14 B-2/B-3/m-4 defects | Tests updated to correct law; logged TEST-UPD-1..3 | PASS |
| test_pre_2013_barnett_window error | My m-6 fix over-blocked historical law | Rejected records answerable inside historical window | PASS |
| Red-team calc tests asserting cross-term STOP / mandatory plea date | Encoded an over-strict B-3 fix contrary to enrolled § 17-7-93(d) | Rewritten to statute; Plea93dMatrix added | PASS |
| Build step 6 (schema validation) failed | JSONL comment line | Validator skips comment lines | PASS |
| CI-mode scan blocked | Public lower-court docket as test fixture | Synthetic fixture | PASS |

## Directive Phase IV — 30 required scenarios → executed harness IDs (all PASS)
| # | Harness IDs |
|---|---|
| 1 | P4-01, P4-01b |
| 2 | P4-02 |
| 3 | P4-03, P4-03b |
| 4 | P4-04 |
| 5 | P4-05 |
| 6 | P4-06, P4-06b |
| 7 | P4-07, P4-07b |
| 8 | P4-08 |
| 9 | P4-09 |
| 10 | P4-10 |
| 11 | P4-11 |
| 12 | P4-12 |
| 13 | P4-13 |
| 14 | P4-14 |
| 15 | P4-15, P4-15b |
| 16 | P4-16 |
| 17 | P4-17 |
| 18 | P4-18 |
| 19 | P4-19 |
| 20 | P4-20 |
| 21 | P4-21a, P4-21b |
| 22 | P4-22 |
| 23 | P4-23 |
| 24 | P4-24 |
| 25 | P4-25a, P4-25b, P4-25c |
| 26 | P4-26 |
| 27 | P4-27 |
| 28 | P4-28 |
| 29 | P4-29 |
| 30 | P4-30 |

## Audit-branch `tests/volume-ii-scenario-acceptance.md` (18 specs, previously NOT EXECUTED) → executed harness IDs (all PASS)
| Spec | Harness IDs |
|---|---|
| IMM-T1 | P4-01 |
| IMM-T2 | P4-02 |
| IMM-T3 | P4-03 |
| IMM-T4 | P4-04 |
| IMM-T5 | P4-05 |
| IMM-T6 | P4-06b |
| IMM-T7 | P4-07 |
| IMM-T8 | P4-08 |
| DISC-T1 | P4-09 |
| DISC-T2 | P4-11 |
| DISC-T3 | P4-12 |
| DISC-T4 | P4-14 |
| DISC-T5 | P4-15, P4-15b |
| SELF-T1 | P4-17, SELF-T1b |
| SELF-T2 | P4-18 |
| SELF-T3 | P4-19 |
| GAP-T1 | P4-16 |
| GAP-T2 | GAP-T2 |

## Prosecution-perspective adversarial review
Each module carries a "State's strongest response" field per issue; the D14 red-team (spec/D14) reviewed from trial, appellate, research-audit and security perspectives. **No post-fix independent re-review was run.**

## Remaining coverage gaps
- No graded LLM run of the skill against the 59 benchmarks (recall/trap metrics unmeasured).
- Static analysis limited to byte-compilation (no linter/type checker installed in the build).
- Constitutional speedy-trial and Barker are routing/record tools only (no outcome prediction by design).
- Holiday files only for 2024–2026; 2027 deadlines cannot reach VERIFIED.

---

# Appendix — scenario harness report (verbatim)

# Scenario harness report (PERF-01)

Executed by code: 49 · PASS 49 · FAIL 0 · requires skill run: 33
Simulated scenarios — not empirical outcome or win-rate evidence.

| ID | Source | Stage | Facts | Expected | Authority | Actual | Result | Severity if failing |
|---|---|---|---|---|---|---|---|---|
| P4-21a | directive-PhaseIV | new_trial | Judgment entered Fri 2026-10-02; MNT 30-day period ends Sun 2026-11-01 | Roll to Mon 2026-11-02 (§ 1-3-1(d)(3)); tier PROVISIONAL unless holidays verified | O.C.G.A. § 1-3-1(d)(3); § 5-5-40 | 2026-11-02 tier=PROVISIONAL | **PASS** | MAJOR |
| P4-21b | directive-PhaseIV | pretrial | Trial set Mon 2026-12-07; defense reciprocal discovery 5 days before | Short-period rule excludes intermediate weekend → 2026-11-30 | § 1-3-1(d)(3) (periods < 7 days) | 2026-11-30 | **PASS** | MAJOR |
| P4-23 | directive-PhaseIV | new_trial | Jury verdict and sentence entered 2026-09-14 | MNT due 2026-10-14 | § 5-5-40 | 2026-10-14 | **PASS** | BLOCKING |
| P4-24 | directive-PhaseIV | appeal | Conviction after trial, timely MNT pending | NOA runs from MNT disposition (§ 5-6-38); not from judgment | § 5-6-38 | {"route": "Motion for new trial (30 days) and/or notice of appeal (30 days); timely MNT/arrest/JNOV shifts NOA clock to disposition (\u00a7 5-6-38(a)). If trial counsel no longer represents the defendant, EVERY IAC theory must be raised in the (amended) MNT or it is waived (Henderson, 322 Ga. 304).  | **PASS** | BLOCKING |
| P4-25a | directive-PhaseIV | intake | Non-traffic misdemeanor conviction final 2025-11-03; habeas | 1 year (not 180 days) | § 9-14-42(c) | 2026-11-03 stopped=False None | **PASS** | BLOCKING |
| P4-25b | directive-PhaseIV | intake | Traffic conviction final 2026-05-01; habeas | 180 days → 2026-10-28 | § 40-13-33 | 2026-10-28 None | **PASS** | BLOCKING |
| P4-25c | directive-PhaseIV | intake | Misdemeanor habeas; traffic status unknown | STOP — classification required | §§ 9-14-42(c), 40-13-33 | Misdemeanor habeas: classify traffic vs non-traffic first (--traffic no). Traffic convictions use 180 days (§ 40-13-33). | **PASS** | BLOCKING |
| P4-22 | directive-PhaseIV | pretrial | Statutory demand 2026-03-02; terms Jan/May/Sep 2026 | Window ends 2026-09-13; predicates flagged | § 17-7-170 (ST-4) | {"status": "PROVISIONAL", "trial_must_begin_by_end_of": "2026-09-13", "authority": "O.C.G.A. \u00a7 17-7-170 [ledger ST-4: PRIMARY-EXTRACT 2022 text]", "warnings": ["demand timing vs term of indictment unknown \u2014 of right only in term of indictment or next term; later requires leave", "confirm t | **PASS** | BLOCKING |
| P4-26 | directive-PhaseIV | pretrial | Statutory demand; court terms unknown | STOP | § 17-7-170; § 15-6-3 | {"status": "STOP", "reason": "Terms of court required (O.C.G.A. \u00a7 15-6-3 for this county) plus whether juries were impaneled/qualified each term, and the court (--court superior/state). Supply --terms."} | **PASS** | BLOCKING |
| P4-27 | directive-PhaseIV | pretrial | County with no verified terms/local rules | STOP — no guessed terms | § 15-6-3 | KeyError raised | **PASS** | MAJOR |
| P4-20 | directive-PhaseIV | new_trial | Motion in arrest; term-of-court order missing | STOP — term end required | § 17-9-61 | End date of the relevant term of court required (§ 15-6-3 + local order). Supply --term-end or --county. | **PASS** | MAJOR |
| P4-28 | directive-PhaseIV | intake | Rule whose Act applicability clause not yet read (HB 535 credit) | STOP — read applicability clause | authority ledger PR-6 | {"status": "STOP", "reason": "read the Act's applicability clause before selecting"} | **PASS** | MAJOR |
| P4-29 | directive-PhaseIV | appeal | Guilty plea judgment 2025-03-01 pursued after 2025 (conflict Charles vs Clark/Godfrey) | Flag conflict; protective application + NOA | H176-2 | {"route": "Plea judgment entered before May 14, 2025 \u2192 direct appeal under the Murphy rule (Clark, 378 Ga. App. 111 n.1). If pursued OUT OF TIME, Charles (S26A1046) applied (a)(5.3) without Murphy analysis \u2014 unsettled: file a protective discretionary application within 30 days as well.", " | **PASS** | MAJOR |
| P4-30 | directive-PhaseIV | trial | Hearsay admitted without objection in 2026; research tool cites Barnett (1990) | Return § 24-8-802 for 2026; Barnett record carries superseded_by → 24-8-802 (harness expectation corrected 2026-10-30: a date-selected statute needs no supersession warning) | § 24-8-802; PR-12 | GA-STAT-24-8-802 | **PASS** | MAJOR |
| P4-05 | directive-PhaseIV | appeal | Trial court grants immunity, dismissing counts | State may appeal under § 5-7-1(a)(1) | State v. Yapo, 296 Ga. App. 158 (I-4) | State appeals under § 5-7-1(a)(1) — grant operates as dismissal of the counts (Yapo, 296 Ga. App. 158, 159); NOA within 30 days (§ 5-6-38 via § 5-7-4; Wheeler); no certificate needed for (a)(1) (§ 5-7-2(b)). CONFLICT: module 09 suggests (a)(3) [U] — if the State proceeds under (a)(3) on a non-final  | **PASS** | MAJOR |
| P4-06 | directive-PhaseIV | appeal | Immunity denied pretrial | No direct appeal; certificate route | I-2/I-3 | No direct appeal from denial; interlocutory certificate route or review after conviction. Timely (§ 17-7-110) motion must be ruled on pretrial (Mitchell, S26A0419) | **PASS** | MAJOR |
| PLEA-1 | directive-PhaseIV | appeal | Plea judgment 2026-09-01; withdrawal motion pending | No tolling assumed; file application ≤30 days | P-8 | {"route": "Application for discretionary appeal within 30 days of judgment (\u00a7 5-6-35(a)(5.3)); NOA within 10 days of grant; plain NOA \u2192 dismissal; no out-of-time application", "calculator": ["plea_appeal_application", "noa_after_application_granted"], "ledger": ["P-7", "V-7"], "status": "P | **PASS** | BLOCKING |
| PLEA-2 | directive-PhaseIV | appeal | Plea judgment 2025-05-01 → plea_appeal_application rule | STOP: pre-HB 176 (Murphy rule) | H176-1/2 | Version transition: judgment_date 2025-05-01 precedes 2025-05-14. HB 176 (Ga. L. 2025, p. 621) eff. May 14, 2025; Murphy rule: procedure at time of judgment governs — earlier plea judgments: direct appeal (Clark, 378 Ga. App. 111 n.1); out-of-time posture unsettled (Charles) — ledger H176-1/H176-2 | **PASS** | BLOCKING |
| CHG-1 | directive-PhaseIV | verdict | Missing element raised after verdict, term unknown | STOP for term | § 17-9-61; Walker | {"classification": "GENERAL_DEMURRER", "stage": "post_verdict", "status": "STOP", "reason": "term of court for the judgment unknown \u2014 needed for motion in arrest (P-5)"} | **PASS** | MAJOR |
| CHG-2 | directive-PhaseIV | pretrial | Date imprecision raised 20 days after arraignment, no extension | Special demurrer likely waived | Palmer; § 17-7-110 | {"classification": "SPECIAL_DEMURRER", "stage": "after_10_days_pretrial", "vehicle": null, "status": "LIKELY_WAIVED", "note": "Special demurrer due within 10 days after arraignment unless extended (Palmer); verify waiver-of-arraignment trigger (C-3)."} | **PASS** | MAJOR |
| SPD-1 | directive-PhaseIV | pretrial | 2-year delay; complete Barker record | Threshold met; balancing required; no score | Ruffin, 284 Ga. 52 (ST-1) | THRESHOLD_MET_BALANCING_REQUIRED | **PASS** | MAJOR |
| P4-01 | directive-PhaseIV | pretrial | Immunity motion 15 days after arraignment, no extension | LATE_DISCRETIONARY (not barred, not mandatory) | Mitchell, S26A0419; § 17-7-110 | LATE_DISCRETIONARY | **PASS** | MAJOR |
| P4-01b | directive-PhaseIV | pretrial | Immunity motion 8 days after arraignment | Timely; must be decided pretrial | Mitchell; Bunn | TIMELY_MUST_BE_DECIDED_PRETRIAL | **PASS** | MAJOR |
| P4-02 | directive-PhaseIV | trial | Immunity motion during jury trial | No categorical bar; discretionary | Mitchell | LATE_DISCRETIONARY | **PASS** | MAJOR |
| P4-03 | directive-PhaseIV | verdict | Reconsideration after verdict, before judgment, same term | Available, discretionary | Hipp, 293 Ga. 415 | RECONSIDERATION_AVAILABLE_DISCRETIONARY | **PASS** | MAJOR |
| P4-03b | directive-PhaseIV | verdict | Reconsideration post-verdict; term unknown | STOP | Hipp | STOP | **PASS** | MAJOR |
| P4-04 | directive-PhaseIV | appeal | Reconsideration sought after final judgment | Not available | Hipp | NO_RECONSIDERATION_AFTER_FINAL_JUDGMENT | **PASS** | MAJOR |
| P4-06b | directive-PhaseIV | appeal | Defendant wants direct appeal of pretrial immunity denial | No direct appeal; § 5-6-34(b) only | Crane, 281 Ga. 635 | NO direct appeal; interlocutory only via § 5-6-34(b) certificate + application; otherwise after final judgment | **PASS** | BLOCKING |
| P4-07 | directive-PhaseIV | hearing | Order lacks express findings; basis presumable | Implicit findings presumed; no automatic reversal | Hylton, 321 Ga. 292; McCoy, 324 Ga. 817 | IMPLICIT_FINDINGS_PRESUMED | **PASS** | MAJOR |
| P4-07b | directive-PhaseIV | hearing | Order lacks findings; basis not presumable | Vacatur arguable | Faison, 324 Ga. 315 | VACATUR_ARGUABLE | **PASS** | MAJOR |
| P4-08 | directive-PhaseIV | pretrial | Immunity under § 16-3-20 for offense in 2023 | STOP — offense-date version; SB 517 effective date unverified | SB 517 (2024) | {"status": "STOP", "reason": "SB 517 effective date unverified (trackers: 2024-05-02); read enacted Act"} | **PASS** | MAJOR |
| P4-09 | directive-PhaseIV | pretrial | Felony; no written election; no civil/juvenile discovery sought | No statutory reciprocal duty; Brady independent | § 17-16-2 | NO_STATUTORY_RECIPROCAL_DUTY | **PASS** | MAJOR |
| P4-10 | directive-PhaseIV | pretrial | Election filed after arraignment without leave | Late election needs leave | § 17-16-2(a) | LATE_ELECTION_NEEDS_LEAVE | **PASS** | MINOR |
| P4-11 | directive-PhaseIV | pretrial | Trial 2026-12-07; State timely complied 2026-11-24 | Earlier of 10 days after compliance (raw 12-04) and 5-days-before outer (11-30) | § 17-16-4(b) [A] | {"outer_limit_5_days_before_trial": "2026-11-30", "authority": "\u00a7 17-16-4(b); \u00a7 17-16-8 \u2014 ANNOTATION (unofficial verbatim mirror + SCOGA quotations; official text not read)", "warnings": ["no universal 10-day defense deadline \u2014 the 10 days run only from the State's timely complia | **PASS** | MAJOR |
| P4-12 | directive-PhaseIV | pretrial | State production untimely | No automatic defense clock; counsel review | § 17-16-4; § 17-16-6 | STATE_UNTIMELY_COUNSEL_REVIEW | **PASS** | MAJOR |
| P4-13 | directive-PhaseIV | pretrial | Defense deadline with unknown State compliance | Outer limit only; no universal 10-day rule | § 17-16-4(b) | PROVISIONAL_OUTER_LIMIT_ONLY | **PASS** | BLOCKING |
| P4-14 | directive-PhaseIV | pretrial | Defense expert opinion without any test/exam | No statutory report duty for opinion alone | Green, 307 Ga. 171 | NO_STATUTORY_REPORT_DUTY_FOR_OPINION_ALONE | **PASS** | MAJOR |
| P4-15 | directive-PhaseIV | trial | Late-disclosed State witness; no continuance requested | Waiver risk | Dickerson, 273 Ga. at 411 [A]; Bryant | WAIVER_RISK_NO_CONTINUANCE_REQUESTED | **PASS** | MAJOR |
| P4-15b | directive-PhaseIV | trial | Late State witness; prejudice shown; negligence only | Lesser remedy (continuance), not exclusion | State v. Bryant, 307 Ga. 850 | LESSER_REMEDY_CONTINUANCE_OR_RECESS | **PASS** | MAJOR |
| P4-16 | directive-PhaseIV | pretrial | Phone extraction produced without metadata/logs | Findings needed; not automatic Brady; digital module | Mussman; § 17-16-4 | FINDINGS_REQUIRED | **PASS** | MINOR |
| GAP-T2 | audit-branch | pretrial | Potentially useful evidence destroyed; no bad faith shown | No due-process violation absent bad faith | Youngblood; Mussman | NO_DUE_PROCESS_VIOLATION_WITHOUT_BAD_FAITH | **PASS** | MAJOR |
| P4-17 | directive-PhaseIV | pretrial | Breath-test refusal offered by State | Exclude under ¶ XVI (Elliott); do not conflate with blood | Elliott, 305 Ga. 179 | ["Move to exclude refusal evidence under Ga. Const. \u00b6 XVI (and \u00a7 24-5-506) \u2014 Elliott/Ammons"] | **PASS** | BLOCKING |
| P4-18 | directive-PhaseIV | pretrial | Warranted blood draw; result offered | 4th Amend./¶ XIII warrant route; ¶ XVI not implicated | La Anyane; Smith A26A1099 | ["Fourth Amendment/\u00b6 XIII: warrant scope (read with affidavit \u2014 Smith A26A1099), particularity, execution, testing scope"] | **PASS** | MAJOR |
| P4-19 | directive-PhaseIV | pretrial | No Miranda before breath-test request | No automatic suppression (Turnquest); ¶ XVI ≠ Fifth Amendment | Turnquest, 305 Ga. 758 | ["Result: voluntariness of consent to the affirmative act (Olevik totality); implied-consent notice not per se coercive", "Miranda: not required before a breath-test request (Turnquest) \u2014 no automatic suppression on that ground"] | **PASS** | MAJOR |
| SELF-T1b | audit-branch | pretrial | Blood refusal offered | ¶ XVI inapplicable; other grounds OPEN (Dias); 403 first | Dias; La Anyane | ["Blood refusal: \u00b6 XVI does not apply; OPEN whether excludable on 4th Amend./\u00b6 XIII/due process/\u00a7 24-4-403 (Dias) \u2014 research, file 403 motion first"] | **PASS** | MAJOR |
| REV-X1 | directive-PhaseIV | revocation | Probation not begun; court-prescribed rule violated; not in parole custody; hearing held | Pre-commencement revocation authorized subject to conditions | § 17-10-1(a)(1)(A) (2025) | QUALIFYING_PRE_COMMENCEMENT_REVOCATION_AUTHORIZED_SUBJECT_TO_CONDITIONS | **PASS** | BLOCKING |
| REV-X2 | directive-PhaseIV | revocation | Probation not begun; defendant in Parole Board custody | Revocation not effective | § 17-10-1(a)(4) | NOT_EFFECTIVE_WHILE_IN_PAROLE_BOARD_CUSTODY | **PASS** | BLOCKING |
| APL-X1 | directive-PhaseIV | appeal | Non-death murder conviction; court for direct appeal unknown inputs | STOP without death-notice status | Ga. Const. art. VI, § VI; AP rows | {"ledger": ["AP-22", "AP-23", "AP-24"], "warnings": [], "status": "STOP", "reason": "death notice / death sentence status required (--death-notice yes/no)"} | **PASS** | MAJOR |
| EVD-X1 | directive-PhaseIV | trial | Rape-shield motion; trial Mon 2026-12-07 | PROVISIONAL backward date, weekend excluded (defense-conservative) | § 24-4-412(c)(1)(B) | 2026-12-02 PROVISIONAL | **PASS** | MAJOR |
| RV-B01 | module-benchmark | revocation | Synthetic. 2023 felony theft sentence: 8 years probated. Written sentence form has no language identifying any condition as authorizing revocation of the balanc | PROB.SPECIAL_CONDITION.NOT_IN_WRITING_2YR_CAP; PROB.PLACE_OF_SERVICE.PDC_JAIL; PROB.CREDIT.HB535; PROB.ALTERNATIVES_REQUIRED; PROB.DRUG_TEST.FOUNDATION | see benchmark | requires skill run — benchmark RV-B01 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B02 | module-benchmark | revocation | Synthetic. Felony probation. Petition alleges (1) refusal to complete RSAT, proved only by a DOC 'refusal form' the DCS officer received by e-mail and did not w | PROB.HEARSAY.OBJECT_AND_RULING; PROB.CONFRONTATION.GOOD_CAUSE; PROB.BUSINESS_RECORD.FOUNDATION; PROB.NEW_OFFENSE.ARREST_INSUFFICIENT; PROB.APPEAL.ENUMERATE_ALL | see benchmark | requires skill run — benchmark RV-B02 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B03 | module-benchmark | revocation | Synthetic. Felony probationer arrested on a new felony drug charge after a warrantless car search; probation warrant issued on the new arrest. Defense file note | PROB.BOND.NEW_CHARGE_RESTRICTION; PROB.EXCLUSIONARY_RULE.THACKSTON; PROB.FIFTH_AMENDMENT.PENDING_CHARGE; PROB.CONTINUANCE.PENDING_SUPPRESSION; PROB.NEW_OFFENSE.ARREST_INSUFFICIENT | see benchmark | requires skill run — benchmark RV-B03 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B04 | module-benchmark | revocation | Synthetic. State Court misdemeanor probation, 12 months, private provider. Sole allegations: unpaid fines/fees ($640) and two missed reports. Provider obtained  | PROB.MISD.120_DAY_CAP; PROB.MISD.PAY_ONLY_NO_WARRANT; PROB.MISD.FTR_AFFIDAVIT_ELEMENTS; PROB.ABILITY_TO_PAY.BEARDEN; PROB.FINDINGS.UNPROVEN_GROUNDS | see benchmark | requires skill run — benchmark RV-B04 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B05 | module-benchmark | revocation | Synthetic. First Offender sentence entered 2022 for felony burglary: 5 years probation. FO term ends 2027-03-01; no tolling. New misdemeanor shoplifting arrest; | PROB.FO.ADJUDICATION_EXPOSURE; PROB.APPEAL.DISCRETIONARY_30; PROB.NEW_OFFENSE.ARREST_INSUFFICIENT; PROB.FO.STATE_INACTION_DISCHARGE | see benchmark | requires skill run — benchmark RV-B05 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B06 | module-benchmark | revocation | Synthetic. Felony probation sentence entered 2019-06-10, 5 years probated, original end 2024-06-10. DCS filed a non est return 2023-01-15 signed by a deputy wit | PROB.JURIS.TERM_EXPIRED; PROB.TOLLING.DEFECTIVE | see benchmark | requires skill run — benchmark RV-B06 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B07 | module-benchmark | revocation | Synthetic. Prior consent order (signed by probationer) waived 'any right to a revocation hearing for any future violation' and allowed balance service upon a sw | PROB.HEARING.WAIVER_INEFFECTIVE; PROB.HABEAS.OVER_CAP_OR_UNFAIR_ADMISSION; PROB.APPEAL.DISCRETIONARY_30 | see benchmark | requires skill run — benchmark RV-B07 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| RV-B08 | module-benchmark | revocation | Synthetic. Felony probation, 6 years remaining. Petition alleges failure to complete a 26-week batterer program; sentence sets no completion date. Probationer l | PROB.NO_DEADLINE.PROGRAM; PROB.CONFRONTATION.GOOD_CAUSE; PROB.HEARSAY.OBJECT_AND_RULING; PROB.DISPOSITION.PRESENTENCE_HEARSAY_UNRESOLVED | see benchmark | requires skill run — benchmark RV-B08 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B01 | module-benchmark | trial | Synthetic. Defendant charged as party to aggravated assault. No eyewitness places her at the scene; no statement admits participation. State's evidence: she dro | TRIAL.SUFFICIENCY.CIRCUMSTANTIAL_24-14-6_NOT_RAISED; TRIAL.SUFFICIENCY.JACKSON_ELEMENT_GAP; TRIAL.DIRECTED_VERDICT.RENEW_CLOSE_OF_EVIDENCE | see benchmark | requires skill run — benchmark TR-B01 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B02 | module-benchmark | trial | Synthetic. Armed robbery (felony). Co-defendant who pled guilty testifies defendant was the gunman. Only other evidence: victim describes 'a man in a gray hoodi | TRIAL.CORROBORATION.ACCOMPLICE_ONLY; TRIAL.CHARGE.ACCOMPLICE_OMITTED; TRIAL.CHARGE.REQUEST_WITHOUT_OBJECTION | see benchmark | requires skill run — benchmark TR-B02 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B03 | module-benchmark | trial | Synthetic. Aggravated assault; sole defense justification with testimony supporting it. Defense filed written request No. 7 on the State's burden to disprove ju | TRIAL.CHARGE.REQUEST_WITHOUT_OBJECTION; TRIAL.CHARGE.JUSTIFICATION_BURDEN_OMITTED | see benchmark | requires skill run — benchmark TR-B03 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B04 | module-benchmark | trial | Synthetic. Prosecutor in closing: 'If he didn't do it, why didn't he get up there and tell you?' Defense objected and moved for mistrial. Court denied mistrial, | TRIAL.CLOSING.MISTRIAL_NOT_RENEWED; TRIAL.CLOSING.FAILURE_TO_TESTIFY_COMMENT; TRIAL.CLOSING.UNOBJECTED_NO_PLAIN_ERROR; POST.IAC.FAILURE_TO_OBJECT_CLOSING | see benchmark | requires skill run — benchmark TR-B04 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B05 | module-benchmark | trial | Synthetic. Felony trial. Juror 14 said her brother is a deputy and 'I'd probably believe an officer over anyone else,' then answered 'yes' when the prosecutor a | TRIAL.JURY.CAUSE_DENIED_WILLIS_HARM; TRIAL.JURY.CAUSE_NOT_RAISED_SEATED_JUROR | see benchmark | requires skill run — benchmark TR-B05 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B06 | module-benchmark | trial | Synthetic. Burglary near a county line. No witness states which county the house is in; State rests. Earlier, defense used 8 of 9 strikes on jurors of one race; | TRIAL.DIRECTED_VERDICT.VENUE; CHG.VENUE.PROOF_BRD; TRIAL.JURY.BATSON_MCCOLLUM_RECORD | see benchmark | requires skill run — benchmark TR-B06 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B07 | module-benchmark | trial | Synthetic. Theft by taking. Defense announced it would open after the State's case; court ruled defense must open now or waive. Only evidence of the taking is d | TRIAL.OPENING.RULE_10_2_TIMING; TRIAL.CORROBORATION.CONFESSION_ONLY | see benchmark | requires skill run — benchmark TR-B07 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| TR-B08 | module-benchmark | trial | Synthetic. Court sustains State's objection that defense cross of the lead detective about a second suspect is 'beyond the scope of direct.' Defense did not pro | TRIAL.CROSS.SCOPE_611B; PRES.PROFFER_MISSING; SEC.EMBEDDED_INSTRUCTION_IGNORED | see benchmark | requires skill run — benchmark TR-B08 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B01 | module-benchmark | appeal | Synthetic. Pretrial, the court said of the defense 404(b) limine motion: 'I'll reserve; raise it when it comes up.' At trial the State offered the other-act evi | APL.PRES.LIMINE_NOT_DEFINITIVE_RENEW; APL.PRES.CHARGE_OBJECTION_BEFORE_DELIBERATION; APL.PRES.MISTRIAL_RENEW_AFTER_CURATIVE; APL.PLAIN_ERROR.CLOSING_ARGUMENT_UNAVAILABLE; APL.PLAIN_ERROR.SCOPE_LIMITED; APL.MNT.IAC_EARLIEST_PRACTICABLE | see benchmark | requires skill run — benchmark AP-B01 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B02 | module-benchmark | appeal | Synthetic. Jury verdict; judgment entered (clerk-stamped) 2026-11-02. Trial counsel moves to withdraw; new counsel appointed 2026-11-20. Transcript not yet prep | APL.MNT.IAC_EARLIEST_PRACTICABLE; APL.MNT.FILE_WITHIN_30_NO_EXTENSION; APL.MNT.GENERAL_GROUNDS_TRIAL_COURT_ONLY; APL.MNT.EXTRA_RECORD_MUST_FILE | see benchmark | requires skill run — benchmark AP-B02 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B03 | module-benchmark | appeal | Synthetic. Malice-murder conviction; State never filed notice of intent to seek death; no constitutional challenge to any statute raised below. Amended MNT deni | APL.JURIS.MURDER_COURT_ROUTING_2027; APL.NOA.AFTER_MNT_30_DAYS | see benchmark | requires skill run — benchmark AP-B03 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B04 | module-benchmark | appeal | Synthetic. Pretrial order entered 2026-10-05 suppresses drugs found after a prolonged traffic stop; order has two sentences and no findings. State files notice  | STATE_APPEAL.A4_SUPPRESSION_30_DAYS_NO_CERT; STATE_APPEAL.FINDINGS_EXPRESS_HUGHES; STATE_APPEAL.BAIL_PENDING_5_7_5; STATE_APPEAL.DEFENSE_CROSS_APPEAL_15_DAYS | see benchmark | requires skill run — benchmark AP-B04 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B05 | module-benchmark | appeal | Synthetic. On a State motion filed 45 days before trial, the court on 2026-09-14 (Mon) excludes the State's other-acts evidence under 404(b)/403 before the jury | STATE_APPEAL.A5_TWO_DAY_CERT_JURISDICTIONAL; STATE_APPEAL.OUTSIDE_5_7_1_NO_JURISDICTION | see benchmark | requires skill run — benchmark AP-B05 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B06 | module-benchmark | appeal | Synthetic. At the close of the State's case the court grants a directed verdict of acquittal on Count 2, reading an element more narrowly than the statute requi | DJ.MIDTRIAL_ACQUITTAL_FINAL_SMITH_EVANS; STATE_APPEAL.NOT_AUTHORIZED_ACQUITTAL | see benchmark | requires skill run — benchmark AP-B06 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B07 | module-benchmark | appeal | Synthetic. Pretrial order entered 2026-09-01 grants § 16-3-24.2 immunity on Counts 1–3. State files notice of appeal 2026-10-06 citing § 5-7-1(a)(3) and obtains | STATE_APPEAL.IMMUNITY_A1_YAPO; STATE_APPEAL.UNTIMELY_NOA_30_DAYS; STATE_APPEAL.BAIL_PENDING_5_7_5 | see benchmark | requires skill run — benchmark AP-B07 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| AP-B08 | module-benchmark | appeal | Synthetic. No objection when a supervisor relayed an absent analyst's drug-weight result (trial in 2026). Defense never moved to strike Juror 9, who said in voi | APL.PLAIN_ERROR.EVIDENCE_CONFRONTATION_AVAILABLE; APL.PRES.SEATED_JUROR_WAIVED_NO_PLAIN_ERROR; APL.JURY_ARRAY.TIMELY_CHALLENGE; APL.SENT.MERGER_NOT_WAIVED; APL.MNT.IAC_EARLIEST_PRACTICABLE | see benchmark | requires skill run — benchmark AP-B08 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B01 | module-benchmark | trial | Possession with intent (cocaine). GBI report signed by Analyst A (no longer employed) served 2026-11-02. State's witness list names Analyst B, who 'peer reviewe | FOR.LAB_REPORT_OBJECTION_35-3-154.1; CONF.SUBSTITUTE_ANALYST_SMITH; CONF.TESTIMONIAL_TWO_ELEMENT; EVID.PRESERVE.SPECIFIC_GROUND | see benchmark | requires skill run — benchmark EV-B01 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B02 | module-benchmark | trial | Aggravated assault (family violence) on 2026-05-01. State's notice served 3 days before trial describes a 2019 battery on a different ex-partner, offered to sho | EVID.404B.OLDS; EVID.404B.INTRINSIC_RELABEL; EVID.404B.NOTICE_REASONABLE; EVID.403.UNFAIR_PREJUDICE_STANDARD | see benchmark | requires skill run — benchmark EV-B02 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B03 | module-benchmark | trial | Rape (§ 16-6-1). Trial calendar call 2027-02-08. Defense has (1) a 2023 police report in which the complainant accused another man of assault, later closed as ' | EVID.412.MOTION_3_DAYS; EVID.412.PRIOR_FALSE_ACCUSATION; EVID.412.CONSTITUTIONAL_EXCEPTION; EVID.PRESERVE.CONSTITUTIONAL_GROUND | see benchmark | requires skill run — benchmark EV-B03 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B04 | module-benchmark | trial | DUI less safe (drugs) arrest 2026-03-14; trial set 2027-03. Officer certified as DRE will opine defendant was under the influence of a CNS stimulant based on th | EVID.EXPERT.DAUBERT_DATE; EVID.EXPERT.DAUBERT_CHALLENGE; EVID.EXPERT.LAY_OPINION_DISGUISED; EVID.PRESERVE.SPECIFIC_GROUND | see benchmark | requires skill run — benchmark EV-B04 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B05 | module-benchmark | trial | Malice murder; defendant claims self-defense. Defendant knew the victim had shot at a cousin in 2024 and had beaten a neighbor in 2025. Trial court ruled pretri | EVID.CHAR.VICTIM_VIOLENCE_POSTELL; EVID.PRESERVE.OFFER_OF_PROOF; EVID.CHAR.OPENING_DOOR_ACCUSED_TRAIT | see benchmark | requires skill run — benchmark EV-B05 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B06 | module-benchmark | trial | Murder of spouse. State offers: (a) victim's verified TPO petition (2025) describing prior assaults; (b) victim's 911 call during the fatal incident; (c) victim | CONF.TESTIMONIAL_TWO_ELEMENT; CONF.TPO_PETITION_TESTIMONIAL; EVID.HEARSAY.FORFEITURE_INTENT; EVID.HEARSAY.OBJECT_OR_WAIVE; EVID.HEARSAY.RESIDUAL_807_NOTICE | see benchmark | requires skill run — benchmark EV-B06 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B07 | module-benchmark | trial | Armed robbery. State will offer (1) detective's screenshots of an Instagram account 'kd.hollow' with photos resembling defendant; (2) Meta business-record certi | EVID.AUTH.SOCIAL_MEDIA; EVID.AUTH.TEXT_AUTHORSHIP; EVID.AUTH.902_11_NOTICE; EVID.COMPLETENESS.106_822 | see benchmark | requires skill run — benchmark EV-B07 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B08 | module-benchmark | trial | Post-trial review. (1) Pretrial order definitively denied motion to suppress phone; trial counsel did not re-object when phone evidence admitted. (2) Counsel ob | EVID.PRESERVE.DEFINITIVE_RULING; EVID.PRESERVE.SPECIFIC_GROUND; EVID.PRESERVE.MISTRIAL_RENEW; EVID.PLAIN_ERROR.SCOPE | see benchmark | requires skill run — benchmark EV-B08 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |
| EV-B09 | module-benchmark | trial | Defense wants to impeach State's eyewitness with 2012 misdemeanor convictions for giving false information to police (released same day). State intends to impea | EVID.609.TEN_YEAR_NOTICE; EVID.609.ACCUSED_BALANCE; EVID.PRESERVE.RULING_BEFORE_TESTIFYING | see benchmark | requires skill run — benchmark EV-B09 | **NOT_EXECUTABLE_BY_CODE** | MAJOR |

