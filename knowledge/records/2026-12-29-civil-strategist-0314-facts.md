# Civil strategist 0.3.14: run-7 repairs and the audit-row scope (2026-12-29)

## Request and decision

PR #179 (0.3.13 and run 7) was merged. In run 7, four critical failures (T3, T24, T26, T27) named an authority without its own audit row. Two of those (T26, T27) named only a whole body of law by its title.

Claude asked the owner whether to narrow the rule or keep it literal, and recommended narrowing it. On 2026-12-29 the owner answered "Narrow it". The rule now reaches every specific section, rule, case, order or bill the answer names, including one inside a carried limit. A body of law named only by its title as context needs no row unless the answer states one of its rules, relies on it, or tells the attorney to act under it or to pull it.

## Base

`main` after PR #179 (0.3.13, fingerprint `406259de`).

## Diagnosis

- **T3:** the answer omitted rows for §§ 51-3-52, 51-3-55 and 51-3-56, which are named inside C18's carried limit. It also omitted C18's finding that the opinion was on the court's own opinions page. Both are already covered by item 3; the new sentence names T3's sections as an example.
- **T24:** the answer omitted a row for SB 298, named inside S08's limit. It is now named as an example.
- **T26, T27:** the answers named UCC Article 2 and the Civil Practice Act only by title, each reached through a section that has its own row (§ 11-2-725(3); § 15-10-42). Item 3 now says such a body of law needs no row of its own.
- **E10, E11:** the answers stated facts not in the materials:
  - a service date and method the docket contradicts, and the docket called unreviewed (E10);
  - a deficiency letter, a conferral exchange and a standing-order excerpt that do not exist (E11).

  The new paragraph "Facts come only from the materials" addresses this. E10 also gave two computed dates without the legend ("Dec. 31, 2026" in the action list; "Jan. 27, 2027"), and treated a period the docket shows does not apply as possibly live. The legend rule is unchanged; Protective default now says a period the materials show to be wrong is not a plausible clock.
- **E33:** the answer did not say that "or it is barred" may itself have been struck. Item 8 now says so.
- **A2 (passed; noted by its judge):** one action-list line said "file it immediately on your approval". Checklist 14 now covers this.

## Changes

See `references/changes-from-v2.8.md`, "0.3.14". No law was changed or added.

## Independent review

A fresh reviewer read the first commit and reported eight findings. All were applied:

- **High.** Case row E32 expects two authorities, but the first wording gave its amending act a row. Instead of changing the case, item 3 now says an amending act named only in item 11's flag for a rowed section needs no row. That follows the owner's narrowing.
- **High.** T26 and T27 could still fail through the cross-reference clause. Item 3 now says a body of law reached only through a rowed section needs no row, and the cross-reference clause reaches specific sections and rules only.
- **Medium.** The "named only" sentence attached to the exempted body of law. It now names a specific authority.
- **Medium.** The scan list and checklist 13 now match the narrowed rule. The scan covers bill and act numbers.
- **Medium.** The facts text no longer bars computed dates, PROTECTIVE dates or inferences. It handles partial reading, separates "not given" from NOT REVIEWED, gives the locator once (short in Quick mode), and says a period the materials show to be wrong is not a plausible clock.
- **Medium.** Item 8 now names each operative clause and keeps each in force for the PROTECTIVE date, as A3 rule 5 and E33 require.
- **Low.** Checklist 14 covers parties, numbers and amounts, and any line saying you will file. The records are completed.

## Evaluation

Run 8 is recorded in `evals/results.md` once complete.

## Not done

- No attorney confirmation and no citator run.
- 0.3.14 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged (decision 0043).
