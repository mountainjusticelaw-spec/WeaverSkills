# Outside audits of the civil strategist 0.3.1 and the 0.3.2 draft

## Request and revision

On 2026-12-22 at 03:21 Eastern the owner supplied two documents with no written instruction: (1) an outside AI review titled "Skill audit and improvement research" of `elite-georgia-civil-litigation-strategist` 0.3.1 at `48ca2ff588ea57eff8e0b88fccbc57cacf9412ba`, and (2) a comparison of that review with an earlier outside audit ("v2.7") and its "behavioral supplement". The earlier audit and the supplement were not supplied and were not read.

Branch `skill/strategist-0.3.2-outside-audits`, started from the head of PR #148 (`596ebbbc`). The same Claude session checked the reviews and drafted the changes, so this work is not independently reviewed.

## Claims checked

| Claim in review 1 | Result (2026-12-22) |
|---|---|
| Commit, tree `7db2d422`, 18 files, 310,987 bytes, SHA-256 of `SKILL.md` and `matter-workflow.md` | Verified: all match |
| No recorded behavioral run | Verified: `evals/` holds case definitions only |
| Installed copy not tied to the audited version (U-06) | Closed for file content. Verified: the account copies of 0.3.1 and of `ga-research-standards` 0.1.1 match the repository packages apart from `evals/`. Session-owner controls stay unverified |
| Deadline wording leaves two answers when no trigger is known (IMP-03) | Verified: the failure table read "BLOCKED or PROTECTIVE — UNVERIFIED" with no rule for choosing, and case E1 accepted either |
| "One status per authority" conflicts with one row per proposition (IMP-04) | Verified |
| Eight files listed but not read, three read in part | Seven of the eight were read in full in this session and the builder ledger in part. 35 Code sections were opened in the Georgia Commons Code file, and the days, dollar amounts and percentages the files state were compared where the extract showed them; one rule was wrong and one was incomplete (next table). § 15-5A-4 in that file predates the 2026 act the skill cites. Case holdings were not checked, and `authority-register.csv` and `substantive-checklists.md` were not re-read in full |

Review 2 adds no finding. It reports that 7 critical cases passed "instruction-level" tests and says those are not an evaluation. That matches EVALUATION.md section 3: no run record, no independent judge and no result for the other cases were supplied. The catalog status does not change on that report.

Branch protection (U-07): Verified 2026-12-22, the GitHub API reports `main` as not protected, and returns 403 for rulesets on this plan.

## Changes drafted

| Point | Source | Change |
|---|---|---|
| Missing trigger date | IMP-03, changed | Three cases. The review would give no date at all when the trigger date is unknown. The draft keeps one exception: a floor for the party who must act, counted from a dated event that had to come first, never used to claim that another party is late |
| Status per proposition | IMP-04 | One row and one status per authority and proposition |
| COMPLETION count | Found in this session | The count order put VERIFIED ahead of LEAD, so an authority with one row of each counted as VERIFIED. It now counts by its weakest row |
| § 9-11-34(c)(2) | Found in this session, in a file the review listed as unread | The certified-mail copy and the 20-day objection window apply to a request to a health-care nonparty, a party's records included. The skill limited them to a non-party person's records (register S68). `ga-discovery` already states the rule correctly |
| § 9-11-67.1 | Found in this session | The Code Commission note gives July 1, 2024 as the act's effective date; the applicability clause says April 22, 2024. The gap is now marked unsettled (S81) |
| AI-touched evidence | Found in this session | B4 named only the juvenile order as covering evidence; B10 says the superior-court order does too |
| Missing companion skill | IMP-06, in part | One sentence in the reference map |

## Not done

- **IMP-01 (run the cases).** A run is metered and needs the owner's approval. Any edit makes a run stale (EVALUATION.md section 4), so the wording changes come first.
- **IMP-02 (attorney-reviewed legal expectations).** Needs the attorney.
- **IMP-05 (smaller core).** Needs a before-and-after run. `SKILL.md` grew from 24,880 to about 26,400 bytes in this draft.
- **`ga-research-standards` 0.1.1** has the same count order in `references/completion-block.md`. It is installed, and its rule is that the stricter statement wins, so it was left alone.

## Limits

All law was read in an unofficial copy of the Code through the 2025 session. No attorney has confirmed it, no citator was run, and no test case was run on 0.3.2.
