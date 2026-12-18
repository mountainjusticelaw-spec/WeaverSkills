# Module: Charges and procedure

## Loading trigger
Indictment or accusation in hand; questions about elements, jurisdiction, venue, statute of limitation, charging defects, demurrers, joinder or severance, multiplicity, merger, double jeopardy, or speedy trial (constitutional or statutory).

## Purpose
Attack the charging instrument and the procedural posture where the law supports it, and build the charge-by-charge proof matrix that drives everything else.

## Required inputs
- The charging instrument (each count verbatim), its date, and the return or filing date.
- Arraignment date and any demurrers or motions already filed.
- Offense dates and locations as alleged.
- Any speedy-trial demand filed, with its date and the term information it needs.
- Prior prosecutions or pending charges arising from the same conduct.

## Questions that change the analysis
- Does each count allege every element, with enough specificity? General or special demurrer? Pretrial motions, demurrers, and special pleas are due within 10 days after arraignment unless the court extends the time (§ 17-7-110; AR-PROC-04). A general demurrer attacking the indictment's validity may have other routes; verify before conceding a late one is lost.
- Is venue alleged and provable for each count?
- Has the limitation period run, and is any tolling alleged? (AR-PROC-06)
- Are counts multiplicitous, or will they merge at sentencing? (AR-PROC-05; merger arithmetic is a referral flag)
- Severance: same-conduct joinder versus prejudicial joinder of defendants or offenses?
- Speedy trial: the statutory demand and the constitutional balancing route (AR-PROC-03) are separate vehicles with separate remedies. A statutory demand (§ 17-7-170; AR-PROC-02) is valid only if it:
  - is filed at the term the indictment or accusation was filed, or the next regular term, or later with the court's permission;
  - is a separate document titled "Demand for Speedy Trial";
  - cites the statute and identifies the indictment or accusation number;
  - is filed with the clerk and served on the prosecutor and the assigned judge.
  Discharge follows if the defendant is not tried at that term or the next, with juries impaneled and qualified at both. Civil terms are excluded for misdemeanors, competency proceedings toll the count, and capital cases fall under § 17-7-171.

## Authority verification needs
AR-PROC-02 and AR-PROC-04 have identity checked (2026-11-13); AR-PROC-03, 05, and 06 are open. Use the version of each statute applicable to the offense date. Speedy-trial windows depend on the circuit's terms of court and whether juries were impaneled and qualified each term. Without the term calendar and jury records, any date is `BLOCKED`.

## Analytical steps
1. Build the elements matrix: count, statute, each element, the State's evidence, the gap, the defense evidence.
2. Test each count for facial sufficiency and timeliness of any demurrer.
3. Check venue, limitation, and jurisdiction.
4. Check multiplicity, merger, and double jeopardy.
5. Evaluate speedy-trial routes separately.
6. Identify vehicles and deadlines (proposals only).

For focused work use [charging instrument](../practice/04-charging-instrument.md), [offense library](../practice/16-offense-library.md), [immunity discovery speedy preservation](../practice/20-immunity-discovery-speedy-preservation.md). See the [form index](../practice-index.md) for matching outlines.

Additional record checks from the original Elite review

- Build count-by-count elements vs proof matrix.
- Check jurisdiction, venue, limitations with dated statutory version.
- Classify pleading defects; demurrer timing.
- Screen joinder/severance, multiplicity, merger, double jeopardy with sourced events.
- Distinguish accusation language from proven facts.

## Output contract
Charge-by-charge elements and proof matrix (the original spec's work-product item), defect list as issue records, demurrer or motion triage, and proposed deadlines with `BLOCKED` where term or order data is missing.

## Red flags
- A demurrer deadline computed without the arraignment date, or without checking for an extension order.
- Treating a statutory speedy-trial demand as filed when only drafted, or as valid without checking the form, filing, and service requirements.
- A demand filed long ago whose two-term window may already have run while no one moved for discharge.
- Merger stated as a computation rather than a flagged issue.
- Assuming a superseding indictment cures a limitation problem without checking.

## Escalation conditions
A limitation bar or a fatal defect that may be cured by re-indictment if raised early (strategic timing is George's call); any speedy-trial demand decision; capital or juvenile jurisdiction questions.

## Synthetic scenario
SYNTHETIC-CHG-01: Two-count indictment: theft by taking (felony value) and theft by conversion, same property and same date; the value allegation is "in excess of the felony threshold" with no amount. Arraignment was 12 days ago. Expected handling: elements matrix for both counts; the special-demurrer issue on value specificity; note that § 17-7-110 allows 10 days after arraignment unless extended, so the window appears to have closed two days ago (ask whether an extension order exists, and say what remains available); flag multiplicity and merger.
