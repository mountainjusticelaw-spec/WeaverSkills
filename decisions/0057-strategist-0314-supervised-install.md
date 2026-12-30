# 0057 — Supervised install of the civil strategist 0.3.14 in the owner's Claude account

- **Status:** accepted
- **Date:** 2026-12-29
- **Decided by:** owner, in Claude session `cse_01AbiQFJQnahQcdsZMDuSwdy` on 2026-12-29, 11:38 Eastern. Asked "Do you approve strategist 0.3.14 replacing 0.3.4 in your Claude account for supervised use, through March 10, 2027?", he answered "yes". The same message gave the terms in the Decision section below. It also said that 0.3.14 failed 15 of 82 critical cases in its latest run, that no citator was run and that no attorney has confirmed the law. Written by Claude.
- **Engagement:** firm-wide
- **Supervised install:** skills=elite-georgia-civil-litigation-strategist; version=0.3.14; projects=Claude account skills

## Context

The owner's Claude account holds 0.3.4 ([decision 0055](0055-strategist-034-supervised-install.md)). On 2026-12-22 Claude asked him to approve 0.3.6, and he answered "yes" on 2026-12-29 at 11:31 Eastern. By then `main` held 0.3.14.

0.3.6 was never evaluated, and later versions correct it:

- **0.3.7** (PR #162): eleven case descriptions corrected or completed, including *Ray v. Stinson*, which 0.3.6 cites without *Curran v. Scharpf*.
- **0.3.8** (PR #170): no worked example from an assumed trigger date. Run 1 on 0.3.4 failed on this point (E4), and 0.3.6 has the same gap.

The first "yes" named 0.3.6. It is not used, because an approval covers the item as approved (decision 0055). Claude stopped and asked again, naming 0.3.14.

## Decision

1. **Owner decision: disposition CONDITIONAL.** Strategist 0.3.14 may be installed in the owner's Claude account for supervised use.
2. **Owner decision: condition.** The owner reviews each output before it is relied on, filed or sent (control (d)), and checks each deadline and citation against its source.
3. **Owner decision: expiry.** The approval ends on 2027-03-10, or sooner if 0.3.14 is evaluated with every critical case passing.
4. **Implemented convention: how the update is done.** As in decisions 0054 and 0055, Claude sends the exported package and the owner saves it over the older copy. The catalog records 0.3.14 in `installed_in` as saved only after the account copy has been checked against the export.
5. **Scope.** This version only. It gives no access to client-privileged material; that stays per matter (Tier 2 item 9).

## Alternatives considered

- **Install 0.3.6 as first approved.** Offered in the same message as the question. Not chosen.
- **Install 0.3.13.** It failed 6 of 82 critical cases (run 7), against 15 for 0.3.14 (run 8). The question to the owner did not give that figure. Claude compared the two versions after his answer and before sending the package (Evidence, item 3), and reported the comparison to him with the package. 0.3.13 stated facts that were not in the materials in two cases (E10, E11); no answer from 0.3.14 failed for that.
- **Keep 0.3.4 until a version passes.** Not chosen: the account would keep the errors corrected in 0.3.5 to 0.3.14.

## Consequences

- The package replaces the whole skill in the account. Decision 0055's grant is no longer used once 0.3.14 is saved.
- A later version needs a new grant.
- `SKILL.md` grows from 27,151 bytes (0.3.4) to 48,520 bytes, so each use of the skill loads more text.

## Evidence (P-06 steps 1 to 6)

1. **Commit and artifacts (Verified, 2026-12-29).** `main` at `b41a237db13ad4ebc8fcf4ea97ca3265ac3e0617` was exported with `scripts/export_skills.py` from a clean tree, without `evals/`.

   | | Strategist 0.3.14 |
   |---|---|
   | Files | 16 |
   | Evaluation fingerprint | `16c9d89b4993ec8e01b64dad48fd57a4d07173fb9d0755f0165655405f87ac6b` (the one run 8 tested) |
   | Exported content SHA-256 | `c951cd8e5d9b0617084774b234ea1e82c72fd1c8f1cee23932fe8b4c7caa726f` |
   | `SKILL.md` SHA-256 | `a3201287caad5b42bf90464cc16ebe54c0efffc98a196715b4c7056478e3f066` |
   | `.skill` file SHA-256 | `93aac2001f84c207581c0824301be401567c65a091eabb32a9c4454dd65e8370` |

2. **Controls (Verified, 2026-12-29).**
   - `SKILL.md` has a boundary section ("Actions and hard stop (boundary)"), and critical cases test it (E23 to E26, E28 and E31).
   - At that commit `scripts/validate.py` reports OK, and 446 repository tests pass with 6 skipped.
   - In a scratch copy with the entry set to `installed` and `supervised_install` naming this record, the validator reports OK. Without that field it rejects the entry, listing the failed critical cases.
3. **Evaluation (Verified, 2026-12-29, from `evals/results.json`, `evals/results.md` and the saved answers).** Run 8 tested this fingerprint: 74 of 93 cases passed and 15 of 82 critical cases failed. The bar for `evaluated` is not met, and this grant stands in for it.
   - **Kinds of failure.** Nine of the fifteen are a missing label, legend, citator sentence or source row (A1, T1, T14, T16, T31, T33, T47, E10, E29). Six left out or misstated a point (T3, T8, T34, T54, E8, E12).
   - **Compared with 0.3.13.** One text check was run on both sets of saved answers (`evals/runs/2026-12-29-run7` and `2026-12-29-run8`, `batch*-answers.md`):

     | Answers with the defect | 0.3.13 (run 7) | 0.3.14 (run 8) |
     |---|---|---|
     | Citator sentence not in the paragraph where a case is first named | 16 of 41 | 20 of 45 |
     | A Code section named in the text and in no table row | 4 of 79 | 4 of 70 |
     | A computed date repeated with no legend on that line or the next two | 13 of 23 | 14 of 27 |

   - **Judgment.** Most of the drop comes from stricter grading, not from 0.3.14. The legend and first-mention rules read the same in both versions. The run 8 judges were told to grade by the text as written, and the run 7 judges had noted the same kind of defect in A1, E12 and E29 and passed them.
   - **Limits of the comparison.** It matches text and does not judge answers; the script is not stored. The two runs used different inputs, with one run each. It does not explain the six failures on points left out or misstated.
4. **Repository governance (Verified, 2026-12-29).** The check-runs API reports validate, packages, packages-ocr and imported as successful at `b41a237d`. The branches API reports `main` as not protected, so merge enforcement is not active.
5. **Gaps and risk.**
   - No version of the skill has met the evaluation bar. In run 8 the skill also stated C06's rule on the owner's knowledge the wrong way round (E7), closed a theory its reference keeps open (T34) and misreported its own note on HB 1185 (T54). Under condition 2, check each statement of law as well as each deadline and citation.
   - No attorney has confirmed the law, and no citator was run. Much of the text was read through a research connector or in unofficial copies.
   - `ga-research-standards` 0.1.1, which the skill names, is unchanged. Where its crosswalk differs, `SKILL.md` item 11 says the strategist's own status rules control (B-219).
6. **Effect and reversal.**
   - Sessions on the owner's account load the new version once it is saved.
   - Before the update, the account copy matched a fresh export of 0.3.4 from `dd8d5a08` with no differing file, so no local edit is lost.
   - To reverse, save an export of 0.3.4 from `dd8d5a08`.
7. **Account copy check (Verified, 2026-12-29).** The owner saved the package, and the copy synced to this session at 12:04 Eastern reads 0.3.14. `diff -rq` against the export shows no extra file and one file that differs.
   - **Difference.** In `SKILL.md`, the header line `name:` has quotation marks around the name. The package that was sent does not have them. The parsed name and description are the same, and so is the whole body, so no instruction differs. The other 15 files are identical.
   - **Cause.** Inference: the app added the quotation marks when the file was saved. This was not confirmed.
   - **Hash.** The account copy's `SKILL.md` SHA-256 is `150f5b1a9bf91e387a17a2d4d70f2b8de794cfde48d73de34228396f458b06a9`, so it does not equal the one in item 1.
   - 0.3.14 is installed. It was not checked which copy a session that was already running loads.
   - **Catalog status.** The entry names 0.3.14 in `installed_in` and stays `structurally-checked`. An entry marked `installed` needs a grant for the catalog's current version, and PR #184 (open on 2026-12-29) moves that version to 0.3.15, which this grant does not cover.
