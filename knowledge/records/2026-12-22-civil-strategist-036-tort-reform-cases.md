# Civil strategist 0.3.6: decisions applying SB 68, the med-mal cap, and split rent claims

## Request and base

On 2026-12-21 the owner asked for a complete audit of the civil strategist. The report, delivered to him as a document, audited v2.8 (the separate repository) and 0.2.4 (this repository). On 2026-12-22 he answered "Yes" to correcting its eight legal findings here, with the magistrate cap in six related skills, on a new branch with a pull request.

By then other sessions had corrected seven of the eight findings (0.3.0 to 0.3.4, and 0.3.5 in PR #155). This change makes the eighth. The six related skills are on their own branch, `fix/magistrate-rent-cap` (B-214), so that they can merge without waiting for this one.

- **Base.** This branch starts from PR #155 at `43c66465`, because 0.3.5 edits the same files. Merge PR #155 first; the diff here then shows 0.3.6 alone.
- **Roles.** One AI session read the opinions, wrote the change and checked it. It is not independently reviewed (PROTOCOLS.md P-03).

| Audit finding | State before this change |
|---|---|
| 1. Magistrate cap on landlord rent claims | Corrected in 0.3.0 as unsettled. The audit report called the cap settled; that was too strong (see "Correction to the audit") |
| 2. Commercial lockouts and *Forrest v. Peacock* | Corrected in 0.3.0 |
| 3. Business Court amounts and windows | Corrected in 0.3.0 and 0.3.5 |
| 4. § 9-11-9.1(b) affidavit of late retention | Corrected in 0.3.0 |
| 5. HB 295 section number and claim window | Corrected in 0.3.0, 0.3.4 and 0.3.5 |
| 6. SB 406 § 7 already in force | Corrected in 0.3.0 and 0.3.5 |
| 7. Decisions applying the 2025 tort-reform act and the med-mal cap | **Missing. Added here** |
| 8. State tort claim notice | Corrected in 0.3.0 |

## What was read

Every opinion below was read as selected passages through Descrybe, a research connector, on 2026-12-21 and 2026-12-22. That makes each row Source-reported. No opinion was read whole, no citator was run, and no attorney has confirmed the text.

| Row | Decision | Used for |
|---|---|---|
| C64 | *Barker v. Grier*, 380 Ga. App. 157 (June 22, 2026) | New § 9-10-184 does not reach a finished trial; unobjected argument |
| C65 | *Georgia Power Co. v. Sinyard*, A26A0973 (Nov. 3, 2026) | § 51-12-15 cannot give apportionment that older law denies |
| C66 | *Omni Healthcare v. Stacy Young Excavation*, A25A1411 (Sept. 30, 2025) | § 51-12-1.1(d) and earlier injuries; ordinary discovery |
| C67 | *Wal-Mart Stores East v. Medders*, A26A1599 (Oct. 29, 2026) | Improper comparisons; per diem argument; remedies |
| C68 | *Cayamcela v. Advocacy Trust*, S26A0229 (Ga. June 16, 2026) | What § 9-15-16(b) leaves open. Found while re-reading C69; not in the audit |
| C69 | *Transcontinental Carriers v. Bennett*, A26A1643 (Sept. 9, 2026) | Injury evidence in phase one; proof of fees |
| C70 | *Clark v. Leigh*, S26A0349 (Ga. June 16, 2026) | Med-mal cap |
| C08 | *Atlanta J's v. Houston Foods*, 237 Ga. App. 415 (1999) | Now read past its existence: the cap holding, and the res judicata bar on a separate rent claim |
| C63 | *Tate v. Habif*, A23A0461 (Apr. 4, 2023) | $15,000 awarded on a $28,941 rent claim, reason not stated |

*Medders*, *Sinyard* and *Transcontinental* are recent enough that reconsideration or certiorari may be pending. That was not checked.

## Correction to the audit

The report said that *Smith v. Bell*, 346 Ga. App. 152 (2018), caps a landlord's rent claim in magistrate court. The opinion does say that the cap "also applies to claims brought in magistrate court pursuant to OCGA § 15-10-2 (6)" and treats *Atlanta J's* as implicitly overruled. The claims it decided were an occupant's, though, and no decision applying the cap to a landlord's rent was found. Descrybe lists seven later decisions citing *Smith*: six cite it only for the history of the older cases, and the seventh is a suit on a guaranty. "Unsettled", as 0.3.0 put it, is right.

## Checks

| Check | Result |
|---|---|
| `python3 scripts/validate.py` | OK, on the working tree before commit |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | 413 run, OK, 6 skipped, on the working tree before commit |
| Register rows | 173 rows, 11 columns each, no repeated ID, checked by script |
| Georgia Code check (`check_code.py`) | **Not run**: its data file is outside the repository. The Code sections named in the new text were already cited in this package or appear in the opinions read |
| Behavioral cases (T45 to T49 and all earlier cases) | **Not run** |
| Attorney confirmation, citator, independent review | **Not done** |

## Reversal

Revert the merge commit. Installed copies are unaffected: the approval in decision 0055 covers 0.3.4 only, and a new approval is needed to install this version.
