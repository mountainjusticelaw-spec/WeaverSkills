# Version history — idea-assessment

Firm original. This file records changes between versions and why. It is a firm record and is not part of the evaluation fingerprint.

## 0.3.0 (2026-10-31)

- **SKILL.md, step 3 "Separate evidence from belief":** added a rule that session capabilities (connected accounts, integrations, files, tools) are not facts about the person. The person's systems, vendors, staff, volumes, and practices are stated as fact only when they said so or a checked source shows it; otherwise labeled Assumption, and asked about when it would change the recommendation. Offers to use a connected tool say it is available in this session.
- **SKILL.md, Quality bar:** added the matching check.
- **evals/cases.md:** added critical regression case E6 (the pilot prompt, with Gmail and Google Calendar connected).
- **Why:** in the 2026-10-31 pilot of version 0.2.0, an automatically invoked run stated "Your office already uses Gmail and Google Calendar" although the prompt named neither; the session's connected tools appear to have been read as facts about the office (pilot record `knowledge/pilots/2026-10-31-three-skills/README.md` in the WeaverSkills repository, finding 1; BACKLOG B-042). That pilot result belongs to 0.2.0 and is not evidence about 0.3.0.
- **Verification of this change:** structural checks only (`scripts/validate.py`, unit tests, isolated package-copy check). E6 has not been run; no model calls were made for this change. Behavioral effect not established.

## 0.2.0 (2026-10-31)

Reconciled with the research inputs' custom skill of the same name (see `sources/inputs/2026-10-31-research/README.md`). No earlier record of individual changes.
