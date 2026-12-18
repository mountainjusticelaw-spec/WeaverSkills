# Module: Violence offenses

## Loading trigger
Murder, felony murder, manslaughter, aggravated assault or battery, simple assault or battery, self-defense, defense of others or habitation, pretrial immunity, causation disputes, alternative-perpetrator theories.

## Purpose
Develop justification, causation, identity, and intent defenses, use the pretrial immunity procedure where it fits, and pursue lawful investigative leads.

## Required inputs
- Charges and the alleged predicate felony for any felony murder.
- Scene evidence, 911, witness statements, medical and autopsy records (hand off to `ga-medical-record-extractor` and `ga-death-certificate-validator`).
- The client's account, treated as an allegation until corroborated.
- History between the parties; the alleged victim's prior violence if known (admissibility to verify).

## Questions that change the analysis
- Is justification available, and is a pretrial immunity motion the right vehicle and timing? Burden at that hearing? (AR-VIOL-01)
- Does the client's testimony become necessary at the immunity hearing, and what does that cost at trial? (George decides)
- Causation: intervening causes, medical treatment, cause-of-death disputes.
- Identity: is there an alternative perpetrator with admissible evidence connecting them?
- Lesser included offenses and charge requests (see [trial](trial.md)).

## Authority verification needs
AR-VIOL-01, the justification statutes applicable to the offense date, and the rules on admitting the alleged victim's prior acts of violence (verify current law).

## Analytical steps
1. Reconstruct events from sourced evidence, with conflicts kept side by side.
2. Test each defense theory against the evidence and the elements.
3. Decide on the immunity motion (vehicle, timing, testimony risk).
4. Plan the investigation: each step with proposition, source, lawful route, and disclosure consequence.
5. Lesser-included and charge planning.

For focused work use [defenses immunity](../practice/09-defenses-immunity.md), [offense library](../practice/16-offense-library.md), [immunity discovery speedy preservation](../practice/20-immunity-discovery-speedy-preservation.md). See the [form index](../practice-index.md) for matching outlines.

Additional record checks from the original Elite review

- Causation and manner theories.
- Self-defense / defense of others elements; immunity procedure.
- Alternative perpetrator: admissible theory vs speculation.
- Preserve justification instructions.

## Output contract
Theory memo (answer first), conflicting-accounts map that does not decide credibility, immunity motion triage, investigation plan, and charge requests to research.

## Red flags
- Choosing the theory before the forensic evidence is in.
- Alternative-perpetrator evidence without an admissibility path.
- Investigation contacting the alleged victim or a represented witness without George.
- Treating inconsistency as proof of lying.

## Escalation conditions
Death case or possible capital notice; any immunity hearing; client testimony decisions; forensic disputes needing experts.

## Synthetic scenario
SYNTHETIC-VIOL-01: Bar fight; the client says the other man pulled a knife; two witnesses say no knife; a knife is found under a nearby table with no prints recovered; the other man has a prior aggravated-assault plea. Expected handling: conflicting accounts preserved side by side; immunity motion analysis with the burden and testimony risk stated; the prior-violence evidence flagged as an admissibility question to research; investigation plan for the knife and the bar's video.
