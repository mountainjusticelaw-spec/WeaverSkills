# 0055 — Supervised install of the civil strategist 0.3.4 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-22
- **Decided by:** owner, in Claude session `session_01AbiQFKmGezdURsiFUTaq7J` on 2026-12-22. He first answered "Yes" to installing 0.3.3. Before anything was installed, `main` moved to 0.3.4 (PR #151), which corrects a High-severity rule that 0.3.3 still carries. Claude stopped and asked again: "Do you approve installing civil strategist 0.3.4 (`main` at `dd8d5a08`) in your Claude account instead of 0.3.3, replacing 0.3.1, on those same terms?" He answered "Yes". The terms stated in the same message: he reviews every output before relying on it, filing it or sending it; the approval ends 2027-03-10, or sooner if that version passes evaluation. Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.3.4; projects=Claude account skills

## Context

The owner's Claude account holds strategist 0.3.1 ([decision 0054](0054-strategist-031-criminal-025-supervised-install.md)). Three versions have merged since:

- **0.3.2** (PR #149): trigger dates, status per proposition, § 9-11-34(c)(2).
- **0.3.3** (PR #150): send versus serve, the connector definition, counting.
- **0.3.4** (PR #151): new trial after default, the § 10-7-24 notice, garnishment exemptions, wild lands.

The installed 0.3.1 contains the errors those versions correct. Decision 0054 covers 0.3.1 only, so the update needs its own grant (AUTHORIZATION.md section 2 item 3). The owner's first "Yes" named 0.3.3. It is not used, because an approval covers the item as approved.

## Decision

1. **Owner decision: disposition CONDITIONAL.** Strategist 0.3.4 may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Owner decision: expiry.** The approval ends on 2027-03-10, or sooner if 0.3.4 is evaluated with every critical case passing.
4. **Implemented convention: how the update is done.** As in decision 0054:
   - Claude sends the exported package, and the owner saves it over the older copy.
   - The catalog does not record 0.3.4 as `installed` until the account copy has been checked against the export.
5. **Scope.** This version only. It gives no access to client-privileged material; that stays per matter (Tier 2 item 9). Decision 0054's grant for `georgia-criminal-defense-elite` 0.2.5 is unaffected.

## Alternatives considered

- **Install 0.3.3 as first approved.** Not chosen. 0.3.3 still says a motion for new trial is never proper after a default judgment, which 0.3.4 corrects (record `knowledge/records/2026-12-22-civil-strategist-032-audit.md`, GCS-01).
- **Keep 0.3.1 until the skill is evaluated.** Not chosen: the account would keep the errors corrected in 0.3.2 to 0.3.4.

## Consequences

- The package replaces the whole skill in the account. Decision 0054's grant for the strategist is no longer used once 0.3.4 is saved.
- A later version needs a new grant.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifacts (Verified, 2026-12-22).** `main` at `dd8d5a083135094569a396c500109ea5740ab413` was exported with `scripts/export_skills.py` from a clean tree, without `evals/`.

   | | Strategist 0.3.4 |
   |---|---|
   | Files | 16 |
   | Evaluation fingerprint | `59ca374bc1017df1a6a841aecf96462d271e1fbc6754b8335ef91126a95753f1` |
   | Exported content SHA-256 | `969379b38363626274d8bf800352b3b7e4c8e96519babb323c1e0e1a38ca0268` |
   | `SKILL.md` SHA-256 | `4d1d0128a4a6907955b217528fe6d43c8c8047609648346558cf8e76b56b05f5` |

2. **Controls (Source verified, 2026-12-22).**
   - `SKILL.md` has a boundary section, and critical cases test it (E23 to E26, E28 and E31).
   - `scripts/validate.py` reports OK on `main` with the entry not yet `installed`.
   - The validator's check for a missing control on an `installed` entry was not run in a scratch copy for this record.
3. **Evaluation.** None. No case has been run on any version of the skill. This grant stands in for that evidence, for supervised use only.
4. **Repository governance (Verified, 2026-12-22).** The check-runs API reports validate, packages, packages-ocr and imported as successful at `dd8d5a08`. Merge enforcement on `main` was not checked for this record.
5. **Gaps and risk.**
   - No attorney has confirmed the law in 0.3.2 to 0.3.4, and no citator was run.
   - Most of the corrections were read in unofficial Code text. The 2026 acts were compared through a transcribed copy of the Legislative Counsel's table of changed sections.
   - `ga-research-standards` 0.1.1, which the skill names, is unchanged. Its crosswalk lacks the CONFIRMED–CHECK line, and the strategist's stricter line governs (B-219).
6. **Effect and reversal.**
   - Sessions on the owner's account load the new version.
   - Before the update (2026-12-22), the synced account copy matched the 0.3.1 package at `253a906` with no differing file, so no local edit is lost.
   - To reverse, save an export of 0.3.1 from `253a906`.
7. **Account copy check (Verified, 2026-12-22).**
   - The owner saved the package. A new synced copy appeared at 11:03 UTC on 2026-12-22, under the plugin ID that held 0.3.1.
   - Running `diff -rq` against the export finds no file that differs, across 16 files. The only file missing is the export marker, which the package leaves out. The `SKILL.md` SHA-256 is `4d1d0128…b05f5`, as in step 1, and the file states "Package version 0.3.4".
   - 0.3.4 is installed. A 0.3.1 copy from 08:49 UTC is still on disk beside it. It was not checked which copy a running session loads, and new sessions should load 0.3.4.
8. **Evaluation after install (2026-12-22, not merged when written).**
   - The first run on 0.3.4 failed 19 of its 67 critical cases, as reassessed on PR #161. So this grant's early end, under decision item 3, has not occurred.
   - The worst failure is E4: a BLOCKED deadline given a date counted from a guessed service date. Under condition (d), check every deadline and citation the skill gives against the source document before relying on it.
