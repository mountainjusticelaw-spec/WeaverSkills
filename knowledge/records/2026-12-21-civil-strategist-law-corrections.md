# Civil Strategist law corrections after the 2026-12-21 audit

## Request and revision

The owner asked for an independent technical audit of `skills/legal/elite-georgia-civil-litigation-strategist` 0.2.4 at `59a9d6e`. The audit ran on 2026-12-21, read-only, and reported eight findings (one high, three medium, four low). The report is a Claude document in the owner's account (https://claude.ai/artifact/EPqTCMc8e8TgA3RSZkaNS3). The owner then authorized the repairs on a new branch with a pull request ([decision 0051](../../decisions/0051-strategist-attorney-confirmed-cites-print.md)).

Branch `fix/strategist-law-corrections`, started from `main` at `859cb8a8e84b3977695e6c012245ed7adb6f99b8` and rebased on `d93716aa27f0627c8abb0e51317b65ad0bda0322` before the first push. The skill folder is unchanged between the audited commit and both (tree `1511a16b`). Proposed version 0.3.0. The same Claude session did the audit and the repairs, so this work is not independently reviewed.

## Findings and repairs

| Finding | Repair | Left open |
|---|---|---|
| F-01 (high): wrong or incomplete law | Corrected in the reference files, tagged [RC], with a register row for each (next table) | Attorney confirmation against official sources |
| F-02 (medium): register gaps never fixed in the text | S28, S32, S45, S50 and S65 are now in the text; the repair table in `register-guide.md` replaces the "outstanding" list | None |
| F-03 (medium): CONFIRMED-CHECK overstated what was read | New `read_level` column; `SKILL.md` and the guide say most case rows are `exists-only` | Reading those cases (B-097) |
| F-04 (medium): no rule for printing a confirmed cite | Decision 0051; `SKILL.md` item 4, `operating-rules.md` A3 rule 8; cases T23, E26, E27 | Behavior not tested |
| F-05 (low): "you send nothing yourself" against "send only on approval" | Owner chose sending on approval ([decision 0052](../../decisions/0052-strategist-may-send-approved-item.md)); boundary, A5 and E3 aligned; case E28 | Behavior not tested |
| F-06 (low): unnamed 2024 appellate act | Probable act named as a LEAD (HB 1267 (2024), Act 601) | Read the act |
| F-07 (low): register dates, section labels, counts | Eight labels and the R06 date corrected; counts that went stale removed from the banners | None |
| F-08 (low): no version in the package; installed copy points to a missing file | Version line in `SKILL.md`; the evaluation note says an installed copy can leave the cases out | None |

## Sources for the corrected law

All reads on 2026-12-21 through the Descrybe research connector unless noted. **None is an official-source read, and no citator was run.** Row IDs are in `references/authority-register.csv`.

| Point | Source read | Level | Rows |
|---|---|---|---|
| Zoning appeals need an application | *Sockwell Corners, LLC v. Newton County*, No. S26A0807 (Ga. June 2, 2026) | Passages | C49 |
| § 9-11-9.1 | Section text as amended by HB 185 (2026), Act 436 | Full section | S50 |
| Renewal after late service | *Hobbs v. Arthur*, 264 Ga. 359 (1994), as quoted by later courts; *Robinson v. Boyd*, 288 Ga. 53 (2010); *Sharpe v. McCartney*, 370 Ga. App. 329 (2024); *Henderson v. Gardner*, No. A26A0001 (2026) | Quotations; page summary; summary; page summary (LEAD) | C21, C50 to C52 |
| Six-year cap; product repose exceptions; magistrate CPA exceptions | §§ 9-3-99, 51-1-11, 15-10-42, 15-10-43(g), 15-10-50(g) | Section text | S28, S32, S65 |
| Business Court | §§ 15-5A-3, -4, -5 as amended by HB 1185 (2026), Act 460 | Section text | S74 to S76 |
| Rent above the magistrate cap | *Setlock v. Setlock*, 286 Ga. 384 (2010); *Smith v. Bell*, 346 Ga. App. 152 (2018); *Waters v. Smith*, No. A25A0181 (2025) | Passages; summary and passages; passages | C08, C53 to C55 |
| Commercial lockouts | *Peacock v. Forrest*, 258 Ga. 158 (1988); *Forrest v. Peacock*, 187 Ga. App. 16 (1988); *Rucker v. Wynn*, 212 Ga. App. 69 (1994) | Passages | C17, C56 to C58 |
| State tort claim notice | § 50-21-26 | Full section | S45 |
| Custody-modification venue | § 19-9-23; Ga. Const. art. VI, § II, ¶ VI | Section text; 2022 posting | S77, R08 |
| HB 295 claim | Enrolled HB 295 (2026), Act 713 | Act text | S78 |
| SB 406 | SB 406 (2026) as passed, Act 715, §§ 5, 7, 8, 9 | Act text, in part | S79 |

## What the attorney should confirm first

1. The rent-cap question. It is marked unsettled, and three other skills (`ga-magistrate`, `ga-pro-se`, `ga-file-packet`) still cite *Atlanta J's* for uncapped rent (B-214).
2. § 9-11-9.1(b) and the *Sharpe* limit on renewal. An error there loses a claim.
3. The tax-year deadline for an HB 295 claim. For 2026 events the protective date is December 31, 2026.
4. *Sockwell Corners*, before the next zoning appeal.

## Checks

Recorded in the pull request for the final commit. No test case, model run, citator check, installation or merge was done.
