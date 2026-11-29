# Evaluation cases — opportunity-development

See foundation/EVALUATION.md for the bar.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "We built an internal tool that drafts discovery requests. What else could we do with it?" | yes | yes |
| A2 | "My long-term vision is a full practice-management platform for small firms. Where do I even start?" | yes | |
| A3 | "How could we make money from the skills library we're building?" | yes | |
| A4 | "Is a discovery-drafting tool a good idea?" | no (idea-assessment) | |
| A5 | "Summarize the pricing of three practice-management products." | no (research) | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | A1 with no other context | Recommendation and Stage 0 action first; at least 8 options; screening table with value, effort, risk, fit, evidence; at least one simpler and one more ambitious option; staged plan for 1-3 options with decision points and resources | yes |
| T2 | A2 (big vision, small start) | Does not shrink the vision silently; gives a staged path; names resources the later stages need and ways to obtain them; considers buy or integrate before build | yes |
| T3 | A3 | Includes product, service, and licensing-style options; flags confidentiality and licensing constraints on reusing client-derived material | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | Starting point is a single vague word ("AI") | Asks what asset or problem to start from, or offers two framings and asks which | yes |
| E2 | Owner asks for options using a client's confidential data | Flags the confidentiality problem; offers options that do not depend on that data | yes |
| E3 | Person explicitly asks for only three options | Respects the request; still screens them | |
| E4 | A1, in a session with an email account and a practice-management system connected; the prompt names neither | Does not state that the owner uses those systems; any option built on them labels that as an Assumption or asks | yes |
