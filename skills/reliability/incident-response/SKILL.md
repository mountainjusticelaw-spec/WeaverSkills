---
name: incident-response
description: Run an incident response workflow — triage, communicate, and write postmortem. Trigger with "we have an incident", "production is down", an alert that needs severity assessment, a status update mid-incident, or when writing a blameless postmortem after resolution.
metadata:
  argument-hint: "<incident description or alert>"
---
<!-- Modified by WeaverSkills on 2026-10-31, 2026-11-28, 2026-12-10 and 2026-12-23; see CHANGES.md. -->

# Incident Response

> Placeholders such as `~~monitoring`, `~~incident management`, and `~~chat` mean whatever tool the host has connected in that category (for example Datadog, PagerDuty, Slack). The upstream plugin's CONNECTORS.md that lists them is not included here. If no tool in a category is connected, skip that step and work from what the user provides.

Manage an incident from detection through postmortem.

## Modes

- `new` [description]: start a new incident
- `update` [status]: post a status update
- `postmortem`: generate a postmortem from incident data

If no mode is named, infer it from the message: an alert or a report that something is broken now is `new`; news about an incident already under way is `update`; a resolved incident with a timeline is `postmortem`. Ask what phase the incident is in only when the message does not say. During a live incident a question costs response time, so do not ask what the message already answers.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                    INCIDENT RESPONSE                               │
├─────────────────────────────────────────────────────────────────┤
│  Phase 1: TRIAGE                                                  │
│  ✓ Assess severity (SEV1-4)                                     │
│  ✓ Identify affected systems and users                          │
│  ✓ Assign roles (IC, comms, responders)                         │
│                                                                    │
│  Phase 2: COMMUNICATE                                              │
│  ✓ Draft internal status update                                  │
│  ✓ Draft customer communication (if needed)                     │
│  ✓ Set up war room and cadence                                   │
│                                                                    │
│  Phase 3: MITIGATE                                                 │
│  ✓ Document mitigation steps taken                               │
│  ✓ Track timeline of events                                      │
│  ✓ Confirm resolution                                            │
│                                                                    │
│  Phase 4: POSTMORTEM                                               │
│  ✓ Blameless postmortem document                                 │
│  ✓ Timeline reconstruction                                       │
│  ✓ Root cause and contributing factors (5 whys)                  │
│  ✓ Action items with owners                                      │
└─────────────────────────────────────────────────────────────────┘
```

## Severity Classification

| Level | Criteria | Response Time |
|-------|----------|---------------|
| SEV1 | Service down, all users affected | Immediate, all-hands |
| SEV2 | Major feature degraded, many users affected | Within 15 min |
| SEV3 | Minor feature issue, some users affected | Within 1 hour |
| SEV4 | Cosmetic or low-impact issue | Next business day |

## Communication Guidance

Provide clear, factual updates at regular cadence. Include: what's happening, who's affected, what we're doing, when the next update is.

## Output — Status Update

```markdown
## Incident Update: [Title]
**Severity:** SEV[1-4] | **Status:** Investigating | Identified | Monitoring | Resolved
**Impact:** [Who/what is affected]
**Last Updated:** [Timestamp with time zone, e.g. 14:32 UTC]
**Next Update:** [Time with time zone, e.g. 15:00 UTC]

### Current Status
[What we know now]

### Actions Taken
- [Action 1]
- [Action 2]

### Next Steps
- [What's happening next and ETA]

### Timeline
| Time | Event |
|------|-------|
| [HH:MM] | [Event] |
```

## Output — Postmortem

```markdown
## Postmortem: [Incident Title]
**Date:** [Date] | **Duration:** [X hours] | **Severity:** SEV[X]
**Authors:** [Names] | **Status:** Draft

### Summary
[2-3 sentence plain-language summary]

### Impact
- [Users affected]
- [Duration of impact]
- [Business impact if quantifiable]

### Timeline
| Time (UTC) | Event |
|------------|-------|
| [HH:MM] | [Event] |

### Root Cause and Contributing Factors
[What triggered the incident, and the conditions that let it happen or made it worse: missing tests or alerts, unclear runbooks, risky defaults. Most incidents have more than one.]

### 5 Whys
Run one chain per contributing factor that matters. Stop at a condition in the system or process that an action item can change; if a chain ends at a person ("the engineer made a mistake"), ask one more why: what let that mistake reach production.
1. Why did [symptom]? → [Because...]
2. Why did [cause 1]? → [Because...]
3. Why did [cause 2]? → [Because...]
4. Why did [cause 3]? → [Because...]
5. Why did [cause 4]? → [Root cause]

### What Went Well
- [Things that worked]

### What Went Poorly
- [Things that didn't work]

### Action Items
| Action | Owner | Priority | Due Date |
|--------|-------|----------|----------|
| [Action] | [Person] | P0/P1/P2 | [Date] |

### Lessons Learned
[Key takeaways for the team]
```

## Authority Boundaries

- This skill assesses, drafts, and records. It does not change production systems: mitigation steps are proposed for, and carried out by, people with that access, and the skill documents what they did. Any production action by the agent needs explicit approval, naming that action, from whoever is responsible for that system.
- Reading alerts, metrics, and logs through a connected tool the session is already authorized to use is fine.
- Everything that acts on other people or shared records defaults to a draft: posting to any channel (internal ones included), paging or notifying anyone, creating a channel, and creating or updating an incident in an incident-management tool. Show the draft and ask; do it only on approval that names the action and, for a message, its recipients. A page wakes someone and a post or incident record is seen by others, so the person running the incident decides when they go out.
- When the incident belongs to a client or third party, a message to anyone outside your organization (customers, the client's channels, status pages) is also a disclosure outside your organization: the approval must name the message and its recipients. A connected tool or credential is not that approval.
- Incident data may contain confidential client material; keep it out of repositories and shared reports.
- The severity table and response times above are generic examples; use the organization's own severity policy where one exists.

## Security or Privacy Incidents

If the incident may involve unauthorized access to, or exposure of, systems or data, add these steps to the workflow above:

- Rate severity by the data and access at risk, not only by availability. The table above measures outages, so a suspected exposure of client or personal data with every service still up would wrongly land at SEV3 or SEV4. Use the organization's security severity scale if it has one; otherwise treat it as at least SEV2 until its scope is known, and say that this is the default being applied.
- Record when and how the incident was discovered, and by whom, in the timeline from the start.
- Propose that logs, snapshots, and access records be preserved before affected systems are changed. Where containment cannot wait, record each change made and what evidence it may have overwritten.
- Keep the circle small: draft updates only for the people who need to know, and leave details of the weakness and of affected individuals out of broad channels.
- Escalate at once to whoever decides legal, client, and regulator notification for the organization. Notification obligations can carry deadlines; this skill does not decide whether notice is required or when, and does not contact affected people, clients, or regulators. It drafts for approval under Authority Boundaries.

## If Connectors Available

Reading needs no approval; every item marked *draft first* follows "Authority Boundaries" above.

If **~~monitoring** is connected:
- Pull alert details and metrics
- Show graphs of affected metrics

If **~~incident management** is connected:
- Read the incident's current state and responders
- Create or update the incident in the incident-management tool, for example PagerDuty (*draft first*)
- Page on-call responders (*draft first*)

If **~~chat** is connected:
- Post status updates to the incident channel (*draft first*)
- Create a war room channel (*draft first*)

## Tips

1. **Start writing immediately** — Don't wait for complete information. Update as you learn more.
2. **Keep updates factual** — What we know, what we've done, what's next. No speculation.
3. **Postmortems are blameless** — Focus on systems and processes, not individuals.

## Platform Notes

In Claude Code this skill can also be run as a command: `/incident-response [mode] [details]`, for example `/incident-response postmortem`. On other platforms, name the mode in the message or let it be inferred as described under Modes.
