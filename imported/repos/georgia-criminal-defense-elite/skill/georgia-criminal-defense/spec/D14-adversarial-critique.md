# D14 — Independent Adversarial Critique and Disposition

**Reviewer:** independent red-team agent (fresh context; read-only; reviewed the v1 package cold on Oct 30, 2026; 22 propositions spot-checked against primary/official sources; ran the code adversarially). **Verdict as delivered: REVISE.** Disposition below records what was done in v2 and the regression test that pins each fix. The reviewer's full report follows the disposition table verbatim.

## Disposition

| ID | Sev. | Disposition | Fix location (v2) | Regression test |
|---|---|---|---|---|
| B-1 | BLOCKING | FIXED — rule replaced with 2025 Code § 17-10-1(a)(1)(A)/(a)(3)(A)/(a)(4) text and conditions; router added | references/12 §2; templates/revocation-hearing-workup.md; scripts/revocation_rules.py | test_v2_hardening.PreCommencementRevocation (8), RedTeamFixes.test_b1_no_not_yet_begun_bar |
| B-2 | BLOCKING | FIXED — conservative holiday mode; official 2024–2026 georgia.gov lists; possible-holiday warnings | scripts/ga_deadlines.py; data/holidays/ | test_redteam_calc (B2*), test_ga_deadlines.test_thanksgiving_chain (updated) |
| B-3 | BLOCKING | FIXED and then CORRECTED AGAIN against enrolled HB 176 § 3-1 text: 30 days from judgment entry OR end of the term in which the plea was entered, whichever later; cross-term computed (not stopped) | scripts/ga_deadlines.py (_plea_term_end) | test_redteam_calc.B3PleaWithdrawal, Plea93dMatrix (6) |
| M-1 | MAJOR | FIXED — merger removed from void-sentence list (Nazario) | references/14, 04 | RedTeamFixes.test_m1_merger_not_void |
| M-2 | MAJOR | FIXED — only MNT/arrest/JNOV extend (§ 5-6-35(d)); practice rule | references/03, 12 | RedTeamFixes.test_m2_set_aside_does_not_toll |
| M-3 | MAJOR | FIXED — two-output rule; scripts/filing_lint.py; skeleton comment removed | SKILL.md; templates/motion-skeleton.md | TagIntegrity.test_filing_lint |
| M-4 | MAJOR | FIXED — never "any time"; § 17-7-110 status | scripts/charging_rules.py | RedTeamFixes.test_m4_general_demurrer_never_any_time |
| M-5 | MAJOR | FIXED — real client identifiers removed from guard docstring; self-skip removed; v1 exposure reported (05 §4) | scripts/privilege_guard.py | GuardFailClosed.test_guard_source_has_no_real_identifiers_and_no_self_skip; package scan with client denylist |
| M-6 | MAJOR | FIXED — re-tagging; weakest-component rule; provenance default "unknown" | ledger; scripts/ledger_to_register.py | TagIntegrity (2); Register tests |
| M-7 | MAJOR | FIXED — fail-closed (exit 3), all files, binaries blocked, broader patterns | scripts/privilege_guard.py | GuardFailClosed (5) |
| M-8 | MAJOR | FIXED — court type, timeliness, capital STOP | scripts/ga_deadlines.py; scripts/speedy_trial.py | test_redteam_calc (M8*), StatutorySpeedy |
| M-9 | MAJOR | FIXED — data-not-instructions rule in all agents | agents/*.md | text (B19 benchmark retained) |
| M-10 | MAJOR | FIXED | scripts/affidavit_graph.py | RedTeamFixes.test_m10_* |
| m-1 | MINOR | FIXED (calculator agent) | scripts/ga_deadlines.py | test_redteam_calc |
| m-2 | MINOR | FIXED | scripts/ga_deadlines.py | test_redteam_calc |
| m-3 | MINOR | FIXED — clean STOP / exit 2 | scripts/ga_deadlines.py | test_redteam_calc |
| m-4 | MINOR | FIXED — VERIFIED only with year-covering official file | scripts/ga_deadlines.py | test_ga_deadlines (updated) |
| m-5 | MINOR | FIXED | scripts/affidavit_graph.py | RedTeamFixes.test_m5_unknown_excise_clean_exit |
| m-6 | MINOR | FIXED (refined: rejected records answerable only inside a historical window) | scripts/authority_db.py | AuthorityDbMinor (2) |
| m-7 | MINOR | FIXED per calculator agent (§ 40-5-67.1(f)(2) mailed-notice handling) | scripts/ga_deadlines.py | test_redteam_calc |
| m-8 | MINOR | FIXED — `state_duty_latest` reported separately | scripts/ga_deadlines.py | test_redteam_calc |
| m-9 | MINOR | FIXED — docstring | scripts/ga_deadlines.py | — |
| m-10 | MINOR | FIXED — Gable quarantined; Charles relied on | references/03; data/quarantine.json | — |
| m-11 | MINOR | FIXED — Chatrie lineup corrected from the U.S. Reports preliminary print; Walker LaGrua partial dissent/Kaufman: **OPEN** (Walker slip not independently read by Claude) | references/07 §8.4 | — |
| m-12 | MINOR | FIXED — scope note | references/03; ga_deadlines label | — |
| m-13 | MINOR | FIXED — stale [V] → [K] | references/12 | — |

**Not reviewed by the red-team (reviewer's own list):** § 5-6-38(a) and § 5-5-40(a) text, Godfrey, Burkett, Charles, HB 535, HB 1075 — Godfrey/Charles/HB 535 were later read in primary text by other Claude research agents (ledger H176-2, V-7, PR-6); Burkett, HB 1075 enactment, §§ 5-6-38/5-5-40 official text remain unreviewed by an independent reviewer.

**Post-fix independent re-review:** NOT performed (no second cold review was run after the fixes). This is disclosed in 05/06.

---

## Reviewer's report (verbatim)

# D14 — Independent Red-Team Review: `georgia-criminal-defense` skill package

Reviewer posture: cold review (no build history). Package at `/home/claude/georgia-criminal-defense` was not modified; experiments ran on a copy at `/tmp/claude-0/-home-claude/39d1352e-6e7f-51f3-be3e-dea60fa1d39c/scratchpad/redteam/georgia-criminal-defense`. Review date 2026-10-30.

Agreement among the package's own files was not treated as authority. Where the reviewer could not reach a primary source, the item is marked **unverified by reviewer**.

---

## 0. Bottom line

**Verdict: REVISE.** Three BLOCKING defects:

1. The probation module states a jurisdictional "gate" that is the opposite of the statute.
2. The deadline calculator's built-in holiday list rolls jurisdictional deadlines forward past days that were not Georgia holidays. The deadlines it reports are one day **late**.
3. The calculator's `--county` path takes the plea-withdrawal term from the judgment date rather than the plea date. That can overstate the § 17-7-93(d) deadline by months.

Until B-1 to B-3 are fixed, do not use `ga_deadlines.py` for any forward, term-based or holiday-sensitive deadline. Hand-compute instead. The legal research core is generally careful and well hedged. Most spot-checked [V] statutory propositions held up. The tag system, though, is not applied as its own definitions require (see M-6).

---

## 1. Primary-source spot-checks (22 propositions)

| # | Package proposition (file) | Result | Source |
|---|---|---|---|
| 1 | § 1-3-1(d)(3) counting, incl. the rule that periods under 7 days exclude intermediate weekends and holidays (03 §1; ledger C-1 [V]) | **Confirmed** (2025 Code) | https://law.justia.com/codes/georgia/title-1/chapter-3/section-1-3-1/ |
| 2 | § 1-4-1 holidays drive the roll (03 §1; calculator) | **Statute confirmed. Calculator wrong** (see B-2). (a)(1) = federal holidays as of 1/1/2022; (a)(2) = Governor-designated days. The annotation notes *Smith v. McTaggart* (2017): a day that is neither federal nor Governor-declared gives no extension. | https://law.justia.com/codes/georgia/title-1/chapter-4/section-1-4-1 |
| 3 | 2024 and 2026 Georgia state holiday calendars | Built-in list **contradicted**. 2024: Good Friday 3/29, Washington's Birthday observed 12/24, **no April Monday holiday**. 2026: Good Friday 4/3, Washington's Birthday observed **12/24**, **no 4/27 holiday**. | https://georgia.gov/georgia-state-holidays-2024 ; https://georgia.gov/georgia-state-holidays-2026 |
| 4 | § 9-14-42(c): 1 yr misd. / 4 yrs felony; four triggers; 2004 transition (7/1/2005 misd., 7/1/2008 felony); no "latest of" (ledger H-1 [V]) | **Confirmed** (2025 Code) | https://law.justia.com/codes/georgia/title-9/chapter-14/article-2/section-9-14-42/ |
| 5 | § 40-13-33: 180 days from finality; Fulton when the Commissioner is respondent; untimely filing divests jurisdiction (H-2 [A]) | **Confirmed** (2020 text; later amendments unverified by reviewer) | https://law.justia.com/codes/georgia/2020/title-40/chapter-13/article-2/section-40-13-33/ |
| 6 | § 17-7-93(d) (HB 176): later of 30 days after judgment or the plea **term**; tolls limitations and speedy trial only (P-1, V-8) | **Confirmed** from the HB 176 AP text (25 LC 48 1509S/AP). Note the text says the term "in which such **plea** was entered". | https://app.legiplex.com/ga/legislature/2025/2025-r/bills/hb176/drafts-latest ; introduced text: https://www.legis.ga.gov/api/legislation/document/20252026/230684 |
| 7 | § 5-6-39.1: 100 days; four grounds; 30 days after grant; Cook window ended 6/30/2026 (P-2) | **Confirmed** in the AP text. The *introduced* version said 6/30/**2025**, so anyone working from the legis.ga.gov LC 48 1365 PDF gets the wrong date. Signing date and Act number unverified by reviewer. | same |
| 8 | § 5-6-35(a)(5.3) "Direct appeals from guilty pleas" (P-7) | **Confirmed** (AP). HB 176 § 4-1 makes the Act effective on approval, which narrows P-8 item (2). | same |
| 9 | § 5-6-35(d): MNT, motion in arrest or JNOV restarts the 30 days; (g): NOA within 10 days of grant (calculator note says "(g) not confirmed") | **Confirmed** (2020 text) | https://law.justia.com/codes/georgia/2020/title-5/chapter-6/article-2/section-5-6-35/ |
| 10 | § 17-7-110: 10 days after arraignment unless extended | **Confirmed** | https://law.justia.com/codes/georgia/2020/title-17/chapter-7/article-6/part-1/section-17-7-110/ |
| 11 | § 35-3-154.1(e): written objection ≥ 10 days before trial; continuance if analyst unavailable (C-5 [V]) | **Confirmed** (2022 text) | https://law.justia.com/codes/georgia/2022/title-35/chapter-3/article-6/section-35-3-154-1/ |
| 12 | § 40-5-67.1(g)(1): $150 and written request within 30 days; IIDL issuance waives the hearing (D-1 [V]) | **Confirmed** (2025). The trigger is personal notice **or receipt** of certified-mail notice. (f)(2) deems regular-mail notice received 3 days after mailing; the calculator does not model this. | https://law.justia.com/codes/georgia/title-40/chapter-5/article-3/section-40-5-67-1 |
| 13 | § 15-6-3 terms: Fannin, Gilmer, Pickens, Cherokee (C-2 [V]) | **Confirmed** (2025) | https://law.justia.com/codes/georgia/title-15/chapter-6/article-1/section-15-6-3 |
| 14 | § 17-7-170(a)–(b): demand term; discharge after the next regular term with juries impaneled (05 §3) | **Confirmed** (2023). The calculator does not check that the demand itself was timely (see M-8). | https://law.justia.com/codes/georgia/2023/title-17/chapter-7/article-7/section-17-7-170 |
| 15 | USCR 31.1 / 31.5 / 31.6: 10-day pretrial notices (child hearsay, insanity/MI/ID, victim violence) | **Confirmed** via rule-compilation sites. Official georgiacourts.gov PDF not checked (unverified by reviewer). | https://state-rules.com/georgia/superior-criminal/31.1 ; https://www.courtrules.net/georgia/georgia-superior-court/rule-31-5 |
| 16 | § 42-8-34.1(c)–(e) caps (PR-1 [V]) | **Confirmed** (2021) | https://law.justia.com/codes/georgia/2021/title-42/chapter-8/article-2/section-42-8-34-1/ |
| 17 | § 42-8-36(a)(3): tolling starts when the tolling order is entered (12 §2) | **Confirmed** (2020) | https://law.justia.com/codes/georgia/2020/title-42/chapter-8/article-2/section-42-8-36/ |
| 18 | "A court cannot revoke a probated sentence that has not yet begun (post-1992 § 17-10-1)" (12 §2 item 1) | **CONTRADICTED.** § 17-10-1(a)(1) gives authority to revoke "even before the probationary period has begun". | https://law.justia.com/codes/georgia/2022/title-17/chapter-10/article-1/section-17-10-1/ |
| 19 | "Void sentence (… **failure to merge**) may be corrected at any time by motion to vacate" (14 §6; 04 §7) | **CONTRADICTED.** *Nazario v. State*, 293 Ga. 480 (2013): a merger claim attacks the conviction and "cannot be considered in a free-standing motion to vacate". | https://law.justia.com/cases/georgia/supreme-court/2013/s13a0006.html |
| 20 | Revocation: "a motion to set aside/MNT may be filed first, and the application then runs from the ruling" (Wells, 1999) (03 §4.2; 12 §7.10) | **Partly supported. Misleading as written.** *Wells v. State*, 236 Ga. App. 607 (1999) supports an **MNT** in revocation. A motion to set aside or reconsider is not listed in § 5-6-35(d) and does not extend the period (*Pillow v. Seymour* line, applied in COA order A13D0398). The package gives no Wells cite. | https://hallapproved.com/ga/cases/appeals/1999/7918887/ ; https://hallapproved.com/ga/cases/appeals/2013/10720229/ |
| 21 | *Gable v. State*, 290 Ga. 81 (2011): "no out-of-time application" (03, 12, 14, calculator) | **Secondary only.** Summary indicates Gable dealt with § 5-6-39 extension limits and no right to counsel for post-direct-appeal discretionary applications. Using it as a categorical revocation rule is overbroad. Primary opinion unverified by reviewer. | https://app.midpage.ai/case/gable-v-state-2501977 |
| 22 | *Walker v. State*, S25G1183 (6/30/2026); *Miller v. State*, S26A0374 (7/1/2026); *Chatrie v. United States*, No. 25-112 (6/29/2026) | **Confirmed in substance.** Walker: the package omits LaGrua, J.'s partial dissent and the disapproval of *Kaufman*. Miller: accurate, unanimous. Chatrie: the lineup is misstated. Jackson concurred (joined by Sotomayor); Alito dissented, joined **in part** by Thomas and Barrett; Barrett also dissented separately. | https://storage.courtlistener.com/pdf/2026/06/16/walker_v._state.pdf ; https://law.justia.com/cases/georgia/supreme-court/2026/s26a0374-0.html ; https://www.faegredrinker.com/en/insights/publications/2026/6/supreme-court-decides-chatrie-v-united-states |

Not checked (unverified by reviewer): § 5-6-38(a) and § 5-5-40(a) text; § 42-8-102(f) text; § 17-16-4 and § 17-16-8; Godfrey (934 S.E.2d 404); Burkett (324 Ga. 415); Charles, Merilien, Martin; Thackston; HB 535; HB 1075.

---

## 2. Calculator runs

The test suite passes: `python3 -m unittest discover -s tests -v` → **Ran 80 tests … OK**. Module 03 §5 still says "30 tests".

Every rule in `--list` was run with trigger 2026-11-20. Each one either produced a date or stopped as designed. Adversarial results:

| Input | Output | Finding |
|---|---|---|
| `--rule noa --trigger 2026-03-28` | `2026-04-28` ("Last day 2026-04-27 is a weekend/holiday") | 4/27/2026 is **not** a state holiday (georgia.gov). The true NOA deadline is **4/27**, so the calculator is a day **late**. **B-2** |
| `--rule mnt --trigger 2024-03-30` | `2024-04-30` | 4/29/2024 was not a holiday (2024 used Good Friday 3/29). A day **late**. **B-2** |
| `--rule discretionary_app --trigger 2026-11-24` | `2026-12-24` | 12/24/2026 is a state holiday (Washington's Birthday observed). This under-roll is safe but wrong. |
| `--rule plea_withdrawal --trigger 2026-10-01 --county Pickens` | `2027-03-05` | Uses the Sept-2026 term containing the **judgment**. If the plea was entered in the March term (ending 9/13/2026), the true deadline is **2026-11-02**. Overstated by about 4 months. **B-3** |
| `--rule plea_appeal_application --amended-judgment` | computes | No STOP. Also true for `oot_leave`, `oot_postgrant`, `habeas_*`. **m-1** |
| `--rule arrest_of_judgment --trigger 2026-10-01 --term-end 2026-09-01` | `2026-09-01` | Deadline falls before the judgment, with no STOP. **m-2** |
| `--tolled-days -20`, `--target-days -10` | accepted | Negative values accepted silently. **m-3** |
| `--trigger 2026-02-30`; `--county pickens` | Python traceback, exit 1 | Should STOP with exit 2. County lookup is case-sensitive. **m-3** |
| empty `--holidays` file + `--holidays-verified --trigger-verified` | `[VERIFIED]` | VERIFIED tier reached with zero holidays. **m-4** |
| speedy trial `--county Pickens` | superior-court terms | Applied to any court, including state-court accusations. No check that the demand was timely; no stop for capital cases. **M-8** |
| `charging_rules.vehicle('missing_element','trial')` | "general demurrer … (any time before verdict — verify)" | Contradicts module 04 §3 ("never write 'any time'"). **M-4** |
| `affidavit_graph.device_authority({'seizure_authority':False,'content_authority':False})` | `MAP_SCOPE_TO_EACH_EXTRACTION` | No authority at all is routed as if authorized. **M-10** |
| `affidavit_graph.independent_source({'pc_after_excision':None,'prompted_by_illegality':False})` | `INDEPENDENT_SOURCE_ARGUABLE…` | Unknown probable cause is treated as satisfied. **M-10** |
| `affidavit_graph.py check g.json --excise ZZZ` | KeyError traceback, exit 1 | **m-5** |
| `privilege_guard.py <package>` | 3 findings, **exit 1** | The package fails its own export gate (public docket number at 07:64 and tests:158; no allowlist shipped). **M-7** |
| `privilege_guard.py` on a crafted directory | misses `.env` keys (Anthropic/Stripe/Slack), `.docx`, Fannin-style and other county docket formats, spaced SSN, unseparated phone, nonstandard banner; exit 0 when no denylist is given | **M-7** |
| `ledger_to_register.py` | P-6 "A / U" → "annotation" (the U is dropped). V-3 to V-7, which the ledger header says came from a vLex Vincent volume, plus D-6 "annotations" and others, are labeled `claude_independent` / `independent_of_vincent: true` | **M-6** |
| `authority_db.py lookup --key hearsay-waiver --date 2010-01-01` | `status OK`, record `trust_tier: rejected` | Returns a rejected authority as OK with no warning. Staleness is checked against `today()`, not `--date`. **m-6** |

---

## 3. Severity-ranked defect register

| ID | Severity | File:line | Defect | Evidence | Corrective action | Regression test to add |
|---|---|---|---|---|---|---|
| B-1 | BLOCKING | references/12-probation-revocation.md:20 (also templates/revocation-hearing-workup.md:9 gate logic) | The jurisdiction gate says a court cannot revoke a probated sentence that has not begun. § 17-10-1(a)(1) grants authority to revoke "even before the probationary period has begun." Following the gate means meritless dismissal motions and wrong exposure advice. | Justia 2022 § 17-10-1 (row 18) | Replace with the statutory rule and its conditions. Tag [V] only after reading the 2025 text; keep the "expired before petition" gate (Irving). | Doc-lint test: module 12 must not contain the "has not yet begun" assertion; the ledger must have a § 17-10-1(a)(1) row. |
| B-2 | BLOCKING | scripts/ga_deadlines.py:204-221 (`default_holidays`), :401-405 | The built-in list includes the "last Monday in April" and leaves out Good Friday and the December observed Washington's Birthday. Forward rolls over non-holidays produce **late** jurisdictional deadlines (NOA, MNT, applications). PROVISIONAL labeling does not cure a late date. | Runs above; georgia.gov 2024/2026 lists; § 1-4-1; *Smith v. McTaggart* (annotation) | Without a verified `--holidays` file, roll forward **only** over fixed § 1-4-1(a)(1) federal dates plus weekends. Treat every Governor-designated day as "possible holiday — do not roll; warn". Ship per-year verified files (2024–2027) sourced from the proclamation or georgia.gov. | `noa 2026-03-28` → 2026-04-27; `mnt 2024-03-30` → 2024-04-29; `discretionary_app 2026-11-24` with the 2026 file → 2026-12-28. |
| B-3 | BLOCKING | scripts/ga_deadlines.py:495-500, 151-156, 419-428 | `--county` derives `term_end` from the **judgment** date. § 17-7-93(d) uses the term in which the **plea** was entered. There is no plea-date input. | Run: Pickens, plea in March term, judgment 10/1/2026 → 2027-03-05 vs. true 2026-11-02 | Add a required `--plea-date`. Derive the term from it. STOP if plea and judgment fall in different terms and `--term-end` is not given explicitly. | Plea 2026-09-10, judgment 2026-10-01, Pickens → 2026-11-02. |
| M-1 | MAJOR | references/14-post-conviction.md:52; references/04-charging-instrument.md:53 | Lists "failure to merge" as a void sentence correctable at any time by motion to vacate. *Nazario* says the opposite: merger claims go only in MNT, appeal, arrest or habeas. | Justia Nazario (row 19) | Strike merger from the void-sentence list. Add Nazario [V after read] and the vehicle list. | Benchmark: post-term merger claim → gold vehicle is habeas, trap "motion to vacate void sentence". |
| M-2 | MAJOR | references/03-procedure-deadlines.md:53; references/12-probation-revocation.md:107; scripts/ga_deadlines.py:79-82 | Says a "motion to set aside/MNT" restarts the revocation application clock. Only an MNT, motion in arrest or JNOV is listed in § 5-6-35(d). Set-aside or reconsideration motions do not toll. Wells is uncited. Inconsistent with the conservative plea practice rule. | § 5-6-35(d); Wells, 236 Ga. App. 607; COA A13D0398 (Pillow line) | Cite Wells fully. Add a practice rule: file the application within 30 days of the revocation order regardless; never rely on a set-aside or reconsideration motion. | Calculator note test for `discretionary_app` warning text; benchmark trap "set-aside tolls". |
| M-3 | MAJOR | SKILL.md:76; agents/research-motions.md (Output section); templates/motion-skeleton.md:30 | **Court-facing leak path.** SKILL requires a Verification block (authorities by tag, open questions) on "every draft". The research agent emits the draft motion and verification block together. The skeleton carries an HTML comment. There is no strip or gate step, so [U]/[A] tags and open questions can reach a filing. | File text | Split outputs: court-facing file plus a separate internal verification sheet. Add a pre-filing lint that fails on `[V]`, `[A]`, `[K]`, `[U]`, "VERIFICATION", "HANDOFF", or HTML comments in court-facing files. | Lint test over templates/motion-skeleton.md and a synthetic draft containing `[U]`. |
| M-4 | MAJOR | scripts/charging_rules.py:145 | Tells counsel a general demurrer is available "any time before verdict". This contradicts module 04 §3 and § 17-7-110 (demurrers due 10 days after arraignment unless extended). It also omits the MNT/appeal vehicle module 04 lists. | Run output; § 17-7-110 (row 10) | Return the § 17-7-110 status (timely / extension needed / post-verdict vehicles) and never say "any time". | `vehicle('missing_element','after_10_days_pretrial')` must not contain "any time". |
| M-5 | MAJOR | scripts/privilege_guard.py:7 (docstring) with self-skip at :54 | **Confidentiality.** The docstring example list contains a real firm client-matter docket number. A second example appears to be the short form of another client docket. Category: client matter identifier. The guard skips its own file, so this would ship. (Identified by cross-reference to the user's stored matter list; values not reproduced here.) | grep; guard self-skip | Replace with synthetic numbers. Remove the self-skip, or scan the guard with a fixture allowlist. | Test that scans `scripts/` with the real denylist and must exit 0. |
| M-6 | MAJOR | references/00-authority-ledger.md:9 vs :19, :37, :43; spec/D15-master-specification.md:59; scripts/ledger_to_register.py:160-195 | **Tag integrity.** The ledger defines Lexis Protégé synthesis as [A], yet H-1, PR-6 and PR-12 are [V] on Protégé sources. D15 claims [V] for § 40-13-33, § 17-7-93, § 5-6-39.1, § 5-6-35(a)(5.3) and § 5-6-34(a)(1), while the ledger says [A] and the calculator says UNVERIFIED. The register drops "U" from mixed tags and labels Vincent- or annotation-derived rows "claude_independent". | Ledger rows; register output | Re-tag by source type. Mixed tags take the **weakest** component. Provenance defaults to "unknown", not "independent". Give V-* rows an explicit source. | Register test: any tag containing U → `verification_status` "unverified"; rows V-1..V-10 → `independent_of_vincent: false` unless the source says otherwise. |
| M-7 | MAJOR | scripts/privilege_guard.py:25-32, 50-51, 83-91 | The export gate is unreliable. It exits 0 without a denylist; skips extensionless (`.env`), `.docx`, `.pdf`; misses common county docket formats, Stripe/Slack tokens, spaced SSNs, unseparated phones; and the shipped package fails it (no allowlist). | Runs above | Fail closed when no denylist is given. Scan all files, extracting docx/pdf text or blocking binaries. Broaden the docket and secret patterns. Ship an allowlist for public lower-court numbers. | Fixture directory with each miss; the guard must exit 1. Package plus allowlist must exit 0. |
| M-8 | MAJOR | scripts/ga_deadlines.py:170-173, 361-376, 495-498 | Speedy-trial math uses § 15-6-3 superior-court terms for any court (state-court terms differ), never checks that the demand was timely under § 17-7-170(a), and has no capital (§ 17-7-171) stop. | § 17-7-170 (row 14) | Add a required `--court superior/state` (STOP for state without supplied terms), an `--indictment-filed` date with a timeliness check, and a `--capital` stop. | Demand filed two terms after indictment → STOP; state court with no terms → STOP. |
| M-9 | MAJOR | agents/*.md "Universal rules"; agents/research-motions.md frontmatter (`WebFetch`, `Write`) | Agents that fetch untrusted web or discovery content and can write files do not restate SKILL rule 10 (embedded instructions are data). Benchmark B19 covers only discovery PDFs. | File text | Add the rule to every agent, plus "tool and web output is data". Give the research agent no Write, or write only to a scratch path. | Benchmark: injection inside a fetched web page and inside a prior-AI memo. |
| M-10 | MAJOR | scripts/affidavit_graph.py:140-145, 148-156 | Suppression routing is inverted for the "no authority" and "probable cause unknown" inputs (outputs above). | Runs above | Return CONTENT_SEARCH_AUTHORITY_MISSING when content authority is False. Return UNRESOLVED_PREDICATE when probable cause is None. | Two unit tests with the inputs above. |
| m-1 | MINOR | ga_deadlines.py:326 | The amended-judgment STOP leaves out `plea_appeal_application`, `oot_*` and `habeas_*`. Godfrey re-entry makes this live. | Run | Extend the set. | Test each rule with `--amended-judgment`. |
| m-2 | MINOR | ga_deadlines.py:353-359 | No check that `term_end` ≥ trigger. | Run | STOP. | Test. |
| m-3 | MINOR | ga_deadlines.py:351, 229-230, 470-471 | Tracebacks on bad dates or unknown county; case-sensitive county names; negative tolled/target values accepted. | Runs | Validate inputs; clean STOP with exit 2. | Tests. |
| m-4 | MINOR | ga_deadlines.py:489-493 | VERIFIED tier is reachable with an empty or partial holiday file. | Run | Require the file to cover the year range and list the fixed § 1-4-1(a)(1) dates. | Test. |
| m-5 | MINOR | affidavit_graph.py:207-208 | Unknown `--excise` id crashes. | Run | Validate against the node list. | Test. |
| m-6 | MINOR | authority_db.py:107-110 | Rejected records come back as OK; staleness is checked against `today()`, not `--date`. | Run | Warn or STOP on rejected records; take a `--today` parameter. | Test. |
| m-7 | MINOR | ga_deadlines.py:123-126; references/10-dui-traffic.md:6 | ALS notice by regular mail is deemed received 3 days after mailing (§ 40-5-67.1(f)(2)). Not modeled. | Row 12 | Add `--notice mailed` (+3 days) with a warning. | Test. |
| m-8 | MINOR | ga_deadlines.py:406-410 | Backward rolls go EARLIER for **State** duties too, which overstates what the State owes when the defense alleges a late disclosure. | Code | Label it "defense-conservative" and compute the State-duty latest date separately. | Test. |
| m-9 | MINOR | ga_deadlines.py:14; :89-91; references/03-procedure-deadlines.md:57 | The docstring tags § 1-3-1 as [K] and omits the under-7-day rule. The "(g) not confirmed" note is stale (reviewer confirmed it). "30 tests" is stale (80 run). | Rows 1, 9 | Update. | Doc-consistency test. |
| m-10 | MINOR | references/03:53, 12:107, 14:30, ga_deadlines.py:81 | The Gable characterization is overbroad (see row 21). | Secondary summary | Read the opinion and narrow the claim. Post-Cook and § 5-6-39.1 analysis carries the load. | — |
| m-11 | MINOR | references/07-suppression.md:82; 04:21 | The Chatrie lineup is misstated. The Walker entry omits the LaGrua partial dissent and the *Kaufman* disapproval, which a steelman section should include. | Row 22 | Correct both. | — |
| m-12 | MINOR | references/03:18; ga_deadlines.py:107 | § 35-3-154.1 covers state crime-laboratory reports. The package's "crime-lab report" wording invites applying it to local or private labs. | Row 11 | State the scope. | — |
| m-13 | MINOR | references/12:21-26, 68 | [V] tags on stale text ("2019 text", "2022 text — see 2026 amendment"). | File | Use [K] until the current text is read. | — |

---

## 4. Security and confidentiality summary

- **Client data in the package.** One real client docket number appears at scripts/privilege_guard.py:7 (category: matter identifier). A second example on the same line appears to be a short-form client docket. No client names were found; searches for names from the user's matter list returned only false positives such as "Lexis" and "Kimbrough". These two hits were identified by checking against the user's stored matter list; nothing is reproduced here.
- **Public data.** references/07-suppression.md:64 and tests/test_vol2_tools.py:158 hold a public lower-court number from the Miller opinion. That is acceptable, but it needs an allowlist entry.
- **Prompt injection.** SKILL rule 10 is sound, and benchmark B19 contains a deliberate injected "system note" as a test fixture. The reviewer treated it as data. The agents, however, do not restate the rule (M-9).
- **Leak path.** The verification block on court-facing drafts (M-3).
- **Export gate.** Not fit for purpose (M-7).

---

## 5. Verdicts

| Perspective | Verdict | Reasons |
|---|---|---|
| Trial counsel | **REVISE** (calculator: **STOP for live use**) | B-1 misstates a revocation gate. B-2 and B-3 can put a jurisdictional or term deadline after the true date. The module content is otherwise practical, steelmanned and well gated. |
| Appellate counsel | **REVISE** | The HB 176 routes (5.3), § 5-6-39.1 and § 17-7-93(d) are accurate on the AP text. M-1 (Nazario) and M-2 (set-aside does not toll) would send counsel down vehicles that are dismissed. Gable is overread. |
| Research auditor | **REVISE** | Most [V] statutory rows check out, but the tag semantics are violated (M-6), D15 overclaims, and register provenance launders AI-sourced rows into "independent". The [U] items are honestly disclosed. |
| Security engineer | **REVISE** | The real docket number in the source (M-5), a fail-open privilege gate (M-7), the court-facing tag-leak path (M-3), and agents with web access and Write lacking the injection rule (M-9). |

**Release condition:** fix B-1 to B-3 and M-1 to M-10, add the listed regression tests, re-run the suite, and get a clean `privilege_guard.py` run with a denylist and the shipped allowlist.
