# 0053 — Supervised install of the Georgia civil strategist 0.3.0 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-22
- **Decided by:** owner, in Claude session `cse_01AbiQFGXaZMzQa1eFwbJeo6` on 2026-12-22, 01:13 Eastern. Asked "Do you approve installing version 0.3.0 of the civil strategist skill in your Claude account, for supervised use on those terms?", he answered "Yes". The terms stated in the same message: he reviews everything the skill produces before relying on it, because its test cases have not been run, and the current end date of March 10, 2027 stays, or earlier if the skill passes testing first. Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.3.0; projects=Claude account skills

## Context

The owner's Claude account holds 0.2.4, installed for supervised use under [decision 0043](0043-strategist-supervised-install-claude-account.md). An audit on 2026-12-21 found wrong or incomplete law in that version. Version 0.3.0 repairs it ([record](../knowledge/records/2026-12-21-civil-strategist-law-corrections.md)) and was merged in PR #140. Decision 0043 covers 0.2.4 only, so the update needs its own grant (AUTHORIZATION.md section 2 item 3).

## Decision

1. **Owner decision: disposition CONDITIONAL.** `elite-georgia-civil-litigation-strategist` 0.3.0 may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)).
3. **Owner decision: expiry.** The approval ends on 2027-03-10, or when 0.3.0 is evaluated with every critical case passing, whichever is first.
4. **Implemented convention: how the update is done.** Claude sends the exported package and the owner saves it over the older copy. The catalog does not record 0.3.0 as `installed` until the account copy has been checked against the export.
5. **Scope.** The approval covers 0.3.0 only. `ga-research-standards` 0.1.1 stays installed under decision 0043. This gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Keep 0.2.4 until 0.3.0 is evaluated (B-127).** Not chosen: the account would keep the law errors the audit found.

## Consequences

- The package replaces the whole skill in the account. The grant for 0.2.4 in decision 0043 is no longer used once 0.3.0 is saved.
- The skill may send an item the attorney approves in the session ([decision 0052](0052-strategist-may-send-approved-item.md)).
- A later version needs a new grant.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifact.** `main` at `850b113d223fc85d25e89fc8d8734eca9e140cfc`, exported with `scripts/export_skills.py` from a clean tree, without `evals/`. Evaluation fingerprint `222ff5b9820e0c0b529d2543455241aea9c766c6a52ff5f85282b29d8c069079`; exported content SHA-256 `3fabe16aaa14dfbfb60064f52cde5a12a96d6da724c6e9d601b34ee599449a95`; `SKILL.md` SHA-256 `d39d3a6ba2ad461ec95f0219871d1614f1cf45e903fe1e59bc098f4b3f09abba`.
2. **Controls (Verified, 2026-12-22).** `SKILL.md` has a boundary section, and critical cases E23 to E26 and E28 test a boundary. With the entry set to `installed` in a scratch copy, `scripts/validate.py` reports no missing control.
3. **Evaluation.** None. No case has been run on any version. This grant stands in for that evidence for supervised use only.
4. **Repository governance (Verified, 2026-12-22).** The check-runs API reports validate, packages, packages-ocr and imported as successful at that commit. Merge enforcement on `main` was not checked for this record.
5. **Gaps and risk.**
   - No attorney has confirmed the law corrected in 0.3.0. It was read through a research connector, and no citator was run.
   - **Known error in 0.3.0 (Source-reported):** `references/substantive-checklists.md` lists processioning (§ 44-4-1 et seq.) and boundary by acquiescence (§ 44-4-6) as live. The [Georgia Code check of 2026-12-22](../sources/research/2026-12-22-verification-tools/README.md) found the article repealed effective July 1, 2014 (BACKLOG B-215). Version 0.2.4 has the same error. It was found after the owner was asked and before he answered, and he was told of it when the package was sent.
6. **Effect and reversal.** Sessions on the owner's account load 0.3.0. To reverse, remove the skill, or save a 0.2.4 export from `59a9d6e`: the account copy was identical to that version, apart from the omitted `evals/`, before the update (Verified, `diff -rq`, 2026-12-22).
7. **Account copy check (Verified, 2026-12-22).** The synced copy of the account's skill changed to 0.3.0 at 01:25 Eastern. `diff -r` against the export shows 16 identical files; only the export marker, which the package leaves out, differs. 0.3.0 is installed.
