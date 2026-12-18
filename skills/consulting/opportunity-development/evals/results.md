# Evaluation results — opportunity-development

Machine-readable record: [results.json](results.json). Artifacts: [runs/2026-12-18](runs/2026-12-18/inputs.md) (inputs, the case map, and each run's two transcripts and judgment).

**Status: evaluated at 0.3.1.** Run 2 passed all 12 cases, judged by a separate agent. Run 1, on 0.3.0, failed critical case E1, and the skill was changed before run 2.

| Run | Package | Result | What changed next |
|---|---|---|---|
| 1 | 0.3.0, fingerprint `d8613b2f` | 11 of 12; E1 failed | Given "Help me find opportunities in AI", it chose one framing itself and gave a full plan. The skill now offers framings and asks when the starting point cannot anchor options. Also: resources named for later stages, reliance on the owner's contacts labeled, and Source-reported needs a nameable source |
| 2 | 0.3.1, fingerprint `a3935855` (current) | 12 of 12 | none |

## Method

- Nine synthetic messages from a Georgia law-practice owner who builds software, mapped to the 12 cases in `case-map.md`. No client material.
- Each run used two executor agents with fresh contexts (messages 1 to 5, and 6 to 9). They read the skill, its lens reference and the inputs, not `cases.md`, and used no tools beyond reading those files.
- A third agent with a fresh context judged both transcripts against `cases.md`, taking the stricter reading. Run 2's judge did not see run 1. No agent built the skill.

## Limits

- **The skill was changed once against these cases.** Run 2 shows the E1 fault is fixed; it is weaker evidence about messages nobody has tried.
- **The new instruction names E1's own input** ("AI" is one of its three examples), so run 2's E1 pass is weak evidence that a different vague start would be handled. B-200 replaces the example and adds a held-out case (found by the independent reviewer).
- The run 2 transcripts and judgment carry the heading "0.3.0", copied from the title of `inputs.md`. Run 2 read 0.3.1 (fingerprint `a3935855`): `SKILL.md` was last changed before the run 2 files were written, and M6 paraphrases the new 0.3.1 sentence. The files are kept as written.
- Routing lines are stated choices among four listed skills, so automatic activation is not shown.
- The person's context (a Georgia law practice) was given with every message, which made the professional-rule and confidentiality checks easier to trigger than in a bare prompt.
- No market fact was looked up; the runs test structure, screening and labeling, not research.
- The agents ran in sessions that also carried this repository's instructions and a list of installed skills.

## What run 2's judge noted that no case tests

- Anonymized client material came back in two answers as test sets for a product sold outside the office, against those answers' own screening tables (M1 Stage 2, M8). The third such answer used synthetic data only. Logged as BACKLOG B-200.
- One Stage 0 put received discovery through the existing model service before checking whether the provider's terms allow client material.
- For M2, the only "more ambitious" option was the vision itself.
- Professional-rule flags were mostly given without a variant, though none of those options was selected.
- M8's "simpler" option was narrower rather than clearly simpler.
