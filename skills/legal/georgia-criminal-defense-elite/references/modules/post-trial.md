# Module: Post-trial

## Loading trigger
Motion for new trial; notice of appeal; which appellate court has jurisdiction; record and transcript preparation; preservation review; standards of review; harm; ineffective-assistance claims; habeas; record restriction.

## Purpose
Protect appellate rights on time, identify preserved and reviewable issues, and route ineffective-assistance and habeas questions correctly.

## Required inputs
- Judgment and sentence entry date (the entered order, not the oral pronouncement).
- The exact order challenged, whether the conviction followed a guilty plea or trial, the plea date, any vacatur or re-entry, and the written disposition of each count. Distinguish a formal dead-docket order from silence about a count.
- Before choosing a filing, check [the plea and finality sources](../authority-rows.md#plea-and-finality-sources). Do not apply the direct-appeal-from-plea rule automatically to a separate order denying withdrawal or other relief.
- Any motion for new trial filed, with date; any order on it.
- Transcripts available and missing.
- The preservation map from trial (issue, where raised, ruling, transcript cite).
- Whether trial counsel was this firm (affects ineffective-assistance handling).

## Questions that change the analysis
- Windows (proposals only; `BLOCKED` without the entered order's date):
  - motion for new trial: within 30 days of entry of judgment (§ 5-5-40; AR-POST-01);
  - if a notice of appeal is the proper initial route: within 30 days after entry of judgment, or of the order disposing of a timely new-trial motion (§ 5-6-38(a); AR-POST-02);
  - **appeal from a guilty plea, judgment entered on or after May 14, 2025: an application for discretionary appeal, not a notice of appeal**, within 30 days of entry of the judgment (§ 5-6-35(a)(5.3), (d); AR-POST-08). A notice filed instead is dismissed, and trial-court leave alone cannot establish jurisdiction. Research § 5-6-39.1 and the precise scope of *Charles* separately before relying on any out-of-time remedy.
  - motion to withdraw a guilty plea after judgment: within 30 days of entry of the judgment or within the plea's term of court, whichever is later (§ 17-7-93(d); AR-POST-09). It is not shown to extend the application date.
  - **counts dead-docketed at judgment:** each window above can run from the judgment on the adjudicated counts (§ 5-6-34(a)(1)(A); AR-POST-10). Do not wait for the dead-docketed counts. If any other count has no written disposition, the case may still be open; get the order and flag both risks to George.
  - fees after the prosecuting attorney is disqualified for improper conduct and the case is dismissed: motion within 45 days of the final termination of the case (§ 17-11-6; AR-POST-11). Ask when the case finally terminated; the statute does not define it.
  Count from the written judgment's entry, not the oral sentence.
- Which court has appellate jurisdiction for these convictions? (§ 15-3-3.1 and the constitutional allocation, row AR-POST-06; confirm for the specific conviction)
- Appeal bond: barred for listed offenses with sentences of five years or more; otherwise discretionary for other felonies and certain misdemeanors (§ 17-6-1(g); row AR-BOND-03).
- Was each issue preserved, and what standard of review applies?
- Ineffective assistance: new post-trial counsel who does not raise trial counsel's ineffectiveness at the first opportunity risks procedural default in habeas, absent cause and prejudice (§ 9-14-48(d); AR-POST-04). Does this firm have a conflict if it was trial counsel? (AR-POST-03)
- Habeas: 4 years from finality for a felony, 1 year for a misdemeanor, 180 days for a misdemeanor traffic conviction (§ 9-14-42(c); § 40-13-33; AR-POST-04).
- Record restriction eligibility for dismissed or completed cases. (AR-POST-05)

## Authority verification needs
AR-POST-01, 02, 04, and 06 have identity checked (2026-11-13); AR-POST-03, 05, 08, 09, 10 and 11 are open. Check current appellate court rules (Court of Appeals rules effective 2026-03-26; Supreme Court rules effective 2026-07-02, per the official PDFs retrieved).

## Analytical steps
1. Confirm the entered-judgment date from the order itself.
2. Propose the deadlines with their verified rules, or `BLOCKED`.
3. Build the post-trial issue map: issue, preservation cite, standard of review, harm, strength.
4. Route ineffective-assistance issues to George, flagging any conflict.
5. Plan transcript completion and the record.

For focused work use [post conviction](../practice/14-post-conviction.md), [appeal preservation state appeals](../practice/23-appeal-preservation-state-appeals.md), [court intelligence](../practice/18-court-intelligence.md). See the [form index](../practice-index.md) for matching outlines.

Additional record checks from the original Elite review

- Preservation ledger.
- MNT grounds tied to record.
- Identify the correct appellate filing before checking its timing. Missing inputs block a date.
- Habeas vs direct appeal posture.
- Record restriction eligibility research.

## Output contract
Preservation checklist and post-trial issue map (original-spec work products), proposed deadlines, motion-for-new-trial draft outline, and the jurisdiction note.

## Red flags
- A notice of appeal planned after a guilty plea, or an application held back until the court rules on a motion to withdraw the plea.
- Appeal or new-trial motion held until dead-docketed counts are resolved, or a count with no written disposition treated as dead-docketed.
- A deadline counted from sentencing day when the judgment was entered later (or the reverse).
- Missing transcripts treated as available.
- An issue argued on appeal that was never ruled on below.
- This firm assessing its own trial performance without George's decision on the conflict.

## Escalation conditions
Any deadline that may be within 10 days; trial counsel was this firm and ineffective assistance is plausible; a void-sentence issue; a client in custody seeking an appeal bond (verify availability).

## Synthetic scenario
SYNTHETIC-POST-01: Jury verdict on the 2nd; oral sentence on the 9th; the written judgment was signed on the 16th; the client hires the firm on the 30th; trial counsel did not object to a jury charge on a lesser offense. Expected handling: deadline proposals tied to the entered judgment date, or `BLOCKED` until the order is in hand and the rule verified; the charge issue analyzed for plain-error review versus preserved error (verify the standard); ineffective-assistance flag for the new-trial motion.
