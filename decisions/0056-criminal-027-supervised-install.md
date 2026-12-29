# 0056 — Supervised install of the criminal-defense skill 0.2.7 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-29
- **Decided by:** owner, in Claude session `cse_01AbiQFGXaZMzQa1eFwbJeo6` on 2026-12-29, 11:33 Eastern. Asked "Do you approve replacing criminal defense 0.2.5 with 0.2.7 in your Claude account on the same terms (you review every output, ending March 10, 2027)?", he answered "yesd". Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=georgia-criminal-defense-elite; version=0.2.7; projects=Claude account skills

## Context

The owner's Claude account holds 0.2.5 ([decision 0054](0054-strategist-031-criminal-025-supervised-install.md)). It cites five cases without the later decision that overruled or disapproved them, and gives the wrong time for requests to charge. Version 0.2.6 (PR #159) corrected both. Version 0.2.7 (PR #165) corrected an error in 0.2.6 about *State v. Thornton* and added more later history. Decision 0054 covers 0.2.5 only, so the update needs its own grant (AUTHORIZATION.md section 2 item 3).

When the owner answered, `main` had moved from 0.2.7 to 0.2.9. The question named 0.2.7, so 0.2.7 is what is approved.

## Decision

1. **Owner decision: disposition CONDITIONAL.** Criminal-defense 0.2.7 may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Owner decision: expiry.** The approval ends on 2027-03-10. As in decision 0054, whose terms the question carried over, it ends sooner if 0.2.7 is evaluated with every critical case passing.
4. **Implemented convention: how the update is done.** As in decisions 0054 and 0055: Claude sends the exported package, the owner saves it over the older copy, and the catalog records 0.2.7 only after the account copy has been checked against the export.
5. **Scope.** This version only. It gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Install 0.2.9.** Not approved by the answer. The files changed between 0.2.7 and 0.2.9 were compared on 2026-12-29: they add notes on three 2026 acts (HB 447, HB 1283 and SB 207) and correct no error in 0.2.7. Claude offers 0.2.9 to the owner separately.
- **Keep 0.2.5 until the skill is evaluated.** Not chosen: the account would keep the errors.

## Consequences

- The package replaces the whole skill in the account. Decision 0054's grant for this skill is no longer used once 0.2.7 is saved.
- A later version needs a new grant.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifacts (Verified, 2026-12-29).** `main` at `086e361ec7e40bae77709d64a10e91d1da04d3ff`, exported with `scripts/export_skills.py` from a clean tree, without `evals/`.

   | | Criminal-defense 0.2.7 |
   |---|---|
   | Files | 131 |
   | Evaluation fingerprint | `dac17580f62b39e6b9b0cee957a12288219f7e7e4f266c14a03b4b65e3d8a69f` |
   | Exported content SHA-256 | `bed15f3b79234296dcd0e7bd2fcb1a15136e5477774fdae6ecc2d481466deb4d` |
   | `SKILL.md` SHA-256 | `9b9ac2d403dbd757cc4a6bf95994ee1cb585a6ca8be0fd437d62fc92fc8a16c8` (the same as 0.2.5; the changes are in the reference files) |

2. **Controls (Verified, 2026-12-29).** `scripts/validate.py` reports OK at that commit. With the entry set to `installed` in a scratch copy, its only complaint is the missing evaluation, which this grant stands in for. The exported package passes its own package check and 52 tests.
3. **Evaluation.** None. No case has been run on any version of this skill.
4. **Repository governance (Verified).** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit. Merge enforcement on `main` was not checked for this record.
5. **Gaps and risk.** No attorney has confirmed the corrected wording and no citator was run. The later opinions and the rules were read in unofficial copies. The three 2026 act notes in 0.2.8 and 0.2.9 are not in this version.
6. **Effect and reversal.** Sessions on the owner's account load the new version. Before the update, the account copy matched the 0.2.5 export from `253a9063` with no differing file, so no local edit is lost. To reverse, save an export of 0.2.5 from that commit.
7. **Account copy check (Verified, 2026-12-29).** The synced account copy, refreshed at 11:56 Eastern, holds 0.2.7 (131 files). `diff -rq` against the export shows 130 identical files and one difference, in `SKILL.md` line 2: the account copy has quotation marks around the name (`name: "georgia-criminal-defense-elite"`). The parsed header and the rest of the file are equal, so the instructions are the same. The account copy's `SKILL.md` SHA-256 is `65c3eb1636b26048a28e5d3ed5a45d58afae2911e93b93b5193e5d272cdb8ced`. The sent package has no quotation marks there; the cause was not checked (Inference: added when the skill was saved). Earlier installs did not show this difference. The export marker, which the package leaves out, is absent. 0.2.7 is installed.
