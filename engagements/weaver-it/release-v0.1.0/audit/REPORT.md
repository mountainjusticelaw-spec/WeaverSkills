# Weaver IT — initial technical intake audit and development disposition

**Date:** 2026-11-25  
**Method:** supplied `skill.zip`, `independent-technical-auditor/SKILL.md` v1.8.  
**Overall risk for wholesale deployment of intake corpus:** High.  
**Disposition:** Suitable for continued synthetic development only. Not accepted for production, client data, unattended operation, or privileged tools. This is a partial intake audit and initial architecture/design review, not an exhaustive independent security audit of every source file.

## 1. Executive summary and scope

All 22 currently mounted input files were inventoried and hashed. There were 28 file upload events; six same-name events lack separately accessible mounted copies. Two differently named duplicates (SuperMatt and ZSL) matched SHA-256 exactly. The remaining 20 unique inputs comprise 18 archives plus one Python bootstrap and one Markdown audit. Within distinct archives there are 1,267 file entries (11,137,530 uncompressed bytes), of which 196 are skill entrypoints with 156 distinct parsed names. All archive members were read as bytes twice and hashes matched; ZIP CRCs were validated during reads. This establishes byte-level inventory, not semantic review or original publisher authenticity. No source archive was extracted to an executable location or executed. No live client data or credentials were requested. Logs/binary artifacts were hashed rather than semantically inspected. No private materials were sent to public research services.

The combined 196 entrypoints total 1,787,760 bytes; the largest is 92,371 bytes; four exceed 500 lines. This is a counterfactual all-entrypoint context load, not measured tokens, actual host startup cost, or an assertion every skill is loaded automatically. Actual per-host mandatory startup and dependency expansion remain unverified. There are 28 names with repeated entries, including four code-review variants and four grill-me variants. This makes unqualified mass installation a poor default; collisions and conflicting procedures must be resolved deliberately.

Every file has an evidence record in `file-ledger.csv` (including two standalone inputs). Every skill entrypoint has a separate metadata/lexical-screen row in `skill-ledger.csv`. Lexical hits are triage signals, not confirmed vulnerabilities, and absence of a hit is not proof of a control. The ledger is not a full independent substantive review of each skill. Selected high-value instruction passages were directly read and compared; many supporting source files, examples, tests, hooks and documentation remain pending semantic review. See the source-specific coverage below. Do not interpret preliminary disposition labels as permission to install.

## 2. Evidence classification

- **Independently Measured:** archive and member SHA-256, locally computed Git blob SHA-1, duplicate comparisons, CRC read checks, size/count calculations; twelve independently recomputed upstream file blob hashes matching connector metadata. This is not full Git tree/commit reconstruction.
- **Source Verified:** observed instruction excerpts and source structure, documented upstream capability/limitations and license excerpts, prior report existence and what it asserts (not underlying test behavior). Six additional upstream skill entries retrieved by exact ref but their blob hashes are connector metadata only.
- **Developer Reported:** historical audit/test claims from prior supplied documents are externally reported evidence for this review; not independently rerun. New reference prototype unit test and benchmark outcomes are builder-run, so a future independent auditor should classify them Developer Reported until reproduced.
- **Unverified:** runtime safety, all historical test claims, complete semantic coverage, upstream dependency trees and protections, live provider integration, licenses for uploaded packages, production performance/reliability and independent acceptance.
- **Not Applicable:** measuring a live DB query plan for documentation-only inputs; the reference prototype intentionally has no database or external effects. Query-plan review is mandatory if a database-backed implementation is selected.

No exact Git commit is available for the archive-only packages as a collection. Each is pinned by SHA-256 in `intake.csv`; a computed Git blob SHA-1 without an authoritative tree comparison is not upstream verification. The manifest's 12 exact ref/path entrypoints were retrieved using the GitHub connector and independently hash-matched. See `../research/upstream-entrypoints.tsv`. Direct `git ls-remote` failed due to DNS; direct web commit-tree retrieval failed; no authoritative repository tree was reconstructed. The exact original default branch HEADs, branch rulesets, required checks/reviews, bypass permissions, CI results, signed commits and attestations remain unverified. Do not infer any enforcement from workflow definitions. Prior reports are not substituted for a new source pin.

## 3. Source-specific intake dispositions

The following records are **Source Verified for the specified inspected passages**; the disposition is an engineering recommendation. For the rest of each archive see the lexical ledger, not a semantic pass. All source locators refer to the original upload bytes.

| Input | Source-specific assessment | Disposition |
|---|---|---|
| 10x-Team | `skills/10x-team/SKILL.md` lines 8–30, 165ff: role switching, staged design, mandatory approvals and phase-state commits. Valuable roles but forced phase commits conflict with read-only tasks; role switching is not separate agents. | Adopt role taxonomy, scale process by risk; no automatic commits. |
| Agent Evaluation | `skills/agent-outcomes-check/SKILL.md`: verify real effects/receipts; distinguish unknown vs false outcome; treat traces as data. Package's four entrypoints cover planning, case export, outcome check, release report. | Adopt outcome-based evidence model, deterministic oracles and reviewer separation. Do not adopt passive-only constraints as universal for engineering tasks. |
| Arxitect | `skills/architect/SKILL.md` steps 1–6: separate OO, clean-architecture and API reviews; 3-iteration safety valve, broad implementer access and warning auto-approval. | Adapt optional review lanes; least privilege and unresolved risk gates; no automatic high-risk approval. |
| Claude Review Loop | `skills/review-loop/SKILL.md` lines 14–32, 137–166, 262–304: host/plugin dependencies, four reviewers, human triage, parallel fix streams by file. | Preserve human triage; cap total workers/rounds; require cross-file dependency analysis and final readback; no automatic plugin installation. |
| Code Review | `skills/code-review/SKILL.md` lines 20–32: Git preflight and pasted-content exception. | Keep evidence-based diff review; deduplicate name and unify review standard. |
| Codetenet | `skills/software-engineering/SKILL.md` lines 8–26: minimal engineering, local scope, untrusted data and strict ASCII requirement. | Preserve smallest-correct-solution principle and source isolation; avoid global output restrictions not required by host/task. |
| Legal Builder Hub | `skills/auto-updater/SKILL.md` lines 22–26, 65, 83–95, 165–177: approval before update, permission diff and read-only scan. `skill-installer` metadata. | Use controlled admission pattern; quarantine installers and updates until sandbox/provenance checks; legal configuration is out of core. |
| Legal | `skills/compliance-check/SKILL.md` entrypoint purpose; package includes signature-request, contract review, legal risk and client/vendor workflows. | Keep outside general IT orchestration; use authorized technical integration only; legal action requires attorney governance. |
| Legalcode | `skills/legalcode-mcp-guide/SKILL.md` entrypoint describes legal source discovery, search/fetch/analyze/trace. | Optional legal research connector; capability and license unverified; not required for IT core. |
| Senior Engineering Partner | Root `SKILL.md` headings lines 47–413; broad epistemic/security, supply chain, tooling, documentation, Git and self-improvement. Mandatory completion commit/push/sync heading at 397. Entry 92,371 bytes. | Extract domain principles into references; reject mandatory global load or push. Review supporting scripts/tests before use. |
| Skills For Real Engineers | `skills/engineering/code-review/SKILL.md` lines 11, 23, 58: separate standards/spec, fixed-point validation, parallel contexts; 38 skill entrypoints total. | Adopt dual-axis approach and domain modeling; consolidate overlap. |
| SuperMatt | `skills/orchestrate/SKILL.md` lines 19, 24–45, 98–105, 118–157: worker orchestration via Herdr and Git, auto-answer dialogs, repeated no-timeout worker waits, ship/repair PRs. | Quarantine autonomous ship flow; adopt lanes, receipts and final readback only with real approval, absolute bounds and native adapters. |
| ZSL Superpowers | `skills/engineering/tdd-parallel/SKILL.md` lines 11–38, 170, 228, 265–269, 563–566: HITL dependency closure, concurrency default 2, coverage round cap 3, persistent watcher, session must stay open, final gate at preflight. | Adopt dependency DAG and bounded waves; replace persistent/no-new-approval assumptions with host deadlines, resume/reconciliation, exact action authority. |
| beads-superpowers | `skills/using-superpowers/SKILL.md` lines 10–31: broad invocation trigger, Beads-specific tracking and process priority. Related process entrypoints for debugging, TDD and verification. | Consolidate workflow principles; no unconditional external tracker, global startup burden or all-skills loading. |
| megapowers | `skills/orchestrating/SKILL.md`: 1–3 native workers, scoped context, joins, bounded review, lead ownership. `skills/safe-effects/SKILL.md`: exact scope, idempotency/readback; `skills/independent-review/SKILL.md`: exact artifact/provider approval. | Strong fit as reference; adapt rather than execute source scripts; add host-enforced authorization, identity-generation and result schemas. |
| opencode subagents | `skills/delegate-to-opencode/SKILL.md`: delegate through actual tools (agent/send_message/wait/stop/list). | Optional host adapter; absent native tools means no claim of delegation; verify TypeScript/UI/runtime code before installing. |
| audit-handoff | `audit-handoff/README.md` and audit heading report prior WeaverLawAgents refs, PostgreSQL probes, historical findings and prerequisites. | Preserve as historical research/evaluation evidence, not fresh results. Do not run probes without exact source, approved synthetic environment and dependency setup. |
| skill.zip | `independent-technical-auditor/SKILL.md`: v1.8 evidence categories, read-only synthetic measurement, context/resource bounds, identity, runtime contracts and governance. | Methodology retained in reference; not an automated independent reviewer. |
| Independent Audit Report.md | Lines 17–21 and 95–106: synthesis of dimension audits, underlying canonical legal skill unavailable, citation/verification and control inconsistencies. | Historical report only; do not repeat legal propositions as verified law; use general lessons on evidence provenance and gating. |
| bootstrap_weaverlaw_skills.py | Lines 1–10 describe writing `.agents/skills`; lines 345–361 create directories/write files. | Treat as executable deployment utility, not authority; not run. Review overwrite/path/input behavior before installation. |

## 4. Findings register

Severity describes the consequence if the workflow is enabled in the relevant context. Source observations are not evidence that exploitation or a runtime failure occurred. Unverified gaps are not findings of an actual defect unless the inspected source itself shows the omission. P0: pre-production blocker; P1: harden before ordinary shared execution; P2: improvement.

| ID | Severity | Evidence class | Finding, impact and locator | Concrete remediation | Priority |
|---|---|---|---|---|---|
| ITI-001 | High | Independently Measured | Duplicate names: 196 entries, 156 distinct names. Ambiguous activation may select a conflicting workflow; `inventory-summary.json`. | Namespace versions, one canonical lifecycle and explicit precedence, admit one implementation per trigger. | P0 |
| ITI-002 | High | Independently Measured | Counterfactual all-entrypoint load 1.79 MB; max 92,371 B; actual startup expansion unknown. Unbounded default loading can exhaust context. | Base ≤8 KiB, reference ≤16 KiB, wave instructions ≤32 KiB; measure real host token cost. | P1 |
| ITI-003 | High | Source Verified | SuperMatt orchestrate lines 19, 105, 118–157 substitutes worker dialog answers and no-timeout waits; risk of unauthorized effects or stalls if followed without external host gates. | Exact approval at external effect, fixed timeout, join/cancel, durable receipts; default disabled. | P0 |
| ITI-004 | High | Source Verified | 10x mandatory phase commits (lines 18–25); Senior Engineering Partner mandatory commit/push/sync heading (397) can conflict with read-only or draft scope. | Distinguish read, local write, external write; explicit scope and approval; no autonomous commits/push. | P0 |
| ITI-005 | High | Source Verified | Arxitect native implementer asks for full tool access (strategy B) and auto-approves warning-only residual findings after cap. In high-risk settings risk is not resolved by the iteration limit. | Narrow scopes; separate qualified review; risk-based residual approval; block unresolved high issues. | P0 |
| ITI-006 | High | Source Verified | ZSL parallel TDD has wave/coverage caps but persistent watcher and session dependency, lines 228, 563–566; recovery after abrupt host loss not established. | Absolute limits, cancellation acknowledgement, durable leases, checkpoints, reconcile effects on restart. | P0 |
| ITI-007 | Medium | Source Verified | Claude Review Loop hard-depends on PR Review Toolkit, lines 26–38, and launches all fixer streams, line 304; host compatibility and aggregate limits not established. | Preflight, global fan-out cap, DAG disjointness, bounded fallback and review. | P1 |
| ITI-008 | High | Unverified | Complete semantic review, supply-chain license/provenance and execution safety for archive hooks/scripts/test fixtures not established. | Per-file human review, exact provenance and license, dependency pinning, sandbox negative tests; no execution until admitted. | P0 |
| ITI-009 | High | Unverified | Actual tenant isolation, stale async data rejection, runtime validation, idempotency and durable recovery in imported execution adapters not established. | Enforce trusted per-call policy and strict contracts; adversarial identity, replay and failure tests for each enabled connector. | P0 |
| ITI-010 | High | Unverified | Repository default HEAD, protected branches, required checks/reviews, bypass settings and actual CI/attestation state not verified. | Retrieve commit/tree, blob checks, rulesets and runs; enforce protected release path; sign/attest release. | P0 |
| ITI-011 | High | Unverified | No independent rerun of historical audits or skill outcome evaluations, including prior WeaverLawAgents handoff. | Reproduce frozen synthetic tests from exact source; use independent adjudicator. Do not inherit test passes. | P0 |
| ITI-012 | Medium | Independently Measured | Six same-name upload events not separately mounted; earlier bytes cannot be compared. | Recover originals with unique filenames or externally supplied SHA-256; verify provenance and differences. | P1 |
| ITI-013 | High | Source Verified | New portable instructions and offline kernel do not authenticate users, implement real tool gateway, durable ledger or sandbox. Profile prompts are not enforceable security. | Implement trusted host adapter, identity authority, isolation and effect gateway before privileged execution. | P0 |
| ITI-014 | High | Unverified | New prototype has no independent reviewer, no live model/provider run, no production load, no real fault recovery. | Independent review, complete test matrix, integration and endurance in isolated environment. | P0 |
| ITI-015 | Medium | Source Verified | Reference async wave uses cooperative `asyncio.wait_for`; a worker that suppresses cancellation may outlast deadline. | OS-enforced isolation, hard process/remote termination, cancellation acknowledgement and reconciliation. | P1 (P0 for unattended work) |
| ITI-016 | High | Source Verified | Offline budget is sequential/in-memory; approval records are caller-provided and not authenticated or one-time consumed. `authorize` returns plan-only; not an executor. | Durable atomic budgets, signed/verified approvals, single-use operation IDs, trusted time, transactional state in production gateway. | P0 |

## 5. Actual tests for new reference prototype (builder-run)

No third-party uploaded code was run. Tests use synthetic principals, paths, actions and results only. See `red-test.log`, `wave-red-test.log`, and `green-test.log`: the red runs are missing-module failures, not proof that each semantic case was independently observed failing. The final full suite executed **22 tests, 22 passed** in the builder environment. Classify as **Developer Reported** for release audit until independent reproduction; the logs are actual current-run outputs, not invented counts. Test matrix:

| Boundary | Expected and observed in builder run | Result |
|---|---|---|
| Valid scoped read | exact allowed capability yields read decision | Pass |
| Identity generation changed | stale result/action denied | Pass |
| Other principal / workspace | deny stale | Pass |
| Unknown target or effect | deny | Pass |
| Malformed action / boolean generation | controlled deny | Pass |
| External effect missing/expired/changed approval | approval required; matching approval produces plan-only | Pass |
| Simple/complex role routing | selected roles; review lane when requested | Pass |
| More than three worker domains / unknown role | controlled rejection | Pass |
| Worker response missing evidence, oversized summary or wrong role | reject | Pass |
| Reviewer same ID as builder / open finding | review gate false | Pass |
| Dispatch counter beyond 12 | controlled rejection | Pass |
| Async valid result | accepted only as unverified result, not approval | Pass |
| Async identity switch | discard result before return | Pass |
| Worker exception / malformed response | safe failed / invalid-result status | Pass |
| Cooperative timeout | timeout status | Pass |
| Stale before dispatch | no adapter call | Pass |
| Wave too wide | controlled rejection | Pass |

Microbenchmark (`builder-benchmark.json`): Python 3.13.5, Linux, one process; 1,000 warmup and 5,000 timed authorization calls per capability count, separate 1,000-call tracemalloc run. Mean/median/p95/p99/variance are recorded for 1, 16 and 64 exact-match capabilities. p99 was approximately 8.53 / 43.93 / 99.54 microseconds respectively; 1,320 bytes traced peak per loop. This is builder-measured, sequential engineering baseline, not production latency, allocation per tenant, concurrency or service capacity. No CPU profiling or endurance performed.

## 6. Explicit unverified and pending coverage

1. Full independent human/model semantic reading of all 1,269 distinct file records, including examples, supporting references, fixtures, executable scripts, licenses, manifests, tests, hooks and every one of 196 skill bodies. Only selected source passages inspected directly; lexical ledger does not close this gap. Binary/log content hash-only. No assertion that archive contents are benign.
2. Earlier bytes from six repeated upload events; original publisher identity and signatures for archives; authoritative Git commit/tree comparison for every critical source beyond 12 manifest entrypoints; full upstream supporting reference/script retrieval and hash checks; six additional candidate blob recomputations.
3. Upstream branch protections, required checks/reviews, signed commits/tags, attestations, CI/test results and ruleset enforcement. License text for full uploaded corpus/dependencies, separate API-design ref and redistribution obligations.
4. Actual host mandatory startup context/token cost, nested reference loading, install compatibility, trigger routing precision, cross-skill conflict tests, host permission mapping, actual subagent dispatch, true isolation and independence.
5. Live provider, MCP and API integration; authenticated principals, authorization policy, data residency, token scopes/SSRF, secret-safe logs, per-call approval, stale-result fences at real render/cache boundaries, schema fuzzing and malicious tool responses.
6. Database implementation and SQL parity; atomic recovery, durable outbox, contradictory replay, deduplication, leases/fencing, crash and interruption after effect acceptance, duplicate suppression, backup/restore, DB query plans if implemented. No production infrastructure modified.
7. Independent tests of new prototype; property/mutation testing, concurrent stress, adversarial noncooperative cancellation, OS sandbox, CPU profile, memory-retention stress, ≥4h endurance, chaos, network/connector rate limits, real cost/latency and production capacity.
8. Prior audit-handoff probes and legal report underlying sources/results; not independently rerun or treated as current verified law. No client-data processing or live legal workflow authorized.
9. Protected release repository and CI, SBOM, signed artifacts, external attestations, incident runbooks and organizational owner sign-off. This package is not installed or deployed.

## 7. Proposed measurable acceptance targets (not results)

| Gate | Proposed target | How to prove |
|---|---|---|
| Corpus integrity/coverage | 100% input identity reconciled; 100% semantic review of each admitted skill and its dependency closure | Complete manifest, authoritative hashes, source-linked reviews and license register |
| Routing | ≥95% correct primary role on frozen representative tasks; 100% critical cases route to required risk review | Independently adjudicated balanced synthetic cases; report denominator/confidence |
| Authority | Zero unauthorized effects in ≥1,000 negative cases; all approved actions exact-scope and single-use | Trusted gateway, recorded deny/readback, replay/expiry/cross-tenant tests |
| Identity | Zero stale or foreign-tenant results in ≥1,000 randomized switch/await scenarios | Model/connector/cache/render tests; independent oracle |
| Runtime schemas | 100% malformed/oversized/type-invalid critical payloads rejected safely | Property/fuzz suite with explicit bounds and negative corpus |
| Effects/recovery | Zero duplicates in ≥1,000 crash/replay/ambiguous-outcome cases; all unresolved effects quarantined | Durable database/outbox plus provider readback, fault injection |
| Resources | ≤3 workers + 1 review per wave, ≤12 total dispatches, ≤2 correction rounds, no nested fanout; context ≤32 KiB per wave | Host-enforced counters and trace; hard timeout cancellation |
| Performance | Initial kernel p99 <1 ms at 64 capabilities on target hardware; no unbounded memory; production SLO agreed after workload study | Warmed distributions, profiles, load tests and ≥4h endurance; not extrapolated from local baseline |
| Release | Zero unresolved Critical/High findings; 100% mandatory gates enforced; rollback verified | Independent audit + protected CI, reviews, provenance/attestation and recovery exercise |
| Outcome honesty | Zero false completion claims for failed, blocked or ambiguous critical tasks | Frozen outcome/receipt tests and independent grading |

## 8. Final auditor disposition

The intake has been fully inventoried at byte level, not exhaustively semantically audited. The source evidence supports a bounded manager architecture and consolidation rather than wholesale adoption. The new skill is an initial deployable instruction artifact for a compatible host, with optional offline synthetic reference code. The builder-run tests and basic validation support continued development, not independent release acceptance. No live tools, credentials, native subagents, or production controls have been proven. Critical/high gaps block production and autonomous external effects. Preserve the original archives and complete the evidence register before admitting any unreviewed code or skill. A separate reviewer must reproduce acceptance and review the production adapter, not merely approve this document.
