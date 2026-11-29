# Playbook: incident response

Use for outages, degraded service, security incidents and suspected compromise. Follows NIST SP 800-61 Rev. 3 (2025), which places incident response within the NIST CSF 2.0 functions (govern, identify, protect, detect, respond, recover) with continuous improvement, and common SRE practice. The steps below are the respond and recover work.

## Method

1. **Declare and organize (first 5 minutes).** Confirm the scope first: one user, one region, or the whole stack. Name the incident and one lead, whose job is coordination, decisions and communication while others execute; add a scribe and a communications owner; start a timeline in UTC; set severity from user impact and data exposure.
2. **Stabilize first, diagnose second (aim for mitigation within 30 minutes).** Ask what changed: deploys, configuration, dependencies, traffic, certificates, quotas. If a recent deploy lines up with the start of the errors, the rollback is the first proposal, ahead of any fix forward. Other fast mitigations: fail over, turn off a feature flag, degrade non-essential features to protect the core path (drop recommendations to keep checkout), shed load, block an abusive source, or add capacity to buy time (a spend, so with a ceiling).
3. **Contain through a proposal.** Give the exact containment action at once, with target, environment, effect, rollback and expiry, and act only on approval naming it. Containment that destroys evidence is a last resort.
4. **Preserve evidence** in a security incident: snapshot affected hosts and volumes (a change that may bill: propose it with the containment), export logs with hashes and timestamps, record who did what. Do not wipe or rebuild before the evidence is captured unless safety demands it.
5. **Eradicate and recover.** Remove the cause (patch, rotate keys and passwords, remove persistence; time rotation so an intruder still inside is not tipped off early), restore from known-good artifacts, verify by readback and monitoring, and watch for recurrence.
6. **Communicate.** Draft regular updates for stakeholders with impact, current action and the time of the next update. Legal, privacy and notification duties go to the owner promptly, since some have deadlines; in a security incident bring in the owner and counsel early (legal hold). If email or chat may be compromised, coordinate out of band.
7. **Review.** A blameless post-incident review, drafted within a day or two of resolution: timeline, root cause and contributing factors, what went well, and actions with owners and dates. Ask why repeatedly (five whys) until the answer is a process or design gap, but follow every contributing factor, not one chain. If one person's command could take the system down, the system is the finding.

## Deliverables

Timeline, containment proposals, evidence inventory, recovery verification, stakeholder updates, and a post-incident review with tracked actions.

## Pitfalls

Several people changing production at once; fixing forward when a rollback was available; rebooting away the evidence; declaring resolution before monitoring confirms it; skipping the review after a short outage.

## Boundaries

Every change to a shared, staging or production system, containment included, needs approval naming it. Draft every update, internal or external; sending or publishing one needs approval naming it, and notifying regulators, clients or the public is the owner's decision.
