# States and dimensions

## Claim states

| State | Meaning | May support filing / operative calendar entry? |
|---|---|---|
| draft | Working text | no |
| proposed | Offered for review with sources | no |
| human-verified | Named human accepted exact claim + version | only if the *use* also cleared dimensions |
| externally-entered | Present in a system of record with entry ID/evidence | no (entry ≠ correctness) |
| blocked | Material checks open or failed | no |
| superseded | Replaced by a later accepted version; prior retained | no |

## Verification dimensions

| ID | Name | PASS requires | Common failure modes |
|---|---|---|---|
| A | Identity | Citation/locator resolves to the intended source | Hallucinated cite; wrong year; wrong court |
| B | Quote/pinpoint | Quoted text matches that version at that pinpoint | OCR drift; truncated quote; wrong page |
| C | Proposition | Source actually supports the assertion in context | Dicta treated as holding; inverted holding |
| D | Applicability | Forum, issue, posture, time, precedent status fit | Out-of-jurisdiction; superseded statute version |
| E | Treatment | Subsequent history/treatment checked to the depth the use requires | “No negative result” without stating scope |

### Dimension results

| Result | Meaning | Blocks filing-ready / calendar-operative use? |
|---|---|---|
| PASS | Check performed and succeeded | no |
| FAIL | Check performed and failed | yes (material) |
| UNKNOWN | Check not completed or inconclusive | yes (material) |
| NEEDS REVIEW | Human judgment required | yes (material) |
| N/A | Dimension does not apply to this claim; **reason required** | no |

Every card still lists A–E. Example: a factual claim with no quotation marks B as `N/A` with reason “no quotation span,” not `UNKNOWN` or `PASS`.

Record for each: result, method (opened official PDF; secondary site; citator upload; human read; or N/A reason), actor, timestamp, evidence pointer, scope notes.

For legal authority, a PASS on A–C needs the primary text opened in the session; secondary, mirror or connector text is at most NEEDS REVIEW. For Georgia matters also apply `ga-research-standards`; where the two differ, the stricter rule governs.

## Relationship to ordinary research labels

Ordinary labels (Verified, Source-reported, Assumption, Estimate, Judgment, Open question) remain useful for low-stakes synthesis. When the use is high-consequence (filing, operative deadline, advice relying on a quote), upgrade to this card rather than a single “Verified” word.
