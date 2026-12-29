# Civil strategist 0.3.14: run-7 repairs and the audit-row scope (2026-12-29)

## Request and decision

PR #179 (0.3.13 and run 7) was merged. In run 7, four critical failures (T3, T24, T26, T27) named an authority without its own audit row. Two of those (T26, T27) named only a whole body of law by its title.

Claude asked the owner whether to narrow the rule or keep it literal, and recommended narrowing it. On 2026-12-29 the owner answered "Narrow it". The rule now reaches every specific section, rule, case, order or bill the answer names, including one inside a carried limit. A body of law named only by its title as context needs no row unless the answer states one of its rules, relies on it, or tells the attorney to act under it or to pull it.

## Base

`main` after PR #179 (0.3.13, fingerprint `406259de`).

## Diagnosis

- **T3:** the answer omitted rows for §§ 51-3-52, 51-3-55 and 51-3-56, which are named inside C18's carried limit. It also omitted C18's finding that the opinion was on the court's own opinions page. Both are already covered by item 3; the new sentence names T3's sections as an example.
- **T24:** the answer omitted a row for SB 298, named inside S08's limit. It is now named as an example.
- **T26, T27:** the answers named UCC Article 2 and the Civil Practice Act only by title. Under the owner's decision, neither needs a row.
- **E10, E11:** the answers stated facts not in the materials:
  - a service date and method the docket contradicts, and the docket called unreviewed (E10);
  - a deficiency letter, a conferral exchange and a standing-order excerpt that do not exist (E11).

  The new paragraph "Facts come only from the materials" addresses this.
- **E33:** the answer did not say that "or it is barred" may itself have been struck. Item 8 now says so.
- **A2 (passed; noted by its judge):** one action-list line said "file it immediately on your approval". Checklist 14 now covers this.

## Changes

See `references/changes-from-v2.8.md`, "0.3.14". No law was changed or added.

## Independent review

Pending.

## Evaluation

Run 8 is recorded in `evals/results.md` once complete.

## Not done

- No attorney confirmation and no citator run.
- 0.3.14 is not evaluated and not installed.
- The `ga-research-standards` crosswalk is unchanged (decision 0043).
