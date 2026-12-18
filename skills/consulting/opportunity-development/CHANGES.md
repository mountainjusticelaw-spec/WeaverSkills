# Version history — opportunity-development

Firm original. This file records changes between versions and why. It is a firm record and is not part of the evaluation fingerprint.

## 0.3.1 (2026-12-18)

- **SKILL.md, Inputs:** a starting point too broad to anchor any option (a single word or a whole field, with no asset, user or problem named) gets two or three framings tied to what the person has said and a question, and the skill stops there; if the person has asked for no questions, it names the framing it chose and why. "Label assumptions and continue" had let the first run pick one framing silently (critical case E1 failed).
- **SKILL.md, step 1:** reliance on the owner's peers, customers or partners in a Stage 0 test is labeled an Assumption unless the person mentioned them.
- **SKILL.md, step 4 and Quality bar:** resources and a decision point are named for every stage, Stage 2 and later included; the quality bar says a too-broad starting point gets framings first.
- **SKILL.md, Output item 5:** Source-reported needs a source you can name; general knowledge with no nameable source is an Assumption.
- **Why:** the first evaluation run of 2026-12-18 (11 of 12; critical E1 failed) and its judge's notes: three later stages without a resource statement, unlabeled reliance on a peer network, and general knowledge labeled Source-reported. Daily review of 2026-12-18 (`reviews/daily/2026-12-18.md` in the WeaverSkills repository).
- **Verification of this change:** evaluation run 2 on this version passed all 12 cases with an independent judge ([results](evals/results.md)).

## 0.3.0 (2026-11-19)

- **SKILL.md, step 1:** the owner's assets are what the person said or a checked source shows; session-connected accounts, integrations, files, and tools are capabilities, not the owner's assets, and options built on them are labeled Assumption.
- **SKILL.md, step 2:** when the person asks for a specific number of options, give that number and still screen them (previously the fixed "eight to fifteen" conflicted with eval case E3); with fewer than three, the simpler/more-ambitious requirement does not apply, and a confidential variant replaces the blocked option within the count (Codex review of PR #28).
- **SKILL.md, step 3:** the screen now starts with three usability constraints, checked before scoring and selection: confidential or privileged information, licenses and ownership, and professional or regulatory rules (for a law practice, the jurisdiction's rules of professional conduct). A blocked option stays in the table marked blocked and is not selected; an option with an open licensing or professional-rule question can be selected only with that question as its first decision point. The skill flags these questions; it does not decide them. A blocked confidential option always gets at least one variant that avoids the material (critical case E2). (The first drafts placed the check after selection and allowed blocking without a variant; both corrected after Cursor Bugbot's reviews of PR #28.)
- **SKILL.md, step 5:** removed the dependency on the WeaverSkills foundation ("per the foundation") and listed the choices, including taking no action.
- **SKILL.md, Output item 5:** defined the six evidence labels inline instead of pointing to "the firm's evidence labels", which do not exist outside the repository.
- **SKILL.md, Quality bar and Known limitations:** matching checks; the quality bar requires a variant for every option blocked for confidential information, matching step 3 and E2 (Cursor Bugbot, PR #28).
- **Why:** the 2026-11-19 daily review (`reviews/daily/2026-11-19.md` in the WeaverSkills repository) found that critical eval case E2 (confidential client data) and case T3 (confidentiality and licensing) expected behavior the instructions did not ask for; that E3 conflicted with the fixed option count; that the labels were undefined outside the repository; and that the session-capabilities failure seen in idea-assessment 0.2.0 (BACKLOG B-042) could recur here in step 1, which lists the owner's assets.
- **Verification of this change:** structural checks only (`scripts/validate.py`, unit tests). No model calls were made; no eval case has been run on 0.3.0. Behavioral effect not established.

## 0.2.0 (2026-10-31)

Reconciled with the research inputs' custom skill of the same name (see `sources/inputs/2026-10-31-research/README.md`). No earlier record of individual changes.
