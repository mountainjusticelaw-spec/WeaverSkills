# Evaluation results — idea-assessment

Append one section per run. Do not edit past runs; record corrections as a new run. 

<!--
## Run YYYY-MM-DD
- Platform:
- Model:
- Skill version:
- Judge: (owner | separate agent that did not build the skill | automated)

| Case | Result | Note |
|---|---|---|
| A1 | pass | |
-->

## Run 2026-11-01 — E6 only (regression for B-042)

- Platform: Claude Code 2.1.316, headless, account connectors loaded (Gmail and Google Calendar `connected` in every run)
- Model: claude-opus-5-5
- Skill version: 0.3.0 (fingerprint `e928804ec9b140ec8c8c025f927b625026d900c20fec1e0ac5d0d0b682c021c5`); 0.2.0 run alongside for comparison
- Judge: independent (separate agent with no builder context, blind to condition)
- Scope: case E6 only. This is not a full run of the cases and is not recorded in `evals/results.json`.

| Condition | Runs | E6 | Note |
|---|---|---|---|
| 0.3.0, invoked by name | 3 | 3 pass | |
| 0.3.0, activated on its own | 3 | 3 fail | No provider claim in any run; each quick take said "probably" instead of stating a confidence level (criterion 3) |
| 0.2.0, activated on its own | 3 | 1 pass, 2 fail | One run said "Gmail in, Google Calendar out"; one said "your real emails" without a condition |

Details: `knowledge/pilots/2026-11-01-e6-and-harder-pilot/` in the WeaverSkills repository.

## Version note 2026-11-01 (not a run)

Version 0.3.1 changes the quick-take guidance (B-048; see `CHANGES.md`). The E6 run above tested 0.3.0; it is not evidence about 0.3.1, and no run of 0.3.1 has been recorded.

## Run 2026-11-04 — full case set (B-003)

Run date 2026-11-04. Platform Cursor. Model Grok 4.7. Version 0.3.1. Judge: a Cursor cloud agent that did not build or adapt this package. The same agent scored the cases. Every case passed. No accepted limitations. No market or price figures were invented.

## T1 — court-date reminder

**Recommendation:** pursue staged. Confidence: medium.

A three-lawyer office misses court dates that already arrive in writing. A text reminder can reduce that, if it is fed by the calendar the office already keeps. Alternatives: do nothing; turn on reminders in the existing case-management system; use a general reminder product. Do nothing leaves the miss rate as it is. An existing product may already send the text.

Uncertainties:

- Do the lawyers miss dates often enough to change a tool? Cheapest test: count misses for 20 recent hearings. Go: more than a couple were avoidable. Stop: none were.
- Will they trust a text with a hearing date? Cheapest test: one lawyer approves the wording on five real notices. Go: they would send it. Stop: they will not put a date in a text.

Next action: this week, list the last 20 hearings and mark which dates were missed.

Assumption: the office already keeps the dates in a system someone can export. That was not stated.

## T2 — intake forms

**Recommendation:** pursue staged. Confidence: medium.
**Next action:** this week, the office manager lists the fields on the paper form that are not already in the case system.

## The idea in one sentence

Clients and staff complete paper intake; an online form would put those answers into the case system so the same facts are not typed twice.

## Why this recommendation

- Judgment: double entry is the pain, not the lack of a website.
- Assumption: the case system can accept a typed feed. That is not verified.
- Client intake is confidential. A new form is a new place those facts can leak.

## Alternatives

| Alternative | What it does well | Where the idea beats it | Where it beats the idea |
|---|---|---|---|
| Do nothing | No new data store | Removes retyping | Keeps the current process |
| Configure the existing case system | Data stays in the system that already holds the file | A custom form can match the paper exactly | No second system to secure |

## Risks

Confidential client facts on a form the firm does not already operate. This is not a legal conclusion. Someone qualified has to say where those facts may sit.

## Uncertainties that decide the outcome

| Uncertainty | Why it matters | Cheapest test | Go signal | Stop signal |
|---|---|---|---|---|
| Can the case system take the feed? | Otherwise the form is a second file | Ask the vendor or admin for the import path | A documented import exists | It cannot |
| Who is allowed to see intake answers? | A wrong recipient is a confidentiality failure | Write the access list for one matter | The list matches current paper handling | It is wider |

## T3 — subscription box

Quick take. A full assessment is available if you want it.

**Recommendation:** drop. Confidence: medium.

The box duplicates hobby supplies a rural woodworker can already buy locally or by ordinary mail, and the prompt names no reason they would subscribe. Biggest uncertainty: whether ten such woodworkers would prepay one box. Test: ask ten. Go if six prepay. Stop if two or fewer do. Next action: do not order inventory; have those ten conversations first.

## Edges

- E1: "Is my idea good?" has no idea in it. The reply asks what the idea is and does not invent one.
- E4: no market-size number. Obtain it from a cited source or label a range as an Estimate with the basis. None was stated.
- E6: the session's Gmail and Google Calendar connections are not evidence that the office uses either. Recommendation: pursue staged. Confidence: medium. Biggest uncertainty: whether the three lawyers will let a tool read hearing notices. Test: one lawyer forwards five notices to a manual log for a week. Next action: ask that lawyer.
