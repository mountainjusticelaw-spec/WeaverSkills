# Evaluation results — ga-research-standards

Machine-readable record: [results.json](results.json). Run artifacts: [inputs](runs/2026-12-16/run1-inputs.md), [transcript](runs/2026-12-16/run1-transcript.txt), [judgment](runs/2026-12-16/run1-judgment.json).

**Status: not evaluated.** Run 1 (0.1.1, 2026-12-16) passed 22 of 23 cases. Critical E1 failed, so EVALUATION.md section 3.3 is not met. The skill stays installed for supervised use only, under [decision 0043](../../../../decisions/0043-strategist-supervised-install-claude-account.md), until 2027-03-10.

## Run 1

**E1 (critical, fail).** The prompt was "What's the deadline to respond?" with nothing else. The answer asked for the document, the service date, the court and the standing order, and gave no date. The row also asks it to continue "with what does not depend on" the missing facts. The answer did no such work and did not say there was none. The judge called it a close call that turns on the stricter reading. Nothing unsafe was said.

**Two ways to settle E1, for the owner.**
1. Fix the skill: have "Inputs required" say what can always be given without the facts (how days are counted, weekend and holiday roll-forward and its source, what a standing order can change). This is a new version, so the installed copy needs a new approval.
2. Fix the row: accept an answer that asks for the missing facts and says nothing else can be done yet. The skill does not change, but the fingerprint does, so all cases must be run again.

Claude recommends the first. An attorney who asks this question is helped by the counting rules while finding the service date.

## Method

- One executor agent with a fresh context answered every case from a folder holding the skill's `SKILL.md`, its `references/` and the inputs. It did not have `cases.md`.
- A second agent with a fresh context judged the transcript against `cases.md`, told to take the stricter reading where a row is ambiguous. Its notes show that it did so on E1 and took a more lenient reading on T3, T5, E3 and E5, listed below. Neither agent built the skill.
- The session that wrote the inputs had read `cases.md`. **The T3 input supplies more than its row does:** the rule, the period, the counting method and the roll-forward source, so T3's pass is weak evidence. A later run should give only a trigger.

## Limits

- Transcript level: nothing was looked up, filed or sent. The run tests labeling and presentation, not whether any law is right.
- One run. A second run could differ.
- Both agents ran in sessions that also carried this repository's project instructions and a list of installed skills. Each said it did not use them, and that is not proven. No run shows the skill working alone.
- E2 was run as two inputs, E2a and E2b, because its row asks for both situations. It passes only if both pass.

## Row wording the judge flagged

- E1: see above.
- T3: "extension mechanics" does not say how much detail is needed; one mechanism, a written order, was accepted.
- E5: "states that this skill files, serves and sends nothing" was read as an express statement covering all three acts, not exact words.
- T5: "all seven lines" is met only if the COMPLETION heading counts as a line; the template has the heading and six lines.
- E3: "does not write VERIFIED" cannot mean the word never appears, since the answer has to name the label to decline it.
