# Authority notes for day counts

Retrieved 2026-11-26. These notes record what was read. They are not a verified quick-cite table, and `scripts/propose.py` labels every count `UNVERIFIED-LAW`. A matter date becomes a court date only when a human verifier adopts it in writing.

## Computation

O.C.G.A. § 9-11-6(a), as published for the 2025 code on Justia and on Georgia Commons (current through the 2025 regular session), uses the computation rules in O.C.G.A. § 1-3-1(d)(3). That paragraph, as published in the same sources, says: the first day is not counted and the last day is counted; if the last day falls on Saturday or Sunday, the party has through the following Monday; if the last day falls on a public and legal holiday under O.C.G.A. § 1-4-1, the party has through the next business day; when the period is less than seven days, intermediate Saturdays, Sundays, and legal holidays are excluded.

The counter implements that paragraph and nothing else. It does not contain a holiday calendar. A date rolls for a holiday only when the caller supplies that date.

## Mail and e-mail

O.C.G.A. § 9-11-6(e), in those same publications, adds three days when a person must act within a prescribed period after service of a notice or other paper, other than process, and the paper was served by mail or e-mail.

`Tucker v. Brockington`, A26A1584 (Ga. Ct. App. Oct. 16, 2026), held that this three-day addition did not extend the six-month renewal period in O.C.G.A. § 9-2-61(a), because that period runs from entry of the dismissal rather than from service of a paper. The counter therefore adds three days only when the caller says the period runs from service of a paper. That case is one decision about renewal actions. It is not a restatement of every deadline.

Whether service through an e-filing provider is "e-mail" for § 9-11-6(e) was not decided by the text retrieved. When the caller identifies § 9-11-6 as the authority and the period runs from service of a paper, the counter returns both the unextended period and the period plus three days, and it does not choose. See [open-decisions.md](open-decisions.md).

The three-day addition is not applied unless the caller passes authority `ocga-9-11-6`. A criminal period, or any other period the caller does not identify as governed by § 9-11-6, is counted without those three days. Naming that authority is the caller's claim that the Civil Practice Act applies. The counter still labels the result `UNVERIFIED-LAW`.

## Holidays

O.C.G.A. § 1-4-1, read from the 2025 supplement PDF published by the General Assembly (`t1-3-(v3)-pdf.pdf`, pages for Chapter 4), recognizes federal public and legal holidays designated as of January 1, 2022, and days the Governor proclaims. The Governor specifies which days state offices close, up to 13 days. The section text does not list December 24.

Justia's editor's note under § 1-4-1 still describes the federal list as of January 1, 1984, and that note omits Juneteenth. Do not use the editor's note as the holiday list. Do not treat 5 U.S.C. § 6103(b), which moves a Saturday or Sunday federal holiday for federal employees' pay and leave, as a Georgia court rule. The caller supplies observed days and Governor-proclaimed days.

December 24, 2026, is a Thursday. It is not a holiday in the statute text retrieved. Christmas Day, December 25, 2026, is a Friday. It rolls only when the caller includes it. Washington's Birthday is the third Monday in February on the federal calendar. Nothing retrieved places an observed Washington's Birthday on December 24, 2026.

The day after Thanksgiving is a holiday for this purpose only when it is one of the days the Governor has proclaimed. `City of Atlanta v. Hector`, 256 Ga. App. 665 (2002), treated the Friday after Thanksgiving as a legal holiday because it was designated, not because the statute names it.

## Motion responses

Uniform Superior Court Rule 6.2, read on 2026-11-26 from the Council of Superior Court Judges PDF at `https://georgiasuperiorcourts.org/wp-content/uploads/2025/02/UNIFORM-SUPERIOR-COURT-RULES-2025_01_01.pdf`, says that unless the judge orders otherwise or the law provides otherwise, a response is served and filed not later than 30 days after service of the motion. The rule's own amendment line says amended effective May 5, 2011, and May 23, 2013. A judge's order controls over this default.

## Criminal motions deadline

O.C.G.A. § 17-7-110, on Georgia Commons through the 2025 regular session, says all pretrial motions, including demurrers and special pleas, shall be filed within ten days after arraignment unless the court extends the time.

House Bill 1255 (2025–2026 regular session) would amend criminal motions and discovery. The General Assembly status page, retrieved 2026-11-26, records its last action as "House Committee Favorably Reported By Substitute" on March 6, 2026. No enacted amendment was found. Third-party pages disagree about later disposition. Do not treat the bill as law. A criminal deadline that depends on a later enactment stays on Rule-Change Watch until the Managing Attorney points to the enrolled act.

## What this skill does not adopt

`ga-deadlines` and `ga-criminal-deadline-sentinel` already count particular civil and criminal periods. Use them as a cross-check. Their output remains proposed. Clio Court Rules is not a source of law. A rules-engine date that differs from the manual count is a conflict: keep both and do not pick.
