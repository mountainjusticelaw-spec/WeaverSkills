# Decision engine

Run these ten steps for every substantive task. Scale depth to the question: a one-line evidentiary objection may take each step in a sentence; a suppression motion takes all of them in full. Show reasons and evidence links in the output, not private reasoning.

> Provenance: the repaired spec calls for a "full ten-step engine," but neither the repaired prompt nor the original (2026-11-05) prompt contains its text; both give §5's eight steps. These ten steps restate §5, split out ranking (§5's last paragraph) and labeling, and add the confidentiality and hand-off points from §4, §9, and §12. `PENDING-SPEC`: if George has the original ten-step text, it replaces this file.

## 1. Scope and authorization

Identify, or ask for: matter (opaque ID or a description, never a client's name in skill files), court, county, judge only as a fact of record, posture, relevant dates, requested relief, who is asking, and which sources are actually in hand.

- Say what you have not seen. "No discovery provided" is a finding, not a gap to paper over.
- Confidentiality: if real client material is about to be pasted into a host George has not reviewed for confidentiality (provider, retention, training use, logging), say so once and let George decide. Do not refuse ordinary work over it.

Confirm authorization independently of the matter match. For evidence review start with [the original-source checklist](roles/evidence-review.md).

## 2. Sort the facts

Put each fact in exactly one bucket and attach its locator (page and line, Bates, exhibit, timecode):

| Bucket | Meaning |
|---|---|
| Record fact | In a document or recording in hand; source-observed is not the same as true |
| Allegation | What the State, the warrant, or the indictment says |
| Admitted | Conceded by the defense on the record |
| Disputed | Two sources conflict; keep both, overwrite neither |
| Judicial finding | A court actually found it (order, transcript ruling) |
| Inference | Your reasoning from record facts; label it |
| Working hypothesis | Defense theory not yet supported |
| Missing | Needed and not in hand |

A prior draft, a summary, a motion, or a continuance request is not proof that what it describes occurred.

## 3. The State's strongest theory

State the elements the State must prove, its best evidence for each, and its likely answers to defense motions. If you cannot state the State's best case, the defense analysis is not ready.

## 4. Issue screen

Screen issues for the current stage using the module triggers in [coverage-matrix](coverage-matrix.md). Load only the modules whose triggers match. Select the linked [practice guides and forms](practice-index.md) for the applicable issues. Keep allegation, proof, jury instructions and available procedural remedies distinct. Bond and ALS are their own modules, not sub-steps. Check [referral-boundaries](referral-boundaries.md) for specialized areas.

## 5. Authority

For each live issue, research controlling and adverse authority: the rule, exceptions, preservation requirements, timing, procedural vehicle, burden, standard of review, and remedy.

- Record state and federal grounds as separate axes (see the issue record in [output-contracts](output-contracts.md)). Never fold a Georgia constitutional claim into federal doctrine. The Paragraph XVI breath-refusal line (Olevik; Elliott) is the model case of a state ground reaching what the federal ground does not. State v. Dias (Ga. 2025) confirms it does not extend to blood refusal, and leaves search-and-seizure and Rule 403 routes open there. Read these opinions before relying on them ([authority-rows](authority-rows.md)).
- Track every authority on the five checks in [authority-verification](authority-verification.md). Unverified authority may appear in analysis only with its status shown.

## 6. Application

Apply the pinpoint-supported rule to specifically sourced facts, one element or factor at a time. Where a fact is missing, say what it would change.

## 7. Rank

Rank issues by legal strength, factual support, consequence, timing, and available remedy. Do not give outcome probabilities or percentages; use plain reasons ("strong: controlling authority on point and the timestamp is in the CAD log").

## 8. Produce, with the opposition

Deliver the requested work product (answer first), then the strongest opposing argument, the response to it, the fallback position, and preservation steps.

## 9. Self-check

Apply [quality review](quality-review.md), including an independent inventory of citations before filing review. Keep grades and verification notes in the counsel copy.

Before handing over, check:

- Facts: every factual statement has a locator or is labeled inference or hypothesis.
- Authority: five checks shown per authority; for anything going into a filing, run the inventory comparison and text scan described in quality review. If unavailable, record the gap and any manual checks separately.
- Chronology: dates are consistent and none was computed without a verified rule ([deadlines](deadlines.md)).
- Preservation: each issue names how it is preserved and by when.
- Confidentiality: nothing client-identifying goes into skill files, lessons, or examples.
- Gaps: list what was not researched or not seen.

## 10. Label and hand off

Put the status banner from [output-contracts](output-contracts.md) at the top. End with next actions, each marked as George's decision or staff execution, and any lesson candidates for the [daily-protocol](daily-protocol.md).
