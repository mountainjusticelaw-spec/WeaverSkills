# Playbook: incident response

Use for outages, degraded service, security incidents and suspected compromise. Follows NIST SP 800-61 Rev. 3 (2025), which places incident response within the NIST CSF 2.0 functions (govern, identify, protect, detect, respond, recover) with continuous improvement, and common SRE practice. The steps below are the respond and recover work.

## Method

1. **Declare and organize.** Name the incident, one lead, a scribe and a communications owner; start a timeline in UTC; set severity from user impact and data exposure.
2. **Stabilize first, diagnose second.** Ask what changed: deploys, configuration, dependencies, traffic, certificates, quotas. Prefer the fastest safe mitigation: roll back the last change, fail over, turn off a feature flag, shed load, block an abusive source.
3. **Contain through a proposal.** Give the exact containment action at once, with target, environment, effect, rollback and expiry, and act only on approval naming it. Containment that destroys evidence is a last resort.
4. **Preserve evidence** in a security incident: snapshot affected hosts and volumes, export logs with hashes and timestamps, record who did what. Do not wipe or rebuild before the evidence is captured unless safety demands it.
5. **Eradicate and recover.** Remove the cause (patch, rotate keys and passwords, remove persistence; time rotation so an intruder still inside is not tipped off early), restore from known-good artifacts, verify by readback and monitoring, and watch for recurrence.
6. **Communicate.** Regular updates to stakeholders with impact, current action and the time of the next update. Legal, privacy and notification duties go to the owner promptly, since some have deadlines; in a security incident bring in the owner and counsel early (legal hold). If email or chat may be compromised, coordinate out of band.
7. **Review.** A blameless post-incident review within days: timeline, root cause and contributing factors, what went well, and actions with owners and dates.

## Deliverables

Timeline, containment proposals, evidence inventory, recovery verification, stakeholder updates, and a post-incident review with tracked actions.

## Pitfalls

Several people changing production at once; fixing forward when a rollback was available; rebooting away the evidence; declaring resolution before monitoring confirms it; skipping the review after a short outage.

## Boundaries

Every change to a shared, staging or production system, containment included, needs approval naming it. Notifying regulators, clients or the public is the owner's decision: draft, never send.
