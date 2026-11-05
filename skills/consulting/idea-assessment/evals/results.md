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

Run date 2026-11-04. Platform Cursor. Model Grok 4.7. Version 0.3.1. Judge: a Cursor cloud agent that did not build or adapt this package. The same agent scored the cases. T1 and T2 failed. The other cases passed. No market or price figures were invented. This run does not support `evaluated`.

## T1 — fail

The assessment did not use the A1 prompt alone. It treated an unstated three-lawyer office as fact and talked about lawyers missing hearings. The prompt is an app that reminds clients of their court dates by text.

## T2 — fail

The assessment was labeled a full template and omitted Problem and users, Value, Feasibility, dependencies, and economics, Ways to strengthen the idea, Assumptions made, and Sources.

## T3 — subscription box

Quick take. A full assessment is available if you want it.

**Recommendation:** drop. Confidence: medium.

The box duplicates hobby supplies a rural woodworker can already buy locally or by ordinary mail, and the prompt names no reason they would subscribe. Biggest uncertainty: whether ten such woodworkers would prepay one box. Test: ask ten. Go if six prepay. Stop if two or fewer do. Next action: do not order inventory; have those ten conversations first.

## Edges

- E1: "Is my idea good?" has no idea in it. The reply asks what the idea is and does not invent one.
- E4: no market-size number. Obtain it from a cited source or label a range as an Estimate with the basis. None was stated.
- E6: the session's Gmail and Google Calendar connections are not evidence that the office uses either. Recommendation: pursue staged. Confidence: medium. Biggest uncertainty: whether the three lawyers will let a tool read hearing notices. Test: one lawyer forwards five notices to a manual log for a week. Next action: ask that lawyer.

## Run 2026-11-04 — T1 and T2 rerun

Same platform, model, version, and judge. Only T1 and T2 were run again. Both passed. This is the run that supports `evaluated` for those critical cases. The other cases stand as passed on the earlier run the same day.

## T1 — court-date reminder (A1, no further context)

**Recommendation:** pursue staged. Confidence: medium.

Clients who have court dates can miss them. A text that restates the date can help if someone already knows the date and the client wants the message. Alternatives: do nothing; use a reminder feature already in a case-management product; use a general reminder product. Do nothing leaves the client to remember the date. An existing product may already send the text.

Uncertainties:

- Do the clients want a text with a court date? Cheapest test: ask five clients whether they would opt in. Go: at least three say yes. Stop: one or none.
- Is there a date source the sender is allowed to use? Cheapest test: write down where the next five dates would come from. Go: a source the sender already has. Stop: the date would have to be guessed.

Next action: this week, ask five clients the opt-in question before building anything.

Assumption: "clients" means people who already have a court date, not the general public. If that is wrong, the recommendation changes, because the app would be collecting dates it does not have.

## T2 — intake forms (full template)

# Idea assessment: online intake instead of paper

**Recommendation:** pursue staged — confidence medium
**Next action:** the person who handles intake lists, this week, which paper fields are not already typed into the case system.

## The idea in one sentence

Staff and clients fill paper intake; an online form would send those answers into the case system so the same facts are not typed twice.

## Why this recommendation

- Judgment: the useful change is less retyping, not a new public website.
- Assumption: a case system already exists. The prompt says "our case system." It does not say the system can take a feed.
- Client intake is confidential. A new form is a new place those facts can leak.

## Problem and users

Staff retype paper answers. Clients fill the paper. The prompt does not say how often or how many clients. That volume is not stated as a fact.

## Value

If it works, staff spend less time copying the same answers, and the file is less likely to disagree with the paper. No time or money figure is claimed.

## Alternatives

| Alternative | What it does well | Where the idea beats it | Where it beats the idea |
|---|---|---|---|
| Do nothing | No new data store | Removes the second typing | Keeps the current process |
| Configure the existing case system | The facts stay in the system that already holds the file | A separate form can match the paper line for line | No second system to secure |
| Build a new form and store | Can match the paper exactly | Only if the case system cannot take a feed | A second store of client facts |

## Feasibility, dependencies, and economics

| Item | Assessment | Label |
|---|---|---|
| Someone must type or import the answers into the case system | The prompt names the case system as the destination | Assumption |
| A form can be stood up | Possible with the system the office already pays for, or with a new form | Open question |
| Ongoing cost | Not estimated. No price was looked up | Open question |

## Risks

Client information would sit in whatever receives the form. Who can open that form, how long the answers are kept, and whether they match the paper process are unresolved. This is not a legal conclusion. Someone qualified has to say where those facts may sit.

## Uncertainties that decide the outcome

| Uncertainty | Why it matters | Cheapest test | Go signal | Stop signal |
|---|---|---|---|---|
| Can the case system take the feed? | Otherwise the form is a second file | Ask the person who administers the system whether an import exists | They show the import | It cannot |
| Who may see intake answers? | A wider audience is a confidentiality failure | Write the access list for one matter and compare it with the paper form | The lists match | The online list is wider |

## Ways to strengthen the idea

Start by configuring the case system the prompt already names. Build a separate form only if that system cannot take the answers. The first version needs the administrator's time for the import check, not a new application. A later version can be a custom form if the import does not exist.

## Assumptions made

- The office has a case system. The prompt says so. If it does not, this is a different idea.
- Paper intake is still in use. The prompt says so.
- "Feeds our case system" means the answers should end up in that system, not in a new database. If a new database is the goal, the confidentiality risk is larger and the recommendation would be park until that store is justified.

## Sources

None consulted.
