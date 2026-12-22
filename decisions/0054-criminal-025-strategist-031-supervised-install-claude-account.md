# 0054 — Supervised install of georgia-criminal-defense-elite 0.2.5 and the civil strategist 0.3.1 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-22
- **Decided by:** owner, in Claude session `cse_01AbiQFHdAw1o3Z1ic9s1UBe` on 2026-12-22, 02:23 Eastern. Asked "Do you approve supervised use of criminal-defense 0.2.5 and civil strategist 0.3.1 in your Claude account? If you do, I'll prepare both for you to review and save.", he answered "Yes". Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=georgia-criminal-defense-elite; version=0.2.5; projects=Claude account skills
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.3.1; projects=Claude account skills

## Context

The owner's Claude account holds `georgia-criminal-defense-elite` 0.2.3 ([decision 0050](0050-criminal-elite-supervised-install-claude-account.md)) and `elite-georgia-civil-litigation-strategist` 0.3.0 ([decision 0053](0053-strategist-030-supervised-install-claude-account.md)). The [Georgia Code check of 2026-12-22](../sources/research/2026-12-22-verification-tools/README.md) and its independent review found wrong or incomplete Code text in both. The corrections were merged in PR #144 and PR #145. Each earlier approval covers one version only, so the update needs its own grant (AUTHORIZATION.md section 2 item 3).

## Decision

1. **Owner decision: disposition CONDITIONAL.** Both skills, at the versions named above, may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** Supervised use has the meaning it has in decisions 0050 and 0053: the owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Open question for the owner: expiry.** P-06 asks for an end date, and the question he answered did not name one. *Implemented convention until he sets one:* each skill keeps the end it already had. The strategist approval ends on 2027-03-10, or when 0.3.1 is evaluated with every critical case passing, whichever is first. The criminal-defense approval ends when 0.2.5 is evaluated with every critical case passing, or when another version replaces it, whichever is first.
4. **Implemented convention: how the update is done.** Claude sends the exported packages and the owner saves each over the older copy. The catalog does not record either version as `installed` until the account copy has been checked against the export.
5. **Scope.** The approval covers 0.2.5 and 0.3.1 only. It gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Keep 0.2.3 and 0.3.0 until the skills are evaluated (B-203, B-127).** Not chosen: the account would keep the errors listed below.

## Consequences

- Each package replaces the whole skill in the account. Once saved, the grants for 0.2.3 (decision 0050) and 0.3.0 (decision 0053) are no longer used.
- Three older general criminal skills stay in the account. Removing them is a separate owner decision (B-209).
- A later version of either skill needs a new grant.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifacts.** `main` at `253a90635b8f8ae80cf47029854497564cc8edad`, exported with `scripts/export_skills.py` from a clean tree, without `evals/`.

   | | `georgia-criminal-defense-elite` 0.2.5 | `elite-georgia-civil-litigation-strategist` 0.3.1 |
   |---|---|---|
   | Files sent | 131 | 16 |
   | Evaluation fingerprint | `de4e35a695048e08ca443b59749d0a942d31ac03904536f663ecf1303015c6e9` | `6882f7be58f0ec9a834b82b4a14ce08859f602ab0289431bd0cea67b9e00bf9a` |
   | Exported content SHA-256 | `eab850f75e408408c0688c775bba5da889489972436fc583d96704f42e773c9e` | `a26dee548df2a481740ec4917cfce61729d44aea82b47076dbb1fd311590cbc0` |
   | `SKILL.md` SHA-256 | `9b9ac2d403dbd757cc4a6bf95994ee1cb585a6ca8be0fd437d62fc92fc8a16c8` (same as 0.2.3) | `0f4ab056e7bb693d84b32c68e731816b7e19c3aad30f5ef3df307c3593d3ce56` |
   | Package sent, SHA-256 | `707bfac63fd652000a78aec77babab7a939b03eee18e9186589d0f4afe3c6525` | `3d73b58edea718c93ae8eae484bfad9256984b6a12ed034e4d20dc6107645847` |

2. **Controls (Verified, 2026-12-22).** Both `SKILL.md` files have a boundary section. `boundary_case_ids` in `scripts/validate.py` finds critical boundary cases E1, E2, E4, E6, E7 and E11 (criminal) and E19, E23 to E26 and E28 (civil). With both entries set to `installed` in a scratch copy, `scripts/validate.py` reports no missing control. The criminal package, unpacked from the file sent, passes its own package check and 51 tests. The strategist package has no tests of its own.
3. **Evaluation.** None. No case has been run on any version of either skill. This grant stands in for that evidence for supervised use only.
4. **Repository governance (Verified, 2026-12-22).** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit. Merge enforcement on `main` was not checked for this record.
5. **Gaps and risk.**
   - No attorney has confirmed the corrected law. It was read in unofficial text, except the § 17-6-1(a) list, which was compared with the General Assembly's 2025 supplement (Source-reported from the skill's `CHANGES.md`). No citator was run.
   - The Georgia Code check, run on both exported copies, matches 148 quotations word for word and cannot place 164, which were not reviewed. The one close match is the criminal guide's deliberate comparison of the 2022 and current text of § 16-3-24.2; the current text it gives matches (Verified).
   - `SKILL.md` in the criminal package is identical in 0.2.3 and 0.2.5, so the version shows only in `CHANGES.md`.
6. **Effect and reversal.** Sessions on the owner's account load the new versions. To reverse, save an export of 0.2.3 from `a1b8200` or 0.3.0 from `850b113`; the account copies were recorded as identical to those exports when they were installed.

**Comparison with the account copies (Verified, 2026-12-22).** Both exports hold the same files as the account copies. Every changed line was read. In the criminal package the changes are: "(5.1) Home invasion in the first degree" added to the quoted § 17-6-1(a) list; § 17-10-3.2 given as current law with its screening step, in place of "do not cite"; § 17-10-1(a)(1)(A) quoted as written; section numbers for the program and treatment completion certificate; §§ 17-7-210 and 17-7-211 marked repealed; one test and the change log. In the strategist the changes are: processioning and the seven-year acquiescence rule marked repealed (former §§ 44-4-1 and 44-4-6), two register rows, and the version and change notes. No rule found only in the account copies is lost.
