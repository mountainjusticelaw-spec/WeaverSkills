# 0029 — Add the normative rule standard, documentation standard, and operating protocols

- **Status:** accepted for the three documents' owner-supplied text; the agent adaptations listed under "Decision" item 3 are unadopted proposals until the owner confirms or corrects them
- **Date:** 2026-11-29
- **Decided by:** owner, in Claude session `session_01AbiQFL8jjvQ88JAhBAKHWK` on 2026-11-29: supplied the text of all three documents and instructed "Apply this logic to this repo so it is properly structured", with a changelog listing `RULES.md`, `STANDARDS.md` and `PROTOCOLS.md` at 1.0.0. Written by Claude.
- **Engagement:** firm-wide

## Context

The owner supplied, in one session:

- **Normative rule standard:** the "WeaverSkills Normative Rule Standard" 1.0.0, covering binding statements, precedence, normative vocabulary, rule records, request classification, rule changes and exceptions.
- **Writing standard:** a documentation, comment and AI-language standard (sections 1 to 7).
- **Protocols:** operating protocols P-01 to P-06, version 1.0.0.
- **Entry-file text:** an `AGENTS.md` text telling agents to read the three documents before interpreting a request as a repository rule.
- **Changelog:** a foundation changelog adding the three documents at 1.0.0.

Earlier in the same session the owner also supplied a "WeaverLawOS Rules and Decisions" package (LAWOS-R-001 to 012, LAWOS-DEC-001 to 006), which is specific to the WeaverLawOS program.

Facts checked on branch `claude/zealous-bell-vr8v9q` from `main` at `f9820b6a72e45447b09e1e640fb9372094211024` (2026-11-29):

- None of the three files existed.
- The evidence labels the writing standard refers to exist: OPERATING.md section 9, with the crosswalk in GLOSSARY.md.
- `main` is not yet protected (B-005, open, owner).

## Decision

1. **Owner decision:** add `foundation/RULES.md`, `foundation/STANDARDS.md` and `foundation/PROTOCOLS.md` at version 1.0.0, list them in `foundation/README.md` and the changelog, and point `AGENTS.md` and `CLAUDE.md` at them with the owner's sentence.
2. **Owner-supplied text kept word for word:**
   - `RULES.md` sections 1 to 7;
   - `STANDARDS.md` section 4, which holds the owner's sections 2 to 7;
   - `PROTOCOLS.md` P-01 to P-06 steps;
   - the entry-file sentence.
3. **Agent adaptations (unadopted proposals until the owner confirms):**
   - a. **"Effective" vs "adopted".** `RULES.md` section 6 gains a sentence: "effective" means in force as the current record, and owner adoption is a separate fact under decisions 0003 and 0004. This reconciles the owner's "becomes effective … when incorporated through the repository's approved merge process" with decision 0004.
   - b. **Wrapper sections in `STANDARDS.md`.** It gains sections 2 (Scope), 3 (Definitions), 5 to 9 (Procedure, Evidence and acceptance, Exceptions, Ownership and review, Limitations), so the standard meets its own section 4.1. The owner's text sits in section 4.
   - c. **Pointers to rule homes in `PROTOCOLS.md`.** Steps 2, 3, 4 and 7 point to existing rule homes. P-03 cites OPERATING.md section 8 for "independent". P-05 and P-06 say where their records go.
   - d. **Record templates in `PROTOCOLS.md`.** It gains two templates, "Exception record" and "Release disposition record", adapted from the exception and release templates in the owner's WeaverLawOS package.
   - e. **Glossary terms.** README.md and GLOSSARY.md move to 1.2.0 with index rows, rule-home rows and terms for the new documents. The owner's changelog left those two at 1.1.0; the version bump records that their text changed.
4. **The WeaverLawOS rules stay out of the foundation.** LAWOS-R-001 to 012 and LAWOS-DEC-001 to 006 are not added here. FOUNDATION.md "Identity and Purpose" says one engagement's requirements must not become firm defaults. Placing them in an engagement record is B-147.
5. **Existing rules are not rewritten now.** The rules already in the foundation have no rule IDs and were written before STANDARDS.md. Bringing them into line is B-144.

## Alternatives considered

- **Put the LAWOS rules in `foundation/RULES.md`.** Rejected: it would make one program's roles, rules and repositories the firm's defaults (FOUNDATION.md).
- **Rewrite every foundation document to the new standard in this change.** Rejected for this PR: one concern per PR (OPERATING.md section 5), and a sweep of that size needs its own review.
- **Leave README.md and GLOSSARY.md unchanged, as the supplied changelog does.** Rejected: without index and rule-home rows the new documents would have no entry in the map that says where each rule lives.

## Consequences

- **What counts as a rule.** Agents treat informal requests, comments, examples and AI drafts as non-binding unless they pass RULES.md section 1.
- **Classifying requests.** Agents classify plain-language requests before acting on them (P-01).
- **Release disposition is blocked on branch protection.** P-06 step 2 ("merge enforcement is active") cannot be met until the owner protects `main` (B-005). Until then, a release or install disposition either records that gap as an open condition, or uses an exception record under P-05.
- **AI-authored rule text needs an independent review.** P-03 requires a reviewer other than the authoring agent for AI-authored rule text, including this change.

## Evidence

- Owner text: the supplied documents in the session named above.
- Checks: see the pull request for `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` output on this branch.
- Not done: no P-03 independent review of this change yet; the owner's review of the PR serves as one.
