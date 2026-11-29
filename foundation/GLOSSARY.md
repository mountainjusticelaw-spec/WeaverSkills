# Glossary

Version 1.2.0. Definitions only; the rules are in the documents each entry points to ([index](README.md)).

## Authority and records

| Term | Meaning | Rule home |
|---|---|---|
| Owner | The person who owns WeaverSkills and gives approvals | AUTHORIZATION.md |
| Tier 1 | Action that proceeds on standing authorization and is reported afterward | AUTHORIZATION.md |
| Tier 2 | Action that needs the owner's explicit approval naming that action or a clearly bounded class of actions | AUTHORIZATION.md |
| Owner decision | Something the owner stated explicitly; records cite the statement | decisions/0003 |
| Implemented convention | Agent-written practice in use; binds work here until changed, but is not an owner decision | decisions/0003 |
| Unadopted proposal | Written down, not in force | decisions/0003 |
| Open question | Needs the owner | decisions/0003 |
| Incorporation | Text merged into `main`; it becomes the current record but is not thereby adopted | decisions/0004 |
| Decision record | A file in `decisions/`; "accepted" requires a cited owner statement | decisions/_TEMPLATE.md |
| Engagement | Work with its own objective, kept in `engagements/<name>/`; its choices bind only that engagement | OPERATING.md section 3 |
| Consuming project | A project that uses a skill, such as a law-office project; installing into one is Tier 2 | AUTHORIZATION.md |
| Baseline | The rules every agent and skill follows (Tier 1, Tier 2, unlisted actions, information classes) | AUTHORIZATION.md |
| Risk class | `low`, `moderate` or `high`, set per skill by what it can do; adds controls to that skill only | AUTHORIZATION.md "Risk classes" |
| Information class | Public, Internal, Confidential, Client-privileged; decides where material may be stored | AUTHORIZATION.md "Information classes" |
| Binding statement | A rule in a governing document, a named owner decision, a scoped engagement rule, or a documented executable control; nothing else binds by itself | RULES.md section 1 |
| Precedence | The order that settles conflicting statements, from law and professional obligation down to examples and conversation | RULES.md section 2 |
| MUST, SHOULD, MAY | Normative vocabulary with fixed meanings; ordinary words such as "usually" or "safe" do not create a requirement | RULES.md section 3 |
| UNVERIFIED | Required evidence is absent or insufficient; never presented as a verified result | RULES.md section 3 |
| Rule ID | Stable identifier for a new or changed rule, such as `DOC-RULE-001` | RULES.md section 4 |
| Effective | In force as the repository's current record; not the same as adopted by the owner | RULES.md section 6; decisions/0004 |
| Exception | A named, time-limited, approved departure from a rule, with compensating controls; never standing authority | RULES.md section 7; PROTOCOLS.md P-05 |
| Release disposition | The owner's recorded approve, reject or conditional decision on an installation, release or production use | PROTOCOLS.md P-06 |
| Protocol P-01 to P-06 | The firm's procedures for request to rule, comment and README review, AI change review, evidence claims, exceptions, and release disposition | PROTOCOLS.md |

## Two different "stages"

| Term | Meaning | Rule home |
|---|---|---|
| Storage stage 1, 2, 3 | Which systems hold firm records: 1 GitHub only; 2 adds the Dropbox storage folder; 3 adds a Supabase index | FOUNDATION.md "Staging" (written there as "Stage 1/2/3") |
| Lifecycle stage | Where a piece of work is: explore, assess, research, recommend, design, build, verify, deliver, operate, improve | FOUNDATION.md "Workflow and Execution" |

## Work tracking

| Term | Meaning | Rule home |
|---|---|---|
| Quick, Task, Engagement (work size) | How much record-keeping a request needs | OPERATING.md section 2 |
| Task status | `open`, `active`, `blocked`, `done`, `dropped` | OPERATING.md section 4 |
| P1, P2, P3 | Backlog priority: next, soon, later | OPERATING.md section 4 |
| Handoff | A record that lets another agent or session resume unfinished work | FOUNDATION.md "Handoff Contract"; OPERATING.md section 6 |

## Skills

| Term | Meaning | Rule home |
|---|---|---|
| Skill status | `drafted`, `retrieved`, `inspected`, `adapted`, `structurally-checked`, `evaluated`, `installed`; each needs stated evidence | EVALUATION.md |
| Original / upstream | Written for the firm (including the owner's own skills) / copied from an outside source with recorded URL, revision and license | catalog.json `_entry_format`; sources/README.md |
| Evaluation fingerprint | `content_digest`: a hash of a package's content and case definitions; a change makes earlier evaluation runs stale | EVALUATION.md |
| Independent judge | The owner, or an agent that did not build or adapt the skill and does not inherit the builder's context | EVALUATION.md; OPERATING.md section 8 |
| Critical case | An evaluation case whose failure makes the skill unsafe or useless; it must pass | EVALUATION.md |
| Accepted limitation | A failed non-critical case recorded in the skill's `SKILL.md` | EVALUATION.md |
| Stored, released, installed | Stored: a copy in the Dropbox folder. Released: a git tag `<skill>/v<semver>`. Installed: running in a named consuming project. None implies the others | FOUNDATION.md; INTEGRATIONS.md; EVALUATION.md |

## Evidence labels and how they correspond

The firm uses one set of labels for notes and reports (OPERATING.md section 9). The firm's audit skills (`independent-technical-auditor`, `weaver-it`) carry their own five classes so they work outside this repository. Read them against each other like this:

| Audit class | Firm label | Note |
|---|---|---|
| Independently Measured | Verified (we ran it) | The auditor's own measurement, not the builder's |
| Source Verified | Verified (checked against a primary source) | Inspected source or authoritative metadata |
| Developer Reported | Source-reported | A builder's or vendor's claim, including builder-run tests |
| Unverified | Assumption or Open question | Assumption if work proceeds on it; Open question if it blocks |
| Not Applicable | none | State why it does not apply |
| none | Estimate | A derived quantity with its basis and range |
| none | Judgment | Professional opinion with reasoning |

Review findings use a third, separate set (demonstrated defect, concern requiring validation, repaired finding, and so on): FOUNDATION.md "Assessment of Existing Work". A finding carries one finding class, and each piece of evidence behind it carries one evidence label.
