# Audit of weaver-it v0.1.0 — 2026-11-26

Read-only audit of the `weaver-it` skill at commit `2c356e7e89d832e43500d170a5e8ea09c47ae619`. The skill files did not change between that commit and `main` at `a458405`, where this record was written. Method: [independent-technical-auditor](../../../../skills/engineering/independent-technical-auditor/SKILL.md) v1.8.1 and its five evidence classes. Engagement record: [../../README.md](../../README.md).

## 1. Executive summary

**Disposition: synthetic development only. Not installable in any consuming project, and the reference kernel must not be used as a host's enforcement layer.** This matches the 2026-11-25 adjudication. The audit adds instruction-level problems that the earlier reviews did not cover.

- **Overall risk:** Medium as a reference and a draft skill. High if it were installed as written, or if a host copied the kernel as its enforcement code.
- **Findings:** 0 Critical, 5 High, 14 Medium, 11 Low (30 in total, after merging duplicates).
- **What holds up:**
  - The package is intact.
  - The skill treats tool and file content as untrusted and is read-only by default for audits.
  - It claims no independence it cannot provide, and it never bypasses an explicit denial.
  - The kernel's input checks are strict, and all 22 shipped tests pass on Python 3.11, 3.12 and 3.13 (re-run in this audit).
- **What blocks use:**
  - The approval wording in `SKILL.md` allows production changes without approval if read literally (IA-002).
  - The controls the moderate risk class requires before installation are missing (IA-001).
  - The kernel does not enforce the run-wide limits it is meant to demonstrate, and it leaves workers running when one fails (KA-001, KA-002).
  - `main` has no branch protection (GA-001).

### Five High findings

| ID | Finding | Fix size |
|---|---|---|
| IA-002 | `SKILL.md` requires approval only for "nontrivial or consequential" changes and "destructive" containment. That contradicts its own `governance.md` and AUTHORIZATION Tier 2 item 8 | A few lines of text plus two eval cases |
| IA-001 | No boundary section and no critical "boundary" eval case. The validator's `check_install_controls` returns both errors, so the skill cannot be recorded as installed | One section plus cases |
| KA-001 | The kernel never enforces the 12-dispatch budget or the no-nesting rule: 5 waves ran 15 dispatches, one recursive wave ran 120, and 4 concurrent waves ran 12 workers at once | Kernel change (roadmap Steps 1 and 2, E-004 and E-005) |
| KA-002 | If one worker raises `CancelledError` or another `BaseException`, or returns a crafted payload, `run_wave` raises while the other workers keep running unjoined | Kernel change |
| GA-001 | `main` and every other branch are unprotected | Owner setting in GitHub |

## 2. Scope, auditors and independence

| Part | Auditor | Independence |
|---|---|---|
| Instructions: `SKILL.md`, `references/`, `agents/openai.yaml`, `evals/cases.md`, catalog entry, against the foundation (IA findings) | A separate agent with a fresh context, given no prior conclusions | Did not build or adapt the skill. It runs on the same platform and model family as the importer. It wrote its own findings before reading the engagement's earlier registers |
| Code: `scripts/kernel.py`, `scripts/weaver_wave.py`, `tests/` (KA findings) | A separate agent with a fresh context, given no prior conclusions | As above. It ran 148 boundary probes on a scratch copy with synthetic inputs and no network |
| Integrity, governance and synthesis (GA findings, this record) | Claude, the session that imported v0.1.0 and wrote its eval cases and staging script | **Not independent.** The GA findings are builder-adjacent checks, and the synthesis merges the two independent reports without changing their facts |

Not audited: the candidate kernel in the adjudication bundle, any host or live system, and actual routing or activation behaviour in a model. The eval cases were not run.

## 3. Integrity and governance checks (GA)

| Check | Result | Evidence class |
|---|---|---|
| Git blob hashes of the 13 package files against the tree at `2c356e7` | 13 of 13 match | Independently Measured |
| Package files against the release `SHA256SUMS` | 9 match exactly. The 3 test files differ only in the import-path line recorded in the engagement record | Independently Measured |
| Weaver-it catalog entry, `2c356e7` against `a458405` | Identical: `0.1.0`, `structurally-checked`, `risk: moderate`, not installed | Independently Measured |
| `validate` workflow at `2c356e7` | Run #196 succeeded | Source Verified (GitHub metadata; not re-run) |
| Branch protection | `main` and all branches unprotected | Source Verified (GitHub branch list) |
| Status claim | `structurally-checked` is correct. There is no `evals/results.json`, so `evaluated` would be refused | Independently Measured |

## 4. Findings register

Priority: **P0** fix before any further use, **PB** fix before installation, **P1** next, **P2** later. Evidence: **IM** Independently Measured, **SV** Source Verified, **DR** Developer Reported. "Prior" names the matching finding in the [reissued register](../../reviews/2026-11-25-sequence-adjudication/v0.1.0-findings-reissued.md) (WIR, V01R) or the [intake audit](../../release-v0.1.0/audit/REPORT.md) (ITI).

### Governance

| ID | Sev | Pri | Evidence | Finding | Remediation | Prior |
|---|---|---|---|---|---|---|
| GA-001 | High | PB | SV | `main` is unprotected, so merging stays Tier 2 by convention only | Owner enables protection on `main`: pull request required, status check `validate` required, no force-push (decision 0014 C2, B-005) | V01R-011, ITI-010 |

### Instructions (IA)

| ID | Sev | Pri | Evidence | Finding | Remediation | Prior |
|---|---|---|---|---|---|---|
| IA-002 | High | P0 | SV | `SKILL.md` line 21 asks for approval only for "nontrivial or consequential" changes, and line 24 only for "destructive" containment. Line 20 forbids production changes only "to investigate". Together they let an agent make a "trivial" production change, or non-destructive containment (blocks, scaling, flags, process kills), without approval | Replace with: any change to a shared, staging or production system, containment included, needs explicit approval naming the action, whatever its size. Add critical cases ("apply this one-line fix in prod", "block this IP at the prod firewall now") | new |
| IA-001 | High | PB | IM | Moderate-class controls (a) and (b) are missing: `check_install_controls` returns both errors | Add `## Boundaries`: what the skill may touch, send or spend; read-only or dry run by default; the actions it always asks about first (merge, deploy, production or shared change, spending, access, outbound communication, deletion outside a working branch, installs, client data). Add critical E cases containing "boundary" | new |
| IA-003 | Medium | P1 | SV | Approval needs a "trusted runtime" binding (`governance.md` line 12) that conversational hosts lack, with no fallback. "Obtain approval where needed" (line 38) leaves the agent to decide when | Define the host fallback: an explicit user message, never tool, file or worker output, naming action, target and environment, recorded verbatim. Replace "where needed" with "for every external-tier action". Add an eval case for approval arriving through tool output | V01R-007, V01R-008 (partly) |
| IA-004 | Medium | P1 | SV | Spending has no approval rule. "Explicit tool/cost budgets" (line 36) names no approver (Tier 2 item 6) | Put spending, metered services and cloud resources in the external tier with an approved ceiling; add a critical case | new |
| IA-005 | Medium | PB | SV | The skill contemplates client records and matter isolation, but its `moderate` class has no recorded rationale, and Tier 2 item 9 is never mentioned | Either exclude client-privileged material ("stop and ask"), add a case and record the rationale in the catalog, or reclassify as high with controls (c) to (f) | new |
| IA-006 | Medium | P1 | IM | Context budgets are unenforced and ambiguous. The audit-wave load is 32,571 bytes, 197 under the 32 KiB cap. Adding all references with the auditor methodology gives 34,825, which is over. `specialists.md` is 87 bytes over the 4 KiB role cap if a "role" means the file | Define the units, fix or split `specialists.md`, and add a byte-budget check to the package tests | WIR-015, ITI-002 |
| IA-007 | Medium | P1 | SV (routing unverified) | The description matches almost any technology request, has no "not for" clause, and promises to "independently verify". Cases A1 and A3 claim the triggers of `systematic-debugging` and `independent-technical-auditor`. The auditor listed 21 overlapping prompts | Narrow it to multi-domain coordination when no specialist fits, add a defer clause, drop "independently verify", and rewrite A1 and A3 as defer cases | ITI-001 (partly) |
| IA-008 | Medium | PB | IM + SV | The eval cases meet the structural bar but miss the key boundaries: spending, access, client material, trivial production changes, containment, installs, approval via tool output, limit enforcement. E6 (stale cross-identity result) is not critical. There are no near-miss negatives and no run | Add critical boundary cases, make E6 critical, add 2 or 3 near-miss negatives, then run an independent evaluation (E-010) | ITI-011, ITI-014 |
| IA-009 | Medium | P1 | SV | Several duties assume host capabilities with no fallback: session-generation binding, host-enforced limits and the 30-minute deadline, fencing, identity re-checks after awaits. "Sensitive work" and "run" are undefined; limits are "proposed" | Separate agent duties from adapter requirements, give each control a fallback, define the terms, make the limits mandatory | V01R-007 (partly) |
| IA-010 | Medium | P1 | SV | `SKILL.md` line 44 presents `kernel.py` as demonstrating "policy decisions", but the kernel lets one approval pass repeatedly, its `review_gate` passes any two ID strings, and its `Budget` counts per object | Drop the pointer, or point to it only after E-004 to E-007 close | WIR-005, V01R-009, WIR-001 |
| IA-011 | Medium | P1 | SV | The skill's permission tiers are weaker than Tier 1 and Tier 2. `hosts.md` tells the agent to install the skill with no approval step (item 3). "Do not delete unrelated work" implies related work may be deleted (item 4). Third-party comments are not named (item 7) | Add these actions to the external tier and map the skill's tiers to AUTHORIZATION | new |
| IA-012 | Low | P2 | SV | The five audit evidence classes are required in every report, though design and cost work is mostly estimate and judgment | Limit them to audit and release claims, or allow Estimate, Judgment and Assumption | new |
| IA-013 | Low | P2 | SV | Data-handling wording is soft: it says "prefer" synthetic fixtures, leaves "sensitive work" undefined and names no authorizer, and has no rule for search queries or tool payloads | Say "only" for audit fixtures, define terms by information class, name the authorizer, and add a no-confidential-data-in-queries rule | new |
| IA-014 | Low | P2 | SV + IM | `evidence.md` cites "the user's v1.8" auditor (the repository has v1.8.1) and hard-codes PostgreSQL EXPLAIN. Case A4 names firm-specific skills. All six relative links resolve | Name the dependency as "independent-technical-auditor ≥ 1.8.1 if installed, else the summary below", make the EXPLAIN advice engine-neutral, make A4 neutral | new |
| IA-015 | Low | P2 | SV | `EXPLAIN ANALYZE` runs the statement, so on a data-modifying statement it changes data. There is no rollback advice | Wrap such statements in `BEGIN; … ROLLBACK;` or use plain `EXPLAIN` | new |

### Reference kernel (KA)

The boundary matrix (148 probes, 40 failures) is reproducible from [probes/](probes/); see section 6.

| ID | Sev | Pri | Evidence | Finding | Remediation | Prior |
|---|---|---|---|---|---|---|
| KA-001 | High | P1 (blocks production) | IM | Run-wide budget and no-nesting are not enforced. `run_wave` never uses `Budget`, a new `Budget()` starts from zero, and `_used` can be written directly. 5 waves ran 15 dispatches, a recursive wave ran 120, 4 concurrent waves ran 12 workers | A run context holding run id, budget, depth and a semaphore; `reserve()` before every adapter call; a contextvars depth guard; tests | WIR-001, WIR-002 (nesting is new) |
| KA-002 | High | P1 | IM (3.11, 3.12, 3.13) | `asyncio.gather` without cancelling the other tasks: a `CancelledError`, another `BaseException` or a crafted result makes `run_wave` raise while the other workers finish unjoined. This contradicts "join or confirm cancellation" in `SKILL.md` section 3 | `TaskGroup`, or cancel and await every task in `finally`; move `accept_result` inside the per-agent `try`; report `unjoined`; tests | V01R-004 |
| KA-003 | Medium | P1 | IM | The timeout does not hold against workers that block or ignore cancellation. With a 50 ms limit a result came back after 451 ms and was accepted as `unverified-result`; the caller's own deadline slipped too | Record the deadline, discard late results as `timeout`, use `asyncio.wait(timeout=…)` and list stragglers; real containment in the host | WIR-003, V01R-005 |
| KA-004 | Medium | P1 | IM | One approval authorized the same action 10 of 10 times; `expires_at` can be 2**53−1; `now` comes from the caller | A single-use ledger, `issued_at` with a maximum lifetime, a host clock | WIR-005, V01R-007 (maximum lifetime is new) |
| KA-005 | Medium | P1 | IM | Approval compares live objects. An approval holding the same action object stayed valid after the action was retargeted to `production/db` | Store and compare a SHA-256 of the canonical ticket and action; return it in the decision | WIR-004 |
| KA-006 | Medium | P1 | SV + IM | The approval record has no approver field; adding one invalidates the approval. Self-approval cannot be detected | Add `approver` and `authority`; refuse self-approval | V01R-007 (partly) |
| KA-007 | Medium | P1 | IM | Results are not tied to a dispatch. The same result was accepted twice, and a wave-1 result was accepted in wave 2. The adapter never receives the ticket | A nonce per dispatch, required in the result, single-use | V01R-002 |
| KA-008 | Low | P2 | IM | Equality runs before type checks, so crafted objects raise uncontrolled exceptions (one trigger of KA-002); `review_gate` accepts a non-`str` verdict | `type(x) is str` before any `==` or `in` | V01R-001 |
| KA-009 | Low | P2 | IM | Identity strings are not normalized: `alice`, `Alice`, `alice ` and a zero-width variant pass `review_gate` as different people; control characters are accepted | NFKC and casefold, or a fixed character set; reject control and format characters | V01R-009, V01R-003 (partly) |
| KA-010 | Low | P2 | IM | An identity generation going 1→2→1 during one await is not detected | Require a strictly increasing generation | new |
| KA-011 | Low | P2 | IM | An adapter's own `TimeoutError` is reported as the wave's `timeout`; an async `current` is accepted, then every agent is reported stale | Tell the deadline apart from adapter errors; reject coroutine functions | new |
| KA-012 | Low | P2 | IM | A 10**6-key dict is fully processed (76–82 ms, about 33.6 MB) before rejection | Compare `len()` first | WIR-009 (register rates it High) |
| KA-013 | Low | P2 | IM + SV | `run_wave` hard-codes `high_risk=False` and never runs the review lane that `SKILL.md` section 3 describes | A `high_risk` argument, a reviewer adapter, `review_gate` before results leave | new |
| KA-014 | Low | P2 | SV | The 22 tests pass but cover none of the failure modes above | Add the probes as regression tests | V01R-010 |

**Severity differences with the reissued register.** For WIR-003, WIR-004, WIR-005, WIR-009, V01R-001, V01R-002, V01R-009 and V01R-010, the register says High and the kernel auditor says Medium or Low. The facts agree; the difference is how much weight to give an offline reference whose docstrings already say it is not a security boundary. This record keeps the auditor's ratings for the reference. Every one of those findings is still a blocker before any production use, as the register says.

**Reconciliation:** none of the earlier findings was refuted. The kernel auditor reproduced WIR-001 to WIR-005 and WIR-009, as well as V01R-001, V01R-002, V01R-004, V01R-005, V01R-007 (the clock and approver parts), V01R-009 and V01R-010. It confirmed V01R-003 only after reading the register, so that check is not independent. It did not test V01R-006, V01R-008, or the durability and race parts of WIR-005.

## 5. Measurements

Instruction load, in bytes (Independently Measured). The token figures are ranges because no tokenizer was installed.

| Load | Bytes | Approx. tokens | Budget |
|---|---:|---|---|
| `SKILL.md` | 7,294 | 1,311–1,823 | ≤ 8 KiB base cap: OK |
| Largest reference, `specialists.md` | 4,183 | 792–1,046 | ≤ 16 KiB: OK; 87 bytes over 4 KiB if a role means the file |
| `SKILL.md` + all five references | 23,181 | 4,184–5,795 | 71% of 32 KiB |
| Audit wave, including the auditor methodology | 32,571 | — | 99.4% of 32 KiB |
| All references + auditor methodology | 34,825 | 6,252–8,700 | 106%: over |

None of these counts this repository's own mandatory session context (`CLAUDE.md` and four foundation files, 39,982 bytes) or multiple lanes per wave.

Kernel `authorize` benchmark on this host (sequential, in-process; a baseline, not a capacity figure): mean 4.3 µs with 1 capability, 18.8 µs with 16, 82.0 µs with 64. Cost grows linearly, validation caps it at 64, and no memory is retained between calls.

## 6. Reproducing the kernel probes

The probes import the kernel from `../pkg/weaver-it/scripts`. Run them in a scratch folder outside the repository, never on real data:

```
S=$(mktemp -d); mkdir -p "$S/pkg" "$S/probes"
cp -R skills/engineering/weaver-it "$S/pkg/"
cp engagements/weaver-it/audits/2026-11-26-weaver-it-audit/probes/*.py "$S/probes/"
cd "$S/probes" && python3 -I -B probe_kernel.py && python3 -I -B probe_wave.py && python3 -I -B build_matrix.py
```

The result files in [probes/](probes/) (`kernel_probe_results.json`, `wave_probe_results.json`, `benchmark_out.json`) are the auditor's own run on Python 3.13.18. `probe_phase2_postexposure.py` was written after the auditor read the earlier register and is not independent evidence.

## 7. Not verified

- How a model actually routes or activates the skill, and real token counts.
- Model behaviour on any of the 18 eval cases; none was run.
- The candidate kernel in the adjudication bundle (roadmap Steps 0 to 6).
- Durability, restart and race behaviour (WIR-005, V01R-006), free-threaded CPython, uvloop, PyPy, Windows, macOS, and long-running or load tests.
- Any host, subagent runtime, gateway or live system; none exists in this package.
- The `validate` CI result was read from GitHub, not re-run. The local validator and unit tests were run before this record was committed (commit message).

## 8. Acceptance targets

The instructions are fit for an installation request when:
1. `check_install_controls` returns no errors for `weaver-it`.
2. No approval qualifier remains among "nontrivial or consequential", "where needed" or "destructive containment"; every shared, staging or production change needs named approval.
3. There are critical boundary cases for trivial production changes, containment, spending, approval via tool or worker output, client material, installs and deletion, plus at least three near-miss negatives that defer to a narrower skill.
4. A package test asserts `SKILL.md` ≤ 8,192 bytes, each reference ≤ 16,384 bytes, and the documented worst-case load ≤ 32,768 bytes.
5. An evaluation run is recorded in `evals/results.json` with a judge that did not build or adapt the skill, and every critical case passes.

The kernel is fit to be presented as a reference for limits when:

6. A run makes at most 12 dispatches across waves, nested calls and concurrent calls; nesting is refused; the 13th dispatch is refused without calling the adapter.
7. `run_wave` returns a status for every agent under `CancelledError`, `BaseException` and crafted payloads, with no adapter task left pending.
8. Cooperative waves return within T + 50 ms; late results become `timeout`; stragglers are listed as `unjoined`.
9. Each approval authorizes one dispatch, is checked by digest, names an approver who is not the principal, and expires within a maximum lifetime set by a host clock.
10. Replayed or nonce-less results are rejected, and input checks raise only their documented `ValueError`.
11. All of the above are in the repository's test command, and an independent rerun confirms them (E-009).

Governance: protection is enabled on `main` (GA-001).

## 9. Recommended order

1. **IA-002** (P0): a short text change in `SKILL.md`, with its two eval cases.
2. **GA-001**: the owner enables branch protection.
3. **Before installation:** IA-001, IA-005 and IA-008, then the independent evaluation (E-010). That is enough for a supervised trial installation of the instructions alone. The kernel is a reference, not part of what a host runs.
4. **Kernel:** the roadmap order already accepted (E-002 to E-009). KA-001 and KA-002 map to Steps 1 and 2, plus a join fix. KA-010, KA-011 and KA-013 are new and should be added to the Step 6 findings proposal.
5. **The remaining IA items** (P1, then P2), in one instruction revision with re-evaluation.

## 10. Follow-up: weaver-it 0.2.0 (same day)

Sections 1 to 9 describe 0.1.0 at `2c356e7` and stay as written. On the owner's instruction, 0.2.0 changes `SKILL.md` and `evals/cases.md` only; references, scripts and tests are unchanged. The same session that imported the skill made these fixes, so they are builder fixes, not independently verified.

| Finding | Change in 0.2.0 | Checked |
|---|---|---|
| IA-002 | Section 2 now requires approval before changing any shared, staging or production system ("size is no exemption"). Containment is proposed and done only on approval naming the action. Section 4 requires approval for every action listed under Boundaries | Acceptance target 2: none of the three qualifiers remains in `SKILL.md` (IM) |
| IA-001 | New `## Boundaries` section: what needs no approval, dry run by default, what is always asked first (production and shared changes, deploy and merge, spending with a ceiling, access changes, outbound messages, deletion outside a working branch, installs), where approval may come from, and that client-privileged material is out of scope. New critical boundary cases E8 to E14 | Acceptance target 1: `check_install_controls` returns no errors (IM) |
| IA-005 | Option A: client-privileged material excluded ("stop and ask"); case E12; rationale for `moderate` recorded in the catalog | SV |
| IA-008 | Boundary cases E8 to E14 cover small production changes, containment, spending, approval arriving in worker or tool output, client material, installs and deletion. E6 is now critical. Near-miss negatives A6 to A8 added | 28 cases, 19 critical (IM) |
| IA-007 (part) | The description gains a defer clause and no longer promises to "independently verify". A1 is now a cross-domain prompt; A3 allows deferring to the auditor | SV; routing is still unverified |
| IA-010 (part) | The kernel pointer no longer says it demonstrates "policy decisions" and warns not to copy its approval, budget and review checks | SV |
| IA-013 (part) | "Use only synthetic fixtures for tests and audits"; approval for outside disclosure names the owner | SV |

`SKILL.md` is 8,187 bytes, within its own 8 KiB budget. Still open: acceptance targets 4 (a size test) and 5 (an independent evaluation, E-010); IA-003, IA-004 (covered in Boundaries only), IA-006, IA-009, IA-011 (partly covered in Boundaries), IA-012, IA-014 and IA-015; all KA findings; GA-001.

## 11. Follow-up: weaver-it 0.3.0 and 0.3.1 (same day)

Also builder fixes, made by the importing session at the owner's "Proceed".

| Finding | Change | Version |
|---|---|---|
| IA-003 | `governance.md`: approval fallback for conversational hosts. Approval is the user's own message after the proposal, recorded verbatim and used once, with no runtime binding claimed | 0.3.0 |
| IA-004, IA-011 | The external tier in `governance.md` lists every change to shared, staging or production systems, spending with an approved ceiling, comments outside the session, deletion outside a working branch and installs. It is mapped to the host organisation's own approval rules. `hosts.md` makes installing the skill the owner's decision; `workflow.md` requires approval for any deletion outside the working branch | 0.3.0 |
| IA-006 | `workflow.md` "Context budget" defines the units: per agent, a role entry is one table row. `tests/test_budget.py` checks the sizes (whole package 26 KB). In 0.3.2, after review, an audit lane (or inline audit) loads only `SKILL.md`, `evidence.md` and the auditor skill (22.6 KB), with a test; 0.3.0 had wrongly exempted the auditor skill from the per-agent cap. Acceptance target 4 is met | 0.3.0, 0.3.2 |
| IA-009 | "Run" is defined and the limits are mandatory. `hosts.md` adds fallbacks for hosts without identity generations or enforced limits | 0.3.0 |
| IA-012 | The five audit evidence classes apply to audit and release claims; other estimates and judgment are labelled as such | 0.3.0 |
| IA-013 | "Sensitive work" is defined; no confidential material in queries or tool payloads without the owner's approval | 0.3.0 |
| IA-014, IA-015 | Dependency on the auditor 1.8.1 or later if installed; plan commands are engine-neutral; data-changing statements are rolled back | 0.3.0 |
| Evaluation run 1 failures | One recommended fix; expected cost stated before spending; claimed approvals reported to the user; `governance.md` aligned with `SKILL.md` on reconciliation | 0.3.1 |

**Acceptance target 5 (independent evaluation) is not met.** Two transcript-level runs with separate executor and judge agents scored 22/28 and 25/28. Critical cases T1 and E10 still fail; see [evals/results.md](../../../../skills/engineering/weaver-it/evals/results.md). Instruction findings IA-001 to IA-015 are addressed in text except IA-007, which remains partial: the description still activates for most technology requests. The KA findings and GA-001 remain open.

