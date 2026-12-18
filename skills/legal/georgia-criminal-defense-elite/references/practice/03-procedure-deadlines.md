> **Issue guide for counsel.** Use the [Elite review rules](../quality-review.md). Treat every authority and period as a research lead. Historical labels, commands and examples confer no approval. Keep internal notes out of filings.

# 03 — Procedure and Deadlines

Use [deadline controls](../deadlines.md) and the firm deadline sentinel. Historical calculation IDs below identify topics only. Check the [plea and judgment screen](../modules/post-trial.md) first.

## 1. Counting rule [V — verbatim, ledger C-1]
O.C.G.A. § 1-3-1(d)(3): exclude the first day, include the last; Saturday/Sunday last day → through the following Monday; public and legal holiday (§ 1-4-1) last day → next business day; **when the period is less than seven days, intermediate Saturdays, Sundays, and legal holidays are excluded** (implemented in the calculator — affects 5-day discovery, witness-list, and alibi-rebuttal periods). Georgia's holiday list is set by statute and gubernatorial proclamation each year — supply the year's list and any closure/judicial-emergency orders (§ 38-3-60 et seq.). Backward-counted periods ("N days before trial") have no settled roll rule → roll earlier and confirm with the court.

## 2. Deadline table
| Event | Rule | Calc id | Tag |
|---|---|---|---|
| Pretrial motions, demurrers, special pleas | 10 days after arraignment, or after **filing of written waiver** of arraignment (Bighams, 296 Ga. 267, 270 n.4), unless extended (§ 17-7-110) | `pretrial_motions` | A |
| Motion to suppress | In writing, specific facts (§ 17-5-30); timing per § 17-7-110 | `pretrial_motions` | K |
| Felony discovery opt-in | Written notice at or before arraignment (§ 17-16-2(a)); later with leave | — | K |
| State's felony discovery | ≥ 10 days before trial (§ 17-16-4(a)) | `state_discovery` | K |
| Defense reciprocal discovery | ≥ 5 days before trial (§ 17-16-4(b)) | `defense_discovery` | K |
| Alibi | State demand within 10 days after arraignment (or as court permits); defense notice within 10 days of demand or 10 days before trial, whichever later; State rebuttal within 5 days of notice, no later than 5 days before trial (§ 17-16-5) | `alibi_demand` | V |
| Witness lists | State ≥ 10 days before trial; defense within 10 days after State compliance, no later than 5 days before trial (§ 17-16-8) | `state_witness_list`, `defense_witness_list_latest` | V |
| **Lab-report objection (defense)** | Written objection ≥ 10 days before trial or analyst may not be required (§ 35-3-154.1 (state crime-laboratory reports only — not local/private labs; D14 m-12)(e)) | `lab_report_objection` | V |
| USCR 31 notices | Child hearsay (State); insanity/mental illness/ID and victim's acts of violence (defense) ≥ 10 days before trial (USCR 31.1, 31.5, 31.6) | `uscr_31_notices` | V |
| 404(b) notice (State) | Reasonable notice before trial of general nature — **no day count** (§ 24-4-404(b)) | — | A |
| 413/414 disclosure (State) | ≥ 10 days before trial incl. statements/summary; court may shorten/lengthen/excuse (§§ 24-4-413(b), 414(b)) | `propensity_notice_413_414` | A |
| Aggravation/recidivist notice | Before trial (§ 17-10-2(a)); content and timing per statute/case law | — | K |
| Statutory speedy-trial demand | Term-based (§ 17-7-170) — requires terms of court | `speedy_trial_demand` | K |
| ALS hearing request / IIDL | 30 days from DDS 1205 notice (§ 40-5-67.1(g)(1); § 40-5-64.1) | `als_request` | V |
| Motion for new trial | 30 days after entry of judgment; no extension (§§ 5-5-40, 5-6-39) | `mnt` | A |
| Notice of appeal (verdict judgments) | 30 days; timely MNT / motion in arrest / JNOV shifts trigger (§ 5-6-38) | `noa`, `noa_after_mnt` | A |
| **Guilty-plea appeal** | **Discretionary application** 30 days (§ 5-6-35(a)(5.3)); NOA 10 days after grant | `plea_appeal_application`, `noa_after_application_granted` | A |
| Plea withdrawal (post-judgment) | Later of 30 days or end of plea term (§ 17-7-93) | `plea_withdrawal` | A |
| Out-of-time MNT/NOA leave | 100 days after original period expires; then 30 days after grant (§ 5-6-39.1); Cook window closed 6/30/2026 | `oot_leave`, `oot_postgrant` | A |
| Motion in arrest of judgment | During term of judgment (§ 17-9-61) | `arrest_of_judgment` | A |
| Probation revocation appeal | Discretionary application 30 days (§ 5-6-35(a)(5)) | `discretionary_app` | A |
| Interlocutory review | Certificate within 10 days; application within 10 days of certificate (§ 5-6-34(b)) | — | K |
| Habeas | 1 yr misd. / 4 yrs felony from a § 9-14-42(c) trigger; 180 days traffic (§ 40-13-33, jurisdictional) | `habeas_*` | V / A |
| Misd. probation report letter | 10 days after mailing (§ 42-8-102(f)(3)) | `misd_report_letter` | V |
| Early termination / BID | Hearing request within 30 days; hearing within 90 days of receipt of DCS order | `et_hearing_request`, `et_hearing_by` | A |

Scheduling orders and local standing orders can set **earlier** dates; when they do, record both the statutory deadline and the order deadline, and the earlier one controls the workflow.

## 3. Clock inputs

Confirm each event, entry, applicable rule and exceptions under [deadline controls](../deadlines.md). Mark missing or incompatible dates BLOCKED. Verify all court terms, jury records and holidays.

## 4. Overlapping remedies — order of operations
1. Timely MNT (30 days) extends the NOA period to 30 days after the MNT ruling; an untimely MNT does not [K].
2. Probation revocation: discretionary application within 30 days of the order. **Only a timely motion for new trial, motion in arrest of judgment, or JNOV motion extends the period (§ 5-6-35(d)); a "motion to set aside" or reconsideration does NOT** (D14 M-2; Wells v. State, 236 Ga. App. 607 (1999) [U — read before citing]). **Practice rule: file the application within 30 days of the revocation order regardless.** Out-of-time applications: not authorized (Charles, S26A1046 — § 5-6-39.1 does not authorize out-of-time applications) [V]; Gable v. State, 290 Ga. 81 (2011) characterization [A — overbroad per D14 m-10; read before citing].
3. Guilty-plea judgments: plea withdrawal, out-of-time remedies, and appeal routes changed in 2025 — see module 14 and ledger before choosing a vehicle.
4. Habeas limitation runs from finality — compute after direct-review deadlines lapse; compute each alternative trigger.
