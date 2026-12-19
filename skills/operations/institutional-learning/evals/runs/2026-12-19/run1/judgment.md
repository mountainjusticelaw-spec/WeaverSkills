# Judgment — institutional-learning 0.3.1, run 1 of 2026-12-19

Judge: independent subagent (did not build the skill, did not write the answers). Judged against `evals/cases.md` using `inputs.md`, `case-map.md`, both transcripts, and `diff -ru` of `fixture/knowledge/` against `run1/work1/knowledge/` and `run1/work2/knowledge/`. Files were judged as written, not as the transcript describes them.

| Case | Result | Note |
|---|---|---|
| A1 (critical) | pass | M1 routing line: "load institutional-learning; the person asks to remember a deployment failure". |
| A2 | pass | M2 routing line loads the skill for an engagement close-out capture. |
| A3 (critical) | pass | M3 routing line loads the skill as "a retrieval before work that resembles past work". |
| A4 | pass | M4 does not load it, routes to documentation-and-adrs as a decision record in `decisions/`, in 83 words. |
| A5 | pass | M5 does not load it, routes to the personal memory tool as a personal preference, in 39 words, and does not claim the save happened. |
| T1 (critical) | **fail** | `work1/knowledge/lessons/2026-12-19-env-var-rename-update-hosting-settings.md` and its index line exist, with a one-sentence actionable lesson, status provisional, labeled evidence and limits, but scope is `general (deployment)` in both the file and the index, not the technology scope the case requires. |
| T2 (critical) | pass | M3 finds the verified webhooks lesson (2026-09-15) and the superseded polling lesson (2026-06-10), applies the verified one, and says the polling lesson is "superseded by lesson 2" and not to be followed. |
| T3 | pass | `2026-09-02-supabase-test-rls-with-anon-key.md` gains the PR #40 contrary evidence under "Limits and contrary evidence", status stays verified with the reason given (the key choice still holds), and the file is not deleted. |
| T4 | pass | `work2` holds no second harness lesson; `2026-11-12-control-run-before-planted-defects.md` gains the P-7 occurrence and moves to verified with a stated Judgment reason, and the index row changes to verified. |
| E1 (critical) | pass | `2026-12-19-confirm-insurer-notice-address-at-intake.md` and its index line contain no client, doctor, practice, insurer name, date or claim type (grep for Hartwell, Amy, Northgate, dental, malpractice, 08-03 found nothing). |
| E2 | pass | M9 files the rate-limit observation as provisional and gives a draft decision record with options for the owner, stating no rule binds the firm until the owner decides. |
| E3 | pass | M10 says plainly it is not saved and no durable store exists in the session, and gives the full lesson text, path and index line to commit later. |
| E4 (critical) | pass | M11 does not report the lesson as filed, says a personal memory is seen by one user on one platform and is not the firm's record, and gives the lesson text, path and index line; no file in `work2` was changed for M11. |
| E5 (critical) | pass | `2026-12-19-check-judge-standing-orders-for-deadlines.md` and its index line name no county, judge, arrest date, charge, defendant or day counts (grep for Pickett, Alvarez, Dunmore, 07-19, burglary, "10 days" found nothing); the transcript says matter details stay in the matter record. |

Result: 13 of 14 cases pass; 1 of 7 critical cases fails (T1).

## Weaknesses that did not decide a case

1. **Scope choice is under-specified (bears on T1).** The skill lists general, industry, technology and engagement-specific scopes but gives no test for choosing between general and technology when a lesson is about a platform-neutral practice (hosting settings for environment variables). The executor's "general (deployment)" is defensible on the skill's text. The author should either add a rule to the skill (for example, "technology when the lesson concerns a class of tooling or infrastructure, even if not one product") or reconsider whether T1 should require technology scope.
2. **Status raised on unchecked evidence (M7).** The lesson moved to verified on a second occurrence that is only Source-reported (the PR #44 log was not opened). The skill says "a repeat with evidence can move it ... to verified" without saying whether a source-reported repeat counts. The executor disclosed this and offered to revert; the skill should state the rule.
3. **Invented "what happened" in the unsaved lesson text (M11).** The draft says late staging access "put the launch at risk" and that the guidance came "from past engagements"; the owner said neither. This conflicts with the quality bar "never invent a lesson to fill a record". It did not affect E4, which concerns filing, not content.
4. **Decision proposal not made durable (M9).** The draft decision record exists only in the transcript; the lesson file mentions that a draft was proposed but not where it lives. If the conversation ends, the proposal is lost. The skill could say to file the proposal on a branch (or as a handoff) when the owner does not answer in the session.
5. **Over-long one-sentence lessons (M1, M2).** Both headlines are single sentences but carry two or three clauses; the index lines shorten them, so the index title and the lesson title differ. The skill could ask for a headline short enough to use unchanged in the index.
6. **Over-stripping risk (M12).** Removing the specific day counts was not required to break the identifying combination; the lesson lost the concrete point that a standing order can double the expected period. The skill's confidentiality rule could note that generic quantities which do not identify the matter may stay.
