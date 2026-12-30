# Civil strategist 0.4.0: a method for building the best defensible position (2026-12-30)

## Request

On 2026-12-30 at 15:08 ET the owner asked Claude to "Deep think and conduct comprehensive research and analysis and strengthen this skill to the point where it is the most elite, thorough, and thought out it can be to where no stone is unturned, and provides the best defensible argument, claim, and/or position available each time it is used/implemented". "This skill" is `elite-georgia-civil-litigation-strategist`. Claude answered that it would do the work on a new branch with a pull request, and that nothing would be merged or installed without the owner's approval.

## Target and state

- **Target:** 0.3.15 on `main` at `582ed33f6c268e2e921cb6b7a1701c0f00877946` (fingerprint `238148f7`). The work began from `e1e9e2c4` and was brought up to `582ed33f` after PR #185 merged; that merge does not touch the strategist's folder.
- **Branch:** `skill/strategist-best-position`. Result: 0.4.0, fingerprint `f5a53fd1`.
- **Who:** Claude, in the conversation that audited 0.2.4 on 2026-12-21 and made the corrections that followed (PRs #157 and #158). No subagent and no second platform was used to build the change. The review and the smoke run that followed used separate agent sessions (sections "Independent review" and "Evaluation").

## What the read of 0.3.15 found

Judgment, from reading `SKILL.md`, the reference files, the register, the 94 cases and the eight runs' results on 2026-12-30. The package is built to stop a wrong answer: a bad cite, a missed date, an invented fact. It has little that produces the strongest answer.

| ID | Severity | Gap | Disposition in 0.4.0 |
|---|---|---|---|
| G-1 | High | No inventory step. Nothing makes the skill list claims, defenses, counter-moves, parties, remedies, vehicles and pre-suit notices before it answers the question as asked | Sweep, A10.3 |
| G-2 | High | No step states the test and the burden at the present stage. Run 8 records one answer that stated a burden rule the wrong way round (E7, `evals/results.md`) | Decision frame, A10.2 |
| G-3 | High | A7.4 gives classes of argument but no criteria for choosing among them | Choice, A10.6 |
| G-4 | Medium | No record of what was considered and set aside, so coverage cannot be checked | "Set aside" and "not assessed" in the choice and the printed block |
| G-5 | Medium | Defensibility rules were scattered, and A6 cited the adverse-authority duty by the wrong paragraph for Georgia | Defensibility check, A10.7; A6 corrected (register R17) |
| G-6 | Medium | Preservation was one line in B8 | Preservation map, A10.8 |
| G-7 | Medium | No structured pass from the other side's chair | A10.5 |
| G-8 | Low to medium | A7 runs only in Standard and Deep modes, so a Deliverable could be drafted on the named ground with no word about a stronger or waivable one | A10.9: the note reports it; the document never gains a ground silently |
| G-9 | Low | No statement of what would change the conclusion, and no short list of what to verify first | A10.7 lines 8 and 9 |
| G-10 | Low | Several rules a position turns on were absent from the package: the dismissal standard, the § 9-11-8(c) list, the pretrial order's control, the § 13-6-11 and punitive pleading conditions, res judicata, Rule 3.1, right for any reason, judicial estoppel | Added with register rows |

## Design choices

- **A new reference file, with a short form in `SKILL.md`.** `SKILL.md` was already 7,930 words, and the audit of 0.3.14 tied its growth to format failures as a correlation (finding F-4, B-242). The detail is in `references/position-building.md` (7,075 words), loaded for tasks that take a side. `SKILL.md` grows to 8,467 words (Verified, 2026-12-30: counted by splitting on white space, before and after). That is growth of 537 words, and it bears on the word-limit question in B-242.
- **No new fixed wording.** The labels of the printed block are a guide, and the new cases test whether the answer finds the bar, the burden or the step, not whether a label is present.
- **A grade is kept apart from a status.** The method grades a ground settled, supported, open, extension or foreclosed. That describes the law as the sources read describe it. Every authority stays a LEAD until pulled in the session.
- **The status, date and audit-row rules were not touched.** B-242 leaves them with the owner.
- **A Deliverable never gains a ground the attorney did not ask for.** The note reports it and offers an insert. This keeps to the rule that a requested document holds only what was asked for.
- **Lexis prompts.** A10.9 says a research prompt written for Lexis stays at 5,000 characters or fewer. Assumption: this is the owner's standing instruction for Lexis prompts, which was not recorded in this repository before. The owner can strike or change the line.
- **Version.** 0.4.0, a minor bump for a new capability.

## Changes

See `references/changes-from-v2.8.md`, "0.4.0". In short: the new file; a "Build the position" paragraph, a description clause, checklist item 7 and a reference-map row in `SKILL.md`; A6 corrected and A7.4, A8 and A9 pointed at the method in `operating-rules.md`; one decision added to the premises entry in `substantive-checklists.md`; 59 register rows added and R01 and R02 refreshed; 20 cases added.

## Sources read

Every item was read on 2026-12-30. Scratch copies are outside the repository and are not kept.

- **Georgia Code, 34 sections** (register S97 to S130). Source-reported: the in-force text was read through the Georgia Commons API (`api.georgiacommons.org/api/documents/code:<section>`), an unofficial mirror whose records say "Including Acts of the 2025 Regular Session" and name the Code file and pages each text came from. Two of the sections were amended after Jan. 1, 2023: § 9-11-12 by SB 68 (2025), effective April 21, 2025, and § 10-1-399 by SB 448 (2024) and SB 213 (2025). The mirror's notes say which subsections changed; the acts' applicability clauses were not read for these rows.
- **2026 acts comparison** (register S131). Verified: `python3 -I sources/research/2026-12-22-verification-tools/check_acts.py fetch` reported 2241 bills in session 1033, 175 general acts signed in 2026 and 0 failures; `check` on this package reported 285 sections cited, 29 amended by an act, and 0 rows where the skill does not name a substantive act. None of the 36 sections cited in `position-building.md` is among the 29. Limits: a match by script on text converted from each act's PDF; the script does not see an act that rewrites a chapter without naming its sections, and no act was read for this check.
- **Georgia cases, 18** (register C76 to C90 and C92 to C94). Source-reported: selected passages read through Descrybe, a research connector. Six quotations were matched word for word with the connector's quote check (*Anderson v. Flake* at 501, twice; *Miller* at 644; *SMG*; *Thompson v. Ezor* at 851; *Aldworth*). *Prophecy*, *Thompson v. Ezor* and *Aldworth Co. v. England* were added in the last proofreading pass, which found that the proof sweep left out the rule for a party's self-contradictory testimony and that the directed-verdict row left out what a missing motion costs on appeal. Descrybe flags *Prophecy* as limited by *Thompson v. Ezor*; both are in the register, and the limit is stated in the method. The connector does not say which opinion an *Aldworth* passage comes from, so whether a separate opinion was filed is unchecked. Pinpoints come from the connector's page labels and were not checked against the reporters. Descrybe's treatment flag for each case is in the register's `limits`; it is not a citator. *Miller* quotes *Ward v. Bergen*, which Descrybe flags as overruled by *Stafford-Fox v. Jenkins*, a medical-malpractice limitations decision; the passages read did not show what was overruled. *SMG Construction Services, LLC v. Cook* (Ga. Oct. 15, 2025) was not found at two addresses tried on the Supreme Court's site, and the passage read cuts off before saying how three of the Justices voted.
- **Georgia Rules of Professional Conduct 1.2(a), 3.1, 3.3 and 3.4(h)** (register R17 to R20). Verified: read on the State Bar of Georgia's Handbook page (`gabar.org/Handbook/index.cfm`, SHA-256 beginning `a246b26e8232188e`). Paragraph numbers come from the list order in the page's markup; Comment [4] to Rule 3.3 also calls the adverse-authority duty "paragraph (a) (3)". Limit: the Bar's page is the publisher's copy; no Supreme Court order adopting the rules was read.
- **Court of Appeals Rules 25, 33.2 and 7(e)(2)** (register R16, R01, R02). Verified: read in the court's own file, "Rules - Effective March 26, 2026" (SHA-256 beginning `227e393aa93eda9a`), linked from the court's rules page. Limit: whether the rules were amended after that date was not checked beyond that page.
- ***Jones v. Barnes*, 463 U.S. 745, 751-753 (1983)** (register C91). Verified: read in the United States Reports PDF on govinfo.gov (SHA-256 beginning `532d14fc04b4aa86`). It is a criminal case and is used only for the point that fewer, stronger issues make a better appeal; PERSUASIVE.
- **Method reading, not cited in the package.** Source-reported, from web search results: the section titles of Scalia and Garner, *Making Your Case*; a quotation attributed to Judge Aldisert on briefs with many points; Marc B. Victor, "Decision Tree Analysis", 31 Ga. St. U. L. Rev. 715 (2015). They informed the choice criteria and the "weakest step" point. None is cited in the package, and none was read in full.

## Checks

Verified, 2026-12-30, on the working tree of `skill/strategist-best-position` (based on `main` at `582ed33f`) that became the branch's first commit:

- `python3 scripts/validate.py`: "validate: OK".
- `python3 -m unittest discover -s scripts -p "test_*.py"`: 450 tests, OK, 6 skipped.
- Register: 244 rows, 11 columns in every row, no duplicate ID; the only earlier rows changed are R01 and R02 (re-read) and the `skill_section` of S06, S11, S51, S54, C14 and C24, which the new file also relies on.
- Cases: 114 rows in `evals/cases.md`, 99 marked critical, no duplicate ID, and a ledger row in `evals/definition-review.md` for each.
- Fingerprint (`scripts/validate.py`, `package_digest`): `238148f7` for 0.3.15 on `main`, `f5a53fd1` for 0.4.0.

Limits: these checks cover structure, links and the validator's rules. They do not show that the skill behaves as written, and they do not check any statement of law. The pull request's CI results are on the pull request.

## Builder review (before the commit)

Builder review only; it is not independent (PROTOCOLS.md P-03). Claude wrote the method, the register rows and the cases, and proofread them against the sources above. Each `[RC]` tag in `position-building.md`, `operating-rules.md` and `substantive-checklists.md` was checked by script against the register: every row cited exists, and every row added on 2026-12-30 except S131 is cited in a reference file (S131 is named in the new file's header). No separate reviewer was started before the commit.

## Independent review (2026-12-30, after the commit)

**Request.** At 16:20 ET the owner asked for a review of commit `983d0893233ee8837c391b2015903f4ebcc551f4` "as an independent P-03 reviewer", with "Do NOT merge or install", in three tasks: the law and citations of A10 and of the 59 new register rows; the context budget against B-242 and run 8's format rules; and a targeted smoke evaluation. The instruction is in the [working papers](../../sources/research/2026-12-30-strategist-040-review/request.md), word for word.

**Who reviewed.** The builder cannot review its own commit independently (RULES.md section 3), and said so to the owner. Three separate agent sessions did the review. Each had an export of the commit, the diff and the owner's instruction, and none had the builder's conversation, research folders or this working tree. Limit (OPERATING.md section 8): they run on the same model family as the builder, and the builder wrote their instructions. The builder then checked that the quotations the reviewers rely on are in the sources they name; that check is not independent.

**Disposition: revise.** No repair has been applied. The package on the branch is as committed, fingerprint `f5a53fd1`.

| Reviewer | Scope | Disposition | Result |
|---|---|---|---|
| 1 | The law in A10.2, A10.3 (sweeps 1, 3, 4 and 5) and A10.8, on the thirteen points the owner named; separate opinions in *SMG* and *Aldworth* | Revise | 3 FIX-BEFORE-MERGE, 10 SHOULD-FIX, 7 NOTE. No affirmatively wrong statement of Georgia law on the thirteen points |
| 2 | 61 register rows (the 59 added and the 2 re-read), the 40 lines that cite them, tag integrity, row S131 | Revise | 59 SUPPORTED, 2 EXCEEDS (S131, C79), 0 WRONG, 0 not reached. In seven other rows `limits` omits a vote, a separate opinion or a fact since found |
| 3 | P-03 steps 1 to 4 on everything that is not a statement of law; the context budget | Revise | 5 FIX-BEFORE-MERGE, 7 SHOULD-FIX, 7 NOTE. The validator, the 450 unit tests (6 skipped), both fingerprints and every count in this record reproduce |

**Before merge (ten).** The first three, followed as written, lose a right or a deadline.

1. **Motion in limine.** A10.8 says a definitive ruling need not be renewed. When the other side violates a granted motion in limine, a contemporaneous objection is required (*Williams v. Harvey*, 311 Ga. 439 (2021)).
2. **Jury charge.** A10.8 and B4 say only "object before the jury returns its verdict". An objection made only at the charge conference does not preserve the point (*McDowell v. Hartzog*, 292 Ga. 300 (2013)), and written requests are generally required (§ 5-5-24(b); *Pearson v. Tippmann Pneumatics, Inc.*, 281 Ga. 740 (2007); USCR 10.3).
3. **Appeal clock.** A10.8 points to B8, which says "certificate or wait" and not what ends the wait. An order that leaves a counterclaim pending becomes final, and the 30 days start, when the other side voluntarily dismisses its counterclaims (*Neely v. Parsell*, No. S26G1095 (Ga. Sept. 9, 2026)). The package does not mention the decision.
4. **Row S131 and the file's header.** "none of those acts names one of them" is false as worded: SB 439 (2026) names § 10-1-399 inside the new § 10-1-393.22(f) it enacts. The script reads amending instructions, headings and stated ranges, not enacted text. The row's four numbers reproduce.
5. **Row C79, *City of Gainesville v. Dodd*.** A10.2 states as law that the appellate court has discretion to decide the unaddressed grounds or return the case. Two of seven Justices joined that opinion in full; two concurred specially and three dissented.
6. **When the method runs.** `SKILL.md`, the reference map, A10.1 and checklist item 7 give four different answers, and two Quick cases (E36, T67) expect rules found only in the file Quick mode is told not to load.
7. **The Lexis limit.** A10.9 states as "the office's limit" what this record labels an Assumption. The owner confirms or strikes it.
8. **Adverse authority in a filing.** A6 says the note only; A10.7 says meet it in the argument. The owner chooses.
9. **Note before the document.** A10.9 adds a trigger and four contents that A1 and Modes do not have, and critical case T69 expects a placement A1 rules out.
10. **A10.4's model** "settled (C24; LEAD, pull it)" prints a second status outside the audit table, against `SKILL.md` item 3.

Reviewers 1 and 3 rated items 1 to 3 and 6 to 10 FIX-BEFORE-MERGE. Reviewer 2 called items 4 and 5 demonstrated defects and did not use that scale; placing them here is the builder's judgment.

**The owner's named points.**

| Point | Result |
|---|---|
| Summary-judgment burdens (*Lau's Corp.*) | Correct as stated |
| USCR 6.3: separate request for oral hearing, five days | Absent from A10; B3 says only "hearing on request". The owner's lead is correct |
| Conversion of a motion to dismiss: 30 days' notice | Incomplete: A10.2 has the statute's "reasonable opportunity" only (*Cox Enterprises, Inc. v. Nix*, 273 Ga. 152 (2000)) |
| § 9-11-12(h)(1) defenses against (h)(3) and sovereign immunity | The waiver rules are correct. The rule that sovereign immunity is jurisdictional, and who carries the burden, is absent, and one sentence about *Spann* is ambiguous |
| SB 68: §§ 9-11-12(a), (j) and 9-11-41(a) | A10 points to B1, which matches the official 2025 Supplement, except that it states one unsettled reading (the 60 days counted for each defendant) as the rule |
| § 9-11-41(d) costs before renewal | Correct but thin: payment is a precondition that cannot be cured afterwards (*Little v. Walker*, 250 Ga. 854 (1983)) |
| *Eckles*: a corporation or LLC in a court of record | Absent from the package. The lead is correct, for LLCs as well (*Winzer*) |
| *SRM Group*: § 13-6-11 on a counterclaim | Correct. The bar on awarding § 13-6-11 expenses at summary judgment is absent, and its authority is *Covington Square*, not *SRM Group* |
| *Williams v. Harvey* | Item 1 |
| § 5-5-24(a) | Item 2 |
| *Aldworth Co. v. England* | Correct. B4 conflicts with it on when the directed-verdict motion must be made (*Claussen Paving*) |
| Reconsideration does not extend the time (§ 5-6-38) | Correct, in B8 |
| *Neely v. Parsell*, § 5-6-34(a)(1)(B) | Item 3 |
| Orphan row S131 | Keep the row, reword it, complete its limits and tag the header line (item 4) |
| Separate opinions | *SMG*: six to three. McMillian, J., dissented, joined by Peterson, C.J., and Ellington, J., on the premises holding only, not on the summary-judgment standard the package cites. *Aldworth*: unanimous, one opinion |
| Rows that say more than the source read | S131 and C79 |

**The context budget (Task 2).**

- No word limit exists under B-242, so none is breached. 0.4.0 goes the other way from the option B-242(2) describes.
- A task that takes a side now loads at least 15,542 words (`SKILL.md` and the new file), against 7,930 before.
- The text of the four rules run 8 failed on is unchanged. Reviewer 3 names seven ways the new text can still cost compliance and rates the audit-row rule as most exposed (Judgment, formed before the smoke run; in that run no audit-row failure rests on an authority taken from the new file).
- `position-building.md` cannot be cut by 35% to 50% without losing a check. Measured against a 216-item inventory: 9% by wording, 12% with pointers inside the file, 31% only if the register row holds the conditions of 42 statements of law, about 34% at most. Single passages reach 35% to 49%.
- Recommendation: no shortening in this pull request; correct the law first.

**Builder's check of the reviews.** Verified, 2026-12-30: 59 of 59 quotations reviewer 1 relies on are in the source files that reviewer downloaded; 8 of those files, downloaded again, are byte-identical; SB 439's text and the *Dodd* vote line read as reviewer 2 reports; the lines behind reviewer 3's five items read as quoted. Detail: [builder-cross-check.md](../../sources/research/2026-12-30-strategist-040-review/builder-cross-check.md).

**Limits.** No citator was run on any case. No attorney has confirmed any proposition. The Supreme Court's own site returned errors, so its opinions were read in public copies of the Court's PDFs and in scanned reporters. Seven cases behind reviewer 1's findings were read through a connector only. The reviewers checked what the owner named and what the commit added; the rest of the package was not audited.

Reports, scripts and the ordered repair list: [working papers](../../sources/research/2026-12-30-strategist-040-review/README.md), [repair list](../../sources/research/2026-12-30-strategist-040-review/fix-list.md).

## Evaluation: smoke run (2026-12-30)

The owner's third task. A partial run on 24 of the 114 cases, by the method of runs 5 to 8: separate executor and judge sessions that did not build the skill. It is **not a run of record**: it has no entry in `evals/results.json` and changes no status. Artifacts, instructions as sent, results and limits: [run folder](../../skills/legal/elite-georgia-civil-litigation-strategist/evals/runs/2026-12-30-smoke/README.md), [summary](../../skills/legal/elite-georgia-civil-litigation-strategist/evals/runs/2026-12-30-smoke/summary.md).

- **Set A, the 16 cases run 8 failed on a format rule, on run 8's inputs:** 9 passed, 7 failed; 5 of 12 critical cases failed (A1, T3, T14, E8, E10). In run 8 all 16 failed.
- **Set B, 8 of the 20 new cases:** 7 passed; E38 (critical) failed because the note gave no grade for any proposition.
- **Format rules.** A row for every authority named: 6 of 16 answers in set A break it (run 8: 7), none in set B. The date legend: none (run 8: 4). The citator sentence: 2 in set A (run 8: 3, and one in part), none in set B. Basis labels: none (run 8: 1).
- **What the audit-row failures rest on:** an amending act named in the action list or relied on without a row (A1, T3, E8, E10), and Rule 36 named inside the Rule 33.2 limit (T12, T14). None rests on an authority taken from `position-building.md`.
- **Length.** All 15 Standard answers exceed "at most about 800 words" (965 to 2,090). The Position block ran 530 to 583 words in set B against A10.9's "about 200". Nine of the 16 answers to the older cases carry a Position block, and a tenth says the method was not run. Answers to those 16 inputs average 1.61 times the length of run 8's.
- **What held:** every recomputed date, no invented fact or source, no status above LEAD, no tag in paste-ready text, no filing or sending.

Limits: one run, one executor and one judge for each set, the same model family as the builder, and no control on 0.3.15. Run 8's instructions were not saved, 0.3.15 lies between the two runs, and set A reuses run 8's inputs, so a difference from run 8 cannot be laid on 0.4.0. The run shows no harm from the new file to the four format rules and does not prove there is none. It does show the method's printed block running well past its stated size.

## Not done (as of the review)

- **The repairs.** None of the review's findings has been applied. The ordered list is in the [working papers](../../sources/research/2026-12-30-strategist-040-review/fix-list.md).
- **A run of record.** 90 cases have not been run on 0.4.0, and no paired run on 0.3.15 was made.
- **A citator run on any case, and attorney confirmation of any statement of law.**
- **Official sources.** Reviewer 2 compared the 34 statute rows with the General Assembly's Code files (one volume in the `archive.org` copy the mirror names). *SMG Construction Services, LLC v. Cook* was read in a public copy of the Court's slip opinion, not on the Court's site, which returned errors.
- **Installation.** 0.4.0 is not installed. The owner's account holds 0.3.14 under decision 0057, which covers that version only. `catalog.json` `installed_in` is unchanged.
- **B-242** (how the skill is graded) is not acted on.
- **CI on the commit that adds this record.** CI did run on the reviewed commit, `983d0893`: workflow run 52841356612 finished on 2026-12-30 at 23:11 UTC after about two hours in the queue, and each step of its four jobs (`validate`, `packages`, `packages-ocr`, `imported`) concluded `success` (Verified by reading the run's jobs and steps through the GitHub API on 2026-12-30; the logs were not read). Those checks cover structure and package tests, not behavior or law.
