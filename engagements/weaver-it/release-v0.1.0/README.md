# Weaver IT — v0.1.0 initial development package

**A general-purpose technical lead with 17 specialist profiles, a portable skill, a source-linked intake audit, and an offline policy/dispatch reference implementation.**

Status: development and synthetic evaluation only. Not a deployed service, independent production certification or automatic access grant. Read `audit/REPORT.md` first for the precise coverage and blockers.

## Choose a starting point

- **Conversational host:** install the packaged single skill (`skill.zip`, delivered separately) in a compatible skill-enabled host if supported. Invoke `weaver-it` by name or ask a technical question. The core instructions select roles and available tools; it works as a single-agent workflow if the host has no actual delegation API. Installation and tool permissions have not been performed for you.
- **Coding host:** inspect the current host's skill/agent formats, then copy the portable `weaver-it/` directory to the approved project-local skill location. `agents/` contains host-neutral individual role briefs; they are not native agent configs. Map them to the supported agent mechanism only after validation. Do not automatically install the original archives.
- **Developer evaluation:** from this directory, Python 3.11+ (tested on 3.13.5), no third-party dependencies: `python -m unittest discover -s tests -v`; optional `python tests/benchmark.py`. The offline kernel and wave runner perform no network or external action. The wave tests use fake adapters; use synthetic inputs only.

## Example requests

- “Diagnose this failing build; reproduce it, identify the root cause and propose a minimal fix. Work read-only until I approve the change.”
- “Compare ways to build an authenticated legal-office document retrieval service. Include tenant isolation, cost, backup, threat model and citations. Use synthetic data only.”
- “Audit this repository at an exact commit, read the code and documents, independently verify hashes and report all evidence gaps. Do not change the repository.”
- “Design a bounded agent workflow for an API migration. Produce the contract, staged plan, approval boundaries, tests and rollback; no deployment.”

## Package map

| Path | Purpose |
|---|---|
| `weaver-it/SKILL.md` | Core orchestrator instructions |
| `weaver-it/references/` | Specialist registry, workflow, governance, evidence and host-adapter guidance |
| `weaver-it/scripts/kernel.py` | Offline strict routing, ticket, authorization-plan and result validation demo |
| `weaver-it/scripts/weaver_wave.py` | Offline bounded async dispatch with injected synthetic adapter |
| `agents/` | 17 standalone host-neutral specialist briefs |
| `ARCHITECTURE.md` | Target runtime architecture, integration and release roadmap |
| `AGENTS.md` | Development constraints for this package |
| `audit/REPORT.md` | Partial intake audit, findings, gaps and acceptance targets |
| `audit/intake.csv`, `file-ledger.csv`, `skill-ledger.csv` | Byte-level inventory, hash ledger and preliminary per-entry screening |
| `audit/inventory.py` | Reproducible read-only ZIP inventory/screening tool |
| `audit/green-test.log`, `builder-benchmark.json` | Actual builder-run test/benchmark records (not independent adjudication) |
| `research/source-register.md`, `upstream-entrypoints.tsv` | Source links, decisions, upstream entrypoint verification |
| `tests/` | Synthetic regression and microbenchmark harness |

No upstream ZIP contents or third-party executables are bundled in this new implementation. Sources remain preserved in the original uploads. Before importing any third-party files, verify exact license and provenance and preserve required notices. This package makes no claim that all input sources have been semantically audited or that any external system is connected.
