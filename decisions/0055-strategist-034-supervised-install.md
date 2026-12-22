# 0055 — Supervised install of the civil strategist 0.3.4 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-22
- **Decided by:** owner, in a Claude session on 2026-12-22, 04:14 Eastern. Asked "Do you approve using civil strategist 0.3.4 in your Claude account in place of 0.3.1, supervised until March 10, 2027?", he answered "Yes". The same message said that 0.3.4 has had no test cases run and no citator check, that he has not confirmed its law, and that he would still need to check every authority before using it. Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.3.4; projects=Claude account skills

## Context

The owner's Claude account holds strategist 0.3.1 ([decision 0054](0054-strategist-031-criminal-025-supervised-install.md)). Two audits found law errors in it, one of them High: it says a motion for new trial is never proper after a default judgment ([record](../knowledge/records/2026-12-22-civil-strategist-032-audit.md)). Version 0.3.2 (PR #149), 0.3.3 (PR #150) and 0.3.4 (PR #151) corrected these and other points. Decision 0054 covers 0.3.1 only, so the update needs its own grant (AUTHORIZATION.md section 2 item 3).

## Decision

1. **Owner decision: disposition CONDITIONAL.** Strategist 0.3.4 may be installed in the owner's Claude account, in place of 0.3.1, for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Owner decision: expiry.** The approval ends on 2027-03-10.
4. **Implemented convention: earlier end.** As in decision 0054, it ends sooner if this version is evaluated with every critical case passing. The question put to the owner this time named only the date, so he may correct this item.
5. **Implemented convention: how the update is done.** Claude sends the exported package and the owner saves it over the older copy. The catalog does not record 0.3.4 as `installed` until the account copy has been checked against the export.
6. **Scope.** This version only. The grant for the criminal-defense skill 0.2.5 in decision 0054 is unchanged. This gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Install 0.3.3.** Not proposed: it has the same law errors as 0.3.1.
- **Keep 0.3.1 until the skill is evaluated.** Not chosen: the account would keep the errors.

## Consequences

- The package replaces the whole skill in the account. The strategist grant in decision 0054 is no longer used once 0.3.4 is saved.
- A later version needs a new grant.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifact.** `main` at `dd8d5a083135094569a396c500109ea5740ab413`, exported with `scripts/export_skills.py` from a clean tree, without `evals/`.

   | | Strategist 0.3.4 |
   |---|---|
   | Files | 16 |
   | Evaluation fingerprint | `59ca374bc1017df1a6a841aecf96462d271e1fbc6754b8335ef91126a95753f1` |
   | Exported content SHA-256 | `969379b38363626274d8bf800352b3b7e4c8e96519babb323c1e0e1a38ca0268` |
   | `SKILL.md` SHA-256 | `4d1d0128a4a6907955b217528fe6d43c8c8047609648346558cf8e76b56b05f5` |

2. **Controls (Verified, 2026-12-22).** `SKILL.md` has a boundary section, and critical cases test the boundary (E23 to E26, E28, E31). With the entry set to `installed` in a scratch copy, `scripts/validate.py` reports no missing control.
3. **Evaluation.** None. No case has been run on any version; there are 77 cases, 67 of them critical. This grant stands in for that evidence for supervised use only.
4. **Repository governance (Verified, 2026-12-22).** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit. GitHub reported `main` as not protected earlier the same day.
5. **Gaps and risk.** No attorney has confirmed the corrected law and no citator was run. Statutes were read in unofficial Code text through the 2025 session, and cases as passages through a research connector. The comparison with the 2026 table of changed sections used a hosted copy, so a change could be missing. The session that wrote the corrections also wrote the new test cases.
6. **Effect and reversal.** Sessions on the owner's account load 0.3.4. Before the update, the account copy matched the 0.3.1 repository text in all 16 files, so no local edit is lost. To reverse, save an export of 0.3.1 from `253a906`, which has the errors listed above.
