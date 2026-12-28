# Verification tools survey and Georgia Code check: 2026-12-22

Owner request (2026-12-22): search GitHub and similar sites by keyword for repositories useful for more verification or improvement. Done by Claude (Opus 5.6) in a cloud session. Nothing here is an owner decision. Evidence labels: [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9. The earlier survey of auditor-type projects is on the branch of PR #134; projects read there are not repeated.

**Corrected the same day.** The first version of the script counted a quotation as word for word when it left out words of the section (found by Codex review on PR #141 and reproduced). The quotation counts below are from the repaired script. The repair also exposed error 6.

## Contents

| File | Purpose |
|---|---|
| `README.md` | Method, results, project table, limits |
| `check_code.py` | The Georgia Code comparison used below. Usage is in its docstring. It is a research script, not a validator check and not part of CI |
| `test_check_code.py` | Six tests of the quotation and citation counts. CI does not run them |
| `check_acts.py` | Added 2026-12-28 (B-224). Lists the Georgia acts of one year from the General Assembly's web service and the sections cited in the skills that they amend; section "2026 acts check" below. Research script, not part of CI |
| `test_check_acts.py` | Fourteen tests of the act parsing, citation reading and act-name matching. CI does not run them |
| `act_markup.py` | Added 2026-12-28 (B-224). Prints an act PDF with struck words as `[-...-]` and underlined (inserted) words as `{+...+}`, so the act's changes can be read; needs pdfplumber. Section "Review of the listed rows" below. Research script, not part of CI |
| `test_act_markup.py` | Five tests of the strike and underline marking, on hand-built character data. CI does not run them |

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

## 2026 acts check

Added 2026-12-28 by Claude (BACKLOG B-224), from the method the [second repository scan](../2026-12-22-repo-scan/georgia-legal.md) used once by hand. The Georgia Code data above stops at the 2025 session; this check covers the acts that came after it. Nothing here is an owner decision.

Reproduce (the data folder should be outside the repository; `fetch` needs `pdftotext` and takes about three minutes on a fresh folder):

```
python3 -I sources/research/2026-12-22-verification-tools/check_acts.py fetch ../ga-acts-2026
python3 -I sources/research/2026-12-22-verification-tools/check_acts.py check ../ga-acts-2026 skills/legal
```

**Run on 2026-12-28, `main` at `50529a97` (Verified, ran it).** The service listed 2,241 House and Senate bills in session 1033 (2025-2026). Of these, 175 are general acts the Governor signed in 2026 and did not veto, the same 175 the scan found. All 175 texts downloaded and converted, with no failures. Results:

- **768 different sections** are cited in `skills/legal`.
- **54 of them** are named, headed or covered by a range in at least one 2026 act. These are the scan's 51 plus §§ 44-17-2, -4 and -5 (HB 413, Act 379, transfer-on-death deeds). The strategist added those three on 2026-12-28 and names the act.
- **14 rows** are Code revision changes only (HB 1268, Act 723).
- **59 rows** come from skills that name the act.
- **26 rows** remain, in 19 section-and-act pairs, where a skill cites a section a substantive 2026 act amends and never names that act anywhere in its files. They are listed below.

The first run of the script found 46 sections. The difference showed two defects, both repaired before these counts:
- It read citations only on lines with "§" or "O.C.G.A.", which missed table rows and quoted statute text.
- It misread acts that number their sections "SECTION 2-1." and carry four-digit line numbers (HB 185).

A test now guards each defect. A third defect, "§§ 15-5A-3 and -4" read as one section, was found by the tests and repaired.

### Skills that cite a 2026-amended section without naming the act

These are candidates for review, not findings that the skill is wrong. Most are effective July 1, 2026. Read the enrolled act before changing a skill. The text extraction loses strike-through, so the act text here cannot show what changed; the HB 1185 check in the scan's README is an example. "Line" is the first place the skill cites the section.

| Section | Act | Effective | Skills (first line) |
|---|---|---|---|
| § 7-3-4 | HB 945 (Act 478) | 2026-07-01 | `ga-law-references` (references/ga-statutes-debt/title-7-ch-3-installment-loan-act.md:90) |
| § 9-11-28 | HB 1208 (Act 387) | 2026-07-01 | `ga-law-references` (references/ga-statutes-debt/title-9-ch-11-civil-practice-act.md:504) |
| § 9-11-30 | HB 1208 (Act 387) | 2026-07-01 | `ga-discovery` (SKILL.md:154); `ga-law-references` (references/ga-statutes-debt/title-9-ch-11-civil-practice-act.md:434); `ga-state-court` (SKILL.md:163) |
| § 15-5A-3 | HB 1185 (Act 460) | 2026-07-01 | `ga-cobb` (CHANGES.md:15); `ga-fulton` (CHANGES.md:12); `ga-gwinnett` (SKILL.md:84) |
| § 15-5A-4 | HB 1185 (Act 460) | 2026-07-01 | `ga-cobb` (CHANGES.md:15) |
| § 15-6-3 | HB 1121 (Act 446) | 2026-07-01 | `ga-gwinnett` (SKILL.md:48); `ga-law-references` (references/ga-statutes-debt/title-15-courts.md:114); `ga-research-standards` (references/crosswalk.md:103) |
| § 15-10-2 | HB 999 (Act 707) | 2026-07-01 | `ga-county-courts` (CHANGES.md:13) |
| § 16-9-64 | HB 447 (Act 627) | 2026-07-01 | `georgia-criminal-defense-elite` (references/attack-matrix.md:68) |
| § 16-13-25 | HB 382 (Act 476) | 2026-07-01 | `georgia-criminal-defense-elite` (references/practice/19-statements-identification-arrest-competency.md:355) |
| § 16-13-25 | HB 1329 (Act 390) | 2026-05-05 | `georgia-criminal-defense-elite` (same line) |
| § 17-10-3.2 | HB 1075 (Act 717) | 2026-07-01 | `ga-statute-authority-ledger` (SKILL.md:84) |
| § 17-10-21 | SB 207 (Act 628) | 2026-07-01 | `ga-statute-authority-ledger` (SKILL.md:84) |
| § 17-16-2 | HB 1283 (Act 719) | 2026-07-01 | `ga-criminal-deadline-sentinel` (references/clio-work-skill.md:140); `ga-statute-authority-ledger` (SKILL.md:83) |
| § 17-16-20 | HB 1283 (Act 719) | 2026-07-01 | `ga-statute-authority-ledger` (SKILL.md:83) |
| § 31-7-12 | HB 659 (Act 385) | 2026-07-01 | `ga-law-references` (references/ga-statutes-debt/title-10-ch-1-fair-business-practices-act.md:216) |
| § 31-7-12.2 | HB 659 (Act 385) | 2026-07-01 | `ga-law-references` (same line) |
| § 40-6-395 | HB 1161 (Act 640) | 2026-07-01 | `ga-statute-authority-ledger` (SKILL.md:80) |
| § 44-7-50 | SB 406 (Act 715) | 2027-01-01 | `ga-law-references` (INSPECTION.md:18; its stored § 44-7-50 text is the 2024 FindLaw copy, without the new subsection (e)) |
| § 53-3-5 | HB 413 (Act 379) | 2026-04-22 | `ga-estates-trusts` (references/deadlines.md:33) |

What each act does was not checked here. Notes from reading the act text (Verified):
- SB 406's change to § 44-7-50 is in its Section 8, effective January 1, 2027 under Section 9(a). It adds subsection (e), a motion to make dispossessory records unavailable to the public. B-187 had already recorded this, and the strategist names the act.
- Captions do not always show the sections an act touches. HB 413's caption names mobile sawmills, but the act also rewrites the transfer-on-death deed sections.

Several `ga-law-references` rows sit in stored statute text copied from FindLaw in 2024 (B-170), not in advice. `ga-statute-authority-ledger` lists section numbers in a table of rows to read, so citing a section there without naming the act may be intended.

### Review of the listed rows (2026-12-28)

Done by Claude on branch `fix/2026-acts-citations` from `main` at `c3745552`, for B-224. Each act was read as passed from legis.ga.gov with `act_markup.py`, which shows the struck and underlined text that pdftotext drops (Verified: script run on the downloaded PDFs; its marking of HB 1185 matched the reading recorded in the [scan's README](../2026-12-22-repo-scan/README.md)). What each act changed is stated from that reading; nothing here was checked against a consolidated Code text, and no skill was evaluated. A separate agent, given the diff and the marked act texts but not this reasoning, then checked every claim in the edits: it found no wrong number or date, and found omissions in `ga-cobb` (the act applies to claims initiated on or after July 1, 2026; new § 15-5A-4(a)(4), (b) and (c)) and `ga-discovery` ("Unless the court orders otherwise"; the "this state" change), and smaller ones in the notes. Each was re-read in the act and corrected in the same PR (Verified).

**Changed (5 skills):**

| Skill (new version) | Section and act | Change |
|---|---|---|
| `ga-discovery` 0.3.3 | §§ 9-11-28(a), 9-11-30(b)(4); HB 1208, Act 387, July 1, 2026 | New bullet: a deposition taken within Georgia is conducted before and recorded by a certified court reporter (§ 15-14-22); sound or video may be added; remote depositions still need stipulation or order |
| `ga-cobb` 0.3.3 | §§ 15-5A-3, 15-5A-4; HB 1185, Act 460, July 1, 2026 | Names the act and states its changes: internal entity claims; removal by agreement 60 days to one year; transfer petition 60 to 90 days; objection 30 to 15 days |
| `ga-law-references` 0.3.4 | §§ 9-11-30, 15-6-3, 44-7-50; HB 1208, HB 1121 (Act 446), SB 406 (Act 715, January 1, 2027) | Dated notes under the three stored 2024 snapshots that are now out of date; snapshot text unchanged |
| `georgia-criminal-defense-elite` 0.2.8 | § 16-9-64; HB 447, Act 627, July 1, 2026 | The gift-card row names the act and states the § 16-9-64(f) penalty (1 to 10 years, fine up to $5,000); it had cited only an ID from an authority map that is not in the package |
| `ga-estates-trusts` 0.1.4 | § 53-3-5; HB 413, Act 379, April 22, 2026 | The 24-month year's-support period is unchanged; (a) is now subject to § 44-17-5(a) on transfer-on-death deeds |

**Not changed (14 rows), with the reason:**

| Section and act | Skills | Reason |
|---|---|---|
| § 9-11-30; HB 1208 | `ga-state-court` | Lists § 9-11-30 among the discovery devices and sends the reader to `ga-discovery`, which now carries the change |
| § 15-5A-3; HB 1185 | `ga-fulton`, `ga-gwinnett` | Cites the section only to say a county business-case division is a different court; no rule from the section is stated |
| § 15-6-3; HB 1121 | `ga-gwinnett`, `ga-research-standards` | The act changed only paragraph (13), Cordele Circuit; the skills cite Gwinnett terms and speedy-trial terms generally. `ga-research-standards` is also installed (Tier 2 to change) |
| § 15-10-2; HB 999 | `ga-county-courts` | States no dollar figure and points to `ga-magistrate`, which already states the cap by filing date and names HB 999 |
| § 16-13-25; HB 382, HB 1329 | `georgia-criminal-defense-elite` | The line quotes a bond statute that refers to Schedule I as a class; the acts add substances to the schedule |
| §§ 17-10-3.2, 17-10-21, 17-16-2, 17-16-20, 40-6-395; HB 1075, SB 207, HB 1283, HB 1161 | `ga-statute-authority-ledger` | A table of sections still to be read ("LEAD (not citable)"); naming acts there adds nothing, and the skill is `evaluated`, so an edit would make its evidence stale |
| § 17-16-2; HB 1283 | `ga-criminal-deadline-sentinel` | Cites the opt-in under § 17-16-2, which the act left as it was |

**Leads from the reading, not acted on:**

- HB 1283 (Act 719) adds § 17-16-2(d.1) and § 17-16-20(b): records held only by a partner agency in a Family Justice Center are not in the prosecution's possession, custody or control because of co-location alone. That bears on criminal discovery requests and on any Brady argument based on shared offices. Correction (2026-12-28, later the same day): `georgia-criminal-defense-elite` already stated (d.1), with the act named; the first note here missed it. It now also carries (b) and the Brady caveat (0.2.9).
- SB 207 (Act 628), Section 5-1 (now in `georgia-criminal-defense-elite` 0.2.9), changes § 17-10-21 (vacating the sentence of a trafficking-victim defendant): the Georgia Crime Information Center report filed with the petition may be up to ten business days old (formerly three), and the clerk must accept the petition and every later filing in the matter under seal without a court order.
- HB 1161 (Act 640) adds § 40-6-395(d), sentencing for fleeing certain Department of Public Safety officers at 30 days per mile traveled, and reletters (d) and (e) as (e) and (f). Citations to (a) and (b), the only ones in the skills, are unaffected. `georgia-criminal-defense-elite` already states the 30-days-per-mile rule, with the act named (offense library).

### Limits of the acts check

- An act that rewrites a whole chapter or article without naming its sections is not matched. The scan's container matching, which covered this, was not carried over.
- "-60 to -62" shorthand counts only its two ends.
- A section number on any line counts, so a date or other number that happens to equal an amended section would be listed. On this run each of the 26 listed rows was read at its first line: all are real citations. `ga-cobb` already says "as in effect from July 1, 2026" and omits only the act's name.
- Bill or act names are matched anywhere in the skill's Markdown files. A skill that names the act in a different paragraph counts as naming it.
- The 2026 Special Session (session 1034) and acts signed in 2025 are not included. Run `fetch` with `--session` and `--year` for them.
- The tests use invented act text. CI does not run them.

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
