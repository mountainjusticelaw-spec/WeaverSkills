# 0050 — Supervised install of georgia-criminal-defense-elite 0.2.3 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-21
- **Decided by:** owner, in Claude session `cse_01AbiQFHdAw1o3Z1ic9s1UBe` on 2026-12-21, 21:09 Eastern. Asked "Do you approve updating the criminal-defense skill in your Claude account to version 0.2.3, for supervised use?", he answered "Yes". He had been told that the version has not been run on its test cases and that supervised use means he reviews everything it produces before relying on it. Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=georgia-criminal-defense-elite; version=0.2.3; projects=Claude account skills

## Context

The owner's Claude account holds an earlier edition of this skill: 35 files, no version number, and no match in this repository's history. It has no notice about court orders on AI use, and it predates the consolidation in [decision 0046](0046-one-criminal-defense-skill.md) and the HB 535 quarantine in 0.2.2. Updating it is Tier 2 item 3 (AUTHORIZATION.md section 2). The skill is high risk and not evaluated, so control (c) allows installation only for supervised use that the owner approves.

## Decision

1. **Owner decision: disposition CONDITIONAL.** `georgia-criminal-defense-elite` 0.2.3 may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Open question for the owner: expiry.** P-06 asks for an end date and none was discussed. *Implemented convention until he sets one:* the approval ends when 0.2.3 is evaluated with every critical case passing, or when another version replaces it, whichever is first.
4. **Implemented convention: how the update is done.** Claude sends the exported package and the owner saves it, replacing the older copy. The catalog does not record the skill as `installed` until the account copy has been checked against the export.
5. **Scope.** The approval covers 0.2.3 only. It gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Wait for an evaluation (B-203).** Not chosen: the account would keep a copy with no AI-order notice and with superseded rules.

## Consequences

- The package replaces the whole skill in the account.
- Three older general skills stay in the account: `ga-criminal-defense-apex`, `elite-georgia-criminal-trial-strategist` and `elite-criminal-defense-attorney-strategist`. This skill says it controls when one of them also loads. Removing them is a separate owner decision.
- The owner said "Saved" on 2026-12-21 at 21:12 Eastern. The catalog entry records the installation.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifact.** `main` at `a1b820035f0cd7ddbe947288346078ac252b8616`, exported with `scripts/export_skills.py` without `evals/`. Evaluation fingerprint `6f84070f1aaa77d73f82182fa7ab2342595e7f6f876544df7f15af6aa7cb0eef`; exported content SHA-256 `d7ecc3a078c195b6e1558f25861c462bf068d3f5a53d01670d9622fa928635fb`; `SKILL.md` SHA-256 `9b9ac2d403dbd757cc4a6bf95994ee1cb585a6ca8be0fd437d62fc92fc8a16c8`.
2. **Controls (Verified, 2026-12-21).** `SKILL.md` has a Boundaries section; critical cases E1 and E11 test a boundary. With the entry set to `installed` in a scratch copy, `scripts/validate.py` reports no missing control. The exported copy passes its own package check and 50 tests.
3. **Evaluation.** None. No case has been run on any version. This grant stands in for that evidence for supervised use only.
4. **Repository governance.** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit. Merge enforcement on `main` was not checked for this record.
5. **Gaps and risk.** Legal accuracy is unevaluated, and no authority row has all five checks. Four firm skills it names are only partly in the account: `ga-research-standards` is there; `ga-criminal-deadline-sentinel`, `ga-statute-authority-ledger` and `ga-proposed-order-candor-gate` are not, so the list of known court AI orders is not available there and the notice tells the reader to look the order up.
6. **Effect and reversal.** Sessions on the owner's account can load 0.2.3. To reverse, remove it, or restore the older copy from the account's version history if the account keeps one (not checked).

**Account copy after the update (Verified, 2026-12-21).** The session's synced account skills hold 131 files, and every one is identical to the exported package. Only the export marker file is absent. The skill also loads in a session with its 0.2.3 text.

**Comparison with the earlier account copy (Verified, 2026-12-21).** Every file in the account copy has a counterpart in 0.2.3. Each line that differs was read: all are earlier wordings of text that 0.2.3 revises, so replacing the copy drops no rule found only there.
