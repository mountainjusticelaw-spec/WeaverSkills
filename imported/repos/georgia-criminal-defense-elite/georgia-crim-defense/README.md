# Georgia Crim Defense — modular multi-agent package

One orchestrator, 14 specialist checklists, schemas and playbooks for use under [Georgia Criminal Defense Elite in WeaverSkills](https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/main/skills/legal/georgia-criminal-defense-elite/SKILL.md).

## Relationship to the elite skill/runtime
Start with the matching Elite modules. The old Cursor paths in agent files identify the [reference archive](../.cursor/skills/georgia-criminal-defense-elite/README.md). The runtime in `src/gcd_elite` enforces matter access and promotion permissions. Treat every case citation in these checklists as a research target (`VERIFY_REQUIRED`).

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
