# Georgia Crim Defense — modular multi-agent package

Lean production package for Cursor: one master orchestrator + specialized agents, schemas, and playbooks.

## Relationship to the elite skill/runtime
This package is a **routing and checklist layer**. It does **not** replace:
- `.cursor/skills/georgia-criminal-defense-elite/` (substantive modules + hard limits)
- `src/gcd_elite` (ACL, ingest, assess, promote)

Always load the mapped skill reference modules. Case cites in agent files are research targets (`VERIFY_REQUIRED`), not approved holdings.

## Suggested usage
1. Start with `agents/00-master-orchestrator.md`.
2. Run `01-intake-triage-agent.md` first.
3. Run `02-charging-agent.md` when accusation/indictment arrives.
4. Run `03` + `04` when reports/bodycam/warrants arrive.
5. Keep `06-discovery-agent.md` continuous.
6. Run `10-evidence-motions-agent.md` before major hearings.
7. Run `12` when trial is realistic; `13` before plea/sentencing; `14` after adverse verdict/plea issues.

## Structure
```
georgia-crim-defense/
  agents/     00–14
  schemas/    issue, case-summary, motion
  playbooks/  handoff, output, authority
```
