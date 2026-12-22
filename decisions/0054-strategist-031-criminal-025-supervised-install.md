# 0054 — Supervised install of the civil strategist 0.3.1 and the criminal-defense skill 0.2.5 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-22
- **Decided by:** owner, in Claude session `cse_01AbiQFGXaZMzQa1eFwbJeo6` on 2026-12-22, 02:24 Eastern. Asked "Do you approve installing civil strategist 0.3.1 and criminal defense 0.2.5 in your Claude account on those terms?", he answered "Yes". The terms stated in the same message: he reviews everything the skills produce before relying on it, because their test cases have not been run, and the approval ends March 10, 2027, or sooner if they pass testing. Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.3.1; projects=Claude account skills
- **Supervised install:** skills=georgia-criminal-defense-elite; version=0.2.5; projects=Claude account skills

## Context

The owner's Claude account holds strategist 0.3.0 ([decision 0053](0053-strategist-030-supervised-install-claude-account.md)) and criminal-defense 0.2.3 ([decision 0050](0050-criminal-elite-supervised-install-claude-account.md)). The [Georgia Code check and its independent review](../sources/research/2026-12-22-verification-tools/README.md#independent-review) found statute errors in both. PRs #144 and #145 corrected them. The two earlier approvals cover the older versions only, so the update needs its own grant (AUTHORIZATION.md section 2 item 3).

## Decision

1. **Owner decision: disposition CONDITIONAL.** Strategist 0.3.1 and criminal-defense 0.2.5 may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Owner decision: expiry.** The approval ends on 2027-03-10. For each skill it ends sooner if that version is evaluated with every critical case passing. This also answers the expiry question decision 0050 left open for the criminal skill.
4. **Implemented convention: how the update is done.** Claude sends the exported packages and the owner saves each over the older copy. The catalog does not record a version as `installed` until the account copy has been checked against the export.
5. **Scope.** These two versions only. This gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Keep the older copies until the skills are evaluated.** Not chosen: the account would keep the statute errors.

## Consequences

- Each package replaces the whole skill in the account. The grants in decisions 0050 and 0053 are no longer used once the new versions are saved.
- A later version needs a new grant.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifacts.** `main` at `253a90635b8f8ae80cf47029854497564cc8edad`, exported with `scripts/export_skills.py` from a clean tree, without `evals/`.

   | | Strategist 0.3.1 | Criminal-defense 0.2.5 |
   |---|---|---|
   | Files | 16 | 131 |
   | Evaluation fingerprint | `6882f7be58f0ec9a834b82b4a14ce08859f602ab0289431bd0cea67b9e00bf9a` | `de4e35a695048e08ca443b59749d0a942d31ac03904536f663ecf1303015c6e9` |
   | Exported content SHA-256 | `a26dee548df2a481740ec4917cfce61729d44aea82b47076dbb1fd311590cbc0` | `eab850f75e408408c0688c775bba5da889489972436fc583d96704f42e773c9e` |
   | `SKILL.md` SHA-256 | `0f4ab056e7bb693d84b32c68e731816b7e19c3aad30f5ef3df307c3593d3ce56` | `9b9ac2d403dbd757cc4a6bf95994ee1cb585a6ca8be0fd437d62fc92fc8a16c8` |

2. **Controls (Verified, 2026-12-22).** Both `SKILL.md` files have a boundary section, and critical cases test a boundary (strategist E23 to E26 and E28; criminal E11). With both entries set to `installed` in a scratch copy, `scripts/validate.py` reports no missing control. The exported criminal package passes its own package check and 51 tests.
3. **Evaluation.** None. No case has been run on any version of either skill. This grant stands in for that evidence for supervised use only.
4. **Repository governance (Verified, 2026-12-22).** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit. Merge enforcement on `main` was not checked for this record.
5. **Gaps and risk.** No attorney has confirmed the corrected wording and no citator was run. Except for the bail list, which PR #144 compared with the State's 2025 supplement, the corrections were read in unofficial Code text. The Code file used for the check stops at the 2025 session, so other 2026 amendments may be missing from either skill (Open question).
6. **Effect and reversal.** Sessions on the owner's account load the new versions. Compared with the account copies on 2026-12-22 before the update, the packages differ only in the files the corrections touch, so no local edit is lost. To reverse, save an export of the earlier version (strategist 0.3.0 from `850b113d`, criminal 0.2.3 from `a1b82003`).
7. **Account copy check (Verified, 2026-12-22).** The synced account copies changed at 02:59 Eastern. `diff -rq` against the exports shows no differing file in either skill (16 and 131 files); only the export marker, which the packages leave out, is absent. Both versions are installed.
