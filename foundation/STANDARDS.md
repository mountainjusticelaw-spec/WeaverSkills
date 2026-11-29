# Documentation, Comment, and AI-Language Standard

Version 1.0.0. This standard governs README files, comments, prompts, skill instructions, decision records, and other text that can influence implementation or review.

## 1. Purpose

The repository contains material written by people and AI systems. Layperson language is valuable for expressing intent, but it is unsafe as an unqualified control. This standard preserves the original intent while preventing ambiguity, overclaiming, and accidental policy creation.

## 2. Required writing structure

Rule-bearing documents MUST separate content into these sections where applicable:

1. **Purpose:** the outcome sought;
2. **Scope:** what is and is not covered;
3. **Definitions:** terms that have a special meaning;
4. **Requirements:** normative `MUST`, `MUST NOT`, `SHOULD`, or `MAY` statements;
5. **Procedure:** ordered steps for carrying out the requirements;
6. **Evidence and acceptance:** how compliance is demonstrated;
7. **Exceptions and escalation:** who may approve deviations;
8. **Ownership and review:** accountable role and review trigger;
9. **Limitations:** what the document does not establish.

A README MAY be concise, but it MUST link to the governing document rather than duplicate detailed rules.

## 3. Plain-language translation

When a user or stakeholder uses informal language, retain the original phrase in a requirements note when useful, then provide a formal interpretation in this format:

> **Intent:** quoted or faithfully paraphrased request.  
> **Proposed control:** precise obligation or prohibition.  
> **Scope:** systems, files, people, and environments affected.  
> **Acceptance evidence:** test, record, review, or measurement required.  
> **Open decision:** unresolved owner choice, if any.

The agent MUST NOT claim that the translation is the user's decision unless the user explicitly adopted it or the repository's approved incorporation process made it effective.

## 4. Prohibited ambiguity in governing text

The following expressions MUST NOT be used as standalone requirements:

- “use common sense”;
- “do what is necessary”;
- “make it safe,” “make it secure,” or “make it reliable” without a threat, failure mode, control, and acceptance test;
- “best practice,” “industry standard,” or “enterprise-grade” without named criteria;
- “as needed,” “when appropriate,” “where practical,” or “if possible” without a decision owner;
- “always” or “never” when an exception path exists but is not stated;
- “the system handles,” “the tool protects,” “the agent knows,” or similar claims without a traced implementation path and evidence;
- “tests pass,” “validated,” “production-ready,” or “approved” without the exact scope, revision, command or source, date, and limitations.

These phrases MAY appear in a quoted stakeholder statement or historical record only when labeled as a quote and followed by a formal interpretation or an explicit `Unverified` label.

## 5. Comment standard

A code comment MUST do at least one of the following:

- explain why an invariant exists;
- identify a security, privacy, correctness, compatibility, or performance constraint;
- document an external contract or version dependency;
- explain a non-obvious algorithmic choice;
- identify a temporary condition with an owner, issue or decision reference, and review/removal condition.

Comments MUST NOT be the only place where a security boundary, authorization rule, data contract, or operational requirement is defined. The rule MUST also exist in a governing document or executable validation.

Comments MUST describe observed behavior or intended invariants, not anthropomorphic claims about what an AI “understands,” “knows,” or “will remember.” Comments MUST NOT use “obvious,” “simple,” “just,” “magic,” or “obviously” to replace an explanation.

A TODO comment MUST use this form:

```text
TODO(owner=<role>; issue=<ID>; review=<date or event>): required change; removal condition.
```

A comment that claims reliability, retry behavior, isolation, security, or data preservation MUST name the exact mechanism or reference the rule and test that establish the claim. Otherwise the claim is `Unverified`.

## 6. Evidence language

Use the repository's evidence labels from `OPERATING.md` and the audit crosswalk in `GLOSSARY.md`. Every result statement MUST identify:

- the exact revision or source inspected;
- the command, test, or observation when execution occurred;
- the environment and data class;
- the date of observation;
- material limitations.

A CI badge, prior transcript, commit message, or developer assertion MUST be labeled `Source-reported` or `Developer Reported` unless independently reproduced.

## 7. AI-generated material

AI-generated text MUST be treated as a draft until reviewed against the source, the applicable rule home, and the evidence requirement. The reviewer MUST check for:

1. invented authority or approval;
2. informal language converted into mandatory policy;
3. unsupported claims of completion, safety, reliability, or production readiness;
4. scope expansion beyond the request;
5. conflicts with higher-precedence rules;
6. missing owner, evidence, exception, or review fields;
7. examples presented as requirements;
8. stale counts, dates, versions, or test results.

The final text MUST distinguish owner decisions, implemented conventions, proposals, assumptions, and open questions.
