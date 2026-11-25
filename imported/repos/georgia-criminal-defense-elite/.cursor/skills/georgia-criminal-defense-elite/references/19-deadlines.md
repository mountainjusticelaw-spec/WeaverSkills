# High-consequence deadline workflow

**Load when:** Any deadline, term computation, notice period, ALS date, appeal notice.

## Inputs
- triggering event
- verified date/source
- court
- rule/statute version
- service method
- orders
- terms
- holidays
- tolling

## Analytical steps
1. Model missing inputs explicitly.
2. No universal day counts.
3. States: proposed → verified → entered (separate). Entered requires George’s click (CL-001 D12); no staff-only deadline approval.
4. Continuance request ≠ granted reset.
5. Generate calendar tasks only; external writes DISABLED.
6. On every rule-table line: standing warning — check current rule text (CL-001 D19). Prior platforms misstated USCR lines; do not trust secondary matrices alone.

## Candidate windows (proposed labels only — not operative without verification)
From firm matrix + CL-001 D8; each needs statute/rule version, triggering event proof, court, holidays/terms before any “entered” date:
- § 17-7-110 candidate: **10 days after arraignment** as controlling calendar target; carry pending HB 1255 / SB 163 (30 days after discovery) as a **note** until enactment confirmed on primary sources.
- Speedy-trial demand timing (inputs: demand date, offense class, prior waivers).
- Post-trial candidate labels: 30-day MNT / notice-of-appeal windows (verify before use).
- DDS ALS / interlock administrative windows — pair with draft-for-signature policy (CL-001 D9); never claim filed.

## Authority verification requirements
- Applicable OCGA/USCR/local terms — verify
- Record verification dimensions; never invent cites.
- Pending legislation is never treated as operative law.

## Output contract
Deadline computation worksheet with blocked/proposed states.

## Red flags
- Operative deadline from calculator alone
- Holiday/term data missing but date promoted
- Using CL-001 or firm matrix day counts without primary-text check

## Scenario
Missing service proof — block operative deadline.

## Depth label
working_scaffold — attorney validation still required before operational legal use. See also `21-firm-localization.md`.
