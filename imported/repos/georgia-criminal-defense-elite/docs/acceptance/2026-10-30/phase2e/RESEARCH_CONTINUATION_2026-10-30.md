# Phase 2E Research Continuation (2026-10-30, after library ingestion)

**RELEASE HOLD.** Nothing in this record:

- lifts a quarantine or changes a skill file;
- certifies anything or claims citator clearance;
- substitutes bill-as-passed text for enacted law.

This record lists evidence and recommends what the attorney should check next.

**Scope.** Work continued in the order the attorney set:

1. final enacted Acts;
2. Shepard's verification;
3. appellate standards;
4. current local standing orders for the firm's circuits.

## 0. Tools and limits during this session

| Tool | Status | Effect |
|---|---|---|
| Firecrawl government search (`firecrawl_gov_search`) | Working, free | The **only** live research source this session. It returns verbatim **excerpts** from indexed pages. It does not open whole documents. |
| Firecrawl scrape / web search | Credits exhausted | Whole official documents could not be opened |
| Direct fetch of legis.ga.gov and other official hosts | Blocked by the container's network policy (DNS refused) | Not bypassed |
| Legal Data Hunter | Daily limit reached; resets 2026-10-31 04:11 UTC | Not used |
| Descrybe | Needs re-authorization | Not used |
| Lexis / Shepard's / KeyCite | No access | **No authority below was Shepardized or KeyCited** |

### Evidence classes used below

| Class | Meaning |
|---|---|
| **OFFICIAL-EXCERPT** | Verbatim excerpt from an official government host (legis.ga.gov, gov.georgia.gov, gasupreme.us, efast.gaappeals.gov, georgiacourts.gov), seen through the search index. The full document was not opened. |
| **SECONDARY-HISTORY** | The history line of the Official Code of Georgia Annotated as reproduced on Justia. Useful for finding the Georgia Laws page, but not the official publication. |
| **EXTRACT** | A case passage seen in a later opinion or in an index excerpt. The holding has not been read in full. |

In the status flags below, NO and NOT INSPECTED mean "not done" or "not confirmed". They do not mean the proposition is false.

---

## 1. Final enacted Acts

### 1.1 HB 535 (2026): trafficking amendments; § 42-8-38(c) revocation credit

Quarantines affected: Q-HB535-EFFECTIVE-DATE, Q-HB535-APPLICABILITY, Q-HB535-TRAFFICKING-EFFECTIVE-DATE, Q-HB535-TRAFFICKING-APPLICABILITY.

| Evidence | Class | What it shows |
|---|---|---|
| legis.ga.gov status page (legislation/70518) | OFFICIAL-EXCERPT | "Act 384"; "House Date Signed by Governor 05/05/2026"; "Effective Date 05/05/2026". The status page shows a single effective date, so it does not reflect the § 3(b) split. |
| LSC *Summary of General Statutes 2026* (sumdoc2026) | OFFICIAL-EXCERPT | "Act 384; HB 535 … Effective May 5, 2026, except that Section 2 of the Act is effective July 1, 2026. Section 1 of the Act is applicable to offenses committed on or after such date." |
| Governor's "2026 Signed Legislation" posting of HB 535 (gov.georgia.gov/document/2026-signed-legislation/hb-535) | OFFICIAL-EXCERPT | The Governor's office posts the **HB 535/AP** document as the signed legislation. Its § 3 reads: "(a) Except as provided in subsection (b) … this Act shall become effective upon its approval by the Governor … and shall apply to offenses committed on or after such date. (b) Section 2 of this Act shall become effective on July 1, 2026." The § 2 text of § 42-8-38(c) reads: "full credit for time served for each day served in confinement since the date of the commission of the violation in accordance with Code Section 17-10-11, excluding any time tolled in accordance with Code Section 42-8-36." |
| Justia, § 16-13-31 history | SECONDARY-HISTORY | "Ga. L. 2026, p. 31, § 1/HB 535, effective May 5, 2026." |
| Justia, § 42-8-38 heading | SECONDARY-HISTORY | "[Effective July 1, 2026]". The history line was not captured. |

**Assessment.** Four independent sources now agree:

- signed May 5, 2026 (Act 384);
- § 1 (trafficking) effective May 5, 2026, for offenses committed on or after that date;
- § 2 (§ 42-8-38(c)) effective July 1, 2026.

The Governor's posting is good evidence that the as-passed text is the text that was signed.

**Still not inspected:**

- the official session-law text, Ga. L. 2026, p. 31;
- any decision construing § 3. For § 2, the transition question remains open: revocation sentences imposed on or after July 1, 2026 for violations, or offenses, that occurred earlier.

**Status flags**

| Proposition | PRIMARY_TEXT_INSPECTED | VERSION_CONFIRMED | APPLICABILITY_REVIEWED | CITATOR_CHECKED | ATTORNEY_APPROVED |
|---|---|---|---|---|---|
| Effective dates | YES for the bill as passed (Dropbox library copy, read earlier); NO for Ga. L. | **NO** | PARTIAL | NO | NO |

**Quarantines: all four RETAINED.**

**Lift criteria proposed for the attorney:**

- *Effective-date quarantines:* inspect Ga. L. 2026, p. 31 (or the official Act 384 printing), and confirm § 3 matches the as-passed text quoted above.
- *Applicability quarantines:* additionally require a construing decision, or an attorney ruling on the § 2 transition question.

### 1.2 HB 1283 (2026): Family Justice Centers; § 17-16-2 and § 17-16-20 discovery

Quarantine affected: Q-HB1283.

| Evidence | Class | What it shows |
|---|---|---|
| legis.ga.gov status page (legislation/73132) | OFFICIAL-EXCERPT | "Act 719"; "House Date Signed by Governor 05/12/2026"; "Effective Date 07/01/2026" |
| LSC 2026 summary | OFFICIAL-EXCERPT | "Act 719; HB 1283 … amends O.C.G.A. Sections 17-5-71, 17-16-2, and 17-16-20 and enacts Article 5 of Chapter 19-13. Effective July 1, 2026." |
| HB 1283/AP § 4 (legis.ga.gov doc 249048) | OFFICIAL-EXCERPT | New § 17-16-20(b): Family Justice Center partner materials "shall not be deemed to be in the possession, custody, or control of the state or prosecution or any law enforcement agency … **based only on the co-location** of such partner or participating agency in a facility with a prosecuting attorney or law enforcement agency." |
| Earlier version, LC 39 4923 (doc 242381) | OFFICIAL-EXCERPT | A **broader** (d.1). It deemed such materials outside the State's control "unless such materials have been obtained, copied, or otherwise come into the actual possession of the prosecuting attorney," and included three savings clauses. |
| Justia, §§ 19-13-70, -76, -78 | SECONDARY | Headed "[Effective July 1, 2026]" |

**Finding: version drift, so check before quoting.**

- The bill changed between LC 39 4923 and the version as passed.
- The as-passed rule is a narrow **co-location** rule. It is not an "actual possession" rule.
- The skill's module 06 already describes the co-location rule, which is consistent with the as-passed text. No skill error was found.
- Any brief or summary quoting the LC 39 4923 "actual possession" language would **misstate** the enacted rule.
- The as-passed § 3 text of § 17-16-2(d.1) itself did not appear in an excerpt this session. Only the § 4 text of § 17-16-20(b) did.
- HB 1283 has no effective-date section. July 1, 2026 is consistent with the default rule that Acts take effect the next July 1 (legis.ga.gov "About Legislation"; O.C.G.A. § 1-3-4).

**Quarantine Q-HB1283: RETAINED.**

**Lift criteria:**

- inspect the enacted Act 719 text of § 17-16-2(d.1) (Ga. L. 2026 page not yet identified);
- confirm the July 1, 2026 effective date;
- decide how it applies to cases pending on that date.

### 1.3 HB 176 (2025): appeals; § 17-7-93 plea withdrawal

| Evidence | Class | What it shows |
|---|---|---|
| LSC 2025 summary | OFFICIAL-EXCERPT | "Act 252; HB 176 … Effective May 14, 2025." Amends §§ 5-5-40, 5-6-34, 5-6-35, 17-7-93; enacts § 5-6-39.1. |
| Justia, §§ 5-6-34 and 5-6-35 history | SECONDARY-HISTORY | "Ga. L. 2025, p. 621, § 1-1 [§ 5-6-34] / § 1-2 [§ 5-6-35]/HB 176, effective May 14, 2025" |

This matches the skill (Clark n.1: Ga. L. 2025, pp. 621, 623). Nothing new. The transition question for a plea entered before May 14, 2025 with judgment after that date remains open (memo, subject 3).

### 1.4 SB 517 (2024): § 16-3-24.2 immunity list

Quarantine affected: Q-SB517-DATE.

| Evidence | Class | What it shows |
|---|---|---|
| LSC 2024 summary | OFFICIAL-EXCERPT | "Act 545; SB 517 … includes Code Section 16-3-20 … and Code Section 17-4-20 … on list of actions immune from prosecution under Code Section 16-3-24.2 … Effective May 2, 2024, and shall apply to all offenses committed and causes of action accruing **after** such date." |
| AOC *Summary of Enacted Legislation* 2024 (georgiacourts.gov) | OFFICIAL-EXCERPT | "SB 517 … Date the Governor Signed: May 2, 2024; Effective Date: May 2, 2024" |

**Assessment.** The "May 2, 2024?" date the skill flagged is corroborated by two official summaries.

Note the LSC wording: "**after** such date". The skill's ledger row IM-5 says "prospective (offense-date)". Whether an offense **on** May 2, 2024 is covered depends on the Act's own words, which have not been read.

**Quarantine Q-SB517-DATE: RETAINED.** The Act and the Ga. L. 2024 page are not inspected.

**Lift criterion:** read Act 545's applicability section, especially the "on or after" versus "after" wording.

### 1.5 SB 63 (2024): bail-restricted offenses

| Evidence | Class | What it shows |
|---|---|---|
| Justia, § 17-6-1 history | SECONDARY-HISTORY | "Ga. L. 2024, p. 505, § 1/SB 63, effective July 1, 2024" |
| Justia, § 17-6-12 history | SECONDARY-HISTORY | "Ga. L. 2024, p. 505, § 3/SB 63, effective July 1, 2024" |

Module 19 marks the July 1, 2024 default date "KNOWN-NOT-REVERIFIED (Justia history note not retrieved)". The history note has now been retrieved. Proposed annotation (**not made**; skill files are held): "Justia history: Ga. L. 2024, p. 505, §§ 1, 3, eff. July 1, 2024 (secondary)."

### 1.6 Out of scope, recorded so it is not missed

**HB 1267 (2024), Georgia Tax Court Act.**

- It amends § 5-6-34 effective July 1, 2026, conditioned on the November 2024 constitutional amendment, which was ratified (Justia § 5-6-34 note; LSC 2024 summary).
- It concerns Tax Court appeals and has no criminal-appeal effect.
- No skill change is needed. It is listed because § 5-6-34 is a criminal-appeal statute the skill relies on.

**HB 218 (§ 24-8-827) and HB 123 (§ 17-7-131).** Code-history searches returned nothing. The status from Phase 2B (LSC summary only) is unchanged.

---

## 2. Shepard's verification

**Not performed. Not possible in this environment:** there is no Lexis, Shepard's, or KeyCite access. No authority in this record, the skill, or the three library files has been citator-checked. Any subsequent treatment reported (for example, Gines overruling Watkins in part) was found by reading the later opinion, not by a citator.

**Request to the attorney:** run Shepard's on the high-priority list:

1. Gines v. State, 324 Ga. 46 (2026)
2. Watkins v. State, 320 Ga. 862 (2025)
3. Mardell v. State, S26A0674 (Oct. 27, 2026)
4. Nazario v. State, 293 Ga. 480
5. Jackson v. Crickmar, 311 Ga. 870
6. Thurmond v. State, 353 Ga. App. 506 (2020)
7. Grimes v. State, 364 Ga. App. 518 (2022)
8. Sinkfield v. State, 311 Ga. ___ (first page not captured; cited at 527–29)
9. Moody v. State, 316 Ga. ___ (first page not captured; cited at 513–14)

Return the reports to `10_RESEARCH_LEDGER_AND_HISTORY` as new files. Upload them yourself, or authorize Claude to upload them as new files; this session has no authority to write them.

---

## 3. Appellate standards

### 3.1 Probation revocation: review standard and route (module 21 already covers it)

| Authority | Class | Point |
|---|---|---|
| **Thurmond v. State, 353 Ga. App. 506 (838 SE2d 592) (2020)**, n.2 | EXTRACT (efast excerpt; citation confirmed through Moreland, a later Court of Appeals opinion) | The burden is **preponderance** under § 42-8-34.1(b), effective Apr. 14, 1988. The pre-1988 "slight evidence" standard is gone. "To the extent that Glenn v. State, 350 Ga. App. 12, 14 (2019) (physical precedent only) and Veats v. State, 300 Ga. App. 600, 602 (1) (2009), hold otherwise, they are hereby disapproved." Review is for manifest abuse of discretion; questions of law are reviewed de novo (Ponder, 341 Ga. App. 276, 277). Thurmond also holds that **actual**, not constructive, force is required for aggravated sodomy when the victim is above the age of consent but incapacitated. |
| Nolden v. State, A25A2176 (Ga. Ct. App. Jan. 29, 2026) | OFFICIAL-EXCERPT | Preponderance; trial-court discretion; order vacated and remanded. Already in module 21. |
| Brock v. State, A26A0234 (Ga. Ct. App. 2026) | OFFICIAL-EXCERPT | Due-process **fatal variance**: the petition alleged possession of a firearm by a convicted felon, but no evidence showed he was a convicted felon. The State conceded. Reversed. |
| Dismissal orders: Lind, A26A1025 (Jan. 7, 2026); Mullavey, A26A2087 (June 3, 2026); Fink, A27D0095 (Sept. 14, 2026); Acree, A27D0174 (Oct. 6, 2026) | OFFICIAL-EXCERPT | A revocation appeal requires a **discretionary application** (§ 5-6-35(a)(5)). A direct appeal is dismissed. An application filed in the trial court does not count. The 30-day limit of § 5-6-35(d) is jurisdictional: Fink filed on day 33 and was dismissed. |

**Proposed skill additions (not made; held):**

- add Thurmond n.2 to module 21 as the answer to any "slight evidence" argument;
- add Brock as a fatal-variance reversal example.

Both are EXTRACT-level until the opinions are read in full.

### 3.2 Structural error (gap G-6 in module 23)

| Authority | Class | Point |
|---|---|---|
| Sinkfield v. State, 311 Ga. ___, 527–29 (1) (year inferred from volume: 2021), quoted in Tritt v. State, A25A1852 (Ga. Ct. App. 2026) | EXTRACT | Structural error is a "structural defect affecting the framework within which the trial proceeds, rather than simply an error in the trial process itself." Automatic reversal can also follow violation of an "essential and substantial" provision of a jury-selection statute. A violation of the Jury Composition Rule alone is not structural. |
| Moody v. State, 316 Ga. ___, 513–14 (5)(b) (year inferred from volume: 2023), quoted in Tritt | EXTRACT | No clear test for "essential and substantial". The primary but nonexclusive question is whether the violation led to "the selection of a juror who likely would not otherwise have been chosen for the array." |
| Supreme Court of Georgia, S25A0566 (Sept. 2025) (caption not captured) | OFFICIAL-EXCERPT | **Griffin**'s actual-prejudice requirement for structural-error claims raised through ineffective assistance (for example, failing to raise structural error on direct appeal) "remains binding in Georgia courts until and unless we overrule it." The Court noted the Eleventh Circuit's contrary view in Hall v. Warden, 686 F. App'x 671 (2017), and declined to reconsider Griffin on its own motion. |
| McCoy v. Louisiana, 138 S. Ct. 1500, 1511 (2018), as quoted by the Ga. Ct. App. | EXTRACT | Three federal rationales for structural error: the right protects an interest other than accurate conviction; the effects are too hard to measure; or the error signals fundamental unfairness. |

**Practice point (EXTRACT level):** when structural error reaches the court through an ineffective-assistance claim (or through habeas), Georgia still requires **actual prejudice** under Griffin. Automatic reversal applies only to structural error that was preserved and raised directly.

**Proposed for module 23 gap G-6** (not made): Sinkfield, Moody, the S25A0566 Griffin passage, and the full Griffin citation. Needed before use: Griffin's full citation, the S25A0566 caption, and the Sinkfield and Moody first pages.

---

## 4. Local standing orders: circuits where the firm practices

| Circuit (counties) | Result this session | Library folder |
|---|---|---|
| **Appalachian** (Fannin, Gilmer, Pickens) | No new 2026 order found in the government index. The 23 Appalachian library documents inventoried earlier this phase remain the record (see the register, L-rows and Appendix). | Populated |
| **Blue Ridge** (Cherokee) | No standing order indexed. Only Cherokee County pages and DA press releases came up. | Empty |
| **Enotah** (Lumpkin, Towns, Union, White) | No standing order indexed. Only Union County's FY2027 indigent-defense agreement (effective July 1, 2026) came up. It is not a court order. | Empty |
| **Bell-Forsyth** (Forsyth) | No results on forsythco.com. A general search found only accountability-court contacts. | Empty |
| **Northeastern** (Hall, Dawson) | No criminal standing order indexed. Found: a Hall County **Domestic Relations** Standing Order (civil, not criminal), and the nejcga.gov live-stream page, which recites the USCR 22 ban on recording. | Empty |

**Conclusion.** The free government index does not hold the circuits' criminal standing orders. The official circuit and clerk sites cannot be opened from this container. **No standing order for Blue Ridge, Enotah, Bell-Forsyth, or Northeastern has been verified.**

Per the attorney's caution, a circuit order (once found) must still be checked for:

- the judge, county, and case type it covers;
- whether it reaches pending matters.

**Recommended:**

- obtain current criminal standing orders from each circuit's court administrator or clerk;
- file them in the library under `00_WeaverLawOS/02_Standing_Orders_Forms/<Circuit>/`, which already holds the Appalachian set;
- then authorize a register update (a new `_v02` file; v01 is not overwritten).

---

## 5. Quarantine status after this session

All **16** quarantines are **retained**. No skill file was changed. Evidence gained this session:

| Quarantine | New evidence | Still missing to lift |
|---|---|---|
| Q-HB535-EFFECTIVE-DATE, Q-HB535-TRAFFICKING-EFFECTIVE-DATE | Status page, LSC 2026, Governor's signed copy, Justia "Ga. L. 2026, p. 31" | Ga. L. 2026, p. 31 inspected |
| Q-HB535-APPLICABILITY, Q-HB535-TRAFFICKING-APPLICABILITY | § 3 text in the Governor's signed copy | A construing decision or attorney ruling; Ga. L. text |
| Q-HB1283 | Status page (Act 719, signed 5/12/2026, effective 7/1/2026); LSC; AP § 4 text | Enacted § 17-16-2(d.1) text; Ga. L. page |
| Q-SB517-DATE | LSC 2024 (Act 545, effective May 2, 2024, "after such date"); AOC summary | Act 545 text, especially the "after" versus "on or after" wording |
| All others | None this session | Unchanged |

## 6. Next steps (in priority order)

1. **Attorney to inspect the Georgia Laws volumes** (Ga. L. 2026, p. 31 for HB 535; the Act 719 page for HB 1283; Ga. L. 2024 for Act 545). These are the last items blocking four quarantines.
2. **Attorney to run Shepard's** on the § 2 list.
3. **Collect the four circuits' criminal standing orders** into the library.
4. **When Legal Data Hunter resets** (2026-10-31 04:11 UTC) or Firecrawl credits refresh, open in full:
   - Thurmond;
   - Brock;
   - Sinkfield;
   - Moody;
   - S25A0566;
   - the Griffin case;
   - the HB 1283/AP § 3 text.
5. **Subjects 5–7 of the research brief** are partly addressed here (enacted legislation and court rules). A full write-up remains outstanding.
