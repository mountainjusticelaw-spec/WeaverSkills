# Changes — georgia-criminal-defense-elite

## 0.2.10 (2026-12-30) — charge-request timing in the template; HB 1283 conflict resolved

| File | Change |
|---|---|
| `assets/templates/preservation-log.md` | Written charge requests are due at the commencement of trial unless the pretrial order says otherwise (USCR 10.3), not "before argument". Module 23 already said so; the template had not been changed with it |
| `references/practice/quarantine.json`, `00-authority-ledger.md` (C-4, DV-6), `06-discovery-brady.md` | The quarantine said "Do not apply" while module 06 stated HB 1283 as law in force. The act as passed was read again on 2026-12-30: Act 719, no effective-date section. `Q-HB1283` is marked resolved, and the act text is [V] while the enactment and July 1, 2026 date are [A]. The HB 535 quarantines are unchanged |
| `evals/cases.md` | Cases E17 and E18 added; not run |

USCR 10.3 was read in the compilation dated 2026-04-09 through a research connector. LEAD. Citator not run — attorney must check subsequent treatment. The account copy is 0.2.7.

## 0.2.9 (2026-12-28) — two more 2026 act changes (B-224 follow-up)

| File | Change |
|---|---|
| `references/practice/06-discovery-brady.md` | Misdemeanor discovery: new § 17-16-20(b) (HB 1283, Act 719) carries the Family Justice Center co-location rule that § 17-16-2(d.1) already noted for felonies. Brady section: says the statute governs only "this article" and does not decide whether a partner agency is part of the prosecution team, marked [U]. |
| `references/practice/14-post-conviction.md` | Record restriction and relief: § 17-10-21 trafficking-victim vacatur as amended by SB 207 (Act 628), Part V, effective July 1, 2026: the GCIC report may be up to ten business days old (formerly three), and the petition and every later filing are sealed without a court order. |

Both verified 2026-12-28 from the acts as passed (legis.ga.gov documents 20252026/249048 and 20252026/249067), read with struck and underlined text marked by `sources/research/2026-12-22-verification-tools/act_markup.py`.

## 0.2.8 (2026-12-28) — 2026 act named on the gift-card row (B-224)

| File | Change |
|---|---|
| `references/attack-matrix.md` | The forgery and card-fraud row now names HB 447 (2026), Act 627, for new § 16-9-64 and states that each offense, including use of a card so obtained under (e), requires intent to defraud, and the 1-to-10-year, $5,000 penalty in § 16-9-64(f). The row cited only GA-L-26-10, an ID in the Apex authority map, which is not in this package. Verified 2026-12-28 from the act as passed (legis.ga.gov document 20252026/249036). |

## 0.2.7 (2026-12-22) — rest of the later history, read in the later opinions (B-233)

Version 0.2.6 gave some of this history in one closing note. This version puts it on the lines that cite the cases and corrects one entry. Each later opinion was read in passages, in an unofficial public copy. No attorney has confirmed the wording and no citator was run. The copy in the owner's account is 0.2.5.

| File | Change |
|---|---|
| `references/practice/00-authority-ledger.md` | **Correction:** *Thornton*, 253 Ga. 524, is not overruled; *Hart*, 322 Ga. 1 (2025), says it remains binding (AP-23). New rows AL-7 (*Wilson*, 277 Ga. 195: no hearing request waives only the hearing) and AL-8 (*Gonzales*, 315 Ga. 661: a premature notice of appeal can ripen). History added at AP-08 and EV-45 |
| `references/practice/23-appeal-preservation-state-appeals.md` | IAC when no hearing was requested; what to do when notice was filed with a count still open |
| `references/practice/14-post-conviction.md` | Premature notice: *Gonzales* and *Seals* compared |
| `references/practice/20-immunity-discovery-speedy-preservation.md` | History of *Porter* at J-15 |
| `tests/test_consolidation.py` | Five more cites must carry their history |
| `evals/cases.md` | E15 and E16 (critical), not run |

## 0.2.6 (2026-12-22) — overruled and disapproved cases, and 2026 rule changes (B-229)

The skill's 504 Georgia case cites were compared with 231,076 downloaded Georgia opinions, and its court rules with the compilation through November 5, 2026 (method and results: `sources/research/2026-12-22-case-and-rule-check/` in the WeaverSkills repository). Of the 478 found there, none had a wrong name or year (471 of the 504 give a year); 26 are in neither source. Five cases were cited without the later decision that overruled or disapproved them. The later opinions and the rule text were read in unofficial copies. No attorney has confirmed the wording and no citator was run. The copy in the owner's account is 0.2.5 and has the uncorrected text.

| File | Change |
|---|---|
| `references/practice/16-offense-library.md` | *Barr* is no longer cited for knowledge of drug weight: *Scott v. State*, 295 Ga. 39 (2014), overruled it. Offense date and § 16-13-54.1 stated |
| `references/practice/22-trial-strategy-advocacy.md`, `04-charging-instrument.md` | Venue may be inferred from closeness: *Worthen*, 304 Ga. 862 (2019), overruled Division 3 of *Jones*. USCR 10.2 as amended |
| `references/practice/12-probation-revocation.md`, `21-revocation-defense-playbook.md` | *Wilson* and *Vincent* carry their disapproval in *Sentinel*, 296 Ga. 315 (2014); history of *Lawrence* noted |
| `references/practice/23-appeal-preservation-state-appeals.md` | Requests to charge are due at the commencement of trial (USCR 10.3), not before the charge conference. Reporter and digital-recording rules from January 1, 2026 (HB 179) |
| `references/practice/07-suppression.md` | *Outlaw* n.5 on which date's law counts for good faith |
| `references/practice/18-court-intelligence.md` | Rules compilation of November 5, 2026 and the rules it changed |
| `references/practice/00-authority-ledger.md` | Rows AL-1 to AL-6 and RU-1 to RU-3; six older rows and one open item point to them |
| `tests/test_consolidation.py` | `test_overruled_cases_carry_their_history` |
| `evals/cases.md` | E13 and E14 (critical), not run |

Seen and not added: the rule on a represented defendant's own filings (*Johnson v. State*, 315 Ga. 876 (2023)), SB 542 (2026), SB 207 (licensing with a criminal record), and the 2026 changes to Schedule I. They are listed in B-229.

## 0.2.5 (2026-12-22) — remaining errors from the Georgia Code check (B-215)

Text read 2026-12-22 in the Georgia Commons Code file (through the 2025 session, checksum verified) and through Descrybe; both are unofficial and share a source. HB 1075 read as passed through Descrybe. No attorney has confirmed the wording and no citator was run. The copy in the owner's account is still 0.2.3.

| File | Change |
|---|---|
| `references/modules/sentencing.md`, `references/authority-rows.md` (AR-SENT-05), `references/skill-routing.md` | § 17-10-3.2 exists (HB 1075, 2026): the "not found, do not cite" instructions are replaced with the screening step. Six other files already described the section |
| `references/practice/12-probation-revocation.md` | § 17-10-1(a)(1)(A) quoted as written |
| `references/practice/11-sentencing-collateral.md` | Section numbers for the Program and Treatment Completion Certificate |
| `references/practice/20-immunity-discovery-speedy-preservation.md` | §§ 17-7-210 and -211 marked repealed effective January 1, 1995 |
| `evals/cases.md` | E12 (critical), not run |

## 0.2.4 (2026-12-22) — first-degree home invasion restored to the bail list

The quoted § 17-6-1(a) list of offenses bailable only before a superior court judge left out "(5.1) Home invasion in the first degree" with no sign of an omission. A reader could send a first-degree home invasion bond request to a court that cannot hear it.

| File | Change |
|---|---|
| `references/practice/19-statements-identification-arrest-competency.md` | Paragraph (5.1) restored; note of the comparison |
| `tests/test_consolidation.py` | `test_superior_court_bail_list_is_complete` |

Evidence: the General Assembly's 2025 supplement to Title 17 (`t17-(v15)-pdf.pdf`, legis.ga.gov), downloaded and compared with the whole quoted list 2026-12-22 (Verified for that text; acts of 2026 not searched). Found by an independent review of PR #141. No evaluation run. The copy in the owner's account is still 0.2.3.

## 0.2.3 (2026-12-22) — court orders on AI use (B-208)

The skill drafts motions and proposed orders and reviews filings, and said nothing about court orders on AI use, one of which reaches criminal filings in Pickens, Gilmer and Fannin Counties.

| File | Change |
|---|---|
| `references/court-ai-orders.md` | New: the same notice the other drafting and filing skills carry (decision 0049) |
| `SKILL.md` | Workflow step 4 points to it before anything is filed |
| `evals/cases.md` | E11 (critical) |

## 0.2.2 (2026-12-22) — HB 535 dates quarantined

The package stated HB 535's effective dates and applicability as settled: the § 42-8-38(c) revocation credit as "eff. 7/1/2026" and, in one module, "Effective date — RESOLVED"; the trafficking amendments as effective for offenses on or after May 5, 2026; and "sentences imposed on/after July 1, 2026" as the applicability rule. Each rests on the bill as passed and the 2026 legislative summary; the enacted Act (Ga. L. 2026, p. 31) and any transitional provisions have not been examined. The Co-Counsel source records these propositions as "Quarantined by attorney directive 2026-10-30" ([quarantine list](https://github.com/mountainjusticelaw-spec/georgia-criminal-defense-elite/blob/ac89680b0c438a6939fd31e22c768c8e5ba03fb1/skill/georgia-criminal-defense/data/quarantine.json), merged in that repository's PR #22); this package's quarantine list did not carry them. The attack matrix also described the credit as "day-for-day credit from the date the violation was committed"; the quoted § 42-8-38(c) text credits only days served in confinement.

Review correction (audit comment on PR #133 at `c98bd22`, findings PR133-F01 and PR133-F02): the bill as passed was checked again on the Governor's signed-legislation copy, pp. 6–7. § 3(a) makes the Act effective "upon its approval by the Governor" for "offenses committed on or after such date" and names no date; May 5, 2026 is the approval date the signing record reports. § 3(b) reads "Section 2 of this Act shall become effective on July 1, 2026." and states no sentencing-date rule. Wording that attributed "offenses on or after 5/5/2026" or "sentences imposed on/after July 1, 2026" to the bill text now separates the bill's words from the unresolved applicability question, and the two residual trafficking cutoffs (the attack matrix's demand cell and the offense library's interpretive-argument bullet) now state the date as quarantined. The regression test is a focused text-pattern check, not semantic verification. It checks each table cell (split on the literal ` | `; each row in the authority ledger, whose status cell governs the row) and, outside tables, each physical line, and reports any date attributed to the bill as passed; a `QUARANTINED` marker anywhere in the same cell or line satisfies it. Its controls include the two patterns the audit found. The `packages` job in `.github/workflows/validate.yml` now runs this package's `tests/` directory; before this change CI did not run it. All four quarantines and the original twelve items are unchanged.

| File | Change |
|---|---|
| `references/practice/quarantine.json` | Q-HB535-EFFECTIVE-DATE, Q-HB535-APPLICABILITY, Q-HB535-TRAFFICKING-EFFECTIVE-DATE, Q-HB535-TRAFFICKING-APPLICABILITY |
| `references/practice/00-authority-ledger.md` | PR-6, O-2, RV-7, RV-8, RV-10 and the open-items notes: dates and applicability marked QUARANTINED; text statuses unchanged |
| `references/practice/12-probation-revocation.md` | "Effective date — RESOLVED" replaced by a quarantine entry that keeps the history |
| `references/practice/16-offense-library.md`, `references/attack-matrix.md` | Trafficking date quarantined; analyze both the SB 79 and HB 535 text. Credit restated as days in confinement since the violation, with the wording the Co-Counsel archive adopted on 2026-11-10 ("days at liberty after the violation earn no credit") |
| `references/practice/21-revocation-defense-playbook.md` and four revocation templates | The "sentences imposed on/after July 1, 2026" rule marked QUARANTINED; credit requested as advocacy, labeled unresolved |
| `tests/test_consolidation.py` | `test_hb535_dates_stay_quarantined` |

Evidence: source inspection of the Co-Counsel quarantine list at the revision linked above, 2026-12-22 (Verified for what that list says). No authority was re-read and no status was raised. The new test fails on `main` at `59a9d6e` and passes on this change. No evaluation run.

## 0.2.1 (2026-12-19) — dead-docketed counts and the fee motion (B-197)

The post-trial module asked for each count's written disposition but did not say that a judgment can be final while other counts are dead-docketed. Waiting for those counts can lose the appeal. The § 17-11-6 fee motion was only in the attack matrix.

| File | Change |
|---|---|
| `references/modules/post-trial.md` | Windows for counts dead-docketed at judgment and for the § 17-11-6 fee motion; a red flag for waiting on dead-docketed counts; AR-POST-10 and 11 listed as open |
| `references/authority-rows.md` | Leads AR-POST-10 (§ 5-6-34(a)(1)(A), with the *Fields* limit) and AR-POST-11 (§ 17-11-6); a dead-docket note under "Plea and finality sources" |
| `references/deadlines.md` | The ALS rule names its row and the open 2026 ledger check |
| `evals/cases.md` | T12 (critical) |

Evidence: S.B. 244 as passed (OSAH copy, read 2026-12-19, pp. 2 and 14; no Act number or signature in that copy). H.B. 176 § 1-1 as quoted in [review 2026-12-17](https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/main/reviews/daily/2026-12-17.md); the signed H.B. 176 could not be read today. All checks stay open.

## 0.2.0 (2026-12-18) — consolidated criminal defense

- Start from WeaverSkills `1e1c66067b66355bc26f0335a888d7ea88768292`. Incorporate the Elite-only 0.1.1 files from `d5e1b2047d85f57054b8bb903b47be89709c0c3f`. Unrelated daily-review work and the separate calculator are outside this change.
- [Co-Counsel source](https://github.com/mountainjusticelaw-spec/georgia-criminal-defense-elite/tree/3e45bcf556e64debc79f61fb3a3f53876277b0b5/skill/georgia-criminal-defense) supplies the topic guides, forms, review checklists, disputed citations, text scan and warrant dependency tool. The [practice index](references/practice-index.md) connects these resources to the existing modules. Older release scripts, research databases and parallel calculators stay in the reference archive.
- [Original Elite](https://github.com/mountainjusticelaw-spec/georgia-criminal-defense-elite/tree/3e45bcf556e64debc79f61fb3a3f53876277b0b5/.cursor/skills/georgia-criminal-defense-elite) contributes additional record checks, six forms, the competency rubric and the second review. The original motion skeleton is now `motion-outline.md`. Keep the existing five checks, attorney decisions, current firm profile, referral limits and deadline controls. Do not carry over probability forecasts, historic staff assignments, automatic writes or cached authority approvals.
- The duplicate entry files are removed. Four archived files now use the original repository’s current template placeholders for office details and local privilege notices. The counsel memo also calls for the approved notice in the private matter copy.
- Filing review rejects empty sets and compares an independent inventory with the recorded rows. A text scan flags internal material. Neither checks the law or grants approval. Post-judgment screening identifies the exact order and disposition of every count. See [research notes](references/authority-rows.md#plea-and-finality-sources) for scope.
- The legal evaluation remains open. Scenario definitions and deterministic script tests are separate.

## 0.1.1 (2026-12-16) — appeals from guilty pleas

The post-trial module, authority row AR-POST-02 and the workflows gave the notice of appeal as the only route. Since May 14, 2025 an appeal from a guilty plea needs an application (§ 5-6-35(a)(5.3)), and a notice filed instead is dismissed. The attack matrix already said so in one line; nothing else did.

| File | Change |
|---|---|
| `references/modules/post-trial.md`, `references/modules/pleas.md` | Plea-or-trial input, the application and withdrawal periods, a red flag |
| `references/authority-rows.md` | Leads AR-POST-08 and AR-POST-09 (all checks open); pointer in AR-POST-02 |
| `references/workflows/09-post-judgment.md`, `worksheets.md`, `README.md` | **[Correction]** entries, and the application added to the event, gate and notice-of-appeal checklists |
| `references/attack-matrix.md` | The 100-day line says it does not bring back an appeal from a plea |
| `evals/cases.md` | T8 (critical) |

Evidence: search-index excerpts read 2026-12-16, listed in [the source revision of the deadline rules](https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/d5e1b2047d85f57054b8bb903b47be89709c0c3f/skills/legal/ga-criminal-deadline-sentinel/references/rules.md) §1L. That revision used excerpts only.

## 0.1.0 (2026-12-10) — imported and restructured

### Provenance

- **Source:** the owner's account copy of `georgia-criminal-defense-elite`, dated 2026-11-13, 35 files. Copied unchanged into this folder. The SHA-256 of each file as received is listed below; the files changed afterwards are named under "Adaptations".
- **Source of the stage workflows:** four LexisNexis Protégé responses the owner supplied in conversation on 2026-12-10: the workflow notebook (Titles 16, 17 and 40), its second revision (Title 15, juvenile delinquency, Parts X and XI, Appendix N), its third revision (deadline citations) and a deadline and currentness audit (Appendix O). Six later responses the same day added Appendices O.8 and P to T; the last of them (Appendix T) revised the checklist for Georgia state proceedings. Their legal content is source-reported. Lexis attaches its own Shepard's note; nothing in them was checked against primary sources in this repository.

### Adaptations

| File | Change |
|---|---|
| `references/workflows/` (new, 13 files) | The notebook, converted to Markdown by stage, with the corrections listed in its README: actions that would leave the office become "prepare for the attorney"; deadlines route to `ga-criminal-deadline-sentinel`; State-side sections marked; juvenile work marked as referral boundary; revision-3 additions marked in place |
| `references/attack-matrix.md` (new) | Carried from the account skill `ga-criminal-defense-apex`, under a leads-only banner |
| `SKILL.md` | "Boundary and non-negotiables" section; "Read when" lines for the workflows and the attack matrix |
| `references/skill-routing.md` | Firm gates section naming the four firm skills in `catalog.json` `dependencies.skills` |
| `references/authority-rows.md` | Four research leads from Lexis's tenth response: AR-PROC-07 to 09 and AR-POST-07, all five checks UNKNOWN |
| `references/deadlines.md` | Rule 7, "Computation tool"; later rules renumbered 8 and 9 |
| `references/coverage-matrix.md` | Workflows paragraph |
| `evals/cases.md`, `CHANGES.md` (new) | Evaluation cases and this record |
| `scripts/filing_gate.py` | Two defects found by the Codex review on PR #118 (2026-12-10) and confirmed by test: a JSON `null` evidence, timestamp or checker was converted to the string "None" and accepted, so null fields could clear a check; and a `tool:` checker could clear treatment, contrary to `references/authority-verification.md` ("treatment judgments go to George") and `ga-research-standards` method step 5. Null and non-string fields now count as missing, and treatment needs an `attorney:` checker |
| `tests/test_scripts.py` | Regression tests for both defects (fail on the received script, pass on the fix); the mechanical-check test no longer lists treatment |
| `assets/templates/authority-table.json` | The example treatment check is recorded by the attorney, with the citator named in the evidence |
| `scripts/filing_gate.py`, `tests/test_scripts.py`, `references/authority-rows.md` | Technical audit on PR #118 (2026-12-10). WS118-01: proposition and applicability now need an `attorney:` checker, like treatment, because `references/authority-verification.md` reserves all three judgments to George; the research log's "or a designated person" is removed so the guide, the log and the gate say the same thing. WS118-03: a top level that is not a JSON object, or a "rows" value that is not a list, exits 2 with a message instead of a traceback; list or object values in `use`, `publication_status`, `cert_status` or a check value block the row. New tests fail on the previous script (3 failures, 3 errors) and pass on the fix |
| `references/workflows/06-sentencing.md`, `08-probation.md`, `09-post-judgment.md`, `README.md` | WS118-02: commands to calculate confinement credit, remaining sentence and release, reporting, incentive, halfway, completion and probation-expiration dates became referrals (collect the records; George or a specialist computes; record who computed and who verified), each marked **[Correction]**, per `references/deadlines.md` rule 5 |
| `evals/cases.md` | T7 (sentencing positive control: ranges given, credit referred), E6 (revocation balance) and E7 (corrected sentence) |

### Not carried from `ga-criminal-defense-apex`

- Its authority map, whose rows are marked "VERIFIED" as of 2026-10-20 with no record of how they were checked.
- The competency matrix, the weekly loop, the learned-intelligence store and the templates. They duplicate hub material or keep state the repository must not hold.

### File hashes as received (account copy, 2026-11-13)

```
b63111173779d57e8e49d3a25f37dedda39ea5ec0235183a7566d3a74c0f8660  ./SKILL.md
e28b11a3365127f88769fb732a0da99b0a214dbf69f32c7bc71a4ae6b5643f0f  ./assets/templates/authority-table.json
78473a616213bbe408dc2623c4a148c72614ea8de3b83b595792657d35102b63  ./assets/templates/chronology.md
85a704f363947e448f430b4f2ae345318071b108f6c0e88d9a9ada370f8fe22b  ./assets/templates/issue-record.md
9512be038ff98fe3ffc729f5f84b0cba2610f9a7a482eea8f887e1c6575b85a5  ./assets/templates/qc-memo.md
e9f1a985dd85863a79a14bd26f70445d5eca431f0efe9091a53852345d2fb27f  ./references/authority-rows.md
6ca6359dada29b45fc9ccfe7fd6782c450a607f8216d117b41a74ec07bec1399  ./references/authority-verification.md
15303d2081cd3e34860e3e40c972688308c6c52556823e8384bfcf5c3d2db3b5  ./references/coverage-matrix.md
ffe4c307954567028d11dd62c4a93faef41b096bb22e49ab7d23b665113fb063  ./references/daily-protocol.md
ae421f620370c14a79690d0088b99d04251748929471b5038e0bb965b283f70d  ./references/deadlines.md
eb9f42ce94338187823739f75dda02bc4ae1ceb9e7018d6adee94ad35865bd74  ./references/decision-engine.md
b5b6f2edf3afeba7704eaaf80c3cd77d61d31b975d9aa38037d6e3055393019b  ./references/modules/als.md
41b38ccfb8fbeaf118b985a8d6cb4a5ce43f9577e20a8a59c68e14c3f76c4371  ./references/modules/bond-bail.md
8f4400fec0a511bd4e527eb3a27ccc3a81a2e6d6cdd5472bfc83bd4ee650ee22  ./references/modules/charges-procedure.md
726afae9b079c7644e909daf7d2103a3ed1bdf79fdcbdfe7fe819d147a3d0a56  ./references/modules/discovery-investigation.md
67babc9fe985626299658c4328521417e6c5534b363222295da06b5b7a3614a9  ./references/modules/drugs.md
7554a608bd2b410b38530b2b686cf1fe77f28f42add6bb81db3062e6d699b414  ./references/modules/dui.md
7ed65fc925986f4d2075d1a235ec9c873509587c23d30bfd17e8b576a0a97088  ./references/modules/ethics.md
a3dda25588057a5632541cb519c2021417e1f361e797346a708b4cd43abf9c5f  ./references/modules/evidence.md
82a41e51aab486edf4a39beb2501c69f7aad8fd0338cd0bd465ad1321e9cff9e  ./references/modules/intake.md
60703ae68a219e36c9d85ae6f557981789e649312b2556e24b6452277e0e0ad9  ./references/modules/other-offenses.md
77b88eeb1e0d106bb530331af4af7213256326565bff1a5158c112ee8ad5d7e3  ./references/modules/pleas.md
2e88668621a279525ad3a902ed407cf6d9dd66936099d23225b211d9b3029865  ./references/modules/post-trial.md
b7b7e29d3ab10063a5f676a93d9f8a2ebd1247bd78666047a7ea16ff172df22e  ./references/modules/search-seizure.md
d795f03b9180c48a9e61c779d9a6baeb235986755db01c94fd4cd18b0f08c5d8  ./references/modules/sensitive-cases.md
5bd513cfcd38a96b7f8720ce395df2b7e6a5203795142841dcb9804b1d130e81  ./references/modules/sentencing.md
892bd822adab1dfd6dca20894315a49c18f5a5aabe30f79b4771e21adc1f7b24  ./references/modules/statements-identification.md
beacbea8043a75a651485737e85d7c0186ae8036af3a0282b4b3d3a5c75eae32  ./references/modules/trial.md
8b3053215a040936c83cec799b12832d89b80b741428db07a41f23b66ca500cd  ./references/modules/violence.md
c5b405ce2288e461f54fe78ab6ca6cbe3807ace5dde509363458a207dedcc435  ./references/output-contracts.md
e188d5ec0378b7259afdf54a3723f49d6940580bda72f288a1a6316354fae68f  ./references/referral-boundaries.md
cec3fde1b181bf35af914869a08f9000df9ec6fa471d029e4764cde007844fc9  ./references/skill-routing.md
d1cea624469519e3858df527476dae4681d82f567caa8268d620bbf99aeb2b5d  ./scripts/filing_gate.py
3287a05ae9e2b45ada67e4e86a991b0287692e09a09bd416cbbae6e2940287cc  ./scripts/package_check.py
73ced6fe5871a914c2a4c801c386b5403f8838f97769680967120ca9cad57bbc  ./tests/test_scripts.py
```
