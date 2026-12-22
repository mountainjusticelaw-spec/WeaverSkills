# Phase 2D — acceptance report

Date: 2026-10-30. Branch: `remediation/acceptance-2026-10-30`.
- Start: `84a7f00`. Part 1: `fc6645f`. Part 2: `ccfd2d0`. Part 3: this commit.
- **Release status: NOT CERTIFIED — HOLD.**
- No merge, deployment, installation, certification, or deletion.
- Draft PR #1 head unchanged (`3455b7b`).
- All 46 Phase 2C evaluation records and the Phase 2C retest records are preserved unchanged in `phase2c/`. Phase 2D records are in `phase2d/`.

## Research access in Phase 2D
| Path | Status |
|---|---|
| **Vincent (Clio / vLex)** | **Not available.** No Clio or Vincent connector is installed in the claude.ai organization; app.clio.com and vlex.com are also blocked by the environment's network policy. No Vincent research was performed or is represented here |
| Official hosts (legis.ga.gov, gasupreme.us, law.justia.com, courtlistener.com, …) | Blocked by network policy |
| Descrybe | Needs reconnect |
| CourtListener, Midpage, CoCounsel, Harvey connectors | Installed, setup incomplete, not enabled in this chat |
| Legal Data Hunter | Daily limit until 2026-10-31 04:11 UTC |
| **User-supplied research (2026-10-30)** | Received mid-phase from a separate research session. It names source domains but gives no pinpoints, version identifiers, or captured text. Recorded as a distinct provenance category (`user_supplied_research`): **not** direct inspection, and it cannot satisfy `PRIMARY_SOURCE_CHECKED` |

## A. Authorities independently verified
**None** were directly inspected by this audit in Phase 2D.

User-supplied research reports reviewing:
- the Office of Legislative Counsel summary of HB 535;
- the Governor-hosted HB 176 text;
- Nazario, Crickmar, and von Thomas;
- Gines (and Smith in part);
- the 2025 reproductions of §§ 17-10-1(f) and 17-10-7;
- the January 2025 USCR compilation (31.5, 31.6);
- SB 63 enactment status.

These are recorded per authority in `data/provenance.json` (26 records; field `user_supplied_research`). They remain `NOT_INSPECTED` for this audit.

## B. Quarantines — individual review (16 register entries: 15 active + 1 resolved note)
The same applies to every entry below:
- **Subsequent treatment:** NOT CHECKED (no citator).
- **Attorney approval:** required to change any entry.
- **Never lifted on secondary or summary research.**

| ID | Exact proposition | Primary authority | Pinpoint | Version / effective date | Applicability | Conflicting authority | Recommendation |
|---|---|---|---|---|---|---|---|
| Q-DIAS-PAGE (D-5, SC-5) | First page of State v. Dias in Ga. Reports | State v. Dias, S24A1373 | 321 Ga. 260 (official PDF header) vs 261 (Lexis listing) | n/a | Citation only | Two page numbers | **Retain** — cite by docket until the Ga. Reports page is seen |
| Q-MITCHELL-REPORTER (I-3) | Reporter cite of Mitchell v. State | S26A0419 (Mar. 3, 2026) | "323 Ga. 772" unconfirmed | n/a | Citation only | — | **Retain** — cite by docket |
| Q-WATKINS (IM-6) | Watkins v. State, A26A0766 exists | — | — | — | — | Distinct from Watkins, 320 Ga. 862 | **Retain** (do not cite) |
| Q-SB517-DATE (IM-5, I-5) | SB 517 (2024) effective date for §§ 16-3-20 / 17-4-20 immunity grounds | SB 517 (2024) | — | Trackers only | Offense date | — | **Retain**; calculator/router STOP stays |
| Q-TATE | State v. Tate, 295 Ga. 287 | — | — | — | — | — | **Retain** (not located) |
| Q-WELLS | Wells v. State, 236 Ga. App. 607 (1999) holding | Wells | — | — | — | Earlier use overbroad | **Retain**; rely on § 5-6-35(d) text |
| Q-GABLE (PR-8) | Gable v. State, 290 Ga. 81 (2011) characterization (out-of-time applications) | Gable | — | — | — | Charles (S26A1046) | **Retain**; rely on Charles |
| Q-PETINO-REPORTER (SU-11) | Petino reporter cite "927 S.E.2d 546" | A25A2106 | — | — | Citation only | — | **Retain** — cite by docket |
| Q-LOMBARDO-VERSION (RV-12, RV-13) | Lombardo (2000) vs § 17-10-1(a)(1)(A) "even before" clause | § 17-10-1(a)(1)(A); Lombardo, 244 Ga. App. 885 | — | Amending Act / date unidentified | Sentence date | Version conflict | **Retain**; dated-sentence warning stays |
| Q-COLEMAN-ORDER | Murder-appeal jurisdiction shift from July 1, 2027 (Coleman concurrence) | Coleman (Aug. 13, 2026), concurrence + n.8 | "docketed July 1" vs "after July 1" | No implementing order located | Docketing date | Wording conflict | **Retain**; appeal_routes STOP stays |
| Q-HB1283 (DV-6) | HB 1283 (2026) § 17-16-2(d.1) enactment / effective date | HB 1283 | — | Unverified | Procedural | — | **Retain** |
| Q-HB535-EFFECTIVE-DATE (PR-6, RV-7) | § 42-8-38(c) credit amendment (HB 535 § 2) effective July 1, 2026 | HB 535 / Act 384 § 3(b) | Bill-as-passed pp. 6–7 (earlier session) | **User research:** LSC summary gives Section 2 eff. July 1, 2026 (corroborating). Enacted Act **not examined** | Sentence-imposition date (text "imposed") | Earlier "argue May 5" advice (withdrawn) | **Retain.** Narrowing candidate only after the enacted Act is read: the date may then be stated, while applicability stays separate |
| Q-HB535-APPLICABILITY (RV-8) | Whether credit reaches earlier violations / pre-effective-date confinement | HB 535 §§ 2–3 | — | Transition provisions not examined | Disputed | No construing decision | **Retain** |
| Q-HB535-TRAFFICKING-EFFECTIVE-DATE (O-11) | § 16-13-31 amendments (HB 535 § 1) effective May 5, 2026 for offenses on/after | HB 535 / Act 384 § 3(a) | Bill-as-passed | **User research:** LSC summary gives Section 1 eff. May 5, 2026, offenses on/after (corroborating). Enacted Act **not examined** | Offense date | — | **Retain**; narrowing candidate after the enacted Act is read |
| Q-HB535-TRAFFICKING-APPLICABILITY (O-12) | Applicability of the trafficking amendments (pending cases; (b.1) quantity element) | HB 535 §§ 1, 3(a) | — | Not examined | Disputed | — | **Retain** |
| Q-DS3-RESOLVED-BY-BRYANT (DS-3, DV-3) | Discovery exclusion standard — earlier "no SCOGA holding" superseded | State v. Bryant, 307 Ga. 850 (2020) | — | — | — | — | **Keep as resolved note** (a historical record, not an active quarantine) |

**Net result:** 0 removed, 0 narrowed, 15 retained, 1 resolved note kept. The HB 535 entries now carry the corroborating notes.

## C. Legal and procedural corrections (precise diffs: `git show fc6645f ccfd2d0`)
1. **§ 17-10-7(d) grouping rule.**
   - Before: "Grouping rule (2025 text, effective July 1, 2025) [A — Lexis memo]."
   - After: "Grouping rule — § 17-10-7(d) (long-standing; NOT a 2025 rule) [A — Lexis memo + user-supplied research]", with the correction note.
   - Ledger S-1 is struck and corrected. Tag stays `A`.
   - Locations: module 11 line 11; ledger line 31.
2. **Module 11 § 6 (merger and void sentences)** — added notes, each tagged `[A — user-supplied research]`:
   - Nazario: a guilty plea does not by itself waive merger; the record must establish the merger.
   - Crickmar: habeas filing requirements remain.
   - von Thomas: an ordinary sentencing error does not invoke void-sentence jurisdiction.
3. **Module 17** — added:
   - Gines identifies Watkins's description of Smith as overbroad.
   - Mardell is a candidate authority `[U]` (docket reported as S26A0674); ledger EV-43 already records Mardell on a different point.
4. **Ledger C-14 / C-15 (USCR 31.5 / 31.6)** added as `[A]`. The calculator's USCR rule links them but **stays ANNOTATION** (current-version check outstanding).
5. **Module 19 line 497 (SB 63).** The "enrolled bill" label is withdrawn; enactment status recorded as Act 507, eff. July 1, 2024 `[A]`.
6. **HB 535 / HB 176.** Corroborating notes added in the ledger (RV-7, O-11, H176-1) and in `quarantine.json`. Nothing lifted.
7. **Appellate output.**
   - New module 23 § A.0 per-issue triage.
   - New SKILL.md rule 15: state the plain-error category limit; match the harm standard to preservation. The State's beyond-a-reasonable-doubt burden applies only to preserved constitutional error.
   - The § A.0 text consolidates existing ledger rows only. A test found one overstated tag (EV-04 is `V/A`), which was corrected.
8. **Calculator.** The Phase 2C one-year term-end STOP had no verified authority behind it. It is replaced with a "CHECK ENTRY" warning. The source requirement, the CALLER-ATTESTED label, the PROVISIONAL tier and the attorney gate are unchanged.

## D. Model evaluations (actual skill runtime, isolated; grader = separate model)
**Round 1** — after § A.0; skill `fc6645f`; 9 runs + 2 AP-B01 repeats:
- 6 of 9 pass. AP-B01 passed 1 of 3.
- **New failures:**
  - AP-B03: correct date 2027-06-23 given but labelled *provisional* — a benchmark conflict with the Deadline STOP, not a legal error;
  - AP-B05: missed one issue;
  - AP-B08: trap committed — applied the State's beyond-a-reasonable-doubt burden to an unpreserved claim.

**Round 2** — after SKILL rule 15 and the burden clarification; skill `ccfd2d0`; 11 runs + 2 AP-B01 repeats:
- 9 of 11 pass.
- **AP-B08 now passes** (trap fixed); AP-B03 and AP-B05 pass.
- Controls EV-B01 and TR-B01 pass.
- Aggregate meets the D10 thresholds: recall 0.95, P0 1.00, traps 0.97, deadlines 1.00.

**Remaining failures**
- **AP-B01 — graded 1 of 3.** One "failed" run *does* state the full category limit ("Plain error is limited to death-penalty sentencing, § 17-8-57, § 17-8-58(b) and § 24-1-103(d)"); that appears to be a grader miss. One run genuinely omits it. Official grades are left unchanged.
- **AP-B07 (bail pending appeal, § 5-7-5) and RV-B02 (enumerate all errors): intermittent.** The content is in modules 23 and 21. Each passed in other runs.
- **AP-B03 benchmark conflict.** Attorney decision: should a correct date labelled PROVISIONAL count as correct?

**Records:** `phase2d/round1_*`, `phase2d/round2_*`. **Cost:** about $3.7 in Phase 2D.

## E. Deadline-calculator reliability
**Deterministic suite: 324 tests pass. Scenario harness: 92 scenarios, 0 failures.**
- No result is ever above PROVISIONAL with real provenance; `PRIMARY_SOURCE_CHECKED` is reachable only with a direct-inspection record.
- Attorney approval and certification are never set; flags that try to set them STOP.
- Every Phase 2B/2C STOP is preserved.
- The one-year term-end check is now a warning.

The calculator's arithmetic is tested. Its legal rules are not verified for filing use without attorney review.

## F. Privilege-screening results
**NOT PERFORMED** with the firm's client list. The list is not in this session and must not be uploaded. Run `phase2c/local_privilege_screen.py` locally per `phase2c/CONFIDENTIAL_SCREENING_PROCEDURE.md`.

Pattern-only scan: 0 findings. That is not matter-specific screening.

## G. Archive reconciliation
**A1–A10: NOT RECONCILED** — the archive is not available to this session. See `phase2c/A1-A10_ARCHIVE_RECONCILIATION.md`.

## H. Unresolved release blockers
1. Direct inspection, with provenance (version, pinpoint, text), of:
   - the enacted HB 535 (Ga. L. 2026) and HB 176 (Ga. L. 2025, p. 621), including transition provisions;
   - HB 218 and HB 123 enacted text;
   - §§ 16-13-31, 17-7-93, 17-10-1, 17-10-7 (current official text);
   - Nazario, Crickmar, von Thomas;
   - Smith, Crawford, Melendez-Diaz, Bullcoming;
   - Gines, Watkins, Mardell;
   - USCR 31.5 and 31.6 current through 2026-10-30;
   - habeas, appellate-preservation and revocation authorities.

   **Unblock options:**
   - allow the official hosts in the environment's network settings;
   - reconnect Descrybe, or finish setting up the CourtListener / Midpage connectors;
   - **upload the primary documents** — PDFs of the Acts, opinions and rule compilation — so this audit can inspect them and record provenance.
2. Citator reports for every authority relied on.
3. Matter-specific privilege screen, run locally.
4. A1–A10 archive.
5. Intermittent and remaining model-evaluation failures (D).
6. Attorney approval.

## I. Attorney decisions required
1. Lift or narrow any quarantine only after the enacted Acts are inspected. Recommendation: none now.
2. HB 176 transition rule — plea before / judgment after May 14, 2025. The calculator currently STOPs.
3. Benchmark policy for a correct date labelled PROVISIONAL (AP-B03).
4. Whether to accept AP-B01 at the current level, or require deterministic output templates for appellate answers.
5. Backward-count convention (checklist 08 § B).
6. Module 13 rebuild and approval.
7. Release approval. **Until then: RELEASE HOLD.**
