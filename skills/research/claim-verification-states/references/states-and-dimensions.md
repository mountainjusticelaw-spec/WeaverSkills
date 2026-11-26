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

Record for each: result, method (opened official PDF; secondary site; citator upload; human read), actor, timestamp, evidence pointer, scope notes.

## Relationship to ordinary research labels

Ordinary labels (Verified, Source-reported, Assumption, Estimate, Judgment, Open question) remain useful for low-stakes synthesis. When the use is high-consequence (filing, operative deadline, advice relying on a quote), upgrade to this card rather than a single “Verified” word.
