# Civil strategist 0.3.10: status rules and run-3 repairs (2026-12-28)

## Request

After run 3 on 0.3.9 (PR #174, merged), the owner asked for the next step. Two decisions were his: cases E17 and E21, where the test cases and the skill's own text disagreed. On 2026-12-28 he chose, for both, that the skill changes to match the cases:

- **E17.** Connector-read case text has the status LEAD, not CONFIRMED-CHECK reported as LEAD.
- **E21.** An authority whose source is unavailable is LEAD. UNVERIFIED — DO NOT FILE applies only after a lookup that was tried and failed.

## Base

`main` after PR #174. The 0.3.9 fingerprint was `3da2e50a`.

## Changes

See `references/changes-from-v2.8.md`, "0.3.10". All changes are to how rules are written. No law was changed or added. `evals/cases.md` and `evals/definition-review.md` are unchanged.

## Evaluation

Run 4 is recorded in `skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md` once complete.

## Not done

- No attorney confirmation and no citator run.
- 0.3.10 is not evaluated and not installed.
