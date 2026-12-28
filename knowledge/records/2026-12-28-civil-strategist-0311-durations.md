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

See `references/changes-from-v2.8.md`, "0.3.11". No law was changed. Two practice routes were added, tagged [K] for authority to be pulled, with no new citation. `evals/cases.md` and `evals/definition-review.md` are unchanged.

## Evaluation

Run 5 is recorded in `skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md` once complete.

## Not done

- No attorney confirmation and no citator run.
- 0.3.11 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged. It is installed under decision 0043, so changing it needs the owner's decision.
