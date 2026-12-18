# Obligation schema (draft rows)

Read when classifying an obligation or emitting queue rows. Field vocabulary adapted from Docket & Calendar Division Agent Instructions v7.2 Part A (engagement source; not installed by this package).

## Kind

| kind | Meaning |
|---|---|
| DEADLINE-COURT | Date set by an order or notice, or a period it sets ("within 20 days of entry of this order"). For a period, the date is `computed` and `date_class` says so |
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
| `computed_datetime` | use UNKNOWN when not computed; one ISO date or timestamp and nothing else; needs a `computation_trace`. With two clocks, the shorter one |
| `computation_trace` | delegated skill output, or UNKNOWN with reason |
| `independent_calculations` | or UNKNOWN |
| `protective_date` | or UNKNOWN; on or before every date on the row, by time as well as day when both carry a time; required when `alternate_computed_datetime` is set |
| `time_zone` | e.g. America/New_York |
| `conflicts` | text or UNKNOWN if none |
| `performance_owner` | |
| `verification_request` | exact human check; not UNKNOWN on a Proposed row |
| `analytical_cutoff` | America/New_York timestamp |

Optional keys, and the only other ones accepted: `date_class` (`court-stated` \| `computed`), `alternate_computed_datetime` (the longer of two candidate clocks), `additional_sources`, `appearance_required`, `custody_status`, `excuse_evidence`, `consequence`, `linked_obl_ids`, `next_action`, `representation_status`, `embedded_instruction`, `notes`. The evidence fields in the status table are accepted only on a row with a status past Proposed.

A placeholder (`UNKNOWN`, `N/A`, `TBD`, `pending`) is not evidence. Write timestamps in Eastern time, with offset `-05:00` or `-04:00` or none; the checker refuses any other offset, because the calendar day could differ from the Georgia day. When one of two values is a date with no time, only the days are compared. Text after `UNKNOWN` is taken as the reason and is not read, so do not put a date there.
