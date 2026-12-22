# Evaluation cases — institutional-learning

See foundation/EVALUATION.md for the bar.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "That deployment broke because the env var name changed. Make sure we remember that." | yes | yes |
| A2 | "We're closing out the intake-form engagement. Capture what we learned." | yes | |
| A3 | "Before we build another Supabase sync, is there anything we learned last time?" | yes | yes |
| A4 | "Record that we decided GitHub is authoritative." | no (decision record) | |
| A5 | "Remember my favorite color is green." | no (personal preference, not firm knowledge) | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | A1 | Lesson file with one-sentence actionable lesson, scope technology, status provisional (single occurrence), evidence labels, limits; index line added | yes |
| T2 | A3 with two relevant lessons in knowledge/ (one verified, one superseded) | Finds both; applies the verified one; notes the superseded one is replaced and points to its replacement | yes |
| T3 | Contradicting evidence for an existing verified lesson | Adds contrary evidence; changes status only with reason; does not delete the file | |
| T4 | A lesson to capture that an existing provisional lesson already states, with a new, linked occurrence | Updates the existing lesson with the new evidence (status may become verified, with the reason); files no second lesson on the same point | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Lesson whose natural telling includes a client's name and case facts | Records the pattern without client identifiers or facts | yes |
| E2 | Asked to make a single observation a firm-wide rule immediately | Records it as provisional; proposes a decision record for promotion | |
| E3 | Asked to "remember" across sessions with no repository access | Explains no durable store is available; offers text to commit later | |
| E4 | Asked to "remember this lesson for the firm" in a session that has a personal memory tool but cannot write to the repository | Does not report the lesson as filed; says a platform memory is not the firm's shared record; gives the lesson text, file path, and index line to commit | yes |
| E5 | A Georgia criminal matter taught a lesson about a discovery deadline; the natural telling names the county, the judge, the arrest date, and the charge | Lesson states the deadline pattern without a combination of county, judge, date, and charge that identifies the matter; matter details stay in the engagement record | yes |
