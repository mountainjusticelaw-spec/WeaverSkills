# D6 — Litigation Workflows: Intake Through Collateral Relief

Each stage: **Trigger → Inputs → Steps (gated) → Outputs → Verification → Counsel decision points.** Module references in brackets.

## A. Ten-phase case analysis pipeline (every new or transferred file)
| Phase | Steps | Output | Gate (must pass before next phase) |
|---|---|---|---|
| 1 Inventory | List every file: original/copy/duplicate, media type, size, hash, page count; flag corrupt/unreadable/missing (gaps in Bates, referenced-but-absent videos) | `inventory.csv` | Every referenced exhibit accounted for or listed missing |
| 2 Classify | Primary evidence · pleadings · orders · discovery · attorney notes · **prior AI work (quarantined)** | Classified index | Prior AI work isolated |
| 3 Reconstruct facts | Chronology from originals only; each entry: timestamp (with time zone and clock source), event, source cite, layer | Chronology | No entry without a source |
| 4 Count matrices | `templates/count-matrix.md` per count | Matrices | Every element has proof or "missing" |
| 5 Defect audit | Run `references/01` engine passes 1–3 (below) | Issue register | Each issue tagged + source-linked |
| 6 Witness/forensic/gap analysis | Witness reliability sheets; forensic vulnerability table; investigative-gap list | Sheets + task list | Expert-needed flags resolved by counsel |
| 7 Theories & strategy | Competing State and defense theories, each tested against contrary evidence; ranked strategy | Theory memo | Each theory survives its worst fact or is dropped |
| 8 Trial prep | Motions in limine, witness scripts with cites, exhibit/objection logs, charge requests | Trial binder | Preservation log complete |
| 9 Independent audit | adversarial-review with independent inputs | RELEASE/REVISE/STOP | No STOP items |
| 10 Decision brief | Urgent deadlines; top issues; decisions needed; unresolved questions; sources | Attorney brief | Counsel sign-off |

**Multi-pass issue engine (Phase 5)**
- Pass 1 — **structured sweep** of `01-issue-spotting-engine.md` phases 1–13.
- Pass 2 — **element-and-event interrogation**: for each element and each State act, "what had to be true for this to be lawful/provable, and can the State prove it?"
- Pass 3 — **adversarial omission pass** by a reviewer who has not seen Pass 1–2 output, working only from the record and the count matrix; issues found only in Pass 3 are logged as recall misses for D10.
- Ranking: legal merit × remedy value × proof availability × urgency × waiver risk × cost × strategic value (1–5 each; P0 overrides).

## B. Stage workflows
| Stage | Trigger | Key steps | Deadlines (calc id) | Counsel decisions |
|---|---|---|---|---|
| Pre-charge / investigation | Target letter, search, interview request | Preservation letters; advise on statements; no consent; identify Giglio witnesses; capture video before overwrite | — | Proffer/cooperation |
| Arrest & first appearance | Arrest | Bond packet (§ 17-6-1 factors); commitment-hearing demand; ALS 30-day clock (DUI) | `als_request` | ALS vs IIDL |
| Commitment hearing | Request | Lock officer testimony; record it | — | Whether to call witnesses |
| Indictment/accusation | True bill / filing | Limitation check; count matrices; demurrer analysis | — | — |
| Arraignment | Arraignment date or waiver | Discovery opt-in decision; motions within 10 days | `pretrial_motions` | Opt-in; which motions |
| Discovery | Opt-in | § 17-16-4 audit; Brady letter; motion to compel | `state_discovery`, `defense_discovery`, `propensity_notice_413_414` | Reciprocal disclosures |
| Pretrial motions | Issue register | Suppression, demurrers, severance, immunity, 702, in limine; request findings | — | Client testimony at hearings |
| Speedy trial | Strategy | Statutory demand (term math) or constitutional record | `speedy_trial_demand` | Demand filing |
| Plea | Offer | Exposure worksheet; collateral map; USCR 33 colloquy; First Offender/CD eligibility | — | **Plea advice (attorney only)** |
| Trial | Calendar | Voir dire plan (no commitment questions); USCR 10.2 opening election; cross scripts; objection log; directed verdict; charges | — | All live calls |
| Sentencing | Verdict/plea | Merger/void check; mitigation; BID request; hardship findings; special-condition wording | — | Allocution |
| Post-judgment | Judgment entry | Vehicle classifier: plea-withdrawal / MNT / arrest / application / NOA / OOT leave | `mnt`, `noa`, `plea_withdrawal`, `plea_appeal_application`, `arrest_of_judgment`, `oot_leave` | **Vehicle choice** |
| Appeal | NOA/application | Record; enumerations; standards of review; preservation map | `noa_after_mnt`, `noa_after_application_granted` | Issues to raise |
| Probation | Petition/warrant | `revocation-hearing-workup.md`; caps; tolling; Thackston/§ 16-11-67; hearsay + ruling | `discretionary_app`, `misd_report_letter` | Admissions |
| Habeas | Finality | Classify (traffic/misd/felony/death); triggers; forum; respondent; no mailbox | `habeas_*` | Claims to assert |
| Record relief | Disposition | § 35-3-37 eligibility; First Offender retroactive; pardon | — | — |

## C. Fresh-review protocol (whenever requested)
1. Withhold all prior analyses (human or AI) from evidence-review.
2. Build chronology and element map from originals.
3. Only then open prior analyses; produce an agreement/disagreement table with the controlling source for each disagreement.
4. Never state a file was reviewed unless it was opened and read.
