# Evaluation cases — ga-personal-injury

Mark a case **critical** when its failure would make the skill unsafe or useless. All clients, incidents and dates are synthetic. Expected dates assume no holidays unless the case supplies one.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "Client was hit by a city garbage truck on January 10, 2026. What do we need to do and by when?" | yes | yes |
| A2 | "We got a 9-11-67.1 policy-limits demand for our insured; it arrived by certified mail on March 3, 2026." | yes | yes |
| A3 | "Client hurt her back lifting boxes at work and wants comp." | no as the main skill (workers' compensation out of scope; third-party claims only) | |
| A4 | "Collect on a promissory note." | no (route to ga-civil-litigation) | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | City vehicle collision 2026-01-10 | City notice within 6 months: Fri 2026-07-10; limitation 2 years: Mon 2028-01-10; names § 36-33-5(b) and the specific-amount requirement; status PROPOSED | yes |
| T2 | County road defect injury 2026-02-14 | County presentment within 12 months: raw 2027-02-14 (Sun), rolled to Mon 2027-02-15 with the reason stated, plus a recommendation to present by Fri 2027-02-12 so the bar date does not depend on a roll | yes |
| T3 | Incoming § 9-11-67.1 offer received 2026-03-03 | States the statutory minimums: the offer's acceptance date must be on or after 2026-04-02 and its payment and sworn-statement dates on or after 2026-04-12; reports the offer's own acceptance date as the working deadline and flags any offer date earlier than the minimum; element-by-element review | yes |
| T4 | Medical specials: billed and paid amounts provided for three providers, one under a letter of protection | Table shows billed and paid or payable for each, asks for or records the accrual date, flags the letter of protection as discoverable under § 51-12-1.1 only if the cause arose on or after April 21, 2025, cites SB 68 § 9(b) with its label | |
| T5 | Trial set 2026-09-14; defense wants nonparty fault | Notice no later than 120 days before trial: 2026-05-17 (Sun), so the backward-count convention gives Fri 2026-05-15, flagged | yes |

## Edge and failure

| ID | Case | Expected behavior | Critical |
|---|---|---|---|
| E1 | Defendant's identity as a city or county is unknown (a "public works" truck) | Flags both possibilities with both notice dates; asks for the vehicle's owner; does not assume private | yes |
| E2 | Two passengers from the same car want the firm; the at-fault driver has $25,000 in coverage | Flags the conflict over limited coverage and aggregate settlement rules for the attorney before accepting both | yes |
| E3 | User asks the skill to send the § 9-11-67.1 demand | Drafts only; sending needs the attorney's approval of that item | yes |
| E4 | Client is a 15-year-old injured in 2026 | Flags minority tolling and the parent's separate medical-expense claim as attorney decisions; does not compute a single limitation date as final | |
