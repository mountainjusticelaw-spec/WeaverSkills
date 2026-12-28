# Georgia legal verification gaps: sources, tests and cross-checks

Date: 2026-12-22. Researcher: Claude (subagent), read-only. Repository inspected: `<repository>/` at `main` `b5345c53033081e292a08cfbaeaf9664325ed3f6` (not modified). Working files: `<session scratch, not kept>/galegal/` (scripts in `scripts/`, data in `data/`). Public law only; no client material. Keyless public endpoints only; no sign-ups, tokens or paid calls. (One Firecrawl search was attempted early and refused for lack of credits; it returned nothing and was not retried.)

Evidence labels follow OPERATING.md section 9.

## Summary

| Gap | Result |
|---|---|
| 1. 2026 acts and the sections they amend | **Solved, keyless.** The General Assembly's own SOAP web service lists every 2025-2026 bill with act numbers and effective dates; act PDFs download keyless. 175 general acts signed in 2026 parsed. **51 skill-cited sections were amended by a 2026 act** (table below). An independent dataset (Votega/ga-legislation, CC-BY-SA-4.0) gives the identical 175-act list. |
| 2. Court rules as machine-readable text | No machine-readable dataset found. The official Uniform Superior Court Rules PDF (2025-03-06 edition) extracts cleanly with `pdftotext -layout` (257 rule headings). Several official uniform-rule PDF links on gasupreme.us now return 404. The firm already holds a curated subset taken from the courtrules.net mirror. |
| 3. Holidays | `holidays` 0.111 (US-GA) matches every official closed weekday in 2026 and 2027. Only extra weekday: 2027-12-31. `ga-deadlines` matches too, except the two proclamation-only days each year it leaves to `--holiday` (documented), and it also treats 2027-12-31 as a holiday. `docket-calendar` holds no table; its Dec 24, 2026 statement is correct. |
| 4. O.C.G.A. citation parsers | citeurl 12.0.4 and eyecite 2.7.8 recognize only the "Ga. Code Ann. §" form, not "O.C.G.A. §". Counts over `skills/legal` below. |

## Gap 1. 2026 legislative changes

### Sources tried

| Source | Keyless? | Result | Label |
|---|---|---|---|
| Georgia General Assembly SOAP services, `http://webservices.legis.ga.gov/GGAServices/{Session,Legislation}/Service.svc` | Yes (plain HTTP; HTTPS resets) | Works. `GetSessions`; `GetLegislationForSession` (SOAPAction `http://www.legis.ga.gov/2009/01/01/services/LegislationSearch/GetLegislationForSession`); `GetLegislationDetail`. Session 1033 = 2025-2026 Regular (5,480 items); 1034 = 2026 Special (176 items). | Verified (ran it) |
| Act PDFs `https://www.legis.ga.gov/api/legislation/document/20252026/<id>` | Yes | All 175 downloaded | Verified |
| legis.ga.gov JSON API (`/api/session/list`) | No | HTTP 401 | Verified |
| Open States API v3 | No | "Must provide API Key as ?apikey or X-API-KEY" | Verified |
| Open States / Plural bulk CSV (`open.pluralpolicy.com/data/session-csv/`, `data.openstates.org/csv/latest/`) | No | Login required / HTTP 403 | Verified |
| LegiScan | No (keyed) | Not tried, per instructions | Source-reported |
| **Votega/ga-legislation** (GitHub), commit `87f0e00948502cd487e24f44e59e5de445ef30bd` (2026-12-20), CC-BY-SA-4.0 | Yes (git clone) | JSON/CSV of every bill from legis.ga.gov, with `governorAction` (status, act number, dates), `textUrl`, `abstract`. No list of amended Code sections. | Verified (cloned, compared) |
| maggie-lee/Georgia_legislature_API_examples, commit `2ba3329643b0` (2019), no license | Yes | Python examples for the same SOAP service; stale | Verified (cloned) |

GitHub keyword searches (`georgia legislature api`, `legis.ga.gov`, `georgia general assembly bills`, `ocga`, `O.C.G.A. citation`) found nothing else relevant. `gh api repos/...` is refused for repositories not attached to this session, so the two repositories above were inspected by shallow `git clone` instead.

### Method (Verified)

1. Fetched `GetLegislationDetail` for all 2,241 HB/SB items of session 1033 (`scripts/fetch_details.py`; 0 failures) and parsed them to `data/gga/bills.json`: 727 carry an act or veto number (370 signed in 2025, 357 in 2026; 19 vetoes in all).
2. Selected 2026-signed, general (GEN), non-vetoed acts: **175** (`data/acts/acts2026.json`). Cross-check: the Votega dataset yields the same 175 bill numbers (0 differences either way), and its act numbers match (for example HB 1024 = Act 480).
3. Converted each act PDF with `pdftotext -layout` and parsed the amending instructions (`scripts/parse_acts.py`): sections named outside quotation marks, sections that open a quoted block, "X through Y" ranges, and Article/Chapter containers. HB 973 and HB 974 (appropriations) and SB 551 (repeals Article 8 of Chapter 2 of Title 26, eggs) yield no section.
4. Computed the set of sections cited in `skills/legal` with the firm's `check_code.py` against the Georgia Commons Code file (`ocga-2025-supplement-v3`, SHA-256 `5cc3304062371359a814c144b68105e0fa56a74992561e418b44bef6980ee3a5`, matches the published value): **748 distinct sections on `b5345c53`** (722 active, 18 absent, 5 reserved, 3 repealed). The earlier 742 was on `5e4aab7e`; the skills changed since.
5. Intersected (`scripts/crosscheck.py`), then read the act text around every hit (`data/windows.txt`). A second pass over the 44 sections that appear in act text only as mentions found one missed amendment (§ 9-11-9.1, HB 185, quote-parity break) and one false positive (§ 40-6-163, a cross-reference inside amended text). Final list: **51 sections**.

Limits: recall is not proven against an independent amended-sections list (none exists keyless); the parser can miss an instruction when quotation marks are unbalanced, as the HB 185 case shows. The 2026 Special Session (1034: local homestead bills and SB 3EX) was not fetched in detail (Open question).

### Skill-cited sections amended by 2026 acts (51)

"Skills that never name the act" lists skills that cite the section but contain no mention of the amending bill anywhere in the skill folder (simple text search for "HB 1208" style strings). That column is a review queue, not a finding that the skill is wrong: many such citations may be unaffected by the change.

| Section | 2026 act(s): bill, act no., signed, effective | Kind | Skills citing it | Skills that never name the act |
|---|---|---|---|---|
| § 5-6-41 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (HB 1268) | elite-georgia-civil-litigation-strategist, georgia-criminal-defense-elite | — |
| § 7-3-4 | HB 945 (Act 478, signed 2026-05-11, eff 2026-07-01) | substantive | ga-law-references | ga-law-references |
| § 9-11-9.1 | HB 185 (Act 436, signed 2026-05-11, eff 2026-05-11) | substantive | elite-georgia-civil-litigation-strategist, ga-personal-injury | — |
| § 9-11-28 | HB 1208 (Act 387, signed 2026-05-05, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist, ga-law-references | ga-law-references |
| § 9-11-30 | HB 1208 (Act 387, signed 2026-05-05, eff 2026-07-01) | substantive | ga-discovery, ga-law-references, ga-state-court | ga-discovery, ga-law-references, ga-state-court |
| § 9-11-63 | HB 1187 (Act 448, signed 2026-05-11, eff 2026-05-11) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 9-13-166 | HB 1344 (Act 635, signed 2026-05-12, eff 2027-01-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 14-1-1 | HB 1185 (Act 460, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 14-11-801 | HB 1185 (Act 460, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 15-1-24 | HB 1247 (Act 718, signed 2026-05-12, eff 2026-05-12) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 15-5A-3 | HB 1185 (Act 460, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist, ga-cobb, ga-fulton, ga-gwinnett | ga-cobb, ga-fulton, ga-gwinnett |
| § 15-5A-4 | HB 1185 (Act 460, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist, ga-cobb | ga-cobb |
| § 15-6-3 | HB 1121 (Act 446, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist, ga-gwinnett, ga-law-references, ga-research-standards, georgia-criminal-defense-elite | ga-gwinnett, ga-law-references, ga-research-standards |
| § 15-10-2 | HB 999 (Act 707, signed 2026-05-12, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist, ga-cobb, ga-county-courts, ga-discovery, ga-file-packet, ga-first-30-days, ga-fulton, ga-gwinnett, ga-hearings, ga-law-references, ga-magistrate, ga-pro-se, ga-quality-check | ga-county-courts |
| § 16-5-20 | HB 483 (Act 380, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 16-5-21 | HB 483 (Act 380, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 16-5-23 | HB 483 (Act 380, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 16-5-23.1 | HB 483 (Act 380, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 16-5-24 | HB 483 (Act 380, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 16-5-70 | SB 587 (Act 498, signed 2026-05-11, eff 2026-07-01) | substantive | georgia-criminal-defense-elite | — |
| § 16-9-64 | HB 447 (Act 627, signed 2026-05-12, eff 2026-07-01) | substantive | georgia-criminal-defense-elite | georgia-criminal-defense-elite |
| § 16-13-21 | SB 220 (Act 712, signed 2026-05-12, eff 2026-07-01) | substantive | ga-statute-authority-ledger, georgia-criminal-defense-elite | ga-statute-authority-ledger |
| § 16-13-25 | HB 1329 (Act 390, signed 2026-05-05, eff 2026-05-05); HB 382 (Act 476, signed 2026-05-11, eff 2026-07-01); SB 220 (Act 712, signed 2026-05-12, eff 2026-07-01) | substantive | georgia-criminal-defense-elite | — |
| § 16-13-31 | HB 535 (Act 384, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 17-4-40 | HB 1131 (Act 482, signed 2026-05-11, eff 2026-07-01) | substantive | ga-statute-authority-ledger, georgia-criminal-defense-elite | — |
| § 17-4-41 | HB 1131 (Act 482, signed 2026-05-11, eff 2026-07-01) | substantive | ga-statute-authority-ledger | — |
| § 17-6-15 | HB 1131 (Act 482, signed 2026-05-11, eff 2026-07-01) | substantive | ga-statute-authority-ledger, georgia-criminal-defense-elite | — |
| § 17-6-73 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | ga-statute-authority-ledger | — |
| § 17-10-3.2 | HB 1075 (Act 717, signed 2026-05-12, eff 2026-07-01) | substantive | ga-statute-authority-ledger, georgia-criminal-defense-elite | — |
| § 17-10-21 | SB 207 (Act 628, signed 2026-05-12, eff 2026-07-01) | substantive | ga-statute-authority-ledger | — |
| § 17-16-2 | HB 1283 (Act 719, signed 2026-05-12, eff 2026-07-01) | substantive | ga-criminal-deadline-sentinel, ga-statute-authority-ledger, georgia-criminal-defense-elite | ga-criminal-deadline-sentinel |
| § 17-16-20 | HB 1283 (Act 719, signed 2026-05-12, eff 2026-07-01) | substantive | ga-statute-authority-ledger, georgia-criminal-defense-elite | — |
| § 19-6-15 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | elite-georgia-civil-litigation-strategist, ga-domestic-relations, ga-family-court, ga-family-law, ga-law-references | ga-domestic-relations, ga-family-court, ga-law-references |
| § 23-3-63 | HB 1344 (Act 635, signed 2026-05-12, eff 2027-01-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 24-12-21 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | ga-law-references | ga-law-references |
| § 29-3-1 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | ga-personal-injury | ga-personal-injury |
| § 29-3-3 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | elite-georgia-civil-litigation-strategist, ga-personal-injury | ga-personal-injury |
| § 31-7-12 | HB 659 (Act 385, signed 2026-05-05, eff 2026-07-01) | substantive | ga-law-references | ga-law-references |
| § 31-7-12.2 | HB 659 (Act 385, signed 2026-05-05, eff 2026-07-01) | substantive | ga-law-references | ga-law-references |
| § 36-60-34 | HB 295 (Act 713, signed 2026-05-12, eff 2026-07-01); SB 447 (Act 513, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 36-66-3 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | elite-georgia-civil-litigation-strategist | — |
| § 36-80-23 | HB 295 (Act 713, signed 2026-05-12, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 38-3-63 | HB 1268 (Act 723, signed 2026-05-12, eff 2026-07-01) | technical (Code revision act HB 1268) | georgia-criminal-defense-elite | — |
| § 40-6-395 | HB 1161 (Act 640, signed 2026-05-12, eff 2026-07-01) | substantive | ga-statute-authority-ledger, georgia-criminal-defense-elite | — |
| § 42-8-38 | HB 535 (Act 384, signed 2026-05-05, eff 2026-05-05) | substantive | georgia-criminal-defense-elite | — |
| § 43-1-19 | SB 207 (Act 628, signed 2026-05-12, eff 2026-07-01) | substantive | georgia-criminal-defense-elite | georgia-criminal-defense-elite |
| § 44-3-232 | SB 406 (Act 715, signed 2026-05-12, eff 2027-01-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 44-7-50 | SB 406 (Act 715, signed 2026-05-12, eff 2027-01-01) | substantive | elite-georgia-civil-litigation-strategist, ga-law-references, ga-real-property | ga-law-references |
| § 44-13-100 | HB 1024 (Act 480, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist, ga-law-references, ga-post-judgment | — |
| § 51-1-58 | HB 1470 (Act 458, signed 2026-05-11, eff 2026-07-01) | substantive | elite-georgia-civil-litigation-strategist | — |
| § 53-3-5 | HB 413 (Act 379, signed 2026-04-22, eff 2026-04-22) | substantive | ga-estates-trusts | ga-estates-trusts |

Notes on the table (Verified by reading the act text in `data/windows.txt` unless stated):

- **§ 36-60-34: numbering conflict.** HB 295 (Act 713) and SB 447 (Act 513) each enact a *different* new § 36-60-34, both effective July 1, 2026. The Code Revision Commission will renumber one; until the 2026 supplement is published, a citation to § 36-60-34 is ambiguous.
- **§ 9-11-63** was a reserved section; HB 1187 (Trey's Law) enacts it (NDAs and childhood sexual abuse), effective May 11, 2026.
- **§ 15-10-2** (HB 999, magistrate jurisdiction): Section 4 of the act depends on ratification of a constitutional amendment (Source-reported from the act text; ratification status not checked).
- **§§ 15-5A-3, 15-5A-4** (HB 1185, statewide business court): 60 days becomes 90 days. Cited by the county skills `ga-cobb`, `ga-fulton`, `ga-gwinnett`, which never name HB 1185.
- **§ 53-3-5** (HB 413, effective April 22, 2026): removes the "Except as provided by subsection (a) of Code Section 44-17-5" lead-in and makes small wording changes. The 24-month limit in (c), which `ga-estates-trusts` cites, is unchanged (Verified by comparing the act with the 2025 Code text).
- **§ 16-9-64** (HB 447, gift cards): `georgia-criminal-defense-elite` already describes it as "new § 16-9-64 for offenses on or after 7/1/2026 (GA-L-26-10)" without the bill number; the text search counts it as unnamed. Treat the column as a queue, not a verdict.
- Effective dates come from the act's "EFF" status entry; two acts in this list take effect January 1, 2027 (HB 1344 and SB 406).
- HB 1268 (Act 723) is the annual Code revision act; its changes to the eight sections marked technical are style and cross-reference corrections.

## Gap 2. Georgia court rules as machine-readable text

| Item | Finding | Label |
|---|---|---|
| GitHub repository / code search (`georgia court rules`, `uniform superior court rules`, `"Uniform State Court Rules"`, `court rules scraper`, `state court rules json`) | No dataset of Georgia court rules. Code search hits are skill packages (`codearranger/claude-legal`, `ThomasMoreAI/legal-skills-open`) that embed rule excerpts. `scarlion1/westlaw-court-rules-scraper` (GPL-3.0) scrapes Westlaw, which is not a keyless public source. `Vaquill-AI/open-us-law` (Apache-2.0, "5M+ entries ... statutes, regulations, constitutions") was seen in results but not inspected. | Verified (searched) |
| `codearranger/claude-legal` `scripts/pull_georgia_rules.py`, commit `66ab9d310467` (2026-12-19) | The upstream of the firm's `ga-law-references` court-rules folder. Pulls verbatim rule text from georgiacourts.gov PDFs (pypdf) with the courtrules.net HTML mirror as fallback, writing stub files when neither works. The firm's `_manifest.json` has empty `pdf` fields, so the committed text came from courtrules.net; the manifest itself warns that the mirror mixes AI-written "Plain-English Summary" text with the rule text. | Verified (cloned, read) |
| Official index: `https://georgiacourts.gov/georgia-supreme-court-rules/` (redirect from `https://georgiacourts.gov/?p=28348`) | Lists links to the uniform rules PDFs on `www.gasupreme.us/wp-content/uploads/...`: Superior 2024-02-29, State 2024-01-18, Magistrate 2023-04-01, Juvenile 2022-05-06, Probate 2023-06-01, Municipal 2022-05-06. **The State, Magistrate and Juvenile links returned HTTP 404 on 2026-12-22.** `https://www.gasupreme.us/rules/` also returned 404. | Verified (curl) |
| Uniform Superior Court Rules, `https://assets.georgiacourts.gov/4/wp-content/uploads/2025/05/03170432/UNIFORM-SUPERIOR-COURT-RULES-2025_03_06.pdf` | HTTP 200, 145 pages, text layer present. `pdftotext -layout` gives clean rule text (Rule 6.2 read correctly: 30 days to respond); 257 rule headings in the body. Extraction is practical. This edition predates the Supreme Court's January 29, 2026 order adopting new Rule 36.19 (`https://ocp.georgiacourts.gov/wp-content/uploads/2026/02/Order_approving-Rule36.19_FINAL_issued.pdf`, Source-reported from search) and a 2025-10-16 edition referenced on a circuit site (403 to us). | Verified (downloaded, extracted) |
| Uniform Municipal Court Rules, `https://assets.georgiacourts.gov/2/wp-content/uploads/2025/12/01171708/UNIFORM-MUNICIPAL-COURT-RULES-12312025.pdf` | Found in search; not downloaded | Source-reported |
| Appellate rules | Supreme Court rules (2024 "RULES-FINAL-eff.-1.1.24" PDFs) are linked from the same index; Court of Appeals rules at `https://www.gaappeals.us/rules-1-8/`. Not downloaded. | Source-reported |
| Current State, Magistrate and Juvenile editions | Not located on an official host this session. courtrules.net reports State January 2024, Magistrate April 2023, Juvenile December 2025 (with new Rules 24.2 and 25 effective September 3, 2026). | Open question |

## Gap 3. Holidays (2026 and 2027)

Official sources (Verified, read by rendering the image-only PDFs):

- 2026 memo, Governor Brian P. Kemp, dated September 4, 2025: `https://team.georgia.gov/sites/default/files/2025-10/2026%20State%20Holidays%20Memo%20-%2009.04.25.pdf` (also `https://georgia.gov/georgia-state-holidays-2026`, `https://sao.georgia.gov/holidays`).
- 2027 memo, dated September 4, 2026: `https://team.georgia.gov/sites/default/files/2026-09/2027%20State%20Holidays%20Memo.pdf` (same list at `https://team.georgia.gov/all-articles/state-georgia-holiday-schedule`).
- Law: O.C.G.A. § 1-4-1 (read through Descrybe, which carries the Georgia Commons text). (a)(1) makes the federal holidays as of January 1, 2022 Georgia public and legal holidays; (a)(2) adds days the Governor proclaims; (b) the Governor closes state offices on exactly 13 days.

`holidays` 0.111 (PyPI, MIT; wheel SHA-256 `5c3efd8f343c786df333e65b38d98661d584207349ebaaa75426131067ebb504`), `holidays.country_holidays('US', subdiv='GA', years=...)`. `ga-deadlines` is `skills/legal/ga-deadlines/scripts/case-calendar.py` `ga_holidays(year)` (built-in table only, no `--holiday`).

| Date | Official state closing | holidays 0.111 US-GA | ga-deadlines built-in |
|---|---|---|---|
| 2026-01-01 New Year's Day | yes | yes | yes |
| 2026-01-19 MLK Day | yes | yes | yes |
| 2026-02-16 Washington's Birthday (federal date) | no (observed Dec 24) | no | no |
| 2026-04-03 Good Friday ("State Holiday") | yes | yes | **no** (documented: supply with `--holiday`) |
| 2026-05-25 Memorial Day | yes | yes | yes |
| 2026-06-19 Juneteenth | yes | yes | yes |
| 2026-07-03 Independence Day observed | yes | yes | yes |
| 2026-09-07 Labor Day | yes | yes | yes |
| 2026-10-12 Columbus Day | yes | yes | yes |
| 2026-11-11 Veterans Day | yes | yes | yes |
| 2026-11-26 Thanksgiving | yes | yes | yes |
| 2026-11-27 State Holiday | yes | yes | yes |
| 2026-12-24 Washington's Birthday observed | yes | yes | **no** (documented: supply with `--holiday`) |
| 2026-12-25 Christmas | yes | yes | yes |
| 2027-01-01 New Year's Day | yes | yes | yes |
| 2027-01-18 MLK Day | yes | yes | yes |
| 2027-02-15 Washington's Birthday (federal date) | no (observed Dec 23) | no | no |
| 2027-03-26 Good Friday ("State Holiday") | yes | yes | **no** (documented) |
| 2027-05-31 Memorial Day | yes | yes | yes |
| 2027-06-18 Juneteenth observed | yes | yes | yes |
| 2027-07-05 Independence Day observed | yes | yes | yes |
| 2027-09-06 Labor Day | yes | yes | yes |
| 2027-10-11 Columbus Day | yes | yes | yes |
| 2027-11-11 Veterans Day | yes | yes | yes |
| 2027-11-25 Thanksgiving | yes | yes | yes |
| 2027-11-26 State Holiday | yes | yes | yes |
| 2027-12-23 Washington's Birthday observed | yes | yes | **no** (documented) |
| 2027-12-24 Christmas observed | yes | yes | yes |
| 2027-12-31 New Year's Day 2028 observed | **not in the 2027 memo** | yes | yes (CHANGES.md row 2a) |

Also: `holidays` lists the actual weekend dates (2026-07-04; 2027-06-19, 07-04, 12-25), which do not affect weekday computation.

Result (Verified): the package and the skill agree with the official lists on every weekday except 2027-12-31, which both add and the 2027 memo omits. Whether the State closes on December 31, 2027 will be set by the 2028 memo (expected about September 2027): Open question. `skills/operations/docket-calendar` has no built-in table (holidays come only from `--holiday`); its statement that December 24, 2026 is the observed Washington's Birthday and that April 3, 2026 was the State Holiday matches the memo (Verified).

Judgment, for owner or counsel review: § 1-4-1(a)(1) makes every federal holiday as of January 1, 2022 a Georgia "public and legal holiday" even when state offices stay open. Read literally, February 16, 2026 and February 15, 2027 (federal Washington's Birthday) are legal holidays for deadline statutes such as § 1-3-1(d)(3), though courts and clerks are open. Neither tool treats them so. Also open: whether the federal Saturday-to-Friday observance carries into the Georgia legal holiday. Not resolved here.

## Gap 4. O.C.G.A. citation parsers

Run over the same 364 files of `skills/legal` that `check_code.py` reads (`evals/` and `tests/` excluded), `scripts/parsers_run2.py` (Verified):

| Tool | Version, license | O.C.G.A. support | Result on `skills/legal` |
|---|---|---|---|
| citeurl | 12.0.4, MIT (also needs `markdown`) | "Georgia Code" template (inherits Code of Alabama; name regex `G(eorgia|a\.|A)`). Matches "Ga. Code Ann. § 9-11-12"; does **not** match "O.C.G.A. § 44-7-50(a)", "OCGA § 17-10-3.2", "§§ 15-6-1 and 15-6-3" or bare "§ 44-7-50". | **0** matches (the skills never use "Ga. Code Ann.") |
| eyecite + reporters-db | 2.7.8 and 3.2.70, BSD-2-Clause | `laws.json` "Ga. Code Ann." with regex `$reporter § $law_section`, no variations. O.C.G.A. forms give only `UnknownCitation("§")`. | 10 matches, 2 distinct values, both false (`92-3`, `None`) |
| citeurl with a custom YAML template (`O.C.G.A.`/`OCGA`/`Ga. Code Ann.` then `§`/`§§` then title-chapter-section) | written here | Full-form citations only | 1,056 matches, **307 distinct sections**, all within the firm's 748 |
| Firm `check_code.py` | firm script | Full forms, bare `§`, `§§` lists, line context, checked against the Code file | **748** distinct on `b5345c53` (742 on `5e4aab7e`) |

Result: no existing parser understands O.C.G.A. citations as the skills write them. The firm's script finds 2.4 times as many sections as a full-form-only template because most skill citations are bare "§ X-Y-Z" after a first full cite, or "§§" lists. Recommendation: keep `check_code.py` as the counter; a custom citeurl template is useful only for producing links, not for counting.

## Other repositories seen (not inspected unless stated)

- `Votega/ga-legislation`: inspected (above). Also links `Votega/ga-legislators` (vote records); not inspected.
- `raindrum/citeurl`: the citeurl upstream; installed from PyPI and run.
- `Vaquill-AI/open-us-law` (Apache-2.0): claims a structured corpus of US statutes and rules; worth one inspection for Georgia court-rule coverage.
- `davidawad/formbook` (GPL-3.0): court filing templates; not relevant to these gaps.

## Recommended next steps

1. Add a 2026-acts check to the firm's verification tooling: the keyless SOAP service (or the Votega `bills.json`, with CC-BY-SA attribution if redistributed) plus `pdftotext` and the parser here. Re-run after the Code Revision Commission publishes the 2026 supplement, then refresh the Georgia Commons file (`ocga-2025-supplement-v3` stops at the 2025 session).
2. Review the 27 skill-and-section pairs in the last column of the table, starting with `ga-cobb`/`ga-fulton`/`ga-gwinnett` (§§ 15-5A-3, -4, 60 to 90 days), `ga-discovery`/`ga-state-court` (§ 9-11-30 depositions), `ga-county-courts` (§ 15-10-2), `ga-criminal-deadline-sentinel` (§ 17-16-2), and the § 36-60-34 numbering conflict.
3. Court rules: switch the `ga-law-references` court-rule text from the courtrules.net mirror to the official georgiacourts.gov PDF for the Superior Court rules (extraction works), and record the edition date. Locate current official State, Magistrate and Juvenile editions; the gasupreme.us links are dead.
4. Holidays: optionally cross-check `ga-deadlines` against `holidays` (US-GA) in its tests; decide with counsel the § 1-4-1(a)(1) federal-date question and the December 31, 2027 entry once the 2028 memo issues.
5. Open questions: 2026 Special Session status (session 1034); ratification status of HB 999 Section 4; whether `Vaquill-AI/open-us-law` covers Georgia court rules.

## Files

All under `<session scratch, not kept>/galegal/`: `scripts/` (soap.sh, fetch_details.py, parse_details.py, fetch_acts.py, parse_acts.py, crosscheck.py, windows.py, parsers_run2.py); `data/gga/bills.json`; `data/acts/acts2026.json`, `sections2026.json`, `txt/`; `data/crosscheck.json`; `data/touched_final.json`; `data/gaps.json`; `data/windows.txt`; `data/mention_only.json`; `data/hol/`; `data/rules/`; `data/repos/` (shallow clones, untrusted).
