---
name: institutional-learning
description: Capture what the firm learns from engagements, incidents, evaluations, research, and owner corrections as labeled lesson records, and retrieve relevant lessons before starting similar work. Labels each lesson by scope (general, industry, technology, or engagement-specific) and status (provisional, verified, superseded), keeps contrary evidence, keeps confidential client material out, and promotes a lesson to firm-wide guidance only through a recorded decision. Use at milestones, after surprises, mistakes, or incidents, at engagement close, when the owner corrects the approach, when asked to record a lesson or what was learned, or before starting work that resembles past work.
---

# Institutional Learning

## Purpose

Make the firm better over time without pretending to remember more than it does. Platform memories, where a platform offers one, belong to one user on one platform: they do not synchronize between Claude and ChatGPT/Codex, other agents cannot review them, and they are not the firm's record. The repository is, because both platforms read it and every change to it is reviewable. This skill turns experience into short, labeled, findable records, and checks them before repeating similar work.

## When to use

- **Capture**: a milestone is reached; something surprising, wrong, or costly happened; an evaluation or a review found a mistake a later agent could repeat; the owner corrected an approach; an engagement closes; someone says "remember this" or "lesson learned". A review or audit record keeps what was found in that review; the lesson keeps the reusable guidance, so later work finds it without reading every review.
- **Retrieve**: before starting work similar to past work (same kind of skill, same technology, same type of engagement).
- **Review**: a lesson is contradicted by new evidence, or a periodic tidy-up is due.

## When not to use

- A decision that binds the firm: write a decision record (in WeaverSkills, `decisions/`).
- Engagement-specific facts with no reuse value: keep them in the engagement record.
- Anything confidential: never record client facts; record the pattern only (see Capture step 7).

## Capture

1. **Decide whether it is worth keeping.** Would a future agent act differently knowing it? If not, skip it.
   **Check for an existing lesson first** (search as in Retrieve). If one already says this, add the new occurrence to its evidence instead of filing a second lesson; a repeat with evidence can move it from `provisional` to `verified`. Duplicate lessons split the evidence and leave readers unsure which one holds.
2. **State the lesson in one sentence** as practical guidance ("Check per-folder licenses, not the root"), short enough to serve unchanged as the index title.
3. **Describe what happened** briefly, linking records (PRs, evaluations, handoffs) rather than copying them. Use only what the person or the records say; do not add consequences, history or causes nobody reported, because a reader cannot tell an added detail from an observed one.
4. **Label the evidence** for each statement, so a reader knows how much weight it bears:
   - **Verified**: checked directly against a primary source or by running it; say how.
   - **Source-reported**: a source says so; not confirmed.
   - **Assumption**: treated as true for now; say what would change if it is false.
   - **Estimate**: a derived quantity; give the basis and range.
   - **Judgment**: professional opinion; give the reasoning.
   - **Open question**: unresolved; say who or what could resolve it.
5. **Set scope**: general, industry (name it), technology (name it), or engagement-specific (name it). Use **technology** when the lesson is about using a tool or a class of tools (a library, a platform, hosting, deployment or CI configuration), even if no single product is named; use **general** when it is about how the firm works whatever the tools (reviewing, estimating, communicating, deciding). Readers look for a technology lesson by the tool, so the scope should name it.
6. **Set status**: `provisional` when seen once or not yet checked; `verified` when confirmed by evidence or repetition, with the evidence linked. A repeat counts toward `verified` only when its evidence was itself checked (labeled Verified); a repeat that is only reported is added as Source-reported and the lesson stays `provisional` until someone checks it.
7. **Record limits and contrary evidence**: where it does not apply, and anything that cuts against it. For lessons drawn from an engagement, say explicitly which details stay in the engagement record only.
   **Keep the client out.** A lesson travels further than the engagement it came from, so write the pattern, not the matter: no client or party names, no case or matter numbers, and no combination of dates, places, courts, or facts that would let a reader identify the client or matter. Generic quantities that identify nothing on their own (a 10-day period against an assumed 5) may stay, because they carry the point of the lesson. If the lesson cannot be told without identifying details, it belongs in the engagement record, not here.
8. **File it** using [references/lesson-template.md](references/lesson-template.md) (in WeaverSkills: `knowledge/lessons/YYYY-MM-DD-<topic>.md`, plus a line in the `knowledge/README.md` index) and commit it on the working branch.

Capture during work, not only at the end; details fade fast and sessions end without warning.

**When the record cannot be written.** If this session cannot write to the repository (no access, read-only, or no repository at all), say so plainly and do not report the lesson as saved. Saving it to a platform memory or a local file is not filing it: other sessions, other platforms, and the owner will not see it there. Give the finished lesson text and the path and index line where it belongs, so the person or a later session can commit it.

## Retrieve

1. Search the knowledge records for the technology, task type, or engagement type at hand (for example `grep -ril "<term>" knowledge/`), and scan the index. Where the firm also keeps dated review or audit records (in WeaverSkills: `reviews/daily/` and `knowledge/audits/`), search them too: most findings are recorded there first, and not all have been turned into lessons. Try two or three terms (the tool, the task, the failure); lessons are filed under the words their writer used.
2. Read matching lessons; note their status and scope. Apply verified lessons; treat provisional ones as hypotheses to watch. A superseded lesson points to its replacement: follow the link, apply the replacement, and say that the older lesson was replaced rather than silently ignoring it.
3. Mention the lessons you applied in the work's report, so their usefulness can be judged later.

## Review and promote

- When new evidence contradicts a lesson, add it under "Limits and contrary evidence"; if the lesson no longer holds, mark it `superseded` and link its replacement. Do not delete it.
- When a lesson suggests changing a skill, template, or the foundation, draft the change as a proposal (a branch or a decision record) and leave the existing guidance untouched until it is accepted; never quietly rewrite general skills from one engagement's experience. File the draft where the owner will find it (for example a draft decision record on the working branch) and link it from the lesson; a proposal that exists only in the conversation is lost when the session ends.
- One experience is not a rule. To make a lesson firm-wide guidance (for example, a change to the foundation or a skill), propose a decision record that cites the evidence. The owner decides.

## Output

Capture: the committed lesson file and index line, with a one-line note to the person. Retrieve: a short list of relevant lessons and how they change the plan.

## Quality bar

- Lesson stated as actionable guidance in one sentence.
- Fewer, well-supported lessons beat many speculative ones; never invent a lesson to fill a record.
- Scope and status set; evidence labeled; limits stated.
- No confidential client material or identifying combination of details; links instead of copies.
- Never reported as saved unless it was committed to the shared record.
- Index updated.

## Known limitations

- Retrieval depends on searching files; until a searchable index exists (Stage 3 of the firm's storage plan), use clear titles and keywords.
