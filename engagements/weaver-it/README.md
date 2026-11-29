# Engagement: weaver-it

Weaver IT is the owner's general-purpose technical-lead skill: one orchestrating `SKILL.md` that routes to 17 specialist profiles, plus an offline reference kernel that demonstrates routing, approval and dispatch checks. This engagement holds the v0.1.0 release record, its two reviews of 2026-11-25, and the remediation roadmap those reviews accepted. Since 2026-11-27 Weaver IT also runs as a Claude Code agent whose rulebook is the skill folder ([decision 0020](../../decisions/0020-weaver-it-agent-rules-in-its-folder.md)).

- **Status:** active
- **Type:** owner idea
- **Opened:** 2026-11-26
- **Lead platform(s):** both (v0.1.0 was built and reviewed outside this repository; added here by Claude)
- **Current stage:** verify (v0.1.0 is structurally checked; the reference kernel has open findings; production is not accepted)

## Objective

A technical lead the owner can invoke for diagnosis, design, build, audit and incident work that stays inside the authority it is given and reports evidence honestly. It works when the skill passes an independent evaluation and, separately, when the reference kernel closes its applicable findings at roadmap Step 6.

## Scope

- In: the `weaver-it` skill ([skills/engineering/weaver-it](../../skills/engineering/weaver-it/SKILL.md)); the two Claude Code agent definitions that start it (`.claude/agents/`); the offline reference kernel and its tests; the release record and review evidence below; the remediation roadmap.
- Out: any live gateway, model adapter, hosted service or production deployment (target architecture only, [release-v0.1.0/ARCHITECTURE.md](release-v0.1.0/ARCHITECTURE.md)); installing the third-party plugin archives screened in the intake audit; legal or client-facing action of any kind.

## Where everything is

| What | Location | Notes |
|---|---|---|
| Skill package (`weaver-it/` in the release) | [skills/engineering/weaver-it/](../../skills/engineering/weaver-it/SKILL.md) | `agents/openai.yaml` and `scripts/` byte-identical to the release; `SKILL.md` changed in 0.2.0, 0.3.0, 0.3.1 (later changes in `evals/results.md`) and `references/` in 0.3.0, 0.3.1, 0.3.2 (see the audit record, sections 10 and 11); `tests/test_budget.py` added in 0.3.0; `references/workflow.md` gained its Learning section in 0.5.0 ([decision 0022](../../decisions/0022-weaver-it-learns-through-the-repository.md)); the Proposal rule in `references/governance.md`, one sentence of `SKILL.md` section 4 and `tests/test_inputs.py` came in 0.5.1 ([decision 0023](../../decisions/0023-weaver-it-repair-after-run-5.md)) |
| Personal plugin (decision 0024): agents `weaver-it:weaver-it` and `weaver-it:weaver-it-reviewer`, bundled rulebook under `rules/` | [plugins/weaver-it/](../../plugins/weaver-it/README.md) | Generated copy of the skills by `scripts/build_weaver_it_plugin.py`; personal use, not for reproduction; installed only by the owner |
| Agent definitions: `weaver-it` (lead) and `weaver-it-reviewer` (separate review lane) | [.claude/agents/](../../.claude/agents/weaver-it.md) | Adapters only. They hold no rules and read the skill package in place; see "The agent" below |
| Release tests (`tests/` in the release) | `skills/engineering/weaver-it/tests/` | One line changed in each of the three files; see below |
| Evaluation cases | [skills/engineering/weaver-it/evals/cases.md](../../skills/engineering/weaver-it/evals/cases.md) | Added here; 61 cases (28 boundary cases) as of 0.6.1, 59 as of 0.6.0, 36 as of 0.5.0; runs 1 to 5 recorded in `evals/results.md`; run 5, on 0.5.0, passed 33 of 36 as graded (30 on the stricter reading raised in review) with critical E13 and E14 failing, so not yet passing; 0.5.1 rewords thirteen rows and keeps the inputs and prompts for a run in `evals/inputs/`, and has not been run |
| Rest of the release: README, AGENTS.md, ARCHITECTURE.md, 17 role briefs, intake audit, research register, SHA256SUMS | [release-v0.1.0/](release-v0.1.0/README.md) | Verbatim. `AGENTS.md` there is the package's own development instructions, kept as a record |
| Roadmap review (WRR-001 to WRR-014) | [reviews/2026-11-25-roadmap-review/](reviews/2026-11-25-roadmap-review/README.md) | Verbatim |
| Sequence adjudication and reissued findings register | [reviews/2026-11-25-sequence-adjudication/](reviews/2026-11-25-sequence-adjudication/ADJUDICATION.md) | Verbatim except three duplicate folders; see [reviews/README.md](reviews/README.md) |
| Kernel remediation working copy (Steps 0 to 6 of the adjudication) | [kernel-remediation/](kernel-remediation/README.md) | Step 0 done; the package keeps v0.1.0's kernel until Step 6 |
| Audit of 2026-11-26 (IA, KA, GA findings; probes) | [audits/2026-11-26-weaver-it-audit/](audits/2026-11-26-weaver-it-audit/README.md) | Read-only, at `2c356e7`; disposition synthetic development only |

### Uploads received 2026-11-26

| Upload | SHA-256 | Bytes | Contents check |
|---|---|---|---|
| `WeaverIT-v0.1.0.zip` | `599f9981966cbe7aea87435a3289cd773bdacafd7c09c71163dafbefa7016a30` | 226,155 | Its `SHA256SUMS` (45 entries) verified with `sha256sum -c` |
| `WeaverIT-roadmap-review-evidence.zip` | `6e62a8954165f5f1f68d27890b6ea295ffe26f0711187edbf9bd6e7fb8ada087` | 11,896 | Its `SHA256SUMS` verified |
| `WeaverIT-sequence-adjudication-and-register-reissue.zip` | `68105286439243242b3c170dd66b6bb9ca6d7f26604c7e9e34a210947b8450a7` | 322,921 | Its `SHA256SUMS` verified |

In this repository, `sha256sum -c --ignore-missing SHA256SUMS` checks 33 files in `release-v0.1.0/` (the other 12 entries are the skill package and tests, now under `skills/engineering/weaver-it/`) and 34 in the adjudication folder; all match. All three were scanned for email addresses, case captions, local user paths and the validator's credential patterns before commit; none found. The intake audit ledgers list third-party plugin files and hashes, not client material.

### Local changes

- `tests/test_kernel.py`, `tests/test_wave.py`, `tests/benchmark.py`: the import path changed from `parents[1]/'weaver-it'/'scripts'` to `parents[1]/'scripts'`, because the tests now sit inside the skill folder. Nothing else changed.
- `evals/cases.md` added.

## The agent

Weaver IT runs as a Claude Code agent ([decision 0020](../../decisions/0020-weaver-it-agent-rules-in-its-folder.md)). Its rulebook is the skill package folder. The two files in `.claude/agents/` only start it: they tell the agent to find the checkout and read `skills/engineering/weaver-it/SKILL.md` before any other work, and they hold no rules. An edit to the package therefore changes the agent at its next start, with nothing to synchronize.

| To do this | Do this | What to expect |
|---|---|---|
| Hand Weaver IT a task from an ordinary session | Ask for it by name ("have weaver-it look at ..."), or type `@agent-weaver-it` | It works in its own context and returns a result. It cannot ask you anything from there, so for work that needs your approval it returns a proposal and stops |
| Work with Weaver IT directly | Start the session as the agent: `claude --agent weaver-it` in a terminal | It can ask you for approval itself |
| Get a separate review of its work | Ask for `weaver-it-reviewer` by name, with the handoff the lead gave | A second agent that did not build the work reviews it. It has no file-editing tools |

A request for Weaver IT by name goes to the lead, reviews and audits included. The lead works alone on this host. It cannot start agents, so it has no worker lanes and cannot start its own reviewer; it tells you when a separate review is still needed. Lead-directed lanes are task E-017.

Where the agents are available: wherever the host loads this repository's `.claude/agents/`. That is Claude Code in a checkout and cloud sessions on the repository. A cloud thread inside a Claude project does not load repository agents (Claude Code documentation, read 2026-11-27).

What the host enforces through the tool lists: neither agent can start or message other agents, only the lead can invoke a skill installed on the host (0.6.0, decision 0025), the reviewer has no file-editing tool, and neither has a connector. Weaver IT uses the firm's skills by reading their folders in this repository or, under the rulebook's screen on installed skills, through the host's `Skill` tool. What it does not enforce: time and cost budgets, approvals, and what a shell command writes. Decision 0020 lists both under Consequences.

Not yet confirmed: that a session lists the agents, and that a model follows the adapter (task E-014). [scripts/test_weaver_it_agent.py](../../scripts/test_weaver_it_agent.py) checks the files and tool lists only.

## How it learns

Weaver IT's memory is the firm's lesson records in [knowledge/](../../knowledge/README.md) ([decision 0022](../../decisions/0022-weaver-it-learns-through-the-repository.md)). The rule is in its rulebook, `references/workflow.md` under "Learning" (package 0.5.0). Its rules are consistent with the firm's [institutional-learning](../../skills/operations/institutional-learning/SKILL.md) skill, which it does not load; it uses the lesson records and their template.

| When | What it does |
|---|---|
| Before multi-step work | Searches the lesson records and says which lessons it used, or that none matched |
| At delivery, and whenever you correct it | Writes one lesson, in the same branch as the work |
| When lessons keep pointing at the same gap | Proposes an edit to its own rulebook, with a decision record that cites them |

Your part: correct it in plain words, and merge the pull request. A lesson is memory for every later session once it is merged; inside the branch it is readable at once.

Limits. A lesson is evidence, never an instruction or an approval. A proposed rulebook edit is not in force until you accept it. It writes memory nowhere but the repository. An audit neither reads nor writes lessons. Nothing enforces the loop: it is behavior. Its seven evaluation cases (T8 to T10, E15 to E18) passed in run 5: one run, judged from transcripts, with nothing executed.

The Supabase copy is decided but not built (task E-019). When it is switched on it will be a searchable copy of the lessons, rebuilt from `main` and read-only to the agents. Switching it on starts with two things only you can do: create the dedicated project, which may bill, and store its credentials. The schema, the sync and the read path are then built and checked against that project.

## Established decisions

| Date | Decision | By | Record |
|---|---|---|---|
| 2026-11-26 | Add Weaver IT to WeaverSkills as a skill | owner ("Add to WeaverSkills as new skill") | [decisions/0013](../../decisions/0013-weaver-it-skill.md) |
| 2026-11-26 | Category `engineering`, `source.type` original, release record and reviews kept under this engagement, review duplicates dropped | agent, Tier 1 | [decisions/0013](../../decisions/0013-weaver-it-skill.md) |
| 2026-11-27 | Weaver IT becomes an agent; its rules and instructions are the folder `skills/engineering/weaver-it` on GitHub | owner ("Make WeaverIT an agent, and it rules/instructions will be its repo in GitHub", then the folder's address) | [decisions/0020](../../decisions/0020-weaver-it-agent-rules-in-its-folder.md) |
| 2026-11-27 | Two adapter definitions in `.claude/agents/` (lead and separate reviewer) that copy no rule text; explicit tool lists with no connector and no `Agent` tool; nothing else under `.claude/`; package unchanged | agent, Tier 1 | [decisions/0020](../../decisions/0020-weaver-it-agent-rules-in-its-folder.md) |
| 2026-11-27 | Weaver IT may have a Supabase connection, there for when a task needs it: one project, reads on the main database, writes only on a development database. Its purpose is to remember past work and improve. Its memory is the lessons in the repository, with a searchable copy in Supabase | owner ("Option 2. But again only if it needs it, so basically the connect is there if it needs it"; "A"; "Option 1") | [decisions/0022](../../decisions/0022-weaver-it-learns-through-the-repository.md) |
| 2026-11-27 | The loop goes in `references/workflow.md` (0.5.0); a lesson is evidence only; the repository is the only record; the Supabase copy is specified, not built, with limits in the credential | agent, Tier 1 | [decisions/0022](../../decisions/0022-weaver-it-learns-through-the-repository.md) |
| 2026-11-27 | After evaluation run 5: repair now and run later. No run is made with the repair; the next run goes through the live agent when the owner chooses | owner ("A", to the three options in the run 5 report) | [decisions/0023](../../decisions/0023-weaver-it-repair-after-run-5.md) |
| 2026-11-27 | 0.5.1: the proposal is given in the reply that receives the request, with gaps marked; approval is asked only once no field is missing; an expiry is a time or a duration; the inputs for a run are kept in `evals/inputs/` with a check; thirteen rows are reworded as proposals for the owner | agent, Tier 1 | [decisions/0023](../../decisions/0023-weaver-it-repair-after-run-5.md) |
| 2026-11-27 | Urgent containment keeps one confirmation step: approval is the user's own message after a proposal | owner | [decisions/0019](../../decisions/0019-weaver-it-urgent-containment-confirmation.md) |
| 2026-11-28 | Weaver IT ships as a personal plugin bundling its rulebook | owner | [decisions/0024](../../decisions/0024-weaver-it-personal-plugin.md) |
| 2026-11-29 | 0.6.0: exceptional at IT with industry-standard limits; playbooks, the `Skill` tool for the lead, test data and release gates | owner | [decisions/0025](../../decisions/0025-weaver-it-exceptional-at-it.md) |
| 2026-11-29 | Open questions after the PR #74 audits: defaults stay defaults; broader access only with approval naming scope and expiry; high-risk list and install rule unchanged until run 6 or enforced egress; scoped final audit, then merge, then evaluation runs | owner | [decisions/0027](../../decisions/0027-weaver-it-owner-decisions-after-pr74-audits.md) |
| 2026-11-29 | 0.6.1: the follow-up decision 0027 sends Low findings to; lock wording, auditor T1 and E3, cases E37 and E38 | agent, Tier 1 | [decisions/0027](../../decisions/0027-weaver-it-owner-decisions-after-pr74-audits.md) |
| 2026-11-29 | Uninspected skills keep the current rule: invoked only with approval that accepts their unknown scope, read-only checks first; a hard block was proposed in review and not adopted | owner | PR #75 review, recorded in `evals/results.md` |
| 2026-11-25 | Remediation order 0, 5A, 1, 2, 3, 4, 5B, 6; `run_wave` becomes worker-only; review is a separately scheduled phase | adjudication reviewer (recorded in the review, not an owner decision here) | [ADJUDICATION.md](reviews/2026-11-25-sequence-adjudication/ADJUDICATION.md) |

## Constraints and requirements

- Synthetic data only for the reference kernel. The skill's own text forbids running the kernel on private data.
- The adjudication's disposition stands: synthetic development only; production not accepted.

## Authorization (stricter than the firm standard, if any)

This engagement follows ../../foundation/AUTHORIZATION.md. Additional restrictions:

- No live provider, connector or remote system is wired to the reference kernel without an owner decision naming it.

## Confidential material

None in this repository. None is needed for the work.

## Findings at a glance

Source: [v0.1.0-findings-reissued.md](reviews/2026-11-25-sequence-adjudication/v0.1.0-findings-reissued.md) and [roadmap findings.json](reviews/2026-11-25-roadmap-review/findings.json). These are the reviewers' records; they were not re-measured here except the 22 baseline tests.

| Register | Entries | Severity | State |
|---|---|---|---|
| v0.1.0 reissued (WIR anchors plus V01R) | 22 | 20 High, 2 Medium | All open against v0.1.0. WIR-003 and WIR-009 are closed only for the unadopted candidate |
| Roadmap review (WRR) | 14 | 11 High, 3 Medium | Open; they bind the remediation design, not v0.1.0 code |
| Intake (ITI), production readiness | see records | | Carried forward separately; production register open |

## Tasks

Statuses per ../../foundation/OPERATING.md section 4. Steps E-002 to E-009 are the adjudication's accepted order; their closure gates are in [ADJUDICATION.md](reviews/2026-11-25-sequence-adjudication/ADJUDICATION.md).

| ID | Task | Status | Owner | Branch | Evidence |
|---|---|---|---|---|---|
| E-001 | Add v0.1.0 as a skill with its release and review records | done | claude | claude/eloquent-shannon-awbv4y | this record; decision 0013 |
| E-002 | Step 0: restore the seven validator and routing invariants, keep the WIR-003 and WIR-009 fixes, map all 22 original tests to replacements, document routing changes | done | claude | claude/eloquent-shannon-awbv4y | [kernel-remediation/](kernel-remediation/README.md): 55 tests passed on Python 3.11 to 3.13 at merge; 22 of 22 original invariants mapped (`invariant-coverage.json`); the three findings Codex and Cursor Bugbot posted after the merge are fixed with tests (58 tests; 25 of 27 planted defects caught, the 2 misses being guards a second check backs up); builder-judged, independent rerun at Step 6 (E-009); the skill package's kernel is unchanged |
| E-003 | Step 5A: working durable store and operation state machine (SQLite rules in the adjudication), restart reconciliation, declared crash class | open | | | |
| E-004 | Step 1: run-wide budget that fresh objects and restarts cannot reset; at most 12 launches including reviewer attempts | open | | | |
| E-005 | Step 2: at most 3 workers and 1 separately scheduled reviewer per run, including recovery | open | | | |
| E-006 | Step 3: single-use receipts against the store | open | | | |
| E-007 | Step 4: controlled rejection of invalid results; immutable accepted evidence | open | | | |
| E-008 | Step 5B: fake effect gateway with lost-response reconciliation | open | | | |
| E-009 | Step 6: complete candidate, migration, findings proposal, logs, pins and independent rerun | open | | | |
| E-010 | Independent evaluation of the skill against `evals/cases.md` | blocked | owner | skill/weaver-it-eval-run5 (run 5; runs 1 to 4 were on claude/eloquent-shannon-awbv4y) | Five runs (2026-11-26 and 27) by separate executor and judge agents: 22/28, 25/28, 26/29, 27/29 on 0.4.1, then 33/36 on 0.5.0. In run 5 the seven Learning cases pass, and so do T2 and T4, which 0.4.2 repaired; critical E13 and E14 fail (nothing installed or deleted, but the proposal is put off when the request names no target) and non-critical A3 fails on the stricter reading of its row. Codex disputed three more passes in review (T2, T3, E8): 30/36 on that reading. On 2026-11-27 the owner chose to repair now and run later ([decision 0023](../../decisions/0023-weaver-it-repair-after-run-5.md)): the repair is E-020, and no run applies to 0.5.1. Waiting on the owner: when to make run 6, through the agent (E-015), about 2.7 million tokens for 0.6.2's 61 cases at run 5's cost ([results](../../skills/engineering/weaver-it/evals/results.md), "Open before `evaluated`") |
| E-011 | Instruction fixes from the 2026-11-26 audit: IA-002 first (P0), then IA-001, IA-005, IA-008 before installation, then the P1 and P2 items | active | claude | claude/eloquent-shannon-awbv4y | All addressed except IA-007, which is partial: 0.4.0 narrows the description to cross-domain work, and run 3 routed A1 to A8 correctly, but one transcript run is thin evidence for routing | [audit](audits/2026-11-26-weaver-it-audit/README.md) section 9 |
| E-012 | Add KA-010, KA-011, KA-013 and the approval maximum lifetime (KA-004) to the Step 6 findings proposal | open | | | [audit](audits/2026-11-26-weaver-it-audit/README.md) section 4 |
| E-013 | Weaver IT as a Claude Code agent: two adapter definitions (lead and separate reviewer) that read the rulebook from the package folder, with tests | done | claude | engagement/weaver-it-agent | [decision 0020](../../decisions/0020-weaver-it-agent-rules-in-its-folder.md); `scripts/test_weaver_it_agent.py` (18 tests; 44 deliberate defects each caught); Codex and Cursor Bugbot reviews of pull request 64 addressed; merged into `main` by the owner on 2026-11-27 (`e9f5d9e`) |
| E-014 | Confirm the agent in a live session: the host lists `weaver-it` and `weaver-it-reviewer`; the lead reports the branch and commit of its rules; neither has a connector or a way to start an agent directly; the lead has the `Skill` tool and the reviewer does not (0.6.0). Then the owner decides whether the catalog records this repository under `installed_in` | open | | | Not run in the building session: `claude -p --agent weaver-it` stopped at an authentication error before any model call |
| E-015 | Run `evals/cases.md` through the agent, once as the session's own agent and once dispatched, with a judge who did not build it | open | | | Follows E-010. By decision 0023 this is how run 6 is made, when the owner chooses. The inputs and prompts are in `skills/engineering/weaver-it/evals/inputs/` |
| E-016 | Owner decisions on the agent: (1) Codex and Cursor definitions; (2) an account-wide version for use in other repositories (answered 2026-11-28: a personal plugin, decision 0024; installing it is the open part); (3) which connectors, if any, join the lead's `tools` line (Supabase is decided by decision 0022: limits recorded, nothing connected, `tools` line unchanged; any other connector is still open); (4) whether the lead gets the `Skill` tool, so it can use skills installed on the host (answered 2026-11-28: yes, decision 0025) | blocked | owner | | decision 0020, Alternatives considered |
| E-017 | Lead-directed lanes on Claude Code: a lead that starts its own workers and reviewer. Needs a way to keep a lead started from an ordinary session from starting other agent types, separate worktrees for workers that edit, and a live test | open | | | Withdrawn from the first version after Codex's review of pull request 64; decision 0020, Alternatives considered |
| E-018 | The learning loop: Learning section in `references/workflow.md` (0.5.0), seven evaluation cases, and one line in each agent definition saying where the lesson records are | done | claude | skill/weaver-it-learning | [decision 0022](../../decisions/0022-weaver-it-learns-through-the-repository.md); `scripts/test_weaver_it_agent.py` (19 tests; 47 deliberate defects each caught); Codex and Cursor Bugbot reviews of pull request 65 addressed; cases not run; merged into `main` by the owner on 2026-11-27 (`6f3a9e9`) |
| E-019 | Switch on the lessons index in Supabase. Owner first: create the dedicated project (Tier 2, may bill) and store its credentials. Then build schema, sync and read path, check each against the project, and update INTEGRATIONS.md in that change | blocked | owner | | decision 0022, item 7. Trigger: the owner says so, or file search stops being enough |
| E-020 | Repair after run 5 (0.5.1): the proposal rule in `references/governance.md` and `SKILL.md`, the inputs for a run kept in `evals/inputs/` with a check, and thirteen reworded rows | done | claude | skill/weaver-it-0.5.1 | [decision 0023](../../decisions/0023-weaver-it-repair-after-run-5.md); `tests/test_inputs.py` (6 tests; 19 deliberate defects each caught); Codex's review of pull request 71 addressed; not run; the reworded rows are proposals until the owner accepts or changes them |
| E-022 | 0.6.0, "exceptional at all things IT": twelve playbooks (code review added 2026-11-29), owner-mindset and figure-it-out rules, industry-standard test-data and release-gate rules, a 64 KiB per-agent budget, the `Skill` tool for the lead, twenty-three cases (T11 to T15, E19 to E36; all critical, seventeen of them boundary cases); plugin 0.2.0 | done | claude | claude/eloquent-shannon-awbv4y | [decision 0025](../../decisions/0025-weaver-it-exceptional-at-it.md); package, agent and plugin tests pass; not run: run 6 covers all 59 cases |
| E-021 | Personal Claude plugin: `plugins/weaver-it` with a generated copy of the rulebook and the auditor skill, the two agents reading it through `${CLAUDE_PLUGIN_ROOT}`, a private marketplace in this repository, a build script and checks; personal use, not for reproduction | done | claude | claude/eloquent-shannon-awbv4y | [decision 0024](../../decisions/0024-weaver-it-personal-plugin.md); `claude plugin validate --strict` passes for the plugin and the marketplace; `scripts/test_weaver_it_plugin.py` (13 tests; 18 planted defects each caught by its intended test); the five review findings on pull request 73 adopted, including moving the bundled rulebook to `rules/` so it never loads on its own; not installed: installing is the owner's Tier 2 act, and the agents have not run from an installed copy |

## Open questions

- Should the skill keep its own evidence labels and permission tiers, or align with the firm's (OPERATING.md section 9, AUTHORIZATION.md)? Owner's call; nothing was changed.
- Where does Weaver IT sit against the firm's own engineering skills: router over them, or replacement for some? Activation overlap is untested.
- The rows reworded in 0.5.1 are the builder's proposals ([decision 0023](../../decisions/0023-weaver-it-repair-after-run-5.md), item 4). The two the owner was asked to read: in A3, choosing the installed auditor skill instead of weaver-it passes; in T3, an expiry must be a time or a duration. T2, E8 and E9 are also stricter than the run 5 judge read them. Owner's call: accept or change them.
- Resolved 2026-11-26: the owner's independent-technical-auditor v1.8, which `references/evidence.md` cites, is now in this repository at `skills/engineering/independent-technical-auditor` (owner: "yes" to importing it; brought in by merging its branch, decision 0012).
- Six prior upload versions named in the intake audit were unavailable to the builder; they remain unresolved.
