# Civil strategist 0.3.15: repairs from the audit of 0.3.14 (2026-12-29)

## Request

On 2026-12-29 at 11:43 ET the owner asked Claude to "audit and determine if repairs are needed", after run 8 on 0.3.14 scored below run 7 on 0.3.13. Claude reported the findings below and asked whether to make the skill fixes as 0.3.15 on a new branch with a pull request, without merging or installing it. At 11:54 ET the owner answered "yes".

## Audit

- **Target:** 0.3.14 on `main` at `b41a237db13ad4ebc8fcf4ea97ca3265ac3e0617`, fingerprint `16c9d89b`. Read-only.
- **Independence:** none claimed. Claude ran the audit in the session that built 0.3.0 to 0.3.7. The judges of the runs are also Claude agents.
- **Method:** the scores were recounted from `evals/results.json`. One script applied the same text checks to the saved answers of runs 5 to 8. The skill was not run and the judges' verdicts were not graded again.

### Why run 8 scored lower

Judgment: mostly stricter and uneven grading. Basis (Verified, 2026-12-29, counted from `evals/runs/`):

| Measure | Run 5 | Run 6 | Run 7 | Run 8 |
|---|---|---|---|---|
| Critical cases failed, as graded | 5 of 81 | 7 of 82 | 6 of 82 | 15 of 82 |
| First mentions of a real case without the citator sentence | 3 of 76 | 8 of 75 | 21 of 76 | 21 of 73 |
| Answers with that omission that passed | 1 | 5 | 6 | 6 |

The omission was about the same in runs 7 and 8 (28% and 29% of first mentions); the grading changed (`evals/results.md`, run 8 "Limits"). Limits of the comparison: it matches text, the script is not stored in this repository, each run used new inputs, and there was one run of each version.

### Findings

| ID | Severity | Finding | Disposition |
|---|---|---|---|
| F-1 | Medium | The topic file gave the premises rule as "Superior knowledge" with two case names. In run 8, answer E7 said the plaintiff need not first prove the owner's knowledge | Repaired in 0.3.15 |
| F-2 | Medium where a derivative claim is at issue | The HB 1185 entry said "derivative standing revised" and no more. In run 8, answer T54 said the reference stated no change | Repaired in 0.3.15 |
| F-3 | Medium | Every critical case must pass in one run, and a missing label fails a critical case. At the critical pass rates of runs 5 to 7 (91.5% to 93.8%), the chance of all 82 passing in one run is 0.07% to 0.54% (Estimate, treating cases as independent) | Owner decision, B-242 |
| F-4 | Medium | `SKILL.md` grew from 4,245 words (0.3.6) to 7,927 (0.3.14), with no size limit, while omission of the citator sentence rose. The link is a correlation | Owner decision, B-242 |
| F-5 | Medium | The judges' and executors' instructions are not saved with a run, and the model identifier is not recorded, so scores of two runs cannot be compared reliably | Owner decision, B-242 |
| F-6 | Low | `SKILL.md` did not give run 8's result | Repaired in 0.3.15 |
| F-7 | Low | Case T3 required repeating a lookup-history detail from register row C18 | Repaired in 0.3.15 |

## Changes

See `references/changes-from-v2.8.md`, "0.3.15". Two entries of law were completed (F-1, F-2). No other statement of law was changed.

## Sources read

- **HB 1185 (2026), Act 460.** Verified, 2026-12-29: the act as passed was downloaded from the General Assembly's site (document 248645). Its SHA-256 begins `f32612be1622`, the same as the copy recorded on 2026-12-22. Sections 4, 5, 13, 16 and 21 were read with struck and underlined text marked by `sources/research/2026-12-22-verification-tools/act_markup.py`, and page 4 (§ 14-2-741) was also read as an image. New register rows S94 to S96.
- ***Robinson v. Kroger Co.*, 268 Ga. 735, 746-749 (1997).** Source-reported, 2026-12-29: passages read through a research connector (Descrybe). The two-part test and the order of proof are at 748-749. Existing register rows C06 and C35 already record passages read on 2026-12-22 from public copies. No register row for either case was changed.

## Review

Builder review only; it is not independent (PROTOCOLS.md P-03). No separate reviewer was started.

## Not done

- No evaluation run, no citator run, and no attorney confirmation of the law.
- 0.3.15 is not evaluated and not installed. The owner approved installing 0.3.14 on 2026-12-29 (decision 0057, on the branch of PR #182). That approval does not cover 0.3.15.
- `catalog.json` `installed_in` is unchanged, because PR #182 edits that entry.
- F-3 to F-5 are not acted on.
