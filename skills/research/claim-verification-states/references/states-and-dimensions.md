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

### What each dimension asks

| ID | Legal authority | Deadline | Fact from the record |
|---|---|---|---|
| A | Does the cited case, statute or rule exist as cited? | Is the trigger document the real one (signed, served, entered), and is its date right? | Does the cited document or testimony exist at that locator? |
| B | Do the quoted words appear at that pinpoint? | Does the rule's text state that period? Quote it | Do the quoted words appear there? No quotation: `N/A` with that reason |
| C | Does it support this proposition? | Does the count reach that date, with the weekend and holiday roll shown? Use the deadline skill, not mental arithmetic | Does the passage say this, in context? |
| D | Right forum, issue, posture, date and precedential weight? | Does that rule govern this paper, court and manner of service, and does an order change it? | Right person, event and time; admissible or not is a separate question |
| E | Later history and treatment. No citator run means `UNKNOWN`, and say so | Amendments to the rule and later orders, extensions or continuances | Contrary evidence looked for, and where. Found and unresolved: `FAIL`. Not looked for: `UNKNOWN` |

### Dimension results

| Result | Meaning | Blocks filing-ready / calendar-operative use? |
|---|---|---|
| PASS | Check performed and succeeded | no |
| FAIL | Check performed and failed | yes (material) |
| UNKNOWN | Check not completed or inconclusive | yes (material) |
| NEEDS REVIEW | Human judgment required | yes (material) |
| N/A | Dimension does not apply to this claim; **reason required** | no |

Every card still lists A–E. Example: a factual claim with no quotation marks B as `N/A` with reason “no quotation span,” not `UNKNOWN` or `PASS`. A legal authority cited in a filing without a pinpoint is `UNKNOWN` on B, because the pinpoint is still needed.

Record for each: result, method (opened official PDF; secondary site; citator upload; human read; or N/A reason), actor, timestamp, evidence pointer, scope notes.

For legal authority, a PASS on A–C needs the primary text opened in the session; secondary, mirror or connector text is at most NEEDS REVIEW. For Georgia matters also apply `ga-research-standards`; where the two differ, the stricter rule governs.

## Relationship to ordinary research labels

Ordinary labels (Verified, Source-reported, Assumption, Estimate, Judgment, Open question) remain useful for low-stakes synthesis. When the use is high-consequence (filing, operative deadline, advice relying on a quote), upgrade to this card rather than a single “Verified” word.
