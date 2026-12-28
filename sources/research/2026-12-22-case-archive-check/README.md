# Case-law sources and later-history check: 2026-12-22

Owner request (2026-12-22, 04:34 Eastern): search GitHub and similar sites by keyword for more repositories useful for verification or improvement. Done by Claude (Opus 5.6) in a cloud session. This is the third survey of the day. It leaves out what the [first](../2026-12-22-verification-tools/README.md) and the [addendum](../2026-12-22-verification-tools-addendum/README.md) covered, except where it goes further. Nothing here is an owner decision. Evidence labels: [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9.

## Result

1. **Best find: a public copy of Georgia's appellate opinions**, `docketx/us-caselaw-ga` on Hugging Face. It holds 231,076 opinions of the Supreme Court and Court of Appeals, taken from CourtListener, through 2026-12-21, under CC0. The addendum listed it with its source and license unchecked; both are on its card. It works offline, with no account or fee.
2. **Second: Harvard's Caselaw Access Project archive** (`static.case.law`). Free scanned printed reporters, Georgia Reports to volume 302 and Georgia Appeals Reports to volume 342 (2017). It shows official page breaks, which the first set often lacks.
3. **Both were used at once** on `elite-georgia-civil-litigation-strategist`. Eleven case descriptions were corrected or completed in 0.3.7 ([record](../../../knowledge/records/2026-12-22-civil-strategist-037-case-check.md)).
4. **Struck-out text in bills can be caught by script** (`struck_text.py`). It reproduces the HB 413 and SB 68 deletions that plain extraction loses.
5. **For the test runs:** `edonadei/caliper` runs the same tasks with and without a skill, repeats them and compares. It competes with Inspect and promptfoo from the addendum. Not installed: runs use paid model time.

## Files

| File | Purpose |
|---|---|
| `later_history.py` | For each Georgia cite in a skill: how many later opinions cite it, the name they give it, and every passage that says it was overruled, disapproved or superseded, including in the citing court's own words. Reads local files only |
| `check_cases.py` | Checks cites against the scanned reporters, official and parallel |
| `struck_text.py` | Marks deleted text in a born-digital bill PDF |
| `test_later_history.py`, `test_case_tools.py` | Fourteen offline tests. CI does not run them |

These are research tools, not validator checks. To rerun the main one, download the `opinions*.jsonl.gz` files of the data set (529 MB) into an empty folder and give the script that folder. It takes about 30 seconds.

## Strategist: results

Verified: run on 2026-12-22 against the 0.3.7 branch.

| Check | Result |
|---|---|
| Georgia cites with an official reporter page | 71. For 68 the case name agrees, in later opinions or in the scanned reporter. 324 Ga. 612 (*Sockwell Corners*) and 380 Ga. App. 157 (*Barker*) have not been cited by page yet. 179 Ga. App. 21 is *Johnson v. State*, which the skill already records as a wrong cite |
| Later Georgia opinions, through 2026-12-21 | 30 passages with critical words read on the 0.3.7 list. One matters: *Curran v. Scharpf*, 290 Ga. 780 (2012), disapproves *Ray v. Stinson*, 254 Ga. 375 (1985), on the point the skill cited it for |
| Case rows read against the opinion | 62 of 75 rows now rest on passages; in 0.3.6 it was 20 of 70 |

Later treatment found, all now in the register: *Ray v. Stinson* (disapproved in part; *Curran* added), *Atlanta J's* (overruled on other grounds, already noted), *Alston & Bird* (superseded by statute on single-defendant cases, already noted), *Lau's Corp.* (abrogated on other grounds, two opinions) and *Almanza*.

**First run missed *Ray*.** The script looked only for words that follow a cite, as in "overruled by". It did not see a court speaking for itself ("the case is hereby disapproved"). It now does, with two tests. PR #159 found *Ray* the same day with a separate script, `ga_case_history.py`; both scripts now agree on this skill.

**A flagged passage is a lead, not a finding.** One 2021 opinion says *Almanza* was "overruled in part" by *Smith v. State*, 309 Ga. 240 (2020). *Smith* keeps *Almanza*'s test and does not use the word "overrule".

## Other Georgia skills: leads

Every other skill under `skills/legal` was run once. It has 549 different Georgia cites. No wrong case name was found. 35 cites have no later citation, so they were not confirmed this way. These carry later treatment that the skill's text did not mention on 2026-12-22, before PR #159. The overruling opinions were then read in passages. The changes are in `georgia-criminal-defense-elite` 0.2.6 (PR #159) and 0.2.7 (PR #165, B-233), not here.

| Case | Where | Later treatment, as later opinions state it |
|---|---|---|
| *State v. Thornton*, 253 Ga. 524 | criminal defense | **Still binding.** Some later opinions call it overruled by *Neal v. State*, 290 Ga. 563 (2012). *Hart v. State*, 322 Ga. 1 (2025), says *Neal* did not overrule it |
| *Johnson v. State*, 259 Ga. 428 | criminal defense | Overruled in part by *Wilson v. State*, 277 Ga. 195 (2003): not asking for a hearing on ineffective assistance waives only the hearing, not the claim |
| ***Jones v. State*, 272 Ga. 900** | criminal defense | **Division 3 overruled on venue** by *Worthen v. State*, 304 Ga. 862 (2019), read here: jurors may infer the county when a location shown to be in it is close enough to the crime scene. The skill cites *Jones* at 901-903 for the State's burden, which is Division 2 |
| *State v. Porter*, 288 Ga. 524 | criminal defense | Disapproved on other grounds (*Johnson v. State*, 315 Ga. 876) |
| *Lofton v. State*, 310 Ga. 770, and *Gialenios v. State*, 310 Ga. 869 | criminal defense | Disapproved in part on other grounds (*Outlaw v. State*, 311 Ga. 396) |
| *Vincent v. State*, 271 Ga. App. 138, and *Wilson v. State*, 292 Ga. App. 540 | criminal defense | Disapproved in *Sentinel Offender Svcs. v. Glover*, 296 Ga. 315 (2014), read here, only so far as they let § 42-8-36 toll sentences in private misdemeanor probation systems. The skill cites both on tolling |
| *Seals v. State*, 311 Ga. 739 | criminal deadline sentinel | One statement (740 n.2) disapproved by *Gonzales v. State*, 315 Ga. 661 (2023). A premature notice of appeal can ripen when the open counts are resolved |
| *Lau's Corp. v. Haskins*, 261 Ga. 491 | five civil skills | Abrogated on other grounds (*Robinson v. Kroger Co.*, 268 Ga. 735) |

## Projects

Copies were read, not run. Nothing was installed.

| Project | Version read | License | Finding |
|---|---|---|---|
| docketx/us-caselaw-ga (Hugging Face) | `8dd831b2a81d` | CC0 | **Use.** Text, date, court and opinion type. Its card admits a gap in opinions added in late 2026; *Medders*, *Sinyard* and *Henderson v. Gardner* are missing |
| static.case.law (Harvard Library Innovation Lab) | site, 2026-12-22 | Public-domain opinions | **Use** for official pages before 2018 |
| Votega/ga-legislation | `87f0e0094850` | CC BY-SA 4.0 | **Use as a cross-check.** Georgia bills with act numbers, signing dates and veto messages. All 12 act numbers of 2025 and 2026 in the skill match. A title can be stale: HB 413 still shows a sawmill bill |
| edonadei/caliper | `e6195fdacfb1` | MIT | **Trial, if the owner approves the cost.** With-and-without runs, three attempts by default, fixed judge model |
| niles-liu/pdf-strikethrough-detect | `77a0a65646d0` | MIT | Finds struck text in scanned PDFs too. Needed only for scanned acts |
| NVIDIA/SkillEvaluator | `54511aaf6cc4` | Apache-2.0 | 500+ static checks without a model key. Overlaps `scripts/validate.py` |
| ai-law-society-lab/Legal_Phantom_Citation (Hugging Face) | card read | CC BY 4.0 | 1,300 passages with planted citation errors. The repository the addendum could not confirm. Source for citation-check test cases |
| Kingsfield-Lawfare/legal-citation-benchmark (Hugging Face) | card read | CC BY 4.0 | 1,979 entries, 27.6% checked against opinion text by its own count. Not a reference set yet |
| codexpublicus/citation-bench | `811db71c0107` | see its LICENSE.md | Tests for citation extractors. Useful only if the firm builds one |
| igorsaevets/krokai-law | `e48d705e338c` | MIT | Word-for-word quotation check. Overlaps `check_code.py` |

No GitHub project tracks Georgia courts' AI orders. A website does: the legalaigovernance.com Georgia page lists 14, for N.D. Ga., Fulton Superior and DeKalb State judges (Source-reported; register row R12). It does not list the Appalachian, Blue Ridge or Conasauga orders.

## Method

- 78 keyword searches of GitHub (395 different repositories), 10 of Hugging Face, 10 of GitLab, 4 of Zenodo and one of Lawve, with web searches for bill-markup tools and AI-order trackers. GitLab and Zenodo gave nothing useful. Codeberg refused every request.
- Topics new to this survey: opinion archives, later history, struck text in bills, Georgia legislation data, AI-order trackers, planted citation errors.
- No client, matter or firm detail went into any query.

## Limits

- The later-history check is a word search, not a citator. Silence does not show good law. It does not see federal decisions, statutes that supersede a case, or criticism that uses other words.
- The opinions are copies on a third-party site. They were not compared with the courts' own files.
- Passages were read, not whole opinions, except *Otu v. Whyte-Otu*. No attorney has confirmed the new wording.
