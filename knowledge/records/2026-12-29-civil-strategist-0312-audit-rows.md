# Civil strategist 0.3.12: run-5 repairs and the E30 decision (2026-12-29)

## Request and decision

PR #177 (0.3.11 and run 5) was merged. Case E30 was a setup error: its row expects Epsilon VERIFIED at proposition C, but the inputs had checked only that proposition, while the skill (item 11) allows VERIFIED only for a source read whole.

Claude asked the owner to choose between keeping the skill's rule and rewriting E30, or loosening the rule. On 2026-12-29 the owner answered "Keep skills rule". So the skill is unchanged on this point. E30's prerequisite in `evals/cases.md` and `evals/definition-review.md` now has Epsilon read whole, C compared and confirmed, D never compared, and the pages bearing on D left out of the packet. The expected behavior of the row is unchanged.

## Base

`main` after PR #177. The 0.3.11 fingerprint was `15983ae1`.

## Changes

See `references/changes-from-v2.8.md`, "0.3.12". No law was changed or added.

## Evaluation

Run 6 is recorded in `skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md` once complete.

## Not done

- No attorney confirmation and no citator run.
- 0.3.12 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged. It is installed under decision 0043.
