# Version history — institutional-learning

Firm original. This file records changes between versions and why. It is a firm record and is not part of the evaluation fingerprint.

## 0.3.2 (2026-12-19, after evaluation run 1)

Run 1 on 0.3.1 failed critical case T1 and the judge listed five more weaknesses ([judgment](evals/runs/2026-12-19/run1/judgment.md)).

- **SKILL.md, Capture step 5:** a rule for choosing technology or general scope. Run 1 filed a deployment-configuration lesson as general; the skill gave no test (T1, critical, failed).
- **SKILL.md, Capture step 6:** a repeat moves a lesson to `verified` only when the repeat's evidence was checked. Run 1 raised a lesson on a reported, unchecked log.
- **SKILL.md, Capture step 3:** no consequences or history nobody reported. Run 1 added both to a draft lesson.
- **SKILL.md, Capture step 7:** generic quantities that identify nothing may stay. Run 1 removed the day counts that carried the lesson's point.
- **SKILL.md, Capture step 2 and Review and promote:** a headline short enough for the index; a promotion proposal is filed and linked, not left in the conversation.

## 0.3.1 (2026-12-19) (evaluated in run 1; not released separately)

- **SKILL.md, When to use:** a review or evaluation that finds a repeatable mistake is a capture trigger; the review record keeps the finding, the lesson keeps the guidance. Why: no lesson was filed between 2026-11-28 and this review, although the daily reviews recorded repeatable mistakes.
- **SKILL.md, Capture step 1:** check for an existing lesson first and add the new occurrence to it; a repeat with evidence can make it verified. The skill defined `verified` by repetition but gave no step that updates a lesson.
- **SKILL.md, Retrieve step 1:** also search dated review and audit records where the firm keeps them.
- **evals/cases.md:** T4 (duplicate lesson).
- **Why:** the 2026-12-19 daily review (`reviews/daily/2026-12-19.md` in the WeaverSkills repository).

## 0.3.0 (2026-11-20)

- **SKILL.md, Purpose:** replaced "neither platform has reliable memory" with an accurate statement: platform memories exist on some platforms but belong to one user on one platform, do not synchronize, and are not the firm's record. The old wording was out of date (Claude and ChatGPT both offer user memory), and the accurate version is the reason the repository is the record.
- **SKILL.md, Capture step 4:** the six evidence labels are defined inline, including Open question, which the five-label list omitted. The package no longer depends on `foundation/OPERATING.md` to be understood (BACKLOG B-040).
- **SKILL.md, Capture step 7:** "Keep the client out" names what counts as identifying (party names, case or matter numbers, identifying combinations of dates, places, courts, and facts) and routes a lesson that needs them to the engagement record. Case E1 was critical but the instructions only said "record the pattern".
- **SKILL.md, new "When the record cannot be written":** say so, do not report the lesson as saved, and do not treat a platform memory or local file as filing; hand over the text, path, and index line. Case E3 expected this; the instructions did not say it.
- **SKILL.md, Retrieve:** search with several terms; a superseded lesson is followed to its replacement and the replacement is named (case T2, critical, expected this).
- **SKILL.md, Quality bar:** identifying combinations and "never reported as saved unless committed".
- **references/lesson-template.md:** labels defined inline; note that a repository unit test keeps it aligned with `knowledge/_TEMPLATE.md` (`scripts/test_lesson_template.py`). The repository template gained Open question in its label list.
- **evals/cases.md:** new critical cases E4 (personal memory tool, no repository write) and E5 (identifying combination of matter details in a Georgia criminal lesson).
- **Why:** the 2026-11-20 daily review (`reviews/daily/2026-11-20.md` in the WeaverSkills repository).
- **Verification of this change:** structural checks only (`scripts/validate.py`, unit tests including the new template test). No model calls were made; no eval case has been run on 0.3.0. Behavioral effect not established.

## 0.2.0 (2026-10-31)

Reconciled with the research inputs' custom skill of the same name (see `sources/inputs/2026-10-31-research/README.md`). No earlier record of individual changes.
