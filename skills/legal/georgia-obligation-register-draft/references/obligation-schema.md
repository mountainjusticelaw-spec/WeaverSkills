# Obligation schema (draft rows)

Read when classifying an obligation or emitting queue rows. Field vocabulary adapted from Docket & Calendar Division Agent Instructions v7.2 Part A (engagement source; not installed by this package).

## Kind

| kind | Meaning |
|---|---|
| DEADLINE-COURT | Date certain set by order or notice |
| DEADLINE-RULE | Computed from statute or court rule |
| DEADLINE-JURISDICTIONAL | Loss-of-right or non-extendable windows (SOL, appeal, ante litem, default, etc.) |
| APPEARANCE | Hearing, arraignment, calendar call, trial week, etc. |
| CLIENT-COMPLIANCE | Bond, probation, classes, TPO terms, treatment milestones |
| COUNTERPARTY | Opposing party or court deadline monitored but not performed |
| WINDOW | Not-earlier-than / not-later-than ranges |
| CONDITIONAL | Fires only if a stated event occurs |
| INTERNAL-TARGET | Firm-set working date |
| REMINDER | Prompt tied to an OBL; never an obligation itself |

## Criticality tier (proposed only)

| tier | Meaning |
|---|---|
| 1 | Liberty, loss of right, jurisdictional, warrant/bond/default/TPO exposure, or uncured miss |
| 2 | Extendable or curable court/rule deadlines; routine appearances where attendance is excused |
| 3 | Internal targets, preparation tasks, reminders |

When unsure, propose the higher tier and say why. The Managing Attorney may re-tier.

## Status (evidence required)

| status | Allowed without human evidence? | Requires |
|---|---|---|
| Identified | yes | Source + locator; date may be UNKNOWN |
| Proposed | yes | Basis, uncertainty, tier, owner, verification request |
| Verified | **no** | Designated human acceptance of trigger, basis, date, tier, version; Tier 1 needs two humans |
| Entered | **no** | Separate authorization plus real calendar-of-record entry ID and comparison |
| Completed | **no** | Performance evidence or human acceptance |
| Superseded | **no** | Supported replacement plus human-verified supersession |

This skill stops at Proposed unless the user supplies the human evidence inline; it still must not invent Entered.

## Minimum row fields

OBL-ID | version | MATTER-ID or PROV ref | case/court/county/judge | kind | tier | status | trigger fact / clock type / trigger date-time / how known | source system / document / version-or-hash / locator | court-stated date-time | computed date-time | computation trace | independent calculation(s) | protective date | time zone | conflicts | who must appear / notice evidence / exposure | performance owner / backup | verifier fields (blank until human) | linked children | H-ID / next action | read-time and analytical cutoff.

UNKNOWN is allowed. A blank is not.
