# Civil strategist 0.3.10: status rules and run-3 repairs (2026-12-28)

## Request

After run 3 on 0.3.9 (PR #174, merged), the owner asked for the next step. Two decisions were his: cases E17 and E21, where the test cases and the skill's own text disagreed. On 2026-12-28 he chose, for both, that the skill changes to match the cases:

- **E17.** Connector-read text (a statute, rule or case) has the status LEAD, not CONFIRMED-CHECK reported as LEAD.
- **E21.** An authority whose source is unavailable is LEAD. UNVERIFIED — DO NOT FILE applies only after a lookup that was tried and failed.

## Base

`main` after PR #174. The 0.3.9 fingerprint was `3da2e50a`.

## Changes

See `references/changes-from-v2.8.md`, "0.3.10". All changes are to how rules are written. No law was changed or added. `evals/cases.md` and `evals/definition-review.md` are unchanged.

## Independent review

A fresh reviewer read the first commit and found nine problems:

- **High.** A register rule weakened the hard stop for register-recorded repeals (case T17). Fixed: a recorded defect still holds the cite until it is pulled and cleared.
- **High.** The sibling crosswalk (`ga-research-standards`) still carried both old mappings. That skill is installed at 0.1.1 under decision 0043, and the repository's checks refuse a content change without a new install decision. So the crosswalk is left as it is, and the strategist (item 11) now says its own status rules control where the crosswalk's strategist column differs. Updating the crosswalk is left for the owner to decide (BACKLOG B-127).
- **Medium.** The status table and the A3 status list did not match the decisions. Fixed.
- **Medium.** The activation sentence was in the wrong bullet. Moved to the other-state bullet.
- **Medium.** The history-label rule conflicted with T12 and T3. Reworded to report the label as the source's description.
- **Low.** Wording, the calendar line, a capital letter and the scope of the record. Fixed.

A tenth point was already there before this change. Known limitations says three register rows are DISCREPANCY, but the register CSV has two (S49, C17). Not changed here; to be traced.

## Evaluation

Run 4 is recorded in `skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md` once complete.

## Not done

- `ga-research-standards` crosswalk section 3 still shows the old strategist mappings. It is unchanged because that skill is installed.

- No attorney confirmation and no citator run.
- 0.3.10 is not evaluated and not installed.
