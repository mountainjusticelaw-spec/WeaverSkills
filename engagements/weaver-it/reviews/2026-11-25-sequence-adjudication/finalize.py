from pathlib import Path
import json,hashlib,zipfile,subprocess,sys
R=Path(__file__).resolve().parent
load=lambda p:json.loads(p.read_text())
old=load(Path('/mnt/data/weaverit-candidate-audit-20261125/findings.json'))
current=[]
for x in old:
 d=dict(x)
 d['reference_status']='Not Applicable' if d['id'] in ('WRC-006','WRC-008') else 'Open'
 d['production_status']='Open'
 d['reference_scope']='Production governance/qualification outside the offline contract' if d['reference_status']=='Not Applicable' else 'Revised offline contract; no new remediation code supplied'
 d['current_evidence']='Source Verified' if d['evidence']=='Source Verified' else 'Unverified' if d['evidence']=='Unverified' else 'Independently Measured'
 current.append(d)
for id,probe,scope in [('WIR-003','B04','Only rejection of results that return after the absolute deadline; not hard termination'),('WIR-009','B20','Only cardinality-before-key-set allocation in the executed malformed-record cases; not general ingress safety')]:
 current.append({'id':id,'severity':'High','reference_status':'Closed','production_status':'Open','reference_scope':scope,'current_evidence':'Independently Measured','support':'boundary-results.json '+probe,'candidate_sha256':'af2156a25234eea3722c4f2c5b2f8299dc57b5d453e80621ddad63c4bdf1ceee','closure_is_not_new_implementation':True})
(R/'candidate-two-scope-register.json').write_text(json.dumps(current,indent=2)+'\n')
report=r'''# Adjudication of the independent second review

Date: November 25, 2026. Role: read-only technical adjudication and audit-record repair. Disposition: synthetic development only; production readiness remains open. No remediation source was changed.

## Decisions

Accepted order: **0 -> 5A -> 1 -> 2 -> 3 -> 4 -> 5B -> 6**. The reviewer-phase decision, invariant map and evidence capture begin in Step 0. The SQLite rules are requirements of 5A, not deferred to Step 3.

### Amendment 1: accepted, with restoration plus hardening

Fresh differential tests confirm that v0.1.0 rejects each of the seven cited cases while the candidate accepts it: empty complete-result evidence, nonstring evidence, a 262,144-character evidence item, unknown expected agent, mismatched expected agent, non-bool routing flag and reviewer requested as primary. Restore those invariants immediately; do not defer them to Step 4. Restore review_gate, but retain its documented limited meaning: a policy predicate, not proof of authenticated independent review.

Do not copy the old validator bodies blindly. Fresh tests show both versions can raise RuntimeError on Python-native status equality; v0.1.0 also has unsafe agent/verdict comparison ordering. Check container type and cardinality first, then exact primitive field-key/value types before comparison, membership or hashing. Keep candidate WIR-003 post-await monotonic rejection and WIR-009 cardinality-first rejection. Preserve legal status variants and define the failed/partial/blocked response contract explicitly.

The complete old-invariant -> proposed-new-interface -> replacement-test map covers all 22 original methods in 22-test-invariant-map.md/json. It is a proposed migration contract, not implemented replacement tests. A test with a newly invalid digest must not be counted as proving identity or capability checks: use otherwise valid fixtures to reach the intended branch.

### Amendment 2: accepted; previous dependency description was incomplete

5A must deliver a working durable store and executable operation-state machine. Merely shipping interfaces cannot support Step 1 restart closure or Step 2 recovery of unresolved occupancy.

Required offline records: namespaced runs with durable cumulative reservations; immutable operation identity and proposed action; approval-record schema; worker/attempt ownership and recovery epoch; explicit unknown outcome/reconciliation state; and permitted state transitions. Use a test authority outside worker-controlled inputs, with monotonic identity generations. Real identity-provider authentication remains a production gap.

A representative state vocabulary is PROPOSED, APPROVED, ADMITTED, DISPATCH_PENDING, IN_FLIGHT, SUCCEEDED, FAILED, OUTCOME_UNKNOWN and RECONCILIATION_REQUIRED, with explicit cancellation states. This is a proposed contract, not existing code. Startup recovery must not equate expired leases or elapsed deadlines with confirmed worker death. Preserve/fence unresolved occupancy; do not refill permits or budget by reconstructing fresh objects. Step 3 implements immutable receipt issuance/consumption against this store; 5B connects the already implemented state machine to the fake effect gateway and later real integrations.

### Amendment 3: accepted; remove review from worker waves

Decision: **run_wave becomes worker-only; restore and harden review_gate.** An actual automated review, when supported, is a separately scheduled phase after worker results and artifacts have been normalized, frozen and hashed. It must receive those exact outputs plus the spec, findings and acceptance criteria. It is counted as a real dispatch against the same run budget and separate reviewer concurrency allocation. No review output means no independent approval; a role name alone is not a reviewer.

The candidate's unchanged positional call route(domains, True, False) now means include_review=True rather than complex_task=True/high_risk=False. Its adapter receives only the role name; the appended reviewer starts in gather alongside the workers. Therefore it cannot be treated as a review of their later outputs. REMEDIATION.md does not describe this routing/API change.

Use keyword-only routing flags and a plan that separates worker_roles from review_required. Do not simply restore a mixed flat role list and continue dispatching it concurrently. Decide the topology and preserve the requirement for review before designing reservation/admission accounting. Actual reviewer retries count toward the twelve-launch ceiling. If required review cannot be admitted, final acceptance stays blocked rather than omitting review.

### Amendment 4: accepted with transaction-state and crash-class qualifications

For read-modify-write reserve/consume operations, require explicit BEGIN IMMEDIATE, conditional mutation with checked row counts, and explicit COMMIT. No provider call or worker execution occurs inside the storage transaction. In Python 3.13 the implementation must choose one transaction-control mode explicitly; a defensible prototype option is autocommit=True plus SQL BEGIN IMMEDIATE/COMMIT/ROLLBACK, rather than mixing this with implicitly opened deferred transactions.

Bound retries by attempts and an absolute deadline. SQLITE_BUSY at BEGIN means admission has not succeeded. On SQLITE_BUSY at COMMIT, finish relevant statements and retry the same COMMIT while the transaction remains active; do not rerun the reserve/consume body. On exhausted retries, roll back and verify the state; if state cannot be established, quarantine the operation/connection and do not dispatch. A stale snapshot or unrelated I/O/corruption failure must not enter an undifferentiated blind busy retry loop.

Fresh synthetic SQLite 3.46.1 tests: in DELETE mode an active reader allowed the writer's BEGIN IMMEDIATE but caused COMMIT to return SQLITE_BUSY with in_transaction=true. Releasing the reader and retrying that same COMMIT produced one increment. In WAL mode, the equivalent writer commit succeeded despite the reader. In both modes a competing writer's BEGIN IMMEDIATE returned SQLITE_BUSY with no transaction. These are transaction observations, not crash durability tests.

Configure and read back the effective settings on every connection. Select WAL plus synchronous=FULL (or EXTRA), or DELETE rollback journaling plus EXTRA for a stronger directory-sync guarantee. FULL is not an unqualified rollback-journal power-loss durability guarantee. Initially claim only the crash class actually exercised: reference process-crash/restart testing, not power-loss qualification. Filesystem, VFS, hardware and restore behavior remain separate evidence requirements.

A receipt is valid only when an authoritative stored record is present, unexpired, correctly bound and in the appropriate unused state. Missing or pruned records deny; never recreate authority from a supplied receipt or reused ID. Missing storage is not the only pruning risk: do not remove unresolved operation/worker state, reuse identifiers, or restore old unused authority from backups. Bound physical storage and WAL growth as well as application row counts.

### Amendment 5: accepted with explicit applicability

Every finding has a reference status and a separate production status, bound to an exact artifact and scope. Reference statuses are Open/Closed for applicable offline requirements. Genuinely production-only requirements are Not Applicable in the reference column, not dishonestly marked Closed.

WIR-003 and WIR-009 have narrowly Closed candidate reference statuses for fresh B04/B20 reruns. Their original v0.1.0 baseline defects remain Open; the unchanged baseline was not repaired. Other implementation findings remain Open. WRC-006, WRC-008 and real authentication/containment portions of WRC-005 remain Open for production. U01, U02, U09, U10 and U14 remain Open in the production-readiness register, as do other unresolved applicable production requirements. An independent model rerun is useful corroboration, not a human release review.

## Fresh evidence in this adjudication

Environment: Python 3.13.5, Linux x86-64; SQLite 3.46.1. The user's reported second sandbox is Python 3.13.18; its logs were not separately supplied or inspected. Under the required taxonomy that separate run remains externally reported (Developer Reported), not this auditor's measurement. The fresh measurements below are independent of accepting that assertion.

- Baseline v0.1.0: 22/22 original tests pass.
- Candidate on unchanged tests: 8 pass, 7 assertion failures, 7 errors.
- Candidate probes B01-B23: all 23 reproduced the archived verdicts.
- Original six negative controls: reproduced on exact baseline bytes.
- Seven requested validator/routing regressions: reproduced side by side.
- Original additional probes: comparison exceptions, duplicate result acceptance, Unicode limitations, and escaping wave exception with surviving sibling reproduced.
- Baseline and candidate manifest entries: 45/45 and 3/3 match respectively. Other archive searches establish WIR identity coverage, not a new assertion that every unspecified archive has a manifest.

These results do not qualify production concurrency, power loss, endurance, real identity or external-effect idempotency. No timing values from the separate model were adopted.

## Correction and reissue of the WIR register

The first audit evidence ZIP contains no WIR IDs or full findings register. The re-audit evidence ZIP also contains none. Candidate audit evidence contains only the seven subject anchors WIR-001, WIR-002, WIR-003, WIR-004, WIR-005, WIR-009 and WIR-015.

The earlier narratives claimed complete 24/29-entry registers that were not preserved in the delivered evidence. That was an audit reporting defect. Those completeness/count claims are withdrawn. This review does not invent missing names, severities or historical dispositions.

Deliverables:

1. v0.1.0-findings-reissued.md/json: 22 currently source-supported entries, using seven recovered WIR subject anchors plus fifteen new V01R identifiers. This is an explicitly reconstructed replacement, NOT the original purported 29-entry register. One entry, V01R-015, concerns the audit process rather than product code.
2. historical-WIR-ID-reconciliation.json: preserves the 29 previously claimed slots, identifying seven recoverable subject anchors and 22 unmapped slots. The slot count is a historical narrative claim, not a reconstructed historical finding total. Unmapped IDs are reserved, not closed or reassigned.
3. ITI-carry-forward.json: preserves the original sixteen builder intake rows separately, without substituting ITI identities for missing WIR identities or converting their underlying claims into new measurements.
4. candidate-two-scope-register.json and production-readiness-register.json: explicit reference/production dispositions and production evidence gaps.

Unmapped WIR slots: 006-008, 010-014, and 016-029. Some earlier chat paragraphs described 025-027, but no archived full register authenticates their complete historical rows. Their independently substantiated subjects appear under transparent new V01R IDs rather than a fabricated historical mapping.

## Findings outside the candidate files and sequencing

No inspected outside-file finding requires another core implementation stage before the amended sequence. They do add mandatory parallel or conditional gates:

- Original tests and reference docs require the Step 0 invariant map and disclosure of changed routing/review semantics. Keep evidence capture and local provenance from Step 0; formal candidate packaging is Step 6.
- SKILL.md/references have an aggregate-loading question (WIR-015); align documentation during implementation and close the separate instruction-package gate at Step 6. Do not confuse the 8 KiB base-file budget with aggregate startup cost.
- Original architecture already calls for ambiguous/quarantined outcomes and restart reconciliation. This reinforces a working state machine in 5A; it does not justify postponing it to 5B.
- ITI imported-corpus issues remain admission blockers only if those skills/hooks/adapters are enabled. Keep them excluded during kernel repair. No new specialist profiles are needed for these repairs.
- Repository protections, human release authority, model/host integration, production load, endurance, observability, accepted SLOs and rollback remain production tracks, not prerequisites to running isolated synthetic tests.
- Once SQLite is introduced, U15 is no longer inapplicable to the new implementation. Collect engine-appropriate EXPLAIN QUERY PLAN and index/retained-state scaling evidence in 5A and later query changes, not PostgreSQL-only EXPLAIN (ANALYZE, BUFFERS).
- Missing historical register identity is an audit-evidence defect corrected transparently now. It must not silently remove or close any implementation concern.

## Proposed closure gates (not achieved results)

0: All restored validation invariants and strict-type probes pass; both retained candidate fixes remain passing; all 22 original invariants have explicit replacement coverage; routing changes are documented.
5A: Real durable store/state machine, unknown-outcome states and restart reconciliation pass synthetic tests; settings and crash class are declared; query plans and retention bounds are recorded.
1: Fresh objects and process restart cannot reset one authoritative run; no more than 12 actual launches across all worker/reviewer attempts.
2: At most 3 implementation workers and 1 separately scheduled reviewer across overlapping activity of one run, including crash recovery and unresolved occupancy.
3: At most one admission/consumption per operation under concurrent and restart attempts; mutation/rebinding/missing/pruned receipts reject; retention is bounded without replay or lost reconciliation.
4: Invalid result fixtures cause controlled rejection; accepted evidence is immutable and bound to exact work; no unaccounted sibling remains after terminal state within the defined reference worker contract.
5B: Fake gateway is exclusive; crash-after-acceptance and lost-response simulations reconcile the same operation without blind duplicate dispatch. Real-provider guarantees are separately qualified.
6: Complete candidate, migration, findings proposal, full logs, exact source pins and independent rerun. All applicable reference findings closed or explicitly open; production register remains separate and open pending real evidence and human release authority.

## Remaining gaps and final disposition

No proposed restoration, durable store, revised routing plan, receipt system or gateway was implemented in this adjudication. No power-loss, production concurrency, endurance, live identity, protected repository or human release test occurred. The separate second-review sandbox provenance and its complete logs remain reported rather than directly inspected. Original missing WIR rows remain unrecovered.

**Final disposition: amended plan accepted; candidate remains synthetic development only; production not accepted.** Newly repeated passing probes preserve two narrow previously verified fixes. They do not turn this plan review into remediation completion.

## Primary technical sources consulted

See source-register.json for exact URLs and bounded supporting propositions. SQLite transaction control supports distinct handling of BEGIN and COMMIT contention; synchronous durability differs by journal mode. Python sqlite3 transaction-control settings must be selected explicitly. Async cancellation is not hard process containment. SQLite query-plan inspection becomes applicable when the durable store is introduced.
'''
(R/'ADJUDICATION.md').write_text(report)
sources=[
 {'url':'https://www.sqlite.org/lang_transaction.html','classification':'Source Verified','supports':'BEGIN IMMEDIATE, DEFERRED defaults, COMMIT busy with active transaction and subsequent commit retry.'},
 {'url':'https://www.sqlite.org/pragma.html#pragma_synchronous','classification':'Source Verified','supports':'WAL FULL versus rollback journal FULL/EXTRA durability; verify effective settings.'},
 {'url':'https://docs.python.org/3.13/library/sqlite3.html','classification':'Source Verified','supports':'Explicit autocommit/transaction-control configuration in Python 3.13.'},
 {'url':'https://www.sqlite.org/eqp.html','classification':'Source Verified','supports':'SQLite EXPLAIN QUERY PLAN exposes query/index strategy, with unstable display format.'},
 {'url':'https://docs.python.org/3.13/library/asyncio-task.html','classification':'Source Verified','supports':'Cooperative cancellation and structured-task contracts, not hard termination.'},
 {'url':'https://www.sqlite.org/rescode.html','classification':'Source Verified','supports':'Error-code distinctions including SQLITE_BUSY_SNAPSHOT. Its broad no-subsequent-busy wording must not override the transaction document and measured DELETE-mode COMMIT-busy case.'}]
(R/'source-register.json').write_text(json.dumps(sources,indent=2)+'\n')
# Post-execution integrity: verify all untouched audited sources and original archives.
meta=load(R/'integrity.json');after={}
for name,v in meta.items():
 checks={n:hashlib.sha256((R/name/n).read_bytes()).hexdigest()==x['sha256'] for n,x in v['members'].items()}
 after[name]={'archive_unchanged':hashlib.sha256(Path(v['archive']).read_bytes()).hexdigest()==v['sha256'],'members_unchanged':all(checks.values()),'member_count':len(checks)}
 assert after[name]['archive_unchanged'] and after[name]['members_unchanged']
(R/'integrity-after.json').write_text(json.dumps(after,indent=2)+'\n')
# Reissue artifacts + exact target source copies + logs, omitting disposable DBs and caches.
files=[p for p in R.rglob('*') if p.is_file() and p.suffix not in ('.db','.pyc') and '__pycache__' not in p.parts and p.name!='SHA256SUMS']
sums=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(R))+'\n' for p in sorted(files))
(R/'SHA256SUMS').write_text(sums)
files.append(R/'SHA256SUMS')
out=Path('/mnt/data/WeaverIT-sequence-adjudication-and-register-reissue.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(files):z.write(p,str(p.relative_to(R)))
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for line in z.read('SHA256SUMS').decode().splitlines():
  h,n=line.split('  ',1);assert hashlib.sha256(z.read(n)).hexdigest()==h
 assert len(load(R/'22-test-invariant-map.json'))==22
 assert len(load(R/'boundary-results.json'))==23
 assert len(load(R/'v0.1.0-findings-reissued.json')['findings'])==22
 print('Verified evidence ZIP:',out,'members',len(z.namelist()))
 print('Archive SHA256:',hashlib.sha256(out.read_bytes()).hexdigest())
 print('Target integrity:',after)
