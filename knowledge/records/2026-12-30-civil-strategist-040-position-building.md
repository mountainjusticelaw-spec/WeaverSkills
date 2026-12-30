# Civil strategist 0.4.0: a method for building the best defensible position (2026-12-30)

## Request

On 2026-12-30 at 15:08 ET the owner asked Claude to "Deep think and conduct comprehensive research and analysis and strengthen this skill to the point where it is the most elite, thorough, and thought out it can be to where no stone is unturned, and provides the best defensible argument, claim, and/or position available each time it is used/implemented". "This skill" is `elite-georgia-civil-litigation-strategist`. Claude answered that it would do the work on a new branch with a pull request, and that nothing would be merged or installed without the owner's approval.

## Target and state

- **Target:** 0.3.15 on `main` at `582ed33f6c268e2e921cb6b7a1701c0f00877946` (fingerprint `238148f7`). The work began from `e1e9e2c4` and was brought up to `582ed33f` after PR #185 merged; that merge does not touch the strategist's folder.
- **Branch:** `skill/strategist-best-position`. Result: 0.4.0, fingerprint `f5a53fd1`.
- **Who:** Claude, in the conversation that audited 0.2.4 on 2026-12-21 and made the corrections that followed (PRs #157 and #158). No subagent and no second platform was used.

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

## Review

Builder review only; it is not independent (PROTOCOLS.md P-03). Claude wrote the method, the register rows and the cases, and proofread them against the sources above. Each `[RC]` tag in the three edited reference files was checked by script against the register: every row cited exists, and every row added on 2026-12-30 except S131 is cited in a reference file (S131 is named in the new file's header). No separate reviewer was started.

## Not done

- No evaluation run. The 20 new cases and the 94 earlier ones have not been run on 0.4.0, so nothing shows yet that the method changes answers for the better, or that it does no harm to the format rules.
- No citator run on any case, and no attorney confirmation of any statement of law.
- No official copy of the Georgia Code was read; statute text came from the mirror.
- The official copy of *SMG Construction Services, LLC v. Cook* was not read.
- 0.4.0 is not installed. The owner's account holds 0.3.14 under decision 0057, which covers that version only.
- `catalog.json` `installed_in` is unchanged.
- B-242 (how the skill is graded) is not acted on.
