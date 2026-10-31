# Inspection record — security-audit

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read.

- **Upstream URL:** https://github.com/cloudflare/security-audit-skill
- **Path in upstream repository:** `skills/security-audit` (license from repository root `LICENSE`)
- **Revision inspected (full SHA):** c1c8a8c1471069fb0e188eeaff69b8e8db6564a8
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code, model claude-opus-5-5 (inspection subagent; did not author the upstream skill)
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Modes, execution safety, full-audit setup, write isolation, planning, budget, principles, workflow, anti-patterns |
| RECONNAISSANCE.md | yes | Phase 1 prompts (agents 1a-1d), prior-run input, architecture summary, coverage ledger and ID derivation |
| HUNTING.md | yes | Phase 2 hunter prompt, promotion procedure, candidate gate, structured result, coverage critics |
| VALIDATION-AND-REPORTING.md | yes | Phases 3-6 |
| ATTACK-CLASSES.md | yes | Ordinary classes plus routing to companions |
| AI-AND-LLM.md, CLIENT-SIDE.md, CLOUD-AND-DEPLOYMENT.md, DATA-ISOLATION-AND-LIFECYCLE.md, DESKTOP-MOBILE-AND-LOCAL-IPC.md, MEMORY-SAFETY-AND-BINARY.md, PROTOCOLS-RPC-AND-MESSAGING.md, RESOURCE-EXHAUSTION-AND-AVAILABILITY.md, SUPPLY-CHAIN-AND-RELEASE.md, WEB-PROTOCOL-AND-AUTH.md | yes, each | Domain companions: When to use, Core discipline, classes, Universal moves, Validation rules |
| report-schema.json | yes | Three-branch `oneOf` (confirmed / needs_validation / rejected), `additionalProperties: false` |
| validate-findings.cjs | yes | 774 lines |
| validate-coverage-ledger.cjs | yes | 873 lines |
| validate-findings.test.cjs | yes | 653 lines |
| validate-coverage-ledger.test.cjs | yes | 741 lines |
| LICENSE | yes | MIT |
| Upstream `README.md` (repository root, not in package) | yes | Read from the clone with `git show` |

Files present but not read: none. Scripts were read, not executed.

## License

- Governing license file and exact name: `LICENSE` (copied from repository root), MIT License.
- Copyright notice: Copyright (c) 2025-2026 Cloudflare, Inc.
- Third-party text inside the package whose license may differ: none found. No vendored code; validators are original and dependency-free.
- Compatible with the firm's license policy (sources/README.md)? yes (permissive; license file kept in the package).

## Dependencies and environment

Required:
- **Agent host with file reading and search.** Guidance mode needs nothing else.
- **Full audit mode:** a delegation mechanism ("Task tool") able to run several agents in parallel with separate contexts and per-agent write roots (README: "a model that supports tool use and parallel sub-agents"). No sequential fallback is stated upstream; see conflicts.
- **Node.js** to run the two validators in full audit mode (Phases 1-5). No npm packages, no `package.json`, no network. Minimum version inferred from code (not stated upstream): `validate-coverage-ledger.cjs` uses `node:`-prefixed built-ins (Node 14.18+/16+); both use Unicode property escapes and `TextDecoder` with `fatal` (full-ICU builds). Tests use `node:test` (Node 18+, or 16.17+). Validators need `fs.constants.O_NOFOLLOW` and `O_NONBLOCK`; where these are absent (Windows) they reject every input.

Optional or conditional:
- **OS-enforced sandbox** (no external network, empty allowlisted environment, read-only target/toolchain, scratch-only writes, CPU/memory/process/file-size/disk/wall-clock limits) plus trusted parent-side descriptor-based artifact promotion. Required only to execute target code or produce `confirmed` verdicts. Not available in WeaverSkills; gated in `SKILL.md`.
- Target's own local toolchains, already installed (the skill forbids installing or fetching dependencies).

Not needed: network hosts, credentials or API keys, MCP servers, browser tools. The skill forbids probing deployed endpoints, real credentials, paid API quota, and publishing.

Sibling skills referenced: none. Every Markdown link resolves to a file inside the package.

Outside the package: the repository root holds only `LICENSE` (copied in) and `README.md` (install instructions `npx skills add ... [--global]`, requirements, usage examples). Nothing in the package needs the README; its install command is not used here (installation into a consuming project is Tier 2).

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| `validate-findings.cjs <file>` | Opens one file no-follow/nonblocking, requires regular file ≤5 MiB and valid UTF-8, pre-scans nesting (≤64) and arrays (≤1,000), parses JSON, checks it against `report-schema.json` with its own interpreter, then semantic rules (sorted unique fingerprints, safe repository-relative paths, trace kinds, verdict-specific forbidden fields, severity ≤ impact). Escapes control characters in output; caps errors at 100. | Reads the input and `report-schema.json` next to itself; prints to stdout/stderr; exit code 0/1. No writes, no subprocesses, no network. | Yes. Does not check that execution evidence was really sandboxed. |
| `validate-coverage-ledger.cjs <file>` | Same safe-read pattern; streaming JSON pre-flight (depth 64, 10,000 units, 1,000 items/fields, 500,000 values); validates each unit's required fields, canonical percent-encoded `coverage_id`, sort order, duplicates and semantic collisions, state-table invariants, agent-ID format, artifact path ownership (`agents/<id>/artifacts/...`), archived-attempt rules. | Reads one file; stdout/stderr only. No writes, no subprocesses, no network. | Yes. Checks path shape only; does not check that artifact files exist. |
| `validate-findings.test.cjs`, `validate-coverage-ledger.test.cjs` | `node:test` suites exercising the validators, including CLI runs on hostile inputs. | Create and delete temporary directories under `os.tmpdir()`, write fixture files, create symlinks, run `mkfifo`, spawn `node` child processes (some with `--max-old-space-size=64`, up to 15 s each). No network. | Yes, in a disposable environment; they write to the system temp directory. |

Scripts were not executed during inspection.

## Instruction conflicts and risks

Verification of claims made in earlier research:

| Claim | Finding |
|---|---|
| Guidance mode by default | Confirmed: "This skill is guidance by default. Loading it does not authorize the complete audit workflow or file creation." |
| Full audit only on explicit request | Confirmed, with a broad trigger: explicit audit or pen-test request, "full, comprehensive, or end-to-end" review, or a request for report artifacts; ambiguous requests get one question. The README shows "security audit this codebase" as enough to start full mode. |
| Parallel subagents required | Confirmed for full mode ("Launch several `research` agents in parallel", fresh verifiers per candidate and per record). Optional in guidance mode ("You may launch focused agents when useful"). No fallback stated. |
| "Independent verification" | The package's meaning is a fresh-context delegated agent that did not hunt or propose the record ("Never skip independent review of a `confirmed` record in any profile"). Same-model fresh agents are context separation, not independent verification in the firm's sense. |
| OS-enforced sandbox required to execute target code | Confirmed, in both modes; upstream already says "If every control cannot be enforced, do not execute target code". But upstream leaves the agent to judge whether controls are enforceable (Agent 1d item 6). |
| Node.js required for validators | Confirmed for full audit mode; zero dependencies; not needed for guidance mode. |

Conflicts:

| Quote | Conflict | Handling |
|---|---|---|
| "Run target-controlled builds, tests, processes ... only inside an OS-enforced sandbox that provides all of these controls" with "Whether the local platform can enforce ..." (RECONNAISSANCE.md 1d.6) | Sandbox-dependent behavior must stay unavailable until enforcement is verified; the firm has no verified sandbox, and agent self-assessment is not verification. | **Adapted.** `SKILL.md` gate: unavailable unless an owner-recorded configuration with test evidence exists; says how to tell; source-only operation with no `confirmed` verdicts until then. |
| "Do not scale away ... independent verification of `confirmed` records"; "Launch one fresh `research` verifier per final ... record, in parallel" | Mandatory delegated agents with no fallback; risk that a single agent's sequential pass gets reported as independent. | **Adapted.** `SKILL.md` gate: full mode as written unavailable without delegation; sequential run only with user acceptance, recorded incomplete and labelled not independent; fresh same-model agents called context-separated review. |
| "Output directory: ... defaulting to `~/security-audit-skill/<repo-name>/run-<N>`" | Writes outside the working tree, in the home directory. Reversible and internal (Tier 1 by effect), but in a cloud session it may be ephemeral, and findings about a client target are confidential. | **Accept as limitation.** Name the output directory per engagement; never write audit output for a client target into this repository (CLAUDE.md, AUTHORIZATION.md Tier 2 item 9). |
| README: `npx skills add ... --global` | Network install, global into all projects. | **Not followed.** README is outside the package; installation is Tier 2. |
| Network, tool installation, running target code by default | None found. The skill forbids network in reconnaissance and hunting, forbids installing or fetching dependencies, forbids live/deployed probing, and never runs target code outside the sandbox. | No change. |
| Frontmatter | Only `name` and `description`; no angle brackets. | No change. |

## Host compatibility

- **Claude Code:** "Task tool" maps to Claude Code's subagent tool; the package's `research` and `general` roles are generic names, not built-in subagent types (map to an exploration-type and a general-purpose agent). Per-agent write isolation and descriptor-based promotion are not provided by Claude Code itself; parent-side promotion would need trusted code the firm has not written. Claude Code's own sandboxing restricts filesystem and network but does not supply the empty environment and resource limits the package requires.
- **OpenAI Codex:** no Codex-specific files (`agents/openai.yaml` absent). Delegation support in Codex varies by version; where absent, the sequential, not-independent path in the gate applies. Shell sandbox modes restrict writes and network but do not, as far as inspected here, meet all listed controls.
- No slash commands, plugin assumptions, or frontmatter extensions.

## Relation to `security-and-hardening`

`skills/security/security-and-hardening` (imported separately) is daily-development guidance: secure-coding defaults, OWASP checks, and dependency triage while building features. `security-audit` is a dedicated defensive vulnerability audit: guidance mode for focused security questions and a six-phase, evidence-graded full audit with a coverage ledger and structured findings. Activation overlaps (the sibling's description includes "auditing an input handler for vulnerabilities"); evals A3 below covers the boundary. Use the sibling while writing code; use this skill for audits and vulnerability research on an existing codebase.

## Conclusion

**Adapt (see CHANGES.md).** The methodology is careful, defensive, and well-bounded: no network, no installs, no live probing, guidance by default, and an explicit evidence ladder that keeps blocked leads as `needs_validation`. Two firm rules required gating text in `SKILL.md`: sandboxed execution is marked unavailable until an owner-recorded, tested configuration exists, and the delegated-agent workflow gets an honestly labelled single-agent fallback. Until a sandbox is recorded, the skill's practical value is source-only review and well-formed `needs_validation` handoffs; it cannot produce `confirmed` findings.
