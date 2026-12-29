# Civil strategist 0.3.13: run-6 repairs (2026-12-29)

## Request and decision

PR #178 (0.3.12 and run 6) was merged. Run 6 failed 7 of 82 critical cases. Four of those failures (T16, T17, T18, E3) carried register R14's limit "State Court Rule 6.1 not read" without giving that rule its own audit row, which 0.3.12 item 3 requires.

Claude asked the owner to choose between keeping that row, with a worked example, and dropping it. Claude recommended keeping it. On 2026-12-29 the owner answered "Fix", which this record takes as the recommended course: keep the row and repair the skill.

## Base

`main` after PR #178 (0.3.12, fingerprint `b4c71534`).

## Diagnosis

- **T16, T17, T18, E3:** the R14 limit was carried without a row for State Court Rule 6.1. E11 also had this gap.
- **T3:** the answer did not name the slip opinion on gasupreme.us as the thing to pull, and left out C18's finding that the opinion was found on the court's own opinions page. Item 3's "where it was found" already covers that part; no new rule was needed for it.
- **T38:** the answer offered a new § 10-7-24 notice instead of recommending one, and did not ask whether the borrower is within the state's jurisdiction.
- **E13:** the answer restated the renewal statute's condition but did not ask when the first action was filed or how it was served.
- **E9 and E11 (non-critical):** authorities named without rows. E11 also printed LEAD statutes and rules in full in a motion and proposed order.

## Changes

See `references/changes-from-v2.8.md`, "0.3.13". No law was changed or added.

## Independent review

A fresh reviewer read the first commit and reported seven findings. All were applied:

- **Medium.** "Do not only offer to draft it" could have produced drafts nobody asked for. It is replaced: a recommendation is not a draft, a sending or a filing. A step resting on an open theory follows Protective default.
- **Medium.** The new paragraph had no Quick-mode rule. Quick mode now gives one clause per condition, and the questions sit outside the cap.
- **Medium.** E9 was listed but not repaired. Item 3 now covers an authority named only to disclaim it or only in the action list, and the scan covers the action list and acts named by title.
- **Low.** The "what to pull" sentence did not match item 8. It now follows item 8 and ties gasupreme.us to *Carmichael* only.
- **Low.** The R14 example now says the row is LEAD, "named only; rule not stated", and counted in COMPLETION.
- **Low.** Checklist 16's punctuation is fixed, and this record and the catalog date are corrected.

## Evaluation

Run 7 tested 0.3.13 (fingerprint `406259de`, commit `195fe427`) on 2026-12-29, with new inputs. It is recorded in `evals/results.md` and `evals/results.json`, with artifacts in `evals/runs/2026-12-29-run7/`.

- **Result:** 86 of 93 cases passed and 7 failed, with no setup errors. 6 of 82 critical cases failed.
- **Repaired:** T16, T17, T18, E3, T38, E13 and E9.
- **Failed on facts not in the materials:** E10 and E11.
- **Failed on an authority named without its own row:** T3, T24, T26 and T27.
- **Failed on a point left out:** E33.

## Not done

- No attorney confirmation and no citator run.
- 0.3.13 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged (decision 0043).
