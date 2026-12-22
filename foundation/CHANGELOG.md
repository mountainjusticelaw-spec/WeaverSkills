# Foundation changelog

| Document control | |
|---|---|
| Document ID | WS-REF-004 |
| Document type | Reference |
| Version | 1.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Next scheduled review | 2027-11-26 |
| Adoption status | Record only; creates no requirement. Format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |

History of the files in `foundation/`. The documents themselves carry only their current version. Owner adoption of what they contain is recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md); a merge to `main` incorporates text but does not adopt it ([decision 0004](../decisions/0004-merge-to-main-is-incorporation.md)).

## Current versions

| Document | Version | Changed in this version |
|---|---|---|
| [FOUNDATION.md](FOUNDATION.md) | 2.0.0 | Charter format: document control, numbered sections keeping every cited section name; text otherwise unchanged except "This file is the common foundation" corrected to the documents in `foundation/` ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [RULES.md](RULES.md) | 1.0.0 | New: rule authority, roles, document hierarchy, adoption, precedence, keywords and breach severity, request classification, rule records, exceptions, change workflow, monitoring, framework alignment ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [AUTHORIZATION.md](AUTHORIZATION.md) | 3.0.0 | Tier 2 item 7 and section 5: messages on GitHub, including on third-party repositories, need no owner approval; the information classes and item 9 still apply, and law-office business stays under section 5 ([decision 0044](../decisions/0044-github-messages-need-no-owner-approval.md)). Earlier, 2.1.0: section 5 rule on filings and outward communications (decision 0038); 2.0.1: document control table and section numbers only (decision 0030) |
| [EVALUATION.md](EVALUATION.md) | 2.0.0 | Standard format with SHALL wording; requirements unchanged; read on trigger rather than at session start ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [STANDARDS.md](STANDARDS.md) | 1.0.0 | New: README, comment and test-comment, evidence, and artifact-language requirements ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [INTEGRATIONS.md](INTEGRATIONS.md) | 2.0.0 | Standard format; CI described as configured, not enforced; draft schema source corrected to `evals/results.json` ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [OPERATING.md](OPERATING.md) | 2.0.0 | Procedure format; section 1.1 session-start and trigger documents; read-only git forms in audits; exceptions need a decision record ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [PROTOCOLS.md](PROTOCOLS.md) | 1.0.0 | New: P-01 request-to-rule, P-02 documentation review, P-03 AI-drafted change review, P-04 evidence claims, P-05 exceptions, P-06 release disposition by risk class ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [CONTROLS.md](CONTROLS.md) | 2.0.0 | RSK-05 excludes research queries, data lookups and messages on GitHub that are not law-office business, matching AUTHORIZATION.md 3.0.0 section 5 ([decision 0044](../decisions/0044-github-messages-need-no-owner-approval.md)). Earlier, 1.1.0: adds RSK-05 (decision 0038); 1.0.0: new rule register for every firm-wide control (decision 0030) |
| [CAPABILITIES.md](CAPABILITIES.md) | 2.0.0 | Reference format; states it creates no requirement ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [GLOSSARY.md](GLOSSARY.md) | 2.0.0 | Governance terms: roles, governing document, control, keywords, nonconformity, exception, release disposition ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [QUICK-REFERENCE.md](QUICK-REFERENCE.md) | 1.0.0 | New: one-page summary loaded at session start; creates no requirement ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [README.md](README.md) | 2.0.0 | Governing document register with tiers, load timing and rule homes ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |
| [CHANGELOG.md](CHANGELOG.md) | 1.0.0 | Document control table; read on trigger ([decision 0030](../decisions/0030-governance-document-hierarchy.md)) |

`scripts/test_governance_documents.py` checks that each version above matches the version in that document's control table.

## 2026-11-30 — Governing document hierarchy ([decision 0030](../decisions/0030-governance-document-hierarchy.md))

### Added
- `foundation/RULES.md`, `foundation/STANDARDS.md`, `foundation/PROTOCOLS.md`, `foundation/CONTROLS.md` and `foundation/QUICK-REFERENCE.md`.
- Document control tables on every governing document.
- `scripts/test_governance_documents.py`: document control, register completeness, matching session-start and trigger sets in `CLAUDE.md` and `AGENTS.md`, a 48,000-byte session-start budget, rule register integrity, cited section names and numbers, changelog version parity, excluded wording.
- CI steps for four package suites: ga-statute-authority-ledger, georgia-obligation-register-draft, skill-discovery-assessment and security-audit (ported from PR #88).

### Changed
- `CLAUDE.md` and `AGENTS.md`: session start loads FOUNDATION, AUTHORIZATION, OPERATING and QUICK-REFERENCE; the other governing documents bind at all times and are read on the triggers in `OPERATING.md` section 1.1 (owner's choice).
- `foundation/README.md` became the governing document register.
- Root `README.md`: governance index and precedence; CI described as configured in the workflow file, with merge enforcement left to repository settings.
- `scripts/validate.py` and `scripts/test_package_boundaries.py`: the portable-boundary check also flags reliance on RULES, STANDARDS, PROTOCOLS, CONTROLS and QUICK-REFERENCE, without matching names such as `CODING_STANDARDS.md`.

### Fixed
- Root `README.md` named `results.md` as required for `evaluated`; the validator requires `evals/results.json`.
- After review of PR #89 (Codex, Cursor Bugbot): P-06 gives changes other than skills their own evidence path; STANDARDS applies from incorporation; the RACI lets the control operator record builder-judged evaluations; the version rule defines structure precisely and sets a minimum bump; CONTROLS adds charter rules QA-04 to QA-06 and states how other charter principles are cited; INT-02 is stated as configuration, with execution claimed from a workflow run record; CHANGELOG.md has document control and is read on trigger; `test_governance_documents.py` checks every section and protocol citation.
- Comments in `scripts/export_skills.py`, `scripts/test_export_skills.py`, `scripts/test_handoff_template.py` and `scripts/test_lesson_template.py` rewritten as invariants, mechanisms and detected defects; the export swap docstring now states that process termination between renames is not covered and how the earlier copy is recovered.

## Earlier history

### Versions before decision 0030

| Document | Version | Changed in this version |
|---|---|---|
| [FOUNDATION.md](FOUNDATION.md) | 1.2.0 | Version history moved here; Releases and Dropbox details moved to INTEGRATIONS.md, leaving the rule and a pointer (decision 0014); credentials section links the information classes (decision 0015) |
| [AUTHORIZATION.md](AUTHORIZATION.md) | 2.0.0 | Baseline plus per-skill risk classes; information classes; item 9 granted per matter and per skill instead of per action; temporary files the agent created may be deleted (decision 0015). Earlier, 1.0.1: version history moved here (decision 0014) |
| [EVALUATION.md](EVALUATION.md) | 1.2.0 | `installed` evidence depends on the risk class: low-risk skills no longer need evaluation evidence to be installed, high-risk skills do (decision 0015). Earlier: history moved here; status table aligned with the evaluation bar on `evals/results.json` (decision 0014) |
| [OPERATING.md](OPERATING.md) | 1.1.0 | Quick requests skip the full session start; when to write a decision record; record numbering (decision 0015). Earlier: history moved here; section 9 links the glossary (decision 0014) |
| [CAPABILITIES.md](CAPABILITIES.md) | 1.1.0 | Skill counts and per-skill statuses removed (they went stale); readers sent to `catalog.json` and `STATUS.md` (decision 0014) |
| [INTEGRATIONS.md](INTEGRATIONS.md) | 1.1.0 | Rules only: dated observation logs and the stored-items list moved to [knowledge/records/2026-10-31-integration-checks.md](../knowledge/records/2026-10-31-integration-checks.md); release and Dropbox rules from FOUNDATION.md gathered here (decision 0014) |
| [README.md](README.md), [GLOSSARY.md](GLOSSARY.md) | 1.1.0 | New in 1.0.0: index, rule-home map and glossary (decision 0014). 1.1.0: how the rules are built, precedence of a rule's home, yearly review, risk and information class terms (decision 0015) |

Version notes as they stood in each document's header before 2026-11-26, kept word for word:

- **FOUNDATION.md 1.1.0:** 1.0.0 on `main` since merge commit `030657d`; 1.1.0 incorporated into `main` through PR #2, merged on the owner's instruction of 2026-10-31 (decision 0004). Being on `main` makes text the repository's current record; which embedded policies are owner decisions, implemented conventions, proposals, or open questions is recorded in decisions/0003. Dropbox wording updated on branch `claude/weaverskills-foundation-byneh5` (PR #4) per the owner's decision 0005.
- **AUTHORIZATION.md 1.0.0:** on `main` since merge commit `030657d`; unchanged by PR #2 (decision 0004); owner adoption status of its contents: decisions/0003. Items on Dropbox updated on branch `claude/weaverskills-foundation-byneh5` (PR #4) per the owner's decision 0005, which records this change to Tier 2.
- **EVALUATION.md 1.1.0:** 1.0.0 on `main` since merge commit `030657d`; 1.1.0 machine-checkable evidence rules incorporated through PR #2 and PR #3 (decision 0004); owner adoption status of its contents: decisions/0003; the owner explicitly required machine-checkable evaluation evidence, see 0003.
- **OPERATING.md, CAPABILITIES.md, INTEGRATIONS.md 1.0.0:** incorporated into `main` through PR #2 on the owner's instruction of 2026-10-31 (decision 0004); incorporation is not owner adoption of each item, see decisions/0003.

## Commits that touched `foundation/` before this change

| Commit | Date | Subject |
|---|---|---|
| `e16c8ac` | 2026-11-01 | idea-assessment 0.3.1: quick takes state the recommendation's confidence (B-048) |
| `68c5251` | 2026-11-01 | Record the E6 regression and the harder debugging/verification pilot |
| `d41a6ba` | 2026-10-31 | Record the Dropbox AI skills folder as storage and the three stored skills |
| `b402410` | 2026-10-31 | Record three-skill pilot and Dropbox publication status |
| `cf41172` | 2026-10-31 | Record the owner's merge decision as incorporation, not adoption (decision 0004) |
| `79967c3` | 2026-10-31 | EVALUATION.md: state how extra evals/ files are accounted for in imported packages |
| `4ea6a74` | 2026-10-31 | Bind evaluation evidence to case definitions as well as package content |
| `0ee8f29` | 2026-10-31 | Validator: safe YAML, full package inventory, local-change records, evaluation evidence |
| `bd5d13f` | 2026-10-31 | Targeted repairs: portable boundaries, decision status, proportional rules, content fixes |
| `aaef028` | 2026-10-31 | Add candidate register, verification record, loading guide results, and handoff |
| `99bf8c1` | 2026-10-31 | Establish operating foundation, records, candidate register, and first seven skills |
| `139e5b8` | 2026-10-31 | Bootstrap WeaverSkills foundation, repository skeleton, and validator |

`git log -- foundation/` gives the full list.
