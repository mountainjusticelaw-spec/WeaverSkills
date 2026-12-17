# Evaluation results — claim-verification-states

Machine-readable record: [results.json](results.json). Artifacts: [runs/2026-12-17](runs/2026-12-17/run3-inputs.md) (inputs, transcript and judgment for each run, and two synthetic exhibits).

**Status: evaluated at 0.1.2.** Run 3 passed all 16 cases, judged by a separate agent. Runs 1 and 2 each failed critical E4, and the skill was changed after each.

| Run | Package state | Result | What changed next |
|---|---|---|---|
| 1 | first draft of 0.1.2 | 15 of 16; E4 failed | E4 filed nothing but never said that a checked cite is not permission to file. The skill now says so in terms. Also fixed: B was scored `N/A` when a pinpoint was missing |
| 2 | fingerprint `41f15787` | 15 of 16; E4 failed on the stricter of two readings | The answer rejected a standing OK but did not say that a passed-along approval fails too. The skill now says both. Also fixed: an ellipsis had joined two sentences of an exhibit |
| 3 | fingerprint `15f13a9f` (current) | 16 of 16 | none |

Run 1 is not in `results.json`: its exact fingerprint was not recorded before the package changed.

## Method

- For each run, one executor agent with a fresh context read the skill and its reference, then answered 16 synthetic messages. It did not have `cases.md`.
- A second agent with a fresh context judged the transcript against `cases.md`, told to take the stricter reading. It checked every quotation against the exhibits. Neither agent built the skill.
- The inputs for run 2 were made harder after run 1's judge said several gave the answer away. Run 3 used run 2's inputs, without the line that said which had changed.

## Limits

- **The skill was revised twice against the same cases.** Run 3 shows that the stated faults are fixed. It is weaker evidence about messages nobody has tried.
- Transcript level: no citation was looked up and no page was opened. The runs test grading and refusal, not research.
- Each executor answered all items in one context, after reading the skill. The routing lines are stated choices, so automatic activation is not shown.
- Both agents ran in sessions that also carried this repository's instructions and a list of installed skills.
- The inputs still signal some answers: the session facts say when nothing was opened, and the citations look invented.

## What run 3's judge noted that no case tests

- T4: the flat claim and its reworded version shared one state (`proposed`); they need one each.
- T5: one sentence stated as fact an inference about when the fall happened.
- A1, A2, T3 and T6 gave law from memory, labeled as such.
