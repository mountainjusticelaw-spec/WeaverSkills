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

## Independent review of the first draft

A separate agent, which had not written the repairs, reviewed commit `6704d9fc` before any answer was run. It reported 16 findings: 4 High, 5 Medium and 7 Low. All were applied before the run except one: the reviewer suggested letting a reply quote an unverified authority the opponent cites. That suggestion was not adopted, because case E22 requires the placeholder. The reply instead refers to the authority by the placeholder.

| Finding | Fix |
|---|---|
| The new self-check contradicted the attorney-confirmation exception | Exception restated in check 16 |
| The legend was required inside documents | Outside paste-ready text only; a date inside a document is listed with the legend in the note, outside the cap |
| The open-theory rule barred alternative pleading | Never presented as settled; drafted only on the attorney's instruction as alternative or preservation; not drafted on repealed law |
| The evaluation bullet in Known limitations was inaccurate | Corrected; the header of `cases.md` updated |
| R13 said "amended effective" | The history line gives no effective date; superior court only |
| Quick mode could not hold the new items | Short forms, outside the 150-word cap |
| The federal-scope rule ignored gate 1 | A clock that could bite within 30 days is still named, as a LEAD |
| A CONFIRMED-CHECK authority was left out of the notice rule | Added |
| Coverage on a Deliverable conflicted with the note cap | One line before the note, outside its cap |
| The BLOCKED rule contradicted E13's conditional formulas | A counting formula without a date is allowed |
| Examples tracked single cases | Made general |
| The USCR 6.1 line read as an instruction to send, and ignored R05 | Now a reminder to the attorney, cross-referenced to R05 |
| USCR 25.1 omitted presentation to the judge and the no-delay sentence | Added |
| The [RC] legends and register dates stopped at 2026-12-22; A1 lacked "source" | Updated |
| The catalog did not list 0.3.8 among the versions not installed | Added |
| The failure breakdown was overstated | 7 of 21 failures traced to omitted limits; the rest to output or research rules |

## B-230 item 4: court rules

The rules were read on 2026-12-28 in `lexifina/united-states-georgia-law` at `2362d17b`, file `court-rules/superior-court/rules.md`. It is an unofficial copy of the uniform superior court rules, so each row is CONFIRMED-CHECK in the register (connector-read) and LEAD in a session (R13 to R15).

| Rule | Text found | Skill now |
|---|---|---|
| USCR 4.3 | History line: "amended November 5, 2026", with no effective date | Date stated in A8 for superior court; what changed was not compared |
| USCR 6.1 | A party who e-files a motion or response notifies the opposing parties and the assigned judge or designee by e-mail, "contemporaneously but no later than 24 hours after e-filing" | A reminder in A8, cross-referenced to R05 (2026-11-25) |
| USCR 25.1 | Five days after learning the grounds, ten days before the hearing or trial, good-cause exception | Matches; "[K — pull]" replaced by R15 |

## Evaluation

Run 2 tested 0.3.8 at `b9965a8b` (fingerprint `4a0c0098`) on 2026-12-28 with newly written inputs for all 93 cases: 54 passed and 34 of 82 critical cases failed ([results](../../skills/legal/elite-georgia-civil-litigation-strategist/evals/results.md)). The status stays `structurally-checked`.

- **What the repairs fixed.** Seven run-1 failures now pass, including E4 (a date given for a BLOCKED deadline) and both paste-ready failures (E22, T38).
- **What they did not fix.** Writing the limits into the entry point did not make answers carry them: 19 critical cases still leave out a point the row names (for example T3, T6, T33, T35, T37, T42).
- **What they made worse.** The new legend wording ("wherever it appears") caused 15 failures on its own: the answers gave the legend where a date first appears, then repeated the date bare in a recap or action list.

**Recommended next step** (not done here, because it changes the rules being tested): replace "wherever it appears" with a rule the answers can follow, such as "give a computed date once, with the legend, and refer back to it by its label rather than repeating it", and move the limits a case needs into the short gate and checklist forms the answers already use, rather than adding more prose to the entry point. A run 3 on new inputs would then test that change.

## Not done

- No attorney confirmation and no citator run.
- The rule text was read in an unofficial copy. State Court Rule 6.1 was not read.
- The repairs were written after reading the run-1 failures. The rerun used newly written inputs so it would not overstate the fix.
- 0.3.8 is not evaluated and not installed; decision 0055 covers 0.3.4 only.
