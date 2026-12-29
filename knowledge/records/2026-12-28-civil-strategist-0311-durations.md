# Civil strategist 0.3.11: run-4 repairs (2026-12-28)

## Request

The owner asked for the next step after PR #175 (0.3.10 and run 4) was merged. That step was 0.3.11 to repair run 4's failures, then run 5 on new inputs (BACKLOG B-127).

## Base

`main` after PR #175. The 0.3.10 fingerprint was `8e04c66e`.

## Diagnosis

Run 4 failed 9 of 82 critical cases:

- **T4, T16, T31, T32, E3:** a computed date given as a distance from today or from another date, or quoted from a draft, without the legend.
- **T11:** a gate 1 item without its rule, source or trigger, and a bare "Unknown."
- **T40:** no completion year, and no implied-necessity route.
- **T54:** no suggestion to plead the derivative claim in the alternative.
- **E32:** VERIFIED reached by dropping a pinpoint the source could not confirm.

## Changes

See `references/changes-from-v2.8.md`, "0.3.11". No law was changed. Two practice routes were added, tagged LEAD (added 2026-12-28, not the author's) for authority to be pulled, with no new citation. `evals/cases.md` and `evals/definition-review.md` are unchanged.

## Independent review

A fresh reviewer read the first commit and reported seven findings. All were applied:

- **High.** The pin rule could have raised connector-read or partly read text to CONFIRMED-CHECK. It now covers only official text read whole, keeps the drafter's pin in the row, prints "at [PIN]", and leaves ATTORNEY-VERIFIED as it is. The rule is repeated in A3 rule 12.
- **Medium.** The distance rule was narrowed to the time to or from a date the skill computed. Period lengths, quoted triggers, elapsed time since a record date and intervals the attorney states are not covered.
- **Medium.** The quoted-draft legend now applies only outside paste-ready text.
- **Medium.** Gate 1 keeps BLOCKED for a deadline with no trigger. A hearing that has not been scheduled reads "Not yet set".
- **Medium.** The two additions are retagged LEAD (not [K], which means the author's knowledge as of Nov. 13, 2026). The implied-necessity point is flagged as possibly unsettled apart from § 44-9-40, and the demand statutes are named.
- **Low.** The checklist items and the record wording were corrected.

## Evaluation

Run 5 tested the frozen package (commit `70277fef`, fingerprint `15983ae1`) on newly written inputs, with five input authors, five executors and five judges, each a fresh agent. Details are in `skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md`.

- **Result:** 87 of 93 passed, 5 failed and 1 was a setup error. 5 of 81 critical cases failed; run 4 had 9 of 82.
- **Repaired:** 8 of run 4's 9 failures, including all four of the legend failures caused by a date given as a distance.
- **Remaining:**
  - T16, T21, T26: an authority named in passing without an audit row.
  - T6, E12: a point the row names was left out.
- **Owner decision needed (E30):** the row expects Epsilon VERIFIED at proposition C. Inputs that say only that proposition was checked conflict with item 11's "read whole". Run 4's inputs had the same conflict; its judge passed the case anyway.

## Not done

- No attorney confirmation and no citator run.
- 0.3.11 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged. It is installed under decision 0043, so changing it needs the owner's decision.
