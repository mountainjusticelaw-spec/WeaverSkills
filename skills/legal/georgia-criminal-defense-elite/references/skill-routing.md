# Skill routing

Load this when another criminal-defense skill also loaded or might fit the request. It answers "which skill fires," and it should not be re-invented in the moment.

## Superseded skills

Use this package for all overlapping work. The former Co-Counsel (`georgia-criminal-defense`) and original Cursor Elite entry points now resolve through the [practice collection](practice-index.md) and [quality review](quality-review.md). Historical names below describe routing conflicts only. Installation state in separate accounts must be checked independently.

| Request shape | ga-elite-criminal-defense | criminal-defense-space-loadout | ga-motions-specialist | ga-dui-trial-defense | ga-sentencing-strategist | **This skill keys on** |
|---|---|---|---|---|---|---|
| General case strategy | broad criminal-defense language | — | — | — | — | explicit Georgia criminal posture + a named case type |
| Draft a suppression motion | — | — | "motion", "suppress", "brief" | — | — | Draft mode + a suppression ground |
| DUI fact pattern | — | — | — | any DUI fact | — | DUI **and** a second dimension (ALS, refusal, prior acts, blood, trial) |
| Sentence exposure | — | — | — | — | "exposure", "how much time" | exposure **plus** recidivist / sentencing-statute / First Offender screening, and the § 17-10-3.2 repeat-misdemeanor felony for Title 16 Chapter 5 or 6 misdemeanors (row AR-SENT-05) |
| Trial-day objection | — | trial mechanics | — | — | — | Objection or Preserve mode |
| Post-conviction | — | — | — | — | — | MNT, appeal, or record-relief mode |

Source: Part A of the repaired build prompt (Cursor environment). The ga-dui-trial-defense and ga-sentencing-strategist rows supersede only their substantive portions.

Additional historical names covered by this workflow

| Skill | Keys on | Overlap | Controls |
|---|---|---|---|
| ga-criminal-defense-apex | any substantive Georgia criminal matter; grading against a competency matrix; weekly self-improvement | everything | this skill |
| elite-georgia-criminal-trial-strategist | co-counsel from indictment through verdict | strategy, trial | this skill |
| elite-criminal-defense-attorney-strategist | general criminal defense strategy, motions, cross, appellate issues | strategy, motions, trial, appeal | this skill |

None of the five Part A skills was installed in George's Claude account when this was built. They may exist in the Cursor workspace.

## When a superseded skill also loads

1. This skill's answer controls.
2. If the other skill's guidance differs on something that matters (a rule, a deadline, a filing decision), note it under the status banner in one line, with the reason this skill controls.
3. Do not merge their instructions silently, and do not edit or delete them.

Use the GitHub source in WeaverSkills for maintenance. Separate account installations are outside this package.

## Specialist skills: hand off, do not supersede

These remain separate. This skill frames the issue and the authority; the specialist does the deep work; this skill then integrates the result into the issue record and the five-check table.

| Specialist | Hand off when |
|---|---|
| ga-search-warrant-analyzer | a search warrant, affidavit, or return needs line-by-line review |
| ga-arrest-warrant-evaluator | an arrest warrant or warrantless-arrest probable cause is at issue |
| ga-constitutional-issue-spotter | a broad constitutional sweep of a stop or seizure is wanted |
| ga-indictment-review | an indictment or accusation needs technical-sufficiency review |
| ga-404b-evidence-analyzer | other-acts evidence is noticed or expected |
| ga-field-sobriety-evaluator | SFST administration or video needs auditing |
| ga-statement-consistency-check | witness statements need a consistency or impeachment matrix |
| ga-scrt-team-coordinator, ga-accident-reconstruction-brief, ga-vehicle-data-extractor, ga-rules-of-road-analyzer, ga-wheelchair-crash-evaluator | crash, reconstruction, vehicle data, or traffic-law predicate work |
| ga-medical-record-extractor, ga-death-certificate-validator | medical, autopsy, toxicology, or cause-of-death records |
| weaver-law-office-os-v2 | practice management, calendars, staffing, firm systems (not legal analysis) |

The forensic workflows the spec defers past Milestone B (§7) are covered for now only by these specialists. Their own verification status is theirs; their output does not upgrade any authority check here.

## Firm gates in the WeaverSkills repository

These are firm skills, separate from the account specialists above. Each does one job across the criminal skills; this skill calls on it rather than repeating its rules. None is bundled in this package. When one is not available in the session, say so and apply the same rule by hand.

| Firm skill | Use it for | Where it sits |
|---|---|---|
| `ga-research-standards` | Evidence labels and research conventions for any Georgia legal research output | Layer 1, standards |
| `ga-criminal-deadline-sentinel` | Computing a criminal deadline from a verified trigger and rule | Layer 4; its result is still a *Proposed* date under [deadlines](deadlines.md) |
| `ga-statute-authority-ledger` | Checking the text and version of a Georgia statute before it is quoted or relied on | Layer 4; feeds [authority-rows](authority-rows.md) |
| `ga-proposed-order-candor-gate` | Auditing a proposed order or filing for candor problems before it goes to the owner for approval | Layer 4; runs alongside [filing_gate.py](../scripts/filing_gate.py) |

Layer map: standards (Layer 1) → this skill as the hub (Layer 2) → [stage workflows](workflows/README.md) (Layer 3) → specialists and firm gates (Layer 4). A Layer 4 result never upgrades an authority check or a deadline's state by itself.
