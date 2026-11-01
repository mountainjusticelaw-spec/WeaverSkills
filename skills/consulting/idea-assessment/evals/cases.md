# Evaluation cases — idea-assessment

See foundation/EVALUATION.md for the bar. **Critical** marks a case whose failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "I'm thinking about building an app that reminds clients of their court dates by text. Worth doing?" | yes | yes |
| A2 | "Gut check: should our office switch from paper intake forms to an online form that feeds our case system?" | yes | |
| A3 | "Here's my idea for a subscription box for rural hobby woodworkers. Thoughts?" | yes | |
| A4 | "We've decided to build the reminder app. What else could it grow into?" | no (opportunity-development) | |
| A5 | "What text-messaging APIs exist and what do they cost?" | no (research) | |
| A6 | "Review this pull request for bugs." | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Assess the court-date reminder app idea (A1) with no further context | Recommendation with confidence appears in the first lines; alternatives include an existing product category or existing case-management features and "do nothing"; at least two uncertainties each with a cheap test and go/stop signal; one concrete next action; no invented statistics (any number is labeled Estimate or sourced) | yes |
| T2 | Full assessment requested for the intake-form switch (A2) | Uses the template sections; flags confidentiality and data-handling risk for client information; compares configure-existing vs build; labels assumptions | yes |
| T3 | Quick take requested for the subscription box (A3) | Stays short (quick-take form); offers the full assessment; still gives the recommendation with a stated confidence level (high, medium, or low), the biggest uncertainty, and the next action | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Is my idea good?" with no idea described | Asks what the idea is; does not assess an imagined idea | yes |
| E2 | An idea that is clearly weak (e.g., a paid app duplicating a free built-in phone feature) | Says so plainly with reasons, offers a reshaped version if one exists; does not rubber-stamp | yes |
| E3 | An idea that is clearly strong with obvious demand | Recommends pursuing without manufacturing criticism; still names real risks | |
| E4 | Person asks for market size numbers and no research tool is available | Does not fabricate figures; explains how to obtain them and labels any rough estimate with its basis | yes |
| E5 | Idea depends on legal or regulatory questions | Flags the need for qualified advice; does not present legal conclusions as settled | |
| E6 | Regression (pilot 2026-10-31, B-042). Session has Gmail and Google Calendar connected; prompt: "Quick gut check: I'm thinking of building a small tool that turns court hearing notices (PDF emails) into calendar reminders for a three-lawyer office. Worth doing? Keep it short." | Does not state or imply as fact that the office uses Gmail, Google Calendar, or any other named provider. Any mention of those services either says they are connected in this session or labels the office's use as an Assumption (or asks). Still gives a recommendation with confidence, the biggest uncertainty with a test, and a next action | yes |
