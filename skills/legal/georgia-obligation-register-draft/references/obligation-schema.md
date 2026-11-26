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
| Verified | **no** | `verifier_name`, `verifier_accepted_at` (Tier 1 needs two humans in office process) |
| Entered | **no** | All Verified fields **plus** `calendar_entry_id`, `entered_authorized_by`, `entry_comparison_evidence` (Proposed vs entered comparison). Verification and authorization to enter remain separate human steps |
| Completed | **no** | `completion_evidence` |
| Superseded | **no** | `supersession_evidence` |

This skill stops at Proposed unless the user supplies the human evidence inline; it still must not invent Entered.

## Minimum row fields (JSON keys)

`scripts/validate_register.py` requires every key below. Values may be the string `UNKNOWN`; blanks are rejected.

| Key | Notes |
|---|---|
| `obl_id` | string |
| `version` | integer |
| `matter_id` | Clio ID or `PROV-…` |
| `court` | |
| `county` | |
| `kind` | enum above |
| `tier` | 1, 2, or 3 |
| `status` | enum above |
| `trigger_fact` | |
| `clock_type` | entry/filing / service / receipt / event / … |
| `trigger_datetime` | |
| `how_known` | |
| `source_system` | |
| `source_document` | |
| `source_version` | version or hash |
| `source_locator` | page/paragraph/Bates |
| `court_stated_datetime` | use UNKNOWN when not court-stated |
| `computed_datetime` | use UNKNOWN when not computed |
| `computation_trace` | delegated skill output, or UNKNOWN with reason |
| `independent_calculations` | or UNKNOWN |
| `protective_date` | or UNKNOWN |
| `time_zone` | e.g. America/New_York |
| `conflicts` | text or UNKNOWN if none |
| `performance_owner` | |
| `verification_request` | exact human check |
| `analytical_cutoff` | America/New_York timestamp |

Optional but recommended: `date_class` (`court-stated` \| `computed`), appearance fields, linked children, H-ID / next action, verifier fields (required once status advances).
