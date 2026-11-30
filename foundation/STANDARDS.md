# Documentation, Comment, Evidence, and AI-Output Standard

Version 1.0.0. History: [CHANGELOG.md](CHANGELOG.md). Adoption status: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md), [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md), and [decision 0029](../decisions/0029-governance-control-framework.md).

## 1. Purpose

Define verifiable engineering standards for normative documentation, README files, source-code comments, evidentiary claims, and AI-generated repository material so that technical records remain accurate, auditable, non-contradictory, and free of unsubstantiated reliability or authority claims.

## 2. Scope

This standard applies to all Markdown documents, skill packages (`SKILL.md`, `references/`), operational records (`STATUS.md`, `BACKLOG.md`, `decisions/`, `handoffs/`, `knowledge/`), source-code comments and docstrings, pull-request descriptions, and AI-authored or AI-edited text in WeaverSkills.

## 3. Definitions

| Term | Definition |
|---|---|
| **Normative Control Standard** | A `foundation/` standard or protocol (`RULES.md`, `STANDARDS.md`, `PROTOCOLS.md`, and successor control standards) that defines enforceable `GOV-*`, `STD-*`, or `PRO-*` controls. |
| **Evergreen Documentation** | Repository overviews, setup guides, and architectural READMEs intended to stay valid across commits without manual synchronization of volatile counts or run dates. |
| **Shadow Claim** | Any statement in documentation, comments, or prompts asserting retry safety, idempotency, isolation, durability, security enforcement, merge protection, or production readiness without a traced implementation path and verification evidence. |
| **Attribution Integrity** | Exact preservation of who authored, verified, or approved a statement—separating Owner Decisions, Implemented Conventions, builder runs, and independent measurements. |

## 4. Normative Controls

### STD-DOC-001 — Canonical Structure and Single-Home Documentation

- **Control ID:** `STD-DOC-001`
- **Owner:** Repository maintainers under Owner oversight
- **Scope:** Normative Control Standards, Control Protocols, and repository README files
- **Trigger:** Authoring or materially revising a Normative Control Standard, Control Protocol, or README file
- **Required Action:** Structure every Normative Control Standard and Control Protocol into nine ordered sections: `1. Purpose`, `2. Scope`, `3. Definitions`, `4. Normative Controls` (or `4. Control Protocols`), `5. Operational Procedure`, `6. Verification Evidence and Acceptance`, `7. Exceptions and Escalation`, `8. Ownership and Review Cadence`, and `9. Limitations`. Keep README files concise and link to the designated Rule Home ([README.md](README.md)) rather than duplicating detailed rules.
- **Prohibited Action:** Omitting any of the nine canonical sections in a Normative Control Standard or Control Protocol, or maintaining parallel, diverging copies of a normative rule outside its designated Rule Home.
- **Verification Evidence:** Automated section-order check in `scripts/validate.py` (`check_governance_controls`) and link validation (`check_links`).
- **Exception Path:** Pre-execution Tier 1 exception under `PRO-EXC-005`; pre-existing charter, baseline, evaluation, operating, integration, capability, index, and glossary documents retain their established layouts unless undergoing a major-version structural revision.
- **Review Cadence:** Continuous via `scripts/validate.py`; annual foundation review.

### STD-DOC-002 — Control Precision and Qualification of Indeterminate Terms

- **Control ID:** `STD-DOC-002`
- **Owner:** Task author and reviewer
- **Scope:** All governing documents, skill boundary sections, and control specifications
- **Trigger:** Drafting or reviewing normative obligations, prohibitions, boundaries, or release gates
- **Required Action:** Express enforceable gates with bounded actors, conditions, limits, and verification oracles. Where lifecycle or engineering guidance uses contextual qualifiers (`"as needed"`, `"when appropriate"`, `"where practical"`, `"if possible"`, `"normally"`, `"usually"`, `"reasonable"`), pair the qualifier with a designated decision owner, an explicit safe default, or a linked normative gate (such as [AUTHORIZATION.md](AUTHORIZATION.md) tiers or [EVALUATION.md](EVALUATION.md) status criteria). Label retained stakeholder quotes explicitly and pair them with a `PRO-GOV-001` translation or `Unverified` tag.
- **Prohibited Action:** Using unbound phrases (`"use common sense"`, `"do what is necessary"`, `"make it safe/secure/reliable"`, `"best practice"`, `"industry standard"`, `"enterprise-grade"`, or standalone `"tests pass"` / `"production-ready"` / `"approved"`) as an authorization rule, security boundary, or release criterion without defined criteria, scope, and evidence.
- **Verification Evidence:** Peer/independent review under `PRO-DOC-002` and `PRO-REV-003`.
- **Exception Path:** Attributed verbatim stakeholder quotes in `decisions/` or research records accompanied by formal control interpretation.
- **Review Cadence:** Per pull request touching governing or skill instructions; annual foundation review.

### STD-COM-003 — Source-Code Comment Invariants and Debt Annotations

- **Control ID:** `STD-COM-003`
- **Owner:** Code author and code reviewer
- **Scope:** All source-code comments, module docstrings, and inline annotations across `scripts/`, `skills/`, and `engagements/`
- **Trigger:** Adding or modifying code comments, docstrings, or deferred-work markers
- **Required Action:** Restrict code comments to: (1) why a non-obvious invariant exists; (2) security, privacy, correctness, concurrency, compatibility, or performance constraints; (3) external specification or version contracts; (4) non-obvious algorithmic or failure-handling choices; or (5) structured technical-debt markers formatted as `TODO(owner=<role>; ref=<ID>; review=<YYYY-MM-DD|event>): <required change>; <removal condition>`. When a comment asserts security, isolation, retry, or durability behavior, name the exact enforcing mechanism or test; otherwise mark the behavior `Unverified` or explicitly out of scope.
- **Prohibited Action:** Defining a security boundary, approval requirement, or data contract solely in a code comment without a governing rule or executable check; using anthropomorphic claims (*"the model knows"*, *"the agent understands"*, *"the tool is trusted"* without naming the verification check); or dismissing complexity with `"obvious"`, `"simply"`, `"just"`, or `"magic"`.
- **Verification Evidence:** Diff inspection under `PRO-DOC-002` and traced mechanism check during code review.
- **Exception Path:** Verbatim upstream third-party files tracked in `UPSTREAM.json` or cold storage under `imported/`, which preserve upstream text unchanged for provenance verification.
- **Review Cadence:** Per pull request modifying source files.

### STD-EVID-004 — Evidentiary Attribution and Evergreen Status Hygiene

- **Control ID:** `STD-EVID-004`
- **Owner:** Person or agent recording a verification, status, or readiness claim
- **Scope:** Pull-request validation notes, audit reports, READMEs, `STATUS.md`, `BACKLOG.md`, and evaluation narratives
- **Trigger:** Stating that a check, test suite, review, export, installation, deployment, or audit occurred or passed
- **Required Action:** Apply [OPERATING.md](OPERATING.md) §9 evidence labels (or the [GLOSSARY.md](GLOSSARY.md) audit crosswalk) and record in operational, audit, and PR verification statements: (1) exact commit SHA or artifact digest; (2) executed command or primary source inspected; (3) environment and information class ([AUTHORIZATION.md](AUTHORIZATION.md)); (4) observation date; (5) outcome, explicitly enumerating skipped, blocked, or unrun checks; and (6) material limitations. Record machine-checked skill evaluations in `evals/results.json` using the schema governed by [EVALUATION.md](EVALUATION.md) ([decision 0028](../decisions/0028-evaluation-model-metadata-by-session-reference.md)). Keep Evergreen Documentation free of volatile skill/test counts and never imply GitHub merge enforcement from workflow YAML existence alone.
- **Prohibited Action:** Presenting `Developer Reported` (`Source-reported`) CI badges, commit messages, or builder-run transcripts as `Independently Measured`; reporting `"all tests pass"` when suites were skipped or unrun; or hardcoding point-in-time catalog counts into evergreen rule/overview files.
- **Verification Evidence:** `PRO-EVID-004` check on PR descriptions and reports; `scripts/validate.py` evaluation-evidence check (`check_evaluation_evidence`).
- **Exception Path:** Dated historical entries in `STATUS.md` change logs, `decisions/`, `reviews/`, and `knowledge/` records that pin the exact date and commit observed.
- **Review Cadence:** Every pull request and audit report; annual foundation review.

### STD-AI-005 — AI-Authored Material Verification and Attribution Integrity

- **Control ID:** `STD-AI-005`
- **Owner:** Submitting author and independent reviewer
- **Scope:** All AI-drafted or AI-transformed governance text, skill instructions, comments, and technical records
- **Trigger:** AI generation or substantive transformation of repository documentation, rules, comments, or evaluation summaries
- **Required Action:** Treat AI-generated output as an unverified draft until checked against primary sources, the designated Rule Home, and `AUTHORIZATION.md` under `PRO-REV-003`. Maintain strict Attribution Integrity: distinguish Owner Decisions (`Adopted`), `Implemented conventions` (`Incorporated`), `Unadopted proposals` (`Proposed`), `Assumptions`, and `Open questions`. Format plain-language stakeholder translations per `PRO-GOV-001`.
- **Prohibited Action:** Claiming an AI-drafted translation or policy is the Owner's or stakeholder's decision without explicit cited adoption ([decision 0003](../decisions/0003-owner-decisions-versus-incorporation.md), [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md)); inventing citations, execution runs, pins, or approvals; or silently expanding task scope.
- **Verification Evidence:** Documented review disposition under `PRO-REV-003` and reproducible local validator/test outputs.
- **Exception Path:** None — Attribution Integrity and anti-fabrication controls (`FOUNDATION.md` "Identity and Purpose") admit no exception.
- **Review Cadence:** Continuous across all AI-assisted pull requests; annual foundation review.

## 5. Operational Procedure

1. Before drafting or editing documentation, comments, or skill instructions, identify the governing Rule Home in [README.md](README.md) and confirm whether target files are Evergreen Documentation, dated records, or Normative Control Standards.
2. When translating informal stakeholder direction into controls, record the structured translation block defined in `PRO-GOV-001`.
3. Audit every changed comment, README claim, and status line under `PRO-DOC-002` to eliminate Shadow Claims, volatile counts, and unqualified ambiguity.
4. Record verification runs using `PRO-EVID-004`, separating locally executed checks from CI metadata and builder-reported artifacts.
5. Complete `PRO-REV-003` review and pass `python3 scripts/validate.py` and `python3 -m unittest discover -s scripts -p "test_*.py"` before commit.

## 6. Verification Evidence and Acceptance

Acceptance requires: (a) `scripts/validate.py` exit `0` (verifying `STD-DOC-001` canonical sections, `GOV-RULE-004` control attributes, link targets, portable skill boundaries, and version parity with [CHANGELOG.md](CHANGELOG.md)); (b) passing unit tests in `scripts/`; and (c) zero unresolved Shadow Claims or attribution defects in `PRO-DOC-002` / `PRO-REV-003` review.

## 7. Exceptions and Escalation

Verbatim upstream files tracked under `UPSTREAM.json` and cold archives under `imported/` are exempt from local wording edits so cryptographic provenance hashes remain intact; local caveats belong in `INSPECTION.md` or `CHANGES.md`. All other Tier 1 deviations require a pre-execution exception record under `PRO-EXC-005`. Attribution Integrity (`STD-AI-005`) and Tier 2 boundaries admit no exceptions.

## 8. Ownership and Review Cadence

Repository maintainers enforce documentation, comment, and evidentiary standards on every branch; the Owner governs baseline policy adoption and Tier 2 approvals. Reviewed annually ([README.md](README.md)) or when validation tooling or evaluation schemas change.

## 9. Limitations

Structural validation confirms required headings, control fields, link integrity, and version synchronization. Detecting semantic overclaiming, subtle Shadow Claims, or unverified factual assertions requires source-traced human or independent-agent review under `PRO-DOC-002` and `PRO-REV-003`.
