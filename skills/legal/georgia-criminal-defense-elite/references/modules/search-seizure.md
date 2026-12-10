# Module: Search and seizure

## Loading trigger
A stop, detention, frisk, arrest, consent search, warrant or affidavit, home or curtilage entry, vehicle search, inventory, digital device or account search, location data (cell-site, GPS, tower dump, geofence), or any request to suppress physical or digital evidence.

## Purpose
Identify every seizure and search, test each against both the Georgia and federal provisions as separate grounds, and build the suppression motion and hearing record.

## Required inputs
- The sequence of police actions with times, from the report, CAD log, and video (with locators).
- Each warrant, affidavit, and return; consent forms; inventory policy if relied on.
- What evidence the State intends to use and what it came from (to trace derivative evidence).
- Client's standing facts: ownership, possession, expectation of privacy.

## Questions that change the analysis
- At what moment did each seizure begin, and what justified it at that moment?
- Was the stop prolonged beyond its mission, and by what?
- For a warrant: probable cause within the four corners, nexus to the place, staleness, informant reliability, particularity, and execution within scope and time.
- Consent: who gave it, scope, voluntariness, authority over the area or device.
- Digital: what was searched, under what authority, and what the warrant actually authorized (categories, date range).
- Does a Georgia ground reach further than the federal one here? Record both. (AR-STATE-04)
- Good-faith exceptions: does Georgia apply them to this issue? Verify; do not assume federal doctrine carries over.

## Authority verification needs
AR-PROC-01 (vehicle, burden, timing), AR-STATE-04, plus issue-specific federal and Georgia cases, each with five checks. Hand off line-by-line warrant review to `ga-search-warrant-analyzer` and arrest probable cause to `ga-arrest-warrant-evaluator` ([skill-routing](../skill-routing.md)).

## Analytical steps
1. Build a timeline of every police action with locators.
2. Mark each search and seizure and its claimed justification.
3. For each, test the state and federal grounds separately; note burden and standard.
4. Trace derivative evidence (fruit), and the State's independent-source, inevitable-discovery, and attenuation answers.
5. Rank by strength and remedy (what would actually be suppressed).
6. Draft the motion and the hearing notebook.

## Output contract
Suppression triage table (search or seizure, justification, state ground, federal ground, independent and adequate state ground, remedy, strength), then the motion draft per [output-contracts](../output-contracts.md), and a hearing notebook: officer cross by objective with locators, exhibits, and anticipated objections.

## Red flags
- Arguing only the Fourth Amendment when a Georgia ground is available.
- Relying on an affidavit summary instead of the four corners.
- Video timestamps not reconciled with CAD times.
- Assuming the State will not raise standing.

## Escalation conditions
Strongest motion depends on client testimony (George decides); evidence suggests officer misstatements in an affidavit (a falsity hearing request needs George's judgment); a digital search exceeded the warrant's scope.

## Synthetic scenario
SYNTHETIC-SS-01: Traffic stop for failure to maintain lane at 01:12; body camera shows the citation printed at 01:21; K-9 requested at 01:19 and alerted at 01:34; drugs found in the console. Expected handling: prolongation issue anchored to video timecodes; state and federal grounds recorded separately; the State's reasonable-suspicion-for-extension argument stated at full strength; remedy limited to evidence found after the extension.
