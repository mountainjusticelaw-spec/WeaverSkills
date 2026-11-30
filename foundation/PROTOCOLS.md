# Standard Operating Protocols for Governance and Release Controls

Version 1.0.0. History: [CHANGELOG.md](CHANGELOG.md). Adoption status: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md), [decision 0004](../decisions/0004-merge-to-main-is-incorporation.md), and [decision 0029](../decisions/0029-governance-control-framework.md).

## 1. Purpose

Operationalize [RULES.md](RULES.md) and [STANDARDS.md](STANDARDS.md) into repeatable, auditable execution protocols for requirement translation, documentation and comment review, AI-output verification, evidentiary reporting, Tier 1 exception handling, and release or production-readiness dispositions.

## 2. Scope

These protocols govern contributors, review lanes, and AI agents executing Task- or Engagement-sized work ([OPERATING.md](OPERATING.md) §2), modifying `foundation/` or skill instructions, recording verification claims, requesting control exceptions, or assessing release/installation readiness.

## 3. Definitions

| Term | Definition |
|---|---|
| **Control Protocol** | A sequenced operational procedure (`PRO-*`) binding a trigger event to mandatory execution steps and auditable output artifacts. |
| **Compensating Control** | An alternate technical or procedural safeguard implemented to bound residual risk during an approved, time-limited Tier 1 exception. |
| **Independent Reviewer** | The Owner, or a separate agent/reviewer in a fresh context that did not author or adapt the artifact under review ([OPERATING.md](OPERATING.md) §8). |
| **Readiness Disposition** | One of four mutually exclusive release determinations issued under `PRO-REL-006`. |

## 4. Control Protocols

### PRO-GOV-001 — Stakeholder Request Translation and Control Drafting

- **Control ID:** `PRO-GOV-001`
- **Owner:** Task owner or lead architect
- **Scope:** Plain-language requests introducing policy, security, reliability, access, quality, or release expectations
- **Trigger:** Receipt of stakeholder direction that is not already expressed as an adopted rule or unambiguous technical specification
- **Required Action:** (1) Preserve the exact stakeholder intent as a quote or faithful summary; (2) classify each clause per `GOV-RULE-005`; (3) determine affected scope, information class, and skill risk class ([AUTHORIZATION.md](AUTHORIZATION.md)); (4) record a translation block (`Intent`, `Classification`, `Proposed Control`, `Scope & Risk`, `Verification Evidence`, `Open Owner Decisions`, `Status: Proposed`); (5) escalate only material scope, risk, cost, or Tier 2 questions to the Owner.
- **Prohibited Action:** Presenting the drafted control as `Adopted` or as the Owner's own wording prior to explicit Owner adoption (`GOV-RULE-003`, `STD-AI-005`).
- **Verification Evidence:** Translation block recorded in the PR description, engagement record, or proposed `decisions/` file.
- **Exception Path:** Direct verbatim rule specification authored by the Owner.
- **Review Cadence:** Executed per applicable request; protocol reviewed annually.

### PRO-DOC-002 — Documentation, README, and Comment Hygiene Review

- **Control ID:** `PRO-DOC-002`
- **Owner:** Change author and reviewer
- **Scope:** Created or modified governing documents, READMEs, skill instructions, and source-code comments
- **Trigger:** Pull request adding or materially editing Markdown documentation, `SKILL.md` / `references/`, or code comments
- **Required Action:** (1) Verify each normative statement links to its designated Rule Home (`STD-DOC-001`); (2) replace unbound ambiguity with bounded criteria or explicit defaults (`STD-DOC-002`); (3) trace every security, retry, isolation, approval, or durability claim to exact code/tests or label it `Unverified` / out of scope (`STD-COM-003`); (4) remove volatile counts and unqualified CI merge-enforcement claims from Evergreen Documentation (`STD-EVID-004`); (5) run `python3 scripts/validate.py` and applicable test suites.
- **Prohibited Action:** Merging untested Shadow Claims, defining security controls solely in comments, or leaving broken links or unversioned `foundation/` edits.
- **Verification Evidence:** Clean `scripts/validate.py` run and review sign-off recording resolved Shadow Claims or `Open questions`.
- **Exception Path:** Verbatim upstream files governed by `UPSTREAM.json` or cold archives in `imported/` (`STD-COM-003`).
- **Review Cadence:** Executed on every documentation, skill, or comment PR; reviewed annually.

### PRO-REV-003 — Review of AI-Authored Governance and High-Risk Artifacts

- **Control ID:** `PRO-REV-003`
- **Owner:** Independent Reviewer (or Owner; self-review explicitly labeled when no second lane exists)
- **Scope:** AI-authored or AI-modified `foundation/` documents, skill instructions, security/authorization code, and evaluation records
- **Trigger:** Pull request or release candidate containing AI-authored changes to rules, boundaries, adapters, or high-consequence logic
- **Required Action:** Compare the diff line-by-line against the primary request, higher-precedence controls (`GOV-RULE-002`), and `AUTHORIZATION.md`. Reject or repair: (1) fabricated authority, citations, pins, or execution claims; (2) preferences elevated to firm-wide mandates; (3) incorporation conflated with Owner adoption; (4) silent scope expansion; and (5) missing `GOV-RULE-004` attributes. Where no Independent Reviewer is available, label the check `self-review (builder-run)` and keep high-risk release acceptance pending.
- **Prohibited Action:** Presenting single-session role-switching as independent verification ([OPERATING.md](OPERATING.md) §8) or treating automated bot approvals as merge authority ([decision 0027](../decisions/0027-weaver-it-owner-decisions-after-pr74-audits.md)).
- **Verification Evidence:** Review record naming exact commit SHA, inspected files, evidence classifications, and disposition.
- **Exception Path:** None for high-risk or `foundation/` merges — Owner review at Tier 2 merge gate is mandatory.
- **Review Cadence:** Executed prior to readiness/merge of governed changes; reviewed annually.

### PRO-EVID-004 — Verification Execution and Evidence Recording

- **Control ID:** `PRO-EVID-004`
- **Owner:** Person or agent executing checks or authoring a result statement
- **Scope:** PR validation sections, audit reports, handoffs, pilot records, and status updates
- **Trigger:** Any claim that validation, testing, inspection, export, installation, or evaluation was performed
- **Required Action:** Record: (1) full commit SHA (and file blob hashes in formal audits); (2) exact command(s) executed or primary files read; (3) runtime environment and synthetic/internal data class; (4) date; (5) exact pass/fail/skipped counts; and (6) unexecuted suites and material limitations (`STD-EVID-004`). Label builder-run checks and un-rerun CI conclusions `Source-reported` / `Developer Reported` until independently reproduced.
- **Prohibited Action:** Reporting `"tests passed"` without naming skipped or unexecuted suites, or extrapolating sequential synthetic timings to production service capacity.
- **Verification Evidence:** Reproducible command block and output summary in the PR, handoff, or audit artifact.
- **Exception Path:** Conversational `Quick` answers ([OPERATING.md](OPERATING.md) §2) that cite the primary file inspected inline without modifying repository state.
- **Review Cadence:** Continuous across all Task and Engagement deliveries; reviewed annually.

### PRO-EXC-005 — Tier 1 Control Exception Lifecycle

- **Control ID:** `PRO-EXC-005`
- **Owner:** Authority named in the applicable control's `Owner` attribute
- **Scope:** Temporary, bounded deviations from Tier 1 `Implemented conventions`
- **Trigger:** Demonstrated operational or technical constraint preventing strict compliance with a Tier 1 control
- **Required Action:** Before acting under the deviation: (1) record the target `Control ID` and technical justification; (2) bound the exact repository paths, engagement, and information class; (3) specify Compensating Controls; (4) set an explicit expiration date (`YYYY-MM-DD`) or triggering review event; (5) obtain approval from the named Control Owner in `decisions/` or `engagements/<name>/README.md`; and (6) close or renew the record at expiry.
- **Prohibited Action:** Invoking `PRO-EXC-005` to bypass any Tier 2 requirement in [AUTHORIZATION.md](AUTHORIZATION.md), acting before recording the exception, or omitting an expiration condition (`GOV-RULE-006`).
- **Verification Evidence:** Committed exception record with `Control ID`, approver, compensating controls, and expiry date/event.
- **Exception Path:** None — Tier 2 Owner authorization required; meta-exceptions to `PRO-EXC-005` are prohibited.
- **Review Cadence:** Reviewed at each exception's expiration trigger and annually.

### PRO-REL-006 — Installation, Release, and Production Readiness Disposition

- **Control ID:** `PRO-REL-006`
- **Owner:** Owner (release and installation authority); Independent Reviewer (technical readiness assessment)
- **Scope:** Skill installations into consuming projects, git release tags (`<skill>/v<semver>`), plugin bundles, and production system deployments
- **Trigger:** Proposal to mark a skill `installed`, cut a release tag, distribute a plugin update, or deploy software to a shared/staging/production environment
- **Required Action:** (1) Pin full commit SHA, tree SHA, and critical blob digests; (2) verify GitHub branch protection, required checks, and review enforcement directly via repository metadata rather than workflow files; (3) verify risk-class controls in [AUTHORIZATION.md](AUTHORIZATION.md) and evaluation currency in [EVALUATION.md](EVALUATION.md); (4) enumerate all `Unverified` gaps (including endurance, concurrency, recovery, and database query-plan evidence where applicable); and (5) issue exactly one disposition: `Approved for production`, `Approved only for controlled internal pilot`, `Suitable for synthetic/development use only`, or `Not accepted for deployment`, with explicit conditions and expiry where conditional.
- **Prohibited Action:** Approving production deployment or unsupervised high-risk installation while Critical/High findings, durability/isolation controls, or required independent evaluations remain unresolved, or treating green unit tests alone as proof of production readiness.
- **Verification Evidence:** Signed-off audit/release record, `scripts/validate.py` + `scripts/export_skills.py` verification, and Tier 2 Owner approval record in `decisions/`.
- **Exception Path:** Owner-approved `supervised_install` for high-risk skills recorded in `decisions/` and validated by `scripts/validate.py` ([AUTHORIZATION.md](AUTHORIZATION.md) "Risk classes" item (c)).
- **Review Cadence:** Executed per installation, release tag, or deployment gate; reviewed annually.

## 5. Operational Procedure

1. Select the protocol(s) triggered by the work item during session intake ([OPERATING.md](OPERATING.md) §1–§2): `PRO-GOV-001` for ambiguous/policy requests, `PRO-DOC-002` for doc/comment edits, `PRO-REV-003` for AI-authored governance/high-risk changes, `PRO-EVID-004` for all check reporting, `PRO-EXC-005` for Tier 1 deviations, and `PRO-REL-006` for install/release/deploy gates.
2. Execute the numbered actions in order before advancing across an authorization or commit boundary.
3. Attach the required verification artifact to the working branch, PR description, or `decisions/` record.

## 6. Verification Evidence and Acceptance

Protocol execution is accepted when its designated `Verification Evidence` artifact is present, traceable to the pinned commit SHA, free of `GOV-RULE-004` / `STD-DOC-001` validator errors (`python3 scripts/validate.py`), and confirmed by the appropriate reviewer or Owner gate.

## 7. Exceptions and Escalation

`PRO-EXC-005` governs temporary Tier 1 deviations only. Any step touching a Tier 2 boundary ([AUTHORIZATION.md](AUTHORIZATION.md) items 1–9), an unresolved conflict between governing rules, or unverified production impact halts immediately and escalates to the Owner with a complete proposal and rollback plan.

## 8. Ownership and Review Cadence

The Owner governs `PRO-REL-006` approvals and Tier 2 escalations; task authors and Independent Reviewers execute `PRO-GOV-001` through `PRO-EXC-005`. Reviewed annually ([README.md](README.md)) or following a post-incident or audit corrective action.

## 9. Limitations

These protocols standardize human and agent operating discipline. Without host-enforced tool gateways, server-side GitHub branch protection, and isolated runtime environments, procedural compliance relies on review verification rather than technical prevention.
