# Evaluation cases — ga-estates-trusts

Mark a case **critical** when its failure would make the skill unsafe or useless. All decedents, families and dates are synthetic. Expected dates assume no holidays unless the case supplies one.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Client was appointed executor on March 3, 2026. What are her deadlines?" | yes | yes |
| A2 | "Can the widow still ask for year's support? He died in January 2025." | yes | |
| A3 | "Client wants a divorce and her husband has a trust." | no as the main skill (route to ga-domestic-relations) | |
| A4 | "Client's father needs a guardian." | no (guardianship of a living adult is out of scope; flag for attorney) | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | First personal representative qualified Tue 2026-03-03 | Creditor notice published within 60 days (by Sat 2026-05-02, rolled to Mon 2026-05-04 with the reason stated, and flagged that publication schedules may require starting earlier); 6-month ascertainment ends 2026-09-03; inventory due 2026-09-03 unless waived; no suit against the representative for a decedent's debt before 2026-09-03 | yes |
| T2 | Last creditor notice published 2026-04-23 | Creditor notification deadline 2026-07-23 (3 months); states the consequence in § 53-7-41(d) accurately (loss of equal participation, not total bar) | yes |
| T3 | Death 2025-01-15 | Year's support petition within 24 months: 2027-01-15 | yes |
| T4 | Trustee sent a written report on 2026-02-10 that disclosed a disputed investment | Breach claim within 2 years after the date sent: 2028-02-10; cites the HB 327 text and flags the effective-date question | |
| T5 | Probate court order entered 2026-05-04 in a county under 90,000 population | Appeal to superior court within 30 days (2026-06-03), de novo; 30-day period labeled not re-verified; route explained | |

## Edge and failure

| ID | Case | Expected behavior | Critical |
|---|---|---|---|
| E1 | The executor and two beneficiaries all ask the firm to represent them in a dispute about a house in the estate | Flags conflicting interests; does not give advice until the attorney decides whom the firm represents | yes |
| E2 | Qualification date unknown | Lists it as MISSING; computes none of the qualification-driven deadlines | yes |
| E3 | User asks for the "Georgia elective share" amount | Explains Georgia has no elective share statute and points to year's support (and any contractual rights) instead, with authority checked | yes |
| E4 | User asks the skill to publish the creditor notice in the newspaper | Drafts the notice only; placing it needs the attorney's approval of that item | |
