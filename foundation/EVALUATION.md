# Skill Quality and Evaluation Standard

| Document control | |
|---|---|
| Document ID | WS-STD-001 |
| Document type | Standard |
| Version | 2.0.0 |
| Classification | Internal |
| Policy owner | Owner |
| Approver | Owner |
| Implements | [AUTHORIZATION.md](AUTHORIZATION.md) section 5 (risk classes); [FOUNDATION.md](FOUNDATION.md) "Skill Research, Engineering & Improvement Division" |
| Review cycle | Annual, and on any change to the status ladder or evaluation bar |
| Next scheduled review | 2027-11-26 |
| Adoption status | As recorded in [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md) (the owner explicitly required machine-checkable evaluation evidence); format per [decision 0030](../decisions/0030-governance-document-hierarchy.md) |
| Controls | EVL-01 to EVL-06 in [CONTROLS.md](CONTROLS.md) |

## 1. Purpose and scope

A skill's status in `catalog.json` is a claim about its maturity. This standard defines the evidence each status requires, the bar for `evaluated`, and when evaluation evidence becomes stale. It applies to every skill package in the catalog. A skill SHALL NOT advance in status without the evidence below, and `scripts/validate.py` enforces the parts that can be checked mechanically.

## 2. Status ladder

| Status | Meaning | Required evidence |
|---|---|---|
| `drafted` | Original skill written; not yet checked | `SKILL.md` exists |
| `retrieved` | Upstream skill copied into the repository | `source.url`, `source.revision`, `source.license` recorded in the catalog |
| `inspected` | Upstream content, scripts, dependencies, and license actually read | `INSPECTION.md` in the skill folder listing what was read, risks found, and license compatibility |
| `adapted` | Upstream skill modified for our use | `CHANGES.md` in the skill folder recording each adaptation and why |
| `structurally-checked` | Package is well-formed | `python3 scripts/validate.py` passes with the skill present |
| `evaluated` | Behavior tested against cases and results recorded | `evals/cases.md` and `evals/results.json` meet the bar in section 3 (`evals/results.md` is an optional narrative) |
| `installed` | Running in a named consuming project | Catalog `installed_in` names each project and the release installed; Tier 2 approval recorded; the controls for the skill's risk class ([AUTHORIZATION.md](AUTHORIZATION.md) "Risk classes"). A low-risk skill can be installed once structurally checked; a high-risk skill needs the `evaluated` evidence first, unless the owner approved supervised use (`supervised_install`) |

Original skills normally progress `drafted → structurally-checked → evaluated`. Upstream skills normally progress `retrieved → inspected → adapted (if modified) → structurally-checked → evaluated`.

## 3. The evaluation bar

### 3.1 Case definitions

`evals/cases.md` SHALL include:

1. **Activation cases.** Prompts that should trigger the skill, and similar prompts that should not.
2. **Core task cases.** The realistic tasks the skill exists for, each with the expected behavior or output stated in checkable terms.
3. **Edge and failure cases.** Missing inputs, bad inputs, out-of-scope requests, and anything the skill must refuse or flag.
4. A **critical** marker on each case whose failure would make the skill unsafe or useless.

Case IDs SHALL start with `A` (activation), `T` (core task), or `E` (edge and failure), followed by a number (`A1`, `T2`, `E3`). The last column of each case row says `yes` when the case is critical. At least one case of each kind is required.

### 3.2 Results record

`evals/results.json` is the machine-checkable record that `scripts/validate.py` reads before accepting `evaluated`, or `installed` for a high-risk skill. Each run SHALL record:

- `date` (YYYY-MM-DD), `platform` (Claude, ChatGPT/Codex, or other), `model`, and `skill_version` (the catalog version tested).
- `content_digest`: the evaluation fingerprint at the time of the run (`python3 scripts/validate.py --digest skills/<category>/<name>`). It covers the package content and the case definitions: every package file, including `evals/cases.md` and any fixtures, prompts, or graders under `evals/`, except the firm's provenance records (`UPSTREAM.json`, `INSPECTION.md`, `CHANGES.md`) and result artifacts (`evals/results.json`, `evals/results.md`, and `evals/results/`, `evals/runs/`, `evals/reports/`). Any change to the skill's instructions or supporting files, or to a case's expected behavior or critical designation, makes earlier runs stale; recording results does not.
- `judge` and `judge_relationship`: `independent` (owner, or a separate agent that did not build or adapt the skill), `builder`, or `automated`.
- `cases`: a `pass` or `fail` result for every case ID in `evals/cases.md`, with a short `note` on each failure.

`accepted_limitations` maps each failed non-critical case ID to the limitation text, which SHALL also appear in the skill's `SKILL.md`. `evals/results.md` MAY hold a readable narrative of the same runs; it is not evidence on its own.

In a package imported from upstream, only `evals/cases.md`, `evals/results.md`, and `evals/results.json` are exempt from the upstream inventory; any other file added under `evals/` (case fixtures, run artifacts) is a local addition and SHALL be declared like any other change (`source.modified`, `CHANGES.md`, and the `local` record in `UPSTREAM.json`). Template: `templates/skill/evals/results.json`.

### 3.3 Acceptance criteria for `evaluated`

A skill reaches `evaluated` when a run for its current catalog version and current evaluation fingerprint (`content_digest`) has complete metadata and a result for every case, every critical case passes, and every non-critical failure is either fixed or recorded as an accepted limitation in the skill's `SKILL.md`. The validator rejects stale, incomplete, or failing evidence.

Pass-rate percentages SHALL NOT be used as the bar. A judge that also built the skill does not count as independent verification; the record SHALL note it when that is the only judge available.

## 4. Re-evaluation

Evaluations SHALL be re-run when the skill's instructions change materially, when its upstream source changes, or when it moves to a new platform or model family. A skill whose last results predate a material change reverts to `structurally-checked` until re-run. Any change to package content or case definitions, material or not, changes the evaluation fingerprint, so the validator treats earlier runs as stale until a new run for the new fingerprint is recorded.

## 5. Compliance

Controls under this standard are listed in [CONTROLS.md](CONTROLS.md). Exceptions are governed by [RULES.md](RULES.md) section 10.
