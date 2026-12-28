# Civil strategist 0.3.8: repairs from the first evaluation run

## Request and base

- **Request.** On 2026-12-28 the owner answered "Do all" to three open questions. The questions were:
  - push the T38 reassessment to PR #161;
  - repair the failures of the first evaluation run, together with the open item 4 of B-230;
  - rerun the full case set on the repaired version.
- **Base.** Branch `skill/strategist-0.3.7-case-archive` at `45c36fca` (PR #162, open). It already covers items 1 to 3 of B-230. It is used as the base so that the two versions do not collide.
- **Roles.** One AI session diagnosed the failures, wrote the repairs and checked them. It did not write the run-1 answers or judge them. The repairs are not independently reviewed (PROTOCOLS.md P-03).

## Diagnosis

Run 1 (0.3.4, PR #161) failed 19 of 67 critical cases and 2 of 10 others. Each failure was traced to its rule home.

- **Content left out (seven cases: T4, T6, T8, T25, T27, T33, E13).** The point was in the reference files, usually in the same sentence as the rule the answer applied. Examples:
  - § 9-3-30 covers realty only;
  - the 45 days cannot be extended without all parties' consent;
  - the ante litem notice is computed from the event;
  - the UCC period may be shortened to one year;
  - neither later case involved a landlord's rent claim.

  The fix is a general rule, not new law: state a rule with the limits written in its reference passage.
- **Output rules the entry point already had, applied narrowly.**
  - The legend was missing on secondary computed dates: T8, T29, T31 and E9.
  - A BLOCKED deadline was given a date from an assumed trigger: E4.
  - A LEAD or not-found authority was printed in full in a notice or a reply sentence: T38 and E22.
  - Review coverage was placed last: T16.
  - A gate 1 item lacked the act or the actor: T11.
  - The hierarchy of law was not stated: T14.
  - Federal strategy went beyond what carries over: E7.
  - The currency caveats were missing: E8.
- **Research discipline.**
  - The constitutional text was not named to pull: T10.
  - An open theory was left pleadable: T34.
  - T3's row was rewritten by 0.3.7, which explains the companion case behind the lookup.

## Changes

See `references/changes-from-v2.8.md`, section 0.3.8. In `SKILL.md`:

- a new paragraph, "Carry a rule's limits with it";
- the open-theory rule;
- the legend, BLOCKED, paste-ready, gate 1, coverage, hierarchy, two-text, federal-scope and currency rules made explicit;
- two lines added to "Before you deliver".

`operating-rules.md` A1's short gate 1 form now includes who acts.

## B-230 item 4: court rules

The rules were read on 2026-12-28 in `lexifina/united-states-georgia-law` at `2362d17b`, file `court-rules/superior-court/rules.md`. It is an unofficial copy of the uniform superior court rules, so each row stays LEAD (R13 to R15).

| Rule | Text found | Skill now |
|---|---|---|
| USCR 4.3 | History line: "amended November 5, 2026" | Date stated in A8; what changed was not compared |
| USCR 6.1 | A party who e-files a motion or response notifies the opposing parties and the assigned judge or designee by e-mail, "contemporaneously but no later than 24 hours after e-filing" | Added to A8 |
| USCR 25.1 | Five days after learning the grounds, ten days before the hearing or trial, good-cause exception | Matches; "[K — pull]" replaced by R15 |

## Evaluation

Recorded in `skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md` once the run is complete.

## Not done

- No attorney confirmation and no citator run.
- The rule text was read in an unofficial copy. State Court Rule 6.1 was not read.
- The repairs were written after reading the run-1 failures. A run that reuses the same inputs would overstate the fix, so the rerun uses newly written inputs (see `evals/results.md`).
