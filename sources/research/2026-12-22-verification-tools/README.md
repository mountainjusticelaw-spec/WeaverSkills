# Verification tools survey and Georgia Code check: 2026-12-22

Owner request (2026-12-22): search GitHub and similar sites by keyword for repositories useful for more verification or improvement. Done by Claude (Opus 5.6) in a cloud session. Nothing here is an owner decision. Evidence labels: [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9. The earlier survey of auditor-type projects is on the branch of PR #134; projects read there are not repeated.

**Corrected the same day.** The first version of the script counted a quotation as word for word when it left out words of the section (found by Codex review on PR #141 and reproduced). The quotation counts below are from the repaired script. The repair also exposed error 6.

## Contents

| File | Purpose |
|---|---|
| `README.md` | Method, results, project table, limits |
| `check_code.py` | The Georgia Code comparison used below. Usage is in its docstring. It is a research script, not a validator check and not part of CI |
| `test_check_code.py` | Six tests of the quotation and citation counts. CI does not run them |

## Result

1. **Best find: the Georgia Commons Code data** (`shanejorr/georgiacommons-ocga-data`, CC0). It holds 29,682 records covering 29,490 different sections (some have more than one printing) with status, text and history, taken from the State's PDF volumes, current through the 2025 session (Verified: README read; release `ocga-2025-supplement-v3` downloaded; SHA-256 of the Code file matched the published `5cc33040…ee3a5`). It was tested against the firm's skills the same night and found real errors.
2. **Next: the official CourtListener MCP server** (`freelawproject/courtlistener-mcp`, BSD-2-Clause) for case citations. It has citation extraction and analysis code (Verified: source read). It was not run. Connecting it needs an account token, which is an access change (AUTHORIZATION.md section 2, item 5).
3. **For the auditor's tests:** the practice Georgia skill is too easy to separate versions, and planted omissions are the harder kind of error (`Dawes-Institute/ai-peer-review-benchmark`: of 100 planted errors the best system found 71, and all 7 that no system found were omissions; Source-reported). `xzx34/RewardAudit` and `IsThatYou/auto-bench-audit` give methods for testing a grader and finding ambiguous cases.
4. No project found computes Georgia court deadlines from verified Georgia authority.

## Georgia Code check

Run 2026-12-22 on `main` at `677c45ca`, `skills/legal`, and on the 21 Georgia and litigation skills in the owner's account copy. Reproduce:

```
python3 -I sources/research/2026-12-22-verification-tools/check_code.py ocga-code.jsonl.gz skills/legal --library skills/legal/ga-law-references/references
```

| Measure | Repository | Account copy |
|---|---|---|
| Different sections cited | 742 | 555* |
| Active in the 2025 Code | 716 | 536* |
| Not active or absent | 26 | 19* |
| Quotations of eight or more words that match the cited section word for word | 154 | 192 |
| Close but different | 4 | 3 |
| Not placed: under 60% of the words found in a section cited on that line | 197 | 177 |

\* Not recounted. The first script skipped a line with no "§" or "O.C.G.A." and counted one example date (03-03-26) as a section; the repository column is recounted with the repaired script on `main` at `5e4aab7e` (it was 659, 632 and 27). A number on an unmarked line counts only when the Code file holds that section, so a wrong number on such a line is still missed.

Every row that was not active was read in context. Most are correct as written: history or "former" cites, sections already marked repealed, and sections created in 2026, which the data does not hold. `§ 14-1-1` is one of those: HB 1185 (2026) enacted it.

### Errors confirmed

| # | Where | Problem | Basis | Installed |
|---|---|---|---|---|
| 1 | `ga-arrest-warrant-evaluator` `SKILL.md` lines 10 and 60 (account only; not in this repository) | Tells the user to test compliance with "the current O.C.G.A. § 17-4-60/61 requirements" for a citizen's arrest. The article was repealed effective May 10, 2021; HB 479 added § 17-4-80 on detention by private persons | Code file history note; Justia 2021 Code page | Yes |
| 2 | `elite-georgia-civil-litigation-strategist` `references/substantive-checklists.md` line 24 | Lists processioning (§ 44-4-1 et seq.) and boundary by acquiescence (§ 44-4-6) as live. The article was repealed effective July 1, 2014 (HB 790). The paragraph is marked unverified ("pull before stating any date"), but nothing marks these two as repealed. The 0.2.4 audit did not catch it and 0.3.0 still has it | Code file history note; HB 790 text on legis.ga.gov | Yes (0.2.4) |
| 3 | `georgia-criminal-defense-elite` 0.2.3 `references/modules/sentencing.md` line 19, `references/authority-rows.md` AR-SENT-05, `references/skill-routing.md` line 14 | Say no § 17-10-3.2 exists and not to cite it. Six other files in the same skill describe it as the 2026 repeat-misdemeanor felony. Judgment: a sentencing task that follows the module can miss the exposure | HB 1075 as passed (legis.ga.gov document 249064) adds § 17-10-3.2. Act 717 and the July 1, 2026 date are Source-reported | Yes |
| 4 | `ga-consumer-debt` `SKILL.md` line 89 | Cites § 7-3-29 for void loans. It was redesignated § 7-3-50 and rewritten in 2020 (SB 462); under § 7-3-50(c) the contract is void when the lender is guilty under (a) or (b). The 2020 Act also changed the short title to Georgia Installment Loan Act | Code file; Justia 2024 chapter page; Department of Banking and Finance guidance of January 27, 2021 | No |
| 5 | `georgia-criminal-defense-elite` `references/practice/12-probation-revocation.md` line 24 | A quotation of § 17-10-1(a)(1)(A) marked as read is not word for word: "violation of the rules" for "has violated any of the rules" | Code file | Yes |
| 6 | `georgia-criminal-defense-elite` `references/practice/19-statements-identification-arrest-competency.md` line 355 | The quoted list of offenses bailable only by a superior court judge, § 17-6-1(a), leaves out "(5.1) Home invasion in the first degree" with no sign of an omission. The line is marked as read from the 2025 text | Code file; Justia 2018 and 2022 Code pages | Yes |

Open leads that can now be closed: `§ 42-8-170?` in `11-sentencing-collateral.md` line 52 (the Program and Treatment Completion Certificate is in §§ 42-2-5.2, 42-3-2 and 51-1-54), and §§ 17-7-210 and -211, "NOT-LOCATED" in guide 20 (repealed effective January 1, 1995).

### Stored statute text in `ga-law-references`

The library holds 67 sections copied from FindLaw, marked current as of March 28, 2024. **18 have been amended since** (Verified from the history notes): §§ 7-3-11, 9-11-12, 9-11-26, 10-1-393, 10-1-399, 11-2-201, 11-3-104, 11-9-203, 15-6-1, 15-6-3, 15-10-2, 15-10-41, 19-6-15, 19-7-1, 44-7-13, 44-7-50, 44-7-55 and 44-7-56. BACKLOG B-170 already named five of these (§§ 9-11-12, 15-10-41, 19-6-15, 44-7-50 and 44-7-56); this is the full list. The largest gaps outside B-170 are § 44-7-13 (no fitness-for-habitation sentence), § 44-7-55 (nothing on a writ not executed within 14 days) and § 15-10-2 (no squatting jurisdiction).

Section titles that are inaccurate or misleading for the section text: §§ 7-3-11, 7-3-14, 18-4-4 and 19-5-13, besides the three B-170 lists.

## Independent review

An outside AI reviewer (not the author; the owner supplied its report on 2026-12-22) reviewed commit `4710ba06` under P-03. **Disposition: REVISE.** It reproduced every repository count and confirmed the six law claims; it could not see the account copy. Its five findings were checked against the Code file and through Descrybe before anything was changed:

| Finding | Checked | Action |
|---|---|---|
| F-01: an incomplete § 17-6-1(a) quotation passed as word for word | Confirmed | Script repaired in PR #142; "(5.1) Home invasion in the first degree" restored in `georgia-criminal-defense-elite` 0.2.4 (PR #144) |
| F-02: `ga-domestic-relations` omits § 19-13-3(e), the additional 30 days when a party avoids service | Confirmed | Added in 0.2.3 (PR #144) |
| F-03: citations without "§" or "O.C.G.A." skipped; an example date counted | Confirmed; the recount gives the reviewer's 716 active sections | Script and counts corrected here |
| F-04: `ga-deadlines` misdescribes § 1-4-1 | Confirmed. The firm's own 0.3.0 change had removed correct text | Corrected in 0.3.4 and in `docket-calendar` (PR #144) |
| F-05: `ga-post-judgment` says the § 44-13-100 list applies only in bankruptcy | Confirmed, § 44-13-100(c) | Corrected in 0.3.1 (PR #144) |

**Found while checking F-05, not reported by the reviewer:** `ga-post-judgment` gave the bankruptcy residence exemption as $21,500 and $43,000. HB 1024 (2026), Act 480, raised it to $50,000 and $100,000 from July 1, 2026, corrected in PR #144 (act read as passed through Descrybe; confirmed by the [U.S. Bankruptcy Court, M.D. Ga., notice of June 12, 2026](https://www.gamb.uscourts.gov/USCourts/node/968)). The Code file stops at the 2025 session and could not show this. Other 2026 amendments may be missing from the firm's skills in the same way (Open question).

Errors 2 to 5 above are corrected on branch `fix/code-check-corrections` (BACKLOG B-215) and error 6 in PR #144. Error 1 is in an account-only skill: a corrected version was sent to the owner on a review card on 2026-12-22, and only he can save it.

## Limits

- The data is unofficial and stops at the 2025 session. A 2026 act can add or change any section it holds. Confirm against the official Code before relying on a result.
- The firm's Descrybe lookups return Georgia Commons text (see the strategist's authority register), so agreement between the two is not independent confirmation.
- The check does not test whether a section supports the sentence that cites it, and it does not cover cases, court rules or federal law.
- Quotations not placed were not reviewed one by one. The group holds quotations from cases, rules and bills on lines that also cite a section, and can also hold a statute quotation that is badly wrong.

## Method

- 140 repository searches (70 keyword phrases, sorted by relevance and by stars, updated in 2026) returned 1,282 different repositories; 18 had been seen in the earlier survey. Topics: report consistency, legal citations, deadlines, Georgia law, legal test sets, skill testing, planted-error tests, skill safety and graders.
- 8 searches inside `SKILL.md` files, 6 npm searches, PyPI lookups, and searches of Hugging Face datasets and papers. GitLab and Codeberg were reached only through web search, which returned nothing useful.
- 25 projects were cloned read-only. No project code was run and nothing was installed.

## Projects

| Project | Commit | License | Finding |
|---|---|---|---|
| shanejorr/georgiacommons-ocga-data | `eeee7e5f8f06` | CC0 | Use: Georgia Code check, tested above |
| freelawproject/courtlistener-mcp | `e8d888e4e67b` | BSD-2-Clause | Candidate for case citations; needs a token |
| john-walkoe/courtlistener_citations_mcp | `082eed1685af` | MIT | Same purpose; the official server is preferred |
| Dawes-Institute/ai-peer-review-benchmark | `3d9188343eeb` | MIT | Pattern: planted omissions |
| xzx34/RewardAudit | `09ba7103992f` | Apache-2.0 | Pattern: test a checker with outputs of known score |
| IsThatYou/auto-bench-audit | `ba249e4376c0` | MIT | Pattern: find ambiguous test cases |
| letsloose501/sqs-skills | `8c9225597bdf` | Apache-2.0 | Skill linter and security scan, standard library only; overlaps `scripts/validate.py`. Worth a sandbox trial |
| tryversal/cite | `5f1927ff150d` | MIT | Offline quotation checker; no Georgia pack |
| teakesdev/corpus-open | `d36f1f24e822` | Apache-2.0 | Flags impossible reporter volumes offline; not tested |
| harveyai/harvey-labs | `5f5ff55d1cf8` | MIT | Large legal task set; opening pages and file list read; few Georgia tasks |
| djmarcuslaw/litigation-deadline-calculator-claude | `59a51e261e92` | MIT | Do not use for Georgia: its Georgia entry cites "Ga. R. Civ. P." and gives no O.C.G.A. or court-rule authority |
| DoGood-Studio/legal-deadline-calculator | `839a772b6ad3` | AGPL-3.0 | Federal rules and state holidays only |
| protomated/claude-court-deadline-reasoning | `066c19ce8b6e` | MIT | No Georgia content |
| foklepoint/n8n-nodes-court-rules | `8453e82b82d0` | MIT | Front end to a keyed outside service |
| andrewjgaber-commits/citation-safe-mcp | `6a8357354ae0` | none found | Do not use: sends text to an outside service |
| pipeworx-io/mcp-georgia-code | `70107baebc38` | MIT | README only; source not read |
| davidmjomba-erm/open-us-law | `dedd43f92608` | Apache-2.0 | Mirror; the dataset itself is CC BY-NC and gated |
| LawEngine/cite-bench, clause-legal, Vaquill-AI/open-legal-answer-benchmark, prophetto1/legal10-benchmark, checkpaper/audits, nathancovey/legal-citation-skill, kabirnarang39/skillci, ALEX-nlp/OpenSkillEval | `e6ac582f061d`, `06f808386e69`, `b2d8e70533b2`, `f784a7ae9ae5`, `a045a88b5b1f`, `0f3c49f441b7`, `f7ce1c5eb8b2`, `d0e109283eee` | mixed; check before any reuse | Opening pages read; nothing needed now |

## Studies (Source-reported)

| Study | Relevance |
|---|---|
| "Who Checks the Citations?", arXiv 2606.21155 | An agent caught 84.4% of planted citation errors with an F1 of 55.0%, and was weakest on wrong page cites |
| FIND, arXiv 2512.18601 | The best model recovered 64% of contradictions planted in long documents, which supports a script for the auditor's report contradictions |
| arXiv 2605.12280 | Nine audit-and-repair rounds gave 15, 8, 12, 2, 8, 1, 4, 1 and 0 defects; repairs caused new ones. One project, same model family |
