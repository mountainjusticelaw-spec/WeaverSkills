> **Issue guide for counsel.** Use the [Elite review rules](../quality-review.md). Treat every authority and period as a research lead. Historical labels, commands and examples confer no approval. Keep internal notes out of filings.

# 17 — Forensic and Scientific Evidence

Competency rule: the skill operates at **L2** (recognize, request, frame cross and 702 challenges) for every discipline below. **Any opinion on what the science shows → qualified expert.** Never state a method was tested unless testing was performed and documented. Research cutoff Oct 29, 2026; tags per ledger.

## 1. Cross-cutting Georgia law
| Rule | Authority | Tag |
|---|---|---|
| Daubert-style reliability for experts in all proceedings since July 1, 2022; Harper gone for trials after that date | § 24-7-702; Garrison v. State, 319 Ga. 711 (2024) | V |
| **Lab report notice-and-demand**: sworn GBI/contract-lab report is prima facie evidence; State serves before first use; **defense must object in writing ≥ 10 days before trial** or risk forfeiting the analyst's live testimony; if objected and analyst unavailable → **continuance mandatory** | § 35-3-154.1(c), (e) (Ga. L. 2004/2005) | V |
| Surrogate analyst relaying absent analyst's report for truth violates Confrontation Clause; plain error found; cocaine count reversed | Smith v. Arizona, 602 U.S. 779 (2024); **Watkins v. State, S24A1187 (Ga. Feb. 18, 2025)** | V (opinion read; Ga. Reports cite unverified) |
| Pre-Smith Georgia cases allowing supervisor/peer-review testimony — vulnerable when assertions relayed for truth | Leger v. State, 291 Ga. 584, 592 (2012) and COA progeny | A (adverse) |
| Waiver risk: no Georgia case found squarely holding failure to object under § 35-3-154.1(e) forfeits confrontation post-Smith | — | U |
| Check timing | Confirm trial date and apply [deadline controls](../deadlines.md) | verification required |

## 2. Discipline matrix (what to request · attack points · expert trigger)
| Discipline | Request in discovery | Attack points | Get an expert when |
|---|---|---|---|
| Breath alcohol (Intoxilyzer 9000) | Inspection certificates, maintenance logs, operator permit, data download, 20-minute observation record | § 40-6-392(a)(1), (f) foundation; sample agreement 0.020; mouth alcohol; RFI | Physiology/partition-ratio or instrument-error opinions |
| Blood alcohol / drugs (GC-FID, LC-MS/MS) | Full case file: chromatograms, calibration curves, controls, uncertainty budget, chain of custody, tube preservative/expiry | Uncertainty of measurement; retrograde extrapolation; drug presence ≠ impairment; metabolite per se vs less safe | Any retrograde extrapolation, impairment, or pharmacology question |
| Controlled-substance ID / weight | Bench notes, balance calibration, sampling plan, net vs gross weight | Mixture vs pure weight for trafficking; hemp vs marijuana (delta-9 THC concentration); sampling of multiple bags | Weight near threshold; hemp defense |
| DNA | Electropherograms, probabilistic genotyping (STRmix/TrueAllele) reports and settings, contamination logs, elimination samples | Mixtures; low-template; transfer (secondary/tertiary); likelihood-ratio misstatement ("prosecutor's fallacy") | Any mixture or LR interpretation |
| Latent prints | ACE-V documentation, verification (blind?), quality of latents, exclusions | Error rates (PCAST 2016); confirmation bias; "100% certainty" testimony | Contested ID |
| Firearms/toolmarks | Bench notes, photos, conclusions scale, proficiency results | Subjective matching; error-rate literature; overstatement limits | Contested ID; ammunition-lot questions |
| Accident reconstruction / EDR | EDR (CDR) report with header, download tool version, vehicle data limitations, scene data, drone/laser scans | Clock offset vs CAD; pre-crash buffer sampling rate; speed source (wheel speed); causation vs fault | Every homicide/serious-injury-by-vehicle case |
| Pathology / medical causation | Autopsy file, photos, toxicology, medical records | Intervening cause; mechanism vs manner; timing of injury | Any causation dispute |
| Sexual-assault exams | SANE notes, photos, colposcopy, lab results | Normal exam common; findings non-specific; chain of custody | Interpretation of findings |
| Child forensic interviews | Full recording, interviewer notes, protocol (e.g., ChildFirst/NICHD), prior disclosures | Suggestive/leading questions, repetition, source contamination; **bolstering limits** (below) | Interview-technique or memory expert |
| Eyewitness ID | Lineup policy, administrator, fillers, instructions, confidence statement | **§ 17-20-2** procedures (below); show-up suggestiveness; cross-race, stress, weapon focus | Eyewitness-memory expert |
| Phone extraction | Tool/version, extraction type (logical/FFS/physical), hashes, full report, scope vs warrant | Overbroad extraction; parsing errors; deleted-data recovery reliability; authorship of messages | Any deleted-data, timeline, or authorship opinion |
| Cell-site / CSLI / drive tests | CDRs, tower lists with azimuths, drive-test data, analyst methodology | Phone location ≠ person location; sector coverage overlap; drive-test conditions; lay vs expert line | Testimony on azimuth/range/drive tests → 702 |
| GPS / ALPR / cloud location | Raw data, accuracy fields, provider legal process | Accuracy radius; time zone; device identity | Precise location claims |
| Video/audio | Native files, DVR export logs, metadata (ffprobe/exiftool), OSD clock vs true time | Compression artifacts; frame rate; clock drift; edits; enhancement limits | Enhancement, authenticity, or speed-from-video claims |
| AI-generated / synthetic media | Native file, provenance (C2PA if any), chain | Detection tools are **experimental** — not reliable alone | Any authenticity dispute |

## 3. Georgia-specific statutes and cases
**Eyewitness identification — §§ 17-20-1 to 17-20-3 (SB 94, Ga. L. 2015, p. 1046)** [V]: agencies must have written policies (by July 1, 2016) providing blind or folder-shuffle administration, "may or may not be present" instruction, description-matched fillers (≥ 4 live / ≥ 5 photo), and a contemporaneous confidence statement in the witness's own words; policies are public records. **Remedy is weak**: court "may consider" noncompliance; exclusion not mandated (§ 17-20-3); Roseboro v. State, 308 Ga. 428 (2020) [A]. Use: Open Records request for the agency policy; cross on deviations; request instruction; due-process suppression on suggestiveness.

**Recording interrogations** [V]: no Georgia statute or rule requires recording; voluntariness may be proved by officer testimony (Butler v. State, 292 Ga. 400 (2013)). Use: argue weight; request agency policy (GA DPS Policy 19.03 exists — not reviewed).

**Child hearsay — § 24-8-820** [V]: statements by a child **under 16** describing sexual contact or physical abuse admissible if (1) proponent gives pretrial notice, (2) **the child testifies** (unless defense forfeits/waives), and (3) the hearer is subject to cross. 2013 amendment removed the reliability finding (offenses on/after July 1, 2013); (b) applies to motions/hearings/trials on/after April 18, 2019. Notice: USCR 31.1 — at least 10 days before trial unless the judge adjusts [V]; Adams v. State, 350 Ga. App. 340 (2019) (email ~2 weeks before trial sufficient) [A].

**Bolstering** [V/A]: a witness "can never bolster the credibility of another witness as to whether the witness is telling the truth" — Brown v. State, 302 Ga. 454, 460 (2017) (§ 24-6-620). **Adverse COA line**: no bolstering where witness says she saw no evidence of coaching (Ward v. State, 353 Ga. App. 1 (2019)); "resistant to suggestibility" testimony allowed (Bowman v. State, 332 Ga. App. 766 (2015)); § 24-8-820 admits outcry/interview statements "even though it was bolstering" (Jackson v. State, 344 Ga. App. 618 (2018)). No SCOGA case specific to forensic interviewers found [U]. → Object to any direct or indirect truthfulness opinion; move in limine to limit "no signs of coaching" testimony; argue Brown.

**Cell-site testimony** [A]: officers may present tower-location data as **lay** testimony when only plotting records and not explaining the science (Shells v. State, 323 Ga. 527, 540–41 (2026), as described in Tabb v. State, 324 Ga. 622 (June 2, 2026)). Ragland v. State, 324 Ga. 205 (2026): FBI precision method; no IAC. No Georgia appellate ruling on a 702 challenge to drive-test/CAST methodology found [U]. → Once testimony addresses azimuths, sector range, or drive tests, insist it is expert testimony subject to § 24-7-702 and a hearing.

**Post-conviction DNA testing — § 5-5-41(c)** [V]: any felony convict; verified motion showing (A) evidence may contain DNA, (B) untested because unknown or technology unavailable, (C) identity was/should have been significant, (D) reasonable probability of acquittal; serve DA **and** Attorney General; State response 60 days; hearing within 90 days of filing; mandatory preservation order on filing.

**Evidence preservation — § 17-5-56** [V]: biological evidence relating to perpetrator identity kept in felonies until crime unsolved period ends or sentence completed, whichever last; reference samples excluded (Clay v. State, 290 Ga. 822 (2012)); State v. Mussman, 289 Ga. 586 (2011) [A].

**GBI DOFS** [A]: ANAB-accredited (certificates FT-0187 to FT-0193 across HQ and regional labs); quality manuals/SOPs not published — obtain via discovery or Open Records; check scope/expiry at search.anab.org.

## 4. Timeline reconstruction rules (all cases)
1. Every timestamp gets a **clock source** (CAD, body cam, DVR OSD, phone, EDR) and a **time zone**.
2. Measure offsets against an anchor (e.g., CAD) — never assume clocks agree.
3. Phone location ≠ person location; device possession must be proven separately.
4. Inconsistency ≠ fabrication; consider perception, memory decay, contamination before alleging lies.
5. Record gaps (missing camera angles, overwritten DVR windows) as investigative tasks with preservation deadlines.
