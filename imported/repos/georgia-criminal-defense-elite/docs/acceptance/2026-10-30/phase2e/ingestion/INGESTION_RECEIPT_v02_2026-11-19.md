# Ingestion Receipt: v02 Research Files (2026-11-19)

**Authority:** attorney instruction "Upload v02" (2026-11-19). It covers the two staged v02 files only.

**RELEASE HOLD.** This filing does not:

- certify the skill, claim Shepard's clearance, or give attorney approval;
- remove any quarantine or put anything in `09_VERIFIED_SKILL_UPDATES`;
- change any skill file, Draft PR #1, or `main`.

## Files written (new files; nothing overwritten, renamed, moved, or deleted)

| File | Dropbox path (`path_display`) | File ID | Size | Server-modified (UTC) | Dropbox `content_hash` = local | Result |
|---|---|---|---|---|---|---|
| Register v02 | `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/LEGAL_INTELLIGENCE/GEORGIA_CRIMINAL_DEFENSE/04_CASELAW_AND_AUTHORITY/CRIMINAL_CourtRulesLocalOrders_Register_2026-10-30_v02.md` | `id:fAEFPQVfC0cAAAAAAAIGcA` | 25,755 | 2026-11-19T21:59:25Z | `ba700bd2435b02d14d1adc2373d8dd50e9a18b241cb472e5a0a0699e924b1361` | MATCH |
| Ledger v02 | `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/LEGAL_INTELLIGENCE/GEORGIA_CRIMINAL_DEFENSE/10_RESEARCH_LEDGER_AND_HISTORY/CRIMINAL_PrimarySourceVerification_Ledger_2026-10-30_v02.csv` | `id:fAEFPQVfC0cAAAAAAAIGcQ` | 55,111 | 2026-11-19T22:03:08Z | `e26cbbea057a11a51f73da060382916b6249b4f9f691fbe22db48f26b283fc64` | MATCH |

The uploaded bytes are in `../library_v02_staged/`.

## v01 files: re-checked after upload, unchanged

| File | File ID | `content_hash` |
|---|---|---|
| Ledger v01 | `id:fAEFPQVfC0cAAAAAAAD9Zw` | `96e58927…a7e4` (unchanged) |
| Register v01 | `id:fAEFPQVfC0cAAAAAAAD9aA` | `47a356eb…e665` (unchanged) |
| Memo v01 | `id:fAEFPQVfC0cAAAAAAAD9aQ` | `e222cab1…9fdb` (unchanged) |

## Pre-upload checks

**Both destinations were empty** (`NOT_FOUND`) at the planned old path and at the new path.

## Discrepancies reported

**D-8: the library had moved.**
- `/00_WeaverLawOS/LEGAL_INTELLIGENCE` no longer exists. The tree is now under `/00_WeaverLawOS/05_WorkSpace/01_George Weaver Jr/04_Projects/LEGAL_INTELLIGENCE/`. This was not done by Claude.
- The destination folders are the **same folders**, confirmed by unchanged folder IDs:
  - `04_CASELAW_AND_AUTHORITY`: `id:fAEFPQVfC0cAAAAAAAD7Rw`;
  - `10_RESEARCH_LEDGER_AND_HISTORY`: `id:fAEFPQVfC0cAAAAAAAD7TQ`.
- The v02 files were filed beside v01 at the new location.

**D-9: old paths inside both files.**
- The `dropbox_path` values in ledger rows 1–21 are the paths as retrieved on 2026-10-30.
- The register Appendix paths are likewise the 2026-10-30 paths.
- File IDs and content hashes are unaffected by the move. The register's change log notes the move; the ledger was filed exactly as built, without editing.

**D-10: one pre-upload edit to the register header.**
- It said "NOT YET UPLOADED: it awaits attorney authorization". That would have been false once the file was filed.
- It now reads "filed 2026-11-19 as a new file under attorney authorization".
- A change-log line about the library move (D-8) was added at the same time.

**D-11: statuses current as of 2026-10-30 only.**
- The register still describes the Oct. 5, 2026 USCR amendments as future-effective "until Nov. 5, 2026". They have since taken effect.
- The Lindsey designation order expired Nov. 1, 2026.
- Both v02 files state they are current through 2026-10-30. An update for these date-driven changes would be a new v03 file.
