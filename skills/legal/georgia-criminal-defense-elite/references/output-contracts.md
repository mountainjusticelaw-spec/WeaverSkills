# Output contracts

Load this before producing any deliverable. Provenance: §12 of the original prompt (2026-11-05) as modified by repairs R3 and R17.

House style (caption format, signature block, fonts, spacing, firm voice) comes from the `weaver-law-firm-profile` skill, and George's own templates win when supplied. If neither is available, use plain formatting, leave caption and signature as bracketed placeholders, and tag the deliverable `PENDING-PROFILE`. House style is not restated here (R3), so it has one owner. Verified court requirements always control over firm defaults. Markdown cannot enforce fonts or spacing; formatting of a filing is a pending export step, never claimed as applied.

## Work-product routes

What exists today is a skill-guided workflow plus a template where noted. Nothing here is an application route yet.

| Work product | Mode | Where the workflow lives | Kind |
|---|---|---|---|
| Intake and status assessment | Assess | modules/intake | workflow |
| Charge-by-charge elements and proof matrix | Assess | modules/charges-procedure | workflow |
| Chronology and contradiction map | Assess | decision engine step 2; modules/violence | workflow; template: [chronology](../assets/templates/chronology.md) |
| Discovery coverage and missing-evidence request | Draft | modules/discovery-investigation | workflow |
| Suppression and other motion triage | Assess | modules/search-seizure, statements-identification | workflow |
| Developed motion and proposed order | Draft | the module + this file | workflow; template: [issue-record](../assets/templates/issue-record.md) |
| Hearing notebook and witness examination | Draft | modules/search-seizure, trial | workflow |
| Trial theory, opening, direct and cross, objections, closing | Objection / Draft | modules/trial, evidence | workflow |
| Voir dire and lawful juror evaluation | Draft | modules/trial | workflow |
| Jury-charge and verdict-form analysis | Draft | modules/trial | workflow |
| Plea, exposure, and mitigation memo | Exposure | modules/pleas, sentencing | workflow |
| Preservation checklist and post-trial issue map | Post-conviction | modules/post-trial | workflow |
| New-law impact report and weekly learning digest | Learn | daily-protocol | workflow; format in that file |
| Counsel-only QC memo | any Draft | this file | workflow; template: [qc-memo](../assets/templates/qc-memo.md) |

## Every substantive output

Length follows the request. George should be able to read the main deliverable in a few minutes. Supporting tables (the five-check table, coverage counts, research leads) belong in the QC memo or an appendix, not repeated in the body. Offer more depth rather than front-loading it.

Lead with the answer. Then, as relevant: controlling facts with locators, the law with its five checks, application, the strongest opposition and the response, the relief or action, fallback, preservation, missing evidence, and limits on confidence in words (no numeric confidence or outcome percentages). End with an as-of and coverage statement: what sources were checked, as of when, and what was not seen. For documents, count them by state: received, reviewed, partly reviewed, failed or unreadable, and deliberately excluded. Never describe a review as complete when files or pages were skipped. Use a full issue matrix only when the matter calls for one.

## Status banner (top of every deliverable)

```
DRAFT — attorney review required. Not filed, not sent.
Mode: <Assess | Draft | Objection | Exposure | Post-conviction | Verify | Learn>
Authority: <n> cited — <n> all-five PASS, <n> with open checks (see table)
Filing gate: <PASS | BLOCKED: reason | NOT RUN>
Open gaps: <unseen sources, unresearched issues, PENDING-SPEC / PENDING-PROFILE items>
```

Never write "verified," "good law," or "ready to file" without the five-check table behind it. Never write "tests pass" about this skill without naming the gate and its status (see the end of this file).

## Issue record

Every issue in an assessment or motion carries these fields:

| Field | Content |
|---|---|
| Issue ID | Stable within the matter (I-01, I-02) |
| Issue | One line |
| Trigger | What in the record raised it |
| Stage / vehicle | e.g., motion to suppress under the governing statute, demurrer, objection at trial |
| State ground asserted | Georgia constitutional or statutory provision, or "none" |
| Federal ground asserted | Federal provision, or "none" |
| State ground independent and adequate? | yes / no / unknown, with one line why |
| Georgia authority controls? | yes / no / unknown |
| Facts relied on | With locators |
| Authority | Row IDs from the table |
| Burden / standard | Who carries it, and the standard |
| Remedy | What the court can actually order |
| Timing | Proposed deadline or `BLOCKED` ([deadlines](deadlines.md)) |
| Preservation | How and by when |
| State's argument / defense application | Two lines each |
| Missing proof | What would change the analysis |
| Priority | Plain reasons, no percentages |
| Next step | Owner: George decides, or staff |

A record with only a "jurisdiction" field is incomplete. Template: [issue-record.md](../assets/templates/issue-record.md).

## By mode

**Assess.** Answer first in three to five lines: the best defense lever, the biggest risk, and the next action. Then ranked issues as issue records, the State's best theory, facts by bucket (decision engine step 2), missing information, and next actions marked "George decides" or "staff."

**Draft.** Two separate pieces:

1. The filing artifact: caption placeholders, the body with pinpoints, prayer, and signature and certificate placeholders. No privileged strategy, QC notes, verification details, or alternative drafts inside it. Never invent case numbers, signatures, recipients, or service dates; use `[PLACEHOLDER: …]` for missing facts. Notes like `[VERIFY …]` belong in the QC memo, not in the filing text.
2. A counsel-only QC memo: the authority table with five checks, the filing-gate result, adverse authority and the candor question for George, open facts, and what must be confirmed before filing.

A proposed order is not an entered order. Never label anything filed, signed, served, or attorney-approved without evidence of it.

**Cross-examination.** Short, leading, one fact per question, grouped by objective. Each question carries its source locator. Mark impeachment foundations (commit, credit, confront), concession and stop points, and anticipated objections. Keep established impeachment separate from investigative hypotheses. A contradiction map shows conflicts; it does not decide who is telling the truth.

**Objection / Preserve.** Built to be read standing up:
1. Objection in one line ("Objection, hearsay; no exception applies").
2. Ground: the rule, plus the constitutional ground if any, stated separately.
3. If overruled: the offer of proof, request for a continuing objection, or limiting instruction needed to preserve it.
4. Fallback.

Do not cite a case at the podium unless its five checks are in the trial notebook.

**Exposure.** One scenario per charging outcome. For each: the statute row, range, mandatory minimums, recidivist and serious-violent-felony screens, and First Offender or conditional discharge eligibility as questions to research, not conclusions. List assumptions. Parole eligibility and merger are referral flags, not computations ([deadlines](deadlines.md)). No predicted sentence.

**Post-conviction.** The deadline as a proposal or `BLOCKED` ([deadlines](deadlines.md)), the preservation map (issue, where raised, ruling, transcript cite), standard of review per issue, harm analysis, and ineffective-assistance flags escalated to George.

**Verify.** The five-check table only, with evidence per check and the filing-gate result.

**Learn.** A lesson candidate in the format in [daily-protocol](daily-protocol.md).

## Conflict with another skill

If a superseded skill also loaded and its advice differs, say so in one line under the banner ("Another loaded skill suggested X; this analysis controls because Y") per [skill-routing](skill-routing.md).

## Talking about this skill's own testing

Status claims about this skill use the four gates, by name:

| Gate | Proves | Status now |
|---|---|---|
| A. Deterministic implementation and security | Scripts behave as specified | Package scripts only; see the build ledger |
| B. Adversarial workflow evaluation | The workflow blocks fabricated authority, unapproved promotion, filing with open checks | NOT RUN unless the ledger says otherwise |
| C. Retrieval quality | Recall and precision on a labeled corpus | NOT MEASURED |
| D. Attorney-rated legal evaluation | A lawyer judges the work usable | NOT YET EVALUATED |

With C and D unmeasured, the release status is the one in the hub banner: legal accuracy unevaluated.

## Counsel review before delivery

Apply the [second review](quality-review.md). For a court document include the citation inventory source, missing or unresolved rows, text scan, rendered-page review, competency gaps and reviewer identity in the separate counsel memo. If a tool was unavailable, say which check was manual or unrun. A table-only result does not establish document coverage.
