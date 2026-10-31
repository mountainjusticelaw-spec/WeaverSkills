---
name: institutional-learning
description: Capture what the firm learns from engagements, incidents, evaluations, research, and owner corrections as labeled lesson records, and retrieve relevant lessons before starting similar work. Labels each lesson by scope (general, industry, technology, or engagement-specific) and status (provisional, verified, superseded), keeps contrary evidence, keeps confidential client material out, and promotes a lesson to firm-wide guidance only through a recorded decision. Use at milestones, after surprises, mistakes, or incidents, at engagement close, when the owner corrects the approach, when asked to record a lesson or what was learned, or before starting work that resembles past work.
---

# Institutional Learning

## Purpose

Make the firm better over time without pretending to remember more than it does. Neither platform has reliable memory across sessions or across Claude and ChatGPT/Codex; the repository does. This skill turns experience into short, labeled, findable records, and checks them before repeating similar work.

## When to use

- **Capture**: a milestone is reached; something surprising, wrong, or costly happened; an evaluation produced an insight; the owner corrected an approach; an engagement closes; someone says "remember this" or "lesson learned".
- **Retrieve**: before starting work similar to past work (same kind of skill, same technology, same type of engagement).
- **Review**: a lesson is contradicted by new evidence, or a periodic tidy-up is due.

## When not to use

- A decision that binds the firm: write a decision record (in WeaverSkills, `decisions/`).
- Engagement-specific facts with no reuse value: keep them in the engagement record.
- Anything confidential: never record client facts; record the pattern only.

## Capture

1. **Decide whether it is worth keeping.** Would a future agent act differently knowing it? If not, skip it.
2. **State the lesson in one sentence** as practical guidance ("Check per-folder licenses, not the root").
3. **Describe what happened** briefly, linking records (PRs, evaluations, handoffs) rather than copying them.
4. **Label the evidence** for each statement: Verified, Source-reported, Assumption, Estimate, Judgment.
5. **Set scope**: general, industry (name it), technology (name it), or engagement-specific (name it).
6. **Set status**: `provisional` when seen once or not yet checked; `verified` when confirmed by evidence or repetition, with the evidence linked.
7. **Record limits and contrary evidence**: where it does not apply, and anything that cuts against it. For lessons drawn from an engagement, say explicitly which details stay in the engagement record only.
8. **File it** using [references/lesson-template.md](references/lesson-template.md) (in WeaverSkills: `knowledge/lessons/YYYY-MM-DD-<topic>.md`, plus a line in the `knowledge/README.md` index) and commit it on the working branch.

Capture during work, not only at the end; details fade fast and sessions end without warning.

## Retrieve

1. Search the knowledge records for the technology, task type, or engagement type at hand (for example `grep -ril "<term>" knowledge/`), and scan the index.
2. Read matching lessons; note their status and scope. Apply verified lessons; treat provisional ones as hypotheses to watch.
3. Mention the lessons you applied in the work's report, so their usefulness can be judged later.

## Review and promote

- When new evidence contradicts a lesson, add it under "Limits and contrary evidence"; if the lesson no longer holds, mark it `superseded` and link its replacement. Do not delete it.
- When a lesson suggests changing a skill, template, or the foundation, draft the change as a proposal (a branch or a decision record) and leave the existing guidance untouched until it is accepted; never quietly rewrite general skills from one engagement's experience.
- One experience is not a rule. To make a lesson firm-wide guidance (for example, a change to the foundation or a skill), propose a decision record that cites the evidence. The owner decides.

## Output

Capture: the committed lesson file and index line, with a one-line note to the person. Retrieve: a short list of relevant lessons and how they change the plan.

## Quality bar

- Lesson stated as actionable guidance in one sentence.
- Fewer, well-supported lessons beat many speculative ones; never invent a lesson to fill a record.
- Scope and status set; evidence labeled; limits stated.
- No confidential client material; links instead of copies.
- Index updated.

## Known limitations

- Retrieval depends on searching files; until a searchable index exists (Stage 3 of the firm's storage plan), use clear titles and keywords.
