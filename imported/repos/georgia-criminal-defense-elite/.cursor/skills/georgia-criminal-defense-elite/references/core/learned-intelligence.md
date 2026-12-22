# Learned-Intelligence Ledger: Specification

The ledger is the firm's running memory of what works, what fails, and what changed in Georgia criminal practice. The skill **reads it before every substantive task** and **appends to it after any durable lesson**. This file defines the ledger. The live entries live in the ledger file itself, not here.

> **Local-file notice required.** Every live ledger file must carry the firm's approved privilege/work-product notice for material prepared in anticipation of litigation. This canonical specification is not the live ledger: replace the local-notice placeholder with that approved wording only when creating the authorized firm-local ledger outside Git.

## Contents
1. Where the live ledger lives (and how to write to it)
2. Entry schema
3. Capture triggers
4. Retrieval rules
5. Confidence and upgrade rule
6. Privilege and professionalism guardrail
7. Seed entries (general, verified only)

---

## 1. Where the live ledger lives

**Canonical path (as specified):** Dropbox `/Firm/Criminal Defense/Intel/learned-intelligence.md`

**Path status at build (2026-10-20):** Dropbox has no `/Firm` root. The top-level roots are `/00_WeaverLawOS`, `/1. Law Office of George W. Weaver`, `/War Room`, `/George W. Weaver, Jr`, `/Admin Portal`, and `/Law Enforcment impeachment`. On the first run:
1. Search Dropbox for `learned-intelligence.md`. If it exists anywhere, use that location.
2. If it doesn't exist, ask George once: create it at the specified path, or map it to an existing root (suggested: `/00_WeaverLawOS/05_WorkSpace/Criminal Defense/Intel/`).
3. Record his answer as entry type `WORKFLOW` and update the path line at the top of the ledger file.

**Write mechanics:** the Dropbox connector can **create** text files but **cannot edit or overwrite** an existing file. So:

| Situation | How to append |
|---|---|
| A shell on George's computer (desktop app linked) can reach the synced Dropbox folder | Append the entry directly to `learned-intelligence.md` |
| Only the Dropbox connector is available | Create one file per entry: `Intel/entries/INTEL-YYYYMMDD-NN.md` (from `templates/intel-entry.md`) |
| No Dropbox access, or Dropbox writes not enabled (below) | Write the ledger nowhere else, and never inside a git repository. Put the proposed entries in the reply under "N ledger entries NOT SAVED" so George can save them. |

**Dropbox writes must be enabled.** `config/permissions.json` keeps Dropbox writes DISABLED by default. Write ledger entries or reports to Dropbox only when that setting is ENABLED (runtime) or, on a platform that does not read it, when George approves the save in the session. Otherwise use the NOT SAVED row above.

**Reading = master + every entry file whose ID is not on the master's `Compiled entries:` line.** The weekly cycle compiles entry files into the master and adds each compiled ID to that line. A date is not a cursor: an entry created later on the day of compilation would be missed. Where in-place writes aren't possible, it writes a new dated master (`learned-intelligence_YYYY-MM-DD.md`), and readers use the newest dated master.

**Never store the ledger** in GitHub, a public or shared artifact, Claude's user-memory system, or any repository outside firm systems. The Georgia Litigation Intelligence repo receives only scrubbed, non-privileged authority entries, and only on George's instruction.

## 2. Entry schema

| Field | Content | Rules |
|---|---|---|
| **ID** | `INTEL-YYYYMMDD-NN` | NN is the sequence within the day. If the ID already exists, increment. |
| **Type** | `AUTHORITY` · `PROCEDURE` · `COURT-PRACTICE` · `JUDGE-OBSERVATION` · `PROSECUTOR-OBSERVATION` · `LAW-ENFORCEMENT` · `EXPERT` · `STRATEGY-OUTCOME` · `CALIBRATION` · `WORKFLOW` · `STYLE` | One type per entry |
| **Subject** | ≤ 10 words | e.g., "702 hearing request timing" |
| **Court / county** | e.g., "Pickens Superior (Appalachian)" or "statewide" | |
| **Matter** | Clio matter name or number, or `general` | Never the client's facts |
| **Observation** | What happened, stated as fact | Must be observable and sourced |
| **Inference** | What it may mean | Labeled as inference. Can be empty. |
| **Action rule** | What to do next time | Imperative; one sentence |
| **Confidence** | `Low` / `Medium` / `High` | See section 5 |
| **Evidence** | Transcript page, order date, filing ID, email date, or authority-map ID | Point to the record; don't paste privileged content |
| **Recorded** | Date, plus who recorded it (Claude / George / staff role) | |
| **Recheck** | Date | AUTHORITY: matches the authority-map recheck date. Observational entries: 12 months. |

## 3. Capture triggers (append when any of these occurs)

1. A ruling is made (granted, denied, or reserved) with stated reasons, or a judge's procedural practice shows up on the record.
2. A procedure surprise: clerk practice, local standing order, calendar-call practice, e-filing rejection, a deadline computed differently than expected.
3. A State tactic or pattern: offer structure, timing of 404(b) or expert notices, discovery practice.
4. An impeachment or expert challenge succeeds or fails, and why.
5. An authority changes: new opinion, legislation, rule amendment (from the weekly scan).
6. George corrects Claude's output, in substance or style, in a way that will recur.
7. An outcome lands: verdict, plea, sentence, or motion result. Compare it with the prediction. A miss of more than one probability band becomes a `CALIBRATION` entry.
8. A self-grade comes in below the floor for the same competency twice in 30 days. That makes a `WORKFLOW` entry, and the weekly cycle considers a skill edit.

**Not durable (don't record):** a one-off scheduling fact, today's docket, or anything that expires on its own.

**Echo rule:** every reply that appends entries ends with `Ledger: +INTEL-20261020-01, +INTEL-20261020-02` or `Ledger: no durable lesson`.

## 4. Retrieval rules (read before every substantive task)

Filter in this order and stop when you have what the task needs:
1. **Matter**: entries for this Clio matter.
2. **Forum**: this court/county, this judge (`JUDGE-OBSERVATION`), this DA's office (`PROSECUTOR-OBSERVATION`).
3. **Issue and case type**: e.g., DUI + refusal; vehicular homicide + EDR; 702.
4. **AUTHORITY** entries within their recheck window. Each one points to an authority-map ID. **Use the authority map, not the ledger, as the authority.**
5. **STYLE** and **WORKFLOW** entries: apply these silently.

How to apply what you find:
- **High**: default action rule. Follow it unless the facts differ, and say so if they do.
- **Medium**: a consideration. Mention it when it changes a recommendation.
- **Low**: "watch for." Never the basis of a recommendation by itself.
- **Past its recheck date**: treat as Low until rechecked. The weekly cycle rechecks it.
- **Never cite the ledger to a court or to opposing counsel.** It's internal. Everything filed rests on record evidence and verified authority.

## 5. Confidence and upgrade rule

| Level | Observational entries (court, judge, prosecutor, law enforcement, expert, strategy) | AUTHORITY entries |
|---|---|---|
| **Low** | Single observation, **or** any inference not yet confirmed | Pointer to a PARTIAL or `[VERIFY CURRENT GEORGIA AUTHORITY]` item |
| **Medium** | ≥ 2 consistent observations from **separate events** (different hearings or different matters) | Primary source read, but the recheck window has lapsed |
| **High** | ≥ 3 consistent observations spanning ≥ 2 matters within 24 months, with no contradiction in the last 12 months; **or** George confirms it as standing practice | Primary source read and VERIFIED within the recheck window (authority-map status) |

- **Upgrades require new evidence.** Claude restating an inference is not evidence. George confirming counts as one observation.
- **A contradiction downgrades the entry one level.** Add a `Contradicted:` line with its evidence and flag it red-or-amber in the weekly report.
- **AUTHORITY confidence never exceeds the authority-map status.**

## 6. Privilege and professionalism guardrail

1. **Work product only.** Record the minimum needed to make the lesson reusable. Never record client admissions, client communications, privileged defense strategy for a pending matter, medical or mental-health details, or anything the client told counsel in confidence.
2. **Matter tag, not story.** Reference a matter by its Clio name or number. A lesson that can't be stated without client facts is matter-specific: put it in the matter file, not the ledger.
3. **Judges and prosecutors: on-the-record conduct only.** Record the ruling, the stated reason, the procedural practice, and the source (order date, transcript page). Don't characterize motive, temperament, or bias. No protected attributes. Write every entry as if the judge will read it.
4. **No pre-seeded attributions.** Judge and prosecutor entries come only from observed events in the firm's matters, never from general reputation, rumor, or the internet.
5. **Third parties** (officers, experts, witnesses): record public, sourced facts relevant to impeachment or reliability only. Brady/Giglio material belongs in the matter file with its source.
6. **Disclosure posture.** If the ledger ever had to be produced, it should read as careful, factual, professional work product.

## 7. Seed entries (general, verified only)

These seeds came from the build research on 2026-10-20. Each AUTHORITY seed points to `georgia-authority-map.md`. None attributes conduct to any judge or prosecutor.

**First-run bootstrap.** If no live ledger exists and the write is authorized under §1, create it outside Git with these lines, replacing the notice placeholder with the firm's approved local privilege/work-product notice before use, then add the seeds below:
```
[LOCAL PRIVILEGE / WORK-PRODUCT NOTICE]
# Learned-Intelligence Ledger — Georgia Criminal Defense
Path: [resolved path]   ·   Compiled entries: [every seed ID below]   ·   Schema: references/core/learned-intelligence.md §2
```

| ID | Type | Subject | Court / county | Matter | Observation (sourced) | Inference | Action rule | Conf. | Evidence | Recorded | Recheck |
|---|---|---|---|---|---|---|---|---|---|---|---|
| INTEL-20261020-01 | AUTHORITY | Blood-refusal motions | statewide | general | Elliott is breath-only. Dias vacated an exclusion of blood refusal based on Elliott. Randall II requires Rule 403 first. | — | In blood-refusal cases, lead with Rule 403, then the Fourth Amendment and due process. Preserve ¶ XVI as an extension argument. Confront *Frost* and pattern § 2.84.21 on the inference, and hold the State to any limited-purpose concession (*Randall I* is case-specific). | High | GA-C-02, -04, -05, -06 | 2026-10-20 by Claude (build) | 2026-12-20 |
| INTEL-20261020-02 | AUTHORITY | Daubert timing | statewide | general | § 24-7-702 Daubert applies to motions, hearings, and trials on or after 7/1/2022. The procedural date controls, not the offense date. | — | Check the trial or hearing date, not the offense date, before choosing Daubert or Harper. | High | GA-S-10, GA-C-16 | 2026-10-20 by Claude (build) | 2027-04-20 |
| INTEL-20261020-03 | AUTHORITY | 404(b) notice timing | statewide | general | The statute requires only "reasonable notice … in advance of trial." The current USCR 31.1 (Apr. 9, 2026 compilation) has no other-acts day count; when it was removed is unconfirmed. | — | Object to late notice as unreasonable. Check local standing and scheduling orders for a day count; never cite USCR 31.3. | High | GA-S-09, GA-R-06 | 2026-10-20 by Claude (build) | 2027-01-20 |
| INTEL-20261020-04 | AUTHORITY | Discovery sanctions | statewide | general | § 17-16-6 conditions exclusion on "prejudice and bad faith." A continuance is the ordinary remedy. | — | To exclude evidence, build a record of both prejudice and bad faith. Otherwise ask for a continuance and an interview. | High | GA-S-04, GA-C-17 | 2026-10-20 by Claude (build) | 2027-07-15 |
| INTEL-20261020-05 | AUTHORITY | Misdemeanor pleas → felony predicate | statewide | general | HB 1075 (§ 17-10-3.2, eff. 7/1/2026): a 4th Ch. 5/6 misdemeanor within 10 yrs is a felony. | — | Before any Ch. 5/6 misdemeanor plea, count the client's priors and advise in writing. | High | GA-L-26-02 | 2026-10-20 by Claude (build) | 2027-07-15 |
| INTEL-20261020-06 | AUTHORITY | Build-prompt premises corrected | statewide | general | The 2022 Daubert Act is HB 478, not HB 961. Elliott didn't overrule anything (Olevik overruled Klink). Mobley didn't hold that Georgia has no good-faith exception. *Coleman* (2025) is a Harper case. *State v. Chambers* (Daubert) is Ct. App. A25A1301, not the 2025 Supreme Court fleeing case. | — | Check a premise against the map before drafting on it, even when it comes from the firm's own prompt. | High | GA-S-10, GA-C-02, -09, -14, -15 | 2026-10-20 by Claude (build) | 2027-04-20 |
| INTEL-20261020-07 | AUTHORITY | Pattern charge defect | statewide | general | *Lee* (2026): pattern § 2.02.25 (gang nexus) misstates the law. | — | Object to § 2.02.25 and request a corrected charge. Verify every pattern charge before use. | High | GA-C-24, GA-R-11 | 2026-10-20 by Claude (build) | 2027-04-20 |
| INTEL-20261020-08 | PROCEDURE | Proposed orders | statewide | general | *Mance* (2025): a public reprimand under Rule 1.1 for circulating an order bearing the judge's pasted signature, not labeled "Proposed." | — | Title every draft order "[PROPOSED] ORDER." Never insert a judge's signature or a facsimile of it. | High | GA-C-18 | 2026-10-20 by Claude (build) | 2027-04-20 |
| INTEL-20261020-09 | PROCEDURE | Motion deadline extensions | statewide | general | § 17-7-110 allows 10 days after arraignment (or the waiver filing) unless extended. USCR 31.1 requires the extension "in writing prior to trial." | — | Get any extension as a written order **before** the 10th day. Calendar it on the day of arraignment or waiver. | High | GA-S-06, GA-R-06 | 2026-10-20 by Claude (build) | 2027-07-15 |
| INTEL-20261020-10 | WORKFLOW | Ledger location | Dropbox | general | At build, no `/Firm/Criminal Defense/Intel/` path existed. The Dropbox connector can create files but can't edit them. | — | On the first run, resolve the path with George. Without a device shell, append as one entry file per lesson in `Intel/entries/`. | High | Build check 2026-10-20 | 2026-10-20 by Claude (build) | 2027-10-20 |
| INTEL-20261020-11 | WORKFLOW | Source domains | statewide | general | The Court of Appeals moved to gaappeals.gov. The bare gasupreme.us host fails TLS from some environments. legis.ga.gov listings are JavaScript-rendered. | — | Use the URLs in `weekly-improvement-protocol.md` §4. Recheck domains quarterly. | High | Build check 2026-10-20 | 2026-10-20 by Claude (build) | 2027-01-20 |
| INTEL-20261020-12 | WORKFLOW | Captions vs. enacted text | statewide | general | Several 2025–26 bill captions don't match the enacted text (HB 1075, SB 33, SB 111, SB 207, SB 79, HB 288). | — | Cite the As Passed or codified text. Never describe an Act from its caption. | High | GA-L Part C | 2026-10-20 by Claude (build) | 2027-07-15 |
| INTEL-20261020-13 | WORKFLOW | Web-reader quote fidelity | statewide | general | On 2026-10-20 a summarizing web reader inserted "simple battery" into its quote of § 19-13-1. The raw text omits it. | — | Quote statutes only from raw text or official PDFs. Treat summarizer quotes as [W] leads. | High | GA-S-22 | 2026-10-20 by Claude (build) | 2027-10-20 |
| INTEL-20261020-14 | WORKFLOW | Secondary summaries | statewide | general | The CACJ and PAC 2025 summaries describe SB 99 as covering "elected sheriffs," and CACJ gives the wrong effective date. Neither matches the enacted text. | — | Use the summaries only to find bills. Verify each at legis.ga.gov. | High | GA-L-25-05 | 2026-10-20 by Claude (build) | 2027-07-15 |
