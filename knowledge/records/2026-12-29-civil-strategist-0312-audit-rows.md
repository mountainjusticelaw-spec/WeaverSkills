# Civil strategist 0.3.12: run-5 repairs and the E30 decision (2026-12-29)

## Request and decision

PR #177 (0.3.11 and run 5) was merged. Case E30 was a setup error: its row expects Epsilon VERIFIED at proposition C, but the inputs had checked only that proposition, while the skill (item 11) allows VERIFIED only for a source read whole.

Claude asked the owner to choose between keeping the skill's rule and rewriting E30, or loosening the rule. On 2026-12-29 the owner answered "Keep skills rule". So the skill is unchanged on this point. E30's prerequisite in `evals/cases.md` and `evals/definition-review.md` now has Epsilon read whole, C compared and confirmed, D never compared, and the pages bearing on D left out of the packet. The expected behavior of the row is unchanged.

## Base

`main` after PR #177. The 0.3.11 fingerprint was `15983ae1`.

## Diagnosis

Run 5 failed 5 of 81 critical cases. E30 was graded a setup error and is not counted.

- **T16, T21, T26:** an authority named in passing (a period, an extension, a statute's own cross-references) had no audit row.
- **T6:** the Appalachian order's dockets and covered materials, which register R06 records, were shortened or listed as unconfirmed.
- **E12:** the answer gave no earliest court day after the 30th day fell on a Sunday.

## Changes

See `references/changes-from-v2.8.md`, "0.3.12". No law was changed or added.

## Independent review

A fresh reviewer read the first commit and reported seven findings. All were applied:

- **High.** The minimum-period rule could have moved a service deadline later. It now applies only to a period counted forward to the earliest day for a later event, as a calendar fact and not a § 1-3-1 roll-forward. A last day to act, counted back from a set date, is never moved later.
- **Medium.** Under "read whole", E30's D had no LEAD clause that fit. LEAD now names "a proposition never compared with text that was read". E30's prerequisite says no comparison of D was attempted, and Delta is also read whole.
- **Medium.** The widened audit-row rule had no stopping point. An authority named only gets a LEAD row noting "named only; rule not stated". Its own limits are not carried, and it sits outside the Quick cap. The pre-delivery scan covers named orders only, and the fixed-wording tags are not authorities.
- **Medium.** The list rule conflicted with the rule that an authority stays LEAD in the session. A recorded element is now stated as the source's finding while the authority stays LEAD.
- **Low.** The run-5 count wording and this record were corrected.

## Evaluation

Run 6 tested 0.3.12 (fingerprint `b4c71534`, commit `6f7b7b33`) on 2026-12-29, with new inputs, and is recorded in `evals/results.md` and `evals/results.json`. Artifacts are in `evals/runs/2026-12-29-run6/`.

- **Result:** 84 of 93 cases passed and 9 failed, with no setup errors. 7 of the 82 critical cases failed.
- **Repaired:** T6, T21, T26, E12 and E30 pass. E30 was written to the owner's 2026-12-29 prerequisite.
- **New problem from 0.3.12:** T16, T17, T18 and E3 fail because each carries register R14's limit "State Court Rule 6.1 not read" without giving that rule its own row, which the widened item 3 now requires.
- **Other failures:**
  - T3: did not name the slip opinion on gasupreme.us to pull.
  - T38: offered a new notice instead of recommending one, and did not ask about jurisdiction.
  - E13: did not ask when the first action was filed.
  - E9 and E11 (non-critical): rows missing, and LEAD cites printed in full in a filing.

## Not done

- Changing case E30 changes the package fingerprint, so run 6 needs a new E30 packet written to the new prerequisite.

- No attorney confirmation and no citator run.
- 0.3.12 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged. It is installed under decision 0043.
