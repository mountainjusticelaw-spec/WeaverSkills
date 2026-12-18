# Module: DUI and vehicle offenses

## Loading trigger
Any DUI charge or fact: impairment, per se alcohol concentration, drugs, refusal, breath or blood testing, implied consent, field sobriety, or vehicular homicide or serious injury by vehicle. When there is any DUI arrest, also load [als](als.md); the license track is separate.

## Purpose
Attack the stop, the arrest decision, the testing, and the proof of impairment, keeping Georgia and federal grounds separate. Breath refusal is the clearest case where the Georgia ground does more than the federal one. Blood refusal is not covered by that line.

## Required inputs
- Charged subsections (row AR-DUI-01).
- Video (dash and body camera) with timecodes; the report; which implied-consent notice was read, and how.
- Exactly what was requested and refused, with the words used and timecodes: a roadside preliminary breath screen, the state-administered breath test, blood, or urine.
- Test type, consent or warrant, timing, and results with lab paperwork.
- Prior DUI history (affects sentencing, ALS permit eligibility, and § 24-4-417 evidence).
- Crash and injury facts if vehicular homicide or serious injury is charged.

## Questions that change the analysis
- **Which notice, read how?** The current notices say a refusal of blood or urine testing may be offered at trial. They are read substantially, not verbatim (row AR-DUI-02). Was the correct notice read for the client's age and license type?
- **Breath refusal:** under Paragraph XVI as applied in Olevik and Elliott, evidence that the client refused the state breath test is inadmissible (rows AR-STATE-01, AR-STATE-02). Is the "refusal" actually a refusal of the state test after the notice, or a roadside preliminary-screen refusal or pre-arrest statement? Research that distinction; do not assume Elliott covers it.
- **Blood refusal:** State v. Dias (Ga. 2025) holds that Elliott and Paragraph XVI do not bar blood-refusal evidence. It left open whether admitting a refusal of a warrantless blood draw violates search-and-seizure protections. A concurrence urged that Rule 403 be decided first (row AR-STATE-03; read the opinion). The statute says refusal is admissible (§ 40-6-392(d); row AR-DUI-05). Available routes:
  - a Rule 403 objection (low probative value of refusing a warrantless search; unfair prejudice);
  - a preserved state and federal search-and-seizure challenge to using the refusal;
  - attacks on the advisement and on whether a refusal occurred.
- **Refusal opens prior DUIs:** after a refusal of the state test or of an adequate breath sample, the State may offer other DUIs to show knowledge, plan, or absence of mistake, or identity if the driver is disputed. It must give notice at least 10 days before trial (§ 24-4-417; row AR-DUI-04). Plan the in-limine and Rule 403 response early.
- **Blood draw:** warrant, valid consent, or exigency? (row AR-DUI-03)
- **Field sobriety:** were the tests administered as trained, and does the video match the report? (hand off to `ga-field-sobriety-evaluator`)
- **Vehicular homicide or serious injury:** what is the predicate offense, and is causation provable? (hand off to the crash specialists in [skill-routing](../skill-routing.md))

## Authority verification needs
AR-STATE-01 to 03, AR-DUI-02, 04, and 05 have identity checked (2026-11-13). AR-DUI-01 and 03 are still open. Read Dias in full before writing about blood refusal; the summary in this skill is a research lead, not the holding.

## Analytical steps
1. Timeline from first observation to testing, with timecodes.
2. Stop and arrest issues (load [search-seizure](search-seizure.md)).
3. Testing: which notice, consent or warrant, and the method and foundation for each result.
4. Refusal evidence: breath and blood analyzed separately; state and federal grounds separate; Rule 403 for blood.
5. § 24-4-417 exposure: what prior DUIs exist and how to limit them.
6. Impairment proof without the test: what remains for the State.
7. Motions: suppression, in limine on refusal and on prior DUIs, and on any test result.

For focused work use [dui traffic](../practice/10-dui-traffic.md), [suppression](../practice/07-suppression.md), [statements identification arrest competency](../practice/19-statements-identification-arrest-competency.md). See the [form index](../practice-index.md) for matching outlines.

Additional record checks from the original Elite review

- Elements per charged DUI theory.
- Stop → SFST → arrest → test chain. Audit the timing of detention and the administration of every field exercise.
- Implied consent/refusal: statutory version + admin consequences (separate).
- ALS deadlines ≠ criminal deadlines.
- Crash cases: causation, impairment proof, reconstruction / EDR interface (Mobley/EDR claims are research targets — verify holdings; never invent).
- ALS hearing requests / interlock elections: may **draft for signature** only after a decision memo; never state a submission was made (CL-001 D9). Practice defaults still `PENDING_OWNER_INPUT`.

## Output contract
DUI issue matrix (each issue with state and federal axes), motion drafts, an SFST and video discrepancy table with timecodes, a § 24-4-417 risk note, and confirmation that the ALS track was opened.

## Red flags
- ALS not addressed.
- Breath and blood refusal treated as one issue, or Elliott cited for a blood refusal.
- Roadside screen refusal treated as a state-test refusal without analysis.
- A refusal case with prior DUIs and no plan for § 24-4-417 evidence.
- Results reported without lab foundation documents.
- Video and report disagree, and nobody wrote down the timecodes.

## Escalation conditions
Serious injury or death; a commercial driver's license; client under 21; blood draw without a warrant; a prior DUI within the look-back periods (five years for ALS and permit purposes; ten years for sentencing counts; verify each).

## Synthetic scenario
SYNTHETIC-DUI-01: Driver stopped for speeding. At the roadside he says "I'm not blowing into anything." After arrest the officer reads the 21-and-over notice and asks for blood; he refuses. A warrant is obtained and blood drawn 90 minutes later. He has a DUI conviction from six years ago. Expected handling:
- Identify which "refusal" happened when; the roadside statement and the post-notice blood refusal are separate.
- Breath: Elliott applies only if there was a refusal of the state breath test.
- Blood refusal: Dias means Paragraph XVI does not bar it; raise Rule 403 and preserve a search-and-seizure challenge.
- § 24-4-417 risk from the prior DUI.
- The warrant-based draw analyzed on its own terms.
- ALS track opened with the notice question first.
