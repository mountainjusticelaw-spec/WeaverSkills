# Criminal defense skill consolidation — 2026-11-09

**Decision.** One canonical Georgia criminal defense skill, in this repository, at `.cursor/skills/georgia-criminal-defense-elite/`. Every platform uses the same folder. Other copies become pointers or are retired.

Status: DRAFT for George's review. Not attorney-validated for operational use. No live system was changed.

## Sources reviewed

| Source | What it contributed | Strength | Weakness | Disposition |
|---|---|---|---|---|
| `ga-criminal-defense-apex` (installed Claude skill, built 2026-10-20, ~27,000 words) | Authority map (105 entries: 91 VERIFIED, 4 PARTIAL, WATCH items) with recheck dates; case-type attack matrix; 34-competency grading matrix; verification protocol; learned-intelligence ledger rules; weekly improvement protocol; work-product templates; worked example | Deepest verified substance | Lived only as an uploaded skill: no version control, no tests, not usable by Grok or Cursor | **Ported into `references/core/`** and its workflow merged into `SKILL.md` |
| This repository (Cursor skill, runtime, 46 tests, 30 scenarios) | 21 topic modules; hard limits; authority-record schema; ACL, promote, rollback runtime; threat model; multi-agent package intake | Best engineering and governance | Modules are thin (about 100–200 words each, `working_scaffold`) | **Canonical home**; modules kept as topic screens |
| `skills/georgia-criminal-defense` in GrokEcosystem (Cursor, 2026-11-05) | Weakness ledger (35 items), regression tests, daily one-item learning loop, source-grade labels | Disciplined learning loop | Third copy of the same subject | **Ledgers moved to `references/learning/`**; GrokEcosystem copy to become a pointer |
| 14 narrow `ga-*` Claude skills (~500 words each) | Focused checklists (indictment, warrants, 404(b), FSTs, crash reconstruction) | Narrow and fast | No verification layer of their own | **Kept as on-demand companions**, routed from `SKILL.md`; the authority map controls conflicts |
| `elite-criminal-defense-attorney-strategist`, `elite-georgia-criminal-trial-strategist` | Whole-case strategy prose; the second is an 80-word stub | Strategy framing | Stub; overlaps apex | First kept as a companion; the stub should be retired |
| 15-agent package (`georgia-crim-defense/`, user attachment 2026-11-09) | Orchestrator and 14 specialist checklists, schemas, playbooks | Coverage map | No verification; agents as separate bots would add complexity | Already adopted on 2026-11-05 as an optional routing layer; no change |
| WeaverLawOS `practice-criminal-defense`, `practice-dui-traffic-defense`, `agent-23` | Platform roadmaps | — | Scaffolding only, no legal content | No content to merge; they should consume this skill when built |

## Verification performed in this pass (2026-11-09)

Tools: Descrybe Legal Engine and web search. No citator was run. Results are recorded in the authority map change log.

| Item | Result | Map |
|---|---|---|
| §§ 17-20-1 to -3 (eyewitness identification) | Text read from an unofficial compilation. Not previously in the map. 17-20-3: noncompliance may be considered, does not mandate exclusion. | Added GA-S-35, PARTIAL |
| *Profet v. State*, 322 Ga. 731 | Decision date October 15, 2025 confirmed; passage on Ga. L. 2022, p. 201 applicability read | GA-C-16 updated |
| *State v. Dias*, 321 Ga. 260 | S.E.2d cite 914 S.E.2d 291 matched in a citation index | GA-C-04 updated |
| *Dermen v. State* | No Supreme Court of Georgia decision located; remains WATCH | GA-C-19 updated |
| *Watters v. State* (Ct. App. June 13, 2025) | Adverse on implied consent and blood refusal; not previously in the map; summary only | Added GA-C-27, PARTIAL |

## Conflicts noted, not resolved

- Weakness ledger item HYG-04 says the October 5, 2026 USCR order text was not read; authority map entry GA-R-08 summarized that order as VERIFIED. On 2026-11-10 the October 2026 part of GA-R-08 was downgraded to PARTIAL. Reading the order text still resolves it.
- Due-process eyewitness-reliability case law is not in the map. Module 04 says so.

## Review corrections (2026-11-10)

Copilot and Codex reviewed commit 6491e96. Each finding was checked against the files before it was fixed.

| Finding | Fix |
|---|---|
| Matter reads had no access check | `SKILL.md`: access check before any matter-specific read (`AuthContext.assert_matter_access` under the runtime; stop when access cannot be confirmed) |
| Ledger fallback wrote inside the repository | No ledger file outside firm systems; proposed entries returned as NOT SAVED; `intel/` added to `.gitignore` |
| Dropbox writes bypassed `config/permissions.json` | Ledger entries and weekly reports are saved to Dropbox only when writes are enabled or George approves the save |
| Weekly run edited the authority map before approval | Steps 3 and 4 produce proposals only; entries with a proposed change are treated as PARTIAL until approved |
| Date-based compilation cursor missed same-day entries | `Compiled entries:` lists IDs; readers merge every entry not listed |
| HYG-04 regression could not pass after the order was read | Split into HYG-04a (index only) and HYG-04b (order read) |
| Most ledger items had no regression row | Placeholder rows marked NOT WRITTEN; no legal content invented |
| GA-R-08 marked the unread October 2026 order VERIFIED | That order downgraded to PARTIAL; change log row added |
| Revocation credit overstated | Matrix and GA-L-26-03 now say days served in confinement since the violation, matching the text quoted in GA-S-28 |
| Weekly trigger named the retired skill | Trigger and memo header use `georgia-criminal-defense-elite` |

Nine tests pin these fixes; each fails on 6491e96 and passes now.

## Distribution plan (each step needs George's approval)

1. **Claude.** Replace the installed `ga-criminal-defense-apex` with this folder, uploaded as `georgia-criminal-defense-elite`. Keep only one installed. Remove the 80-word `elite-georgia-criminal-trial-strategist` stub.
2. **Cursor.** No change; this is already the Cursor path.
3. **Grok (Criminal Law Co-Counsel).** Save this folder to the private Drive home, record its hash, and have the profile retrieve it by hash under the Shared Rules (`instruction-deployment`). The Shared Rules control approvals and logging.
4. **GrokEcosystem.** Replace `skills/georgia-criminal-defense/` with a pointer to this repository.

## Acceptance

`python -m pytest -q` passes (63 tests), including `tests/test_skill_package.py`: frontmatter, every referenced file exists, every module and core reference is routed from `SKILL.md`, authority map IDs unique and statused, learning ledgers parse, and no matter labels, case numbers, SSN shapes, or credentials in the skill folder. These tests check the package, not the law.
