# Skill Status and Evaluation Standard

Version 1.2.0. History: [CHANGELOG.md](CHANGELOG.md). Which items the owner has adopted: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md).

A skill's status in `catalog.json` is a claim. Each status requires the evidence below. A skill does not advance without it, and `scripts/validate.py` enforces the parts that can be checked mechanically.

## Status ladder

| Status | Meaning | Required evidence |
|---|---|---|
| `drafted` | Original skill written; not yet checked | `SKILL.md` exists |
| `retrieved` | Upstream skill copied into the repository | `source.url`, `source.revision`, `source.license` recorded in the catalog |
| `inspected` | Upstream content, scripts, dependencies, and license actually read | `INSPECTION.md` in the skill folder listing what was read, risks found, and license compatibility |
| `adapted` | Upstream skill modified for our use | `CHANGES.md` in the skill folder recording each adaptation and why |
| `structurally-checked` | Package is well-formed | `python3 scripts/validate.py` passes with the skill present |
| `evaluated` | Behavior tested against cases and results recorded | `evals/cases.md` and `evals/results.json` meet the bar below (`evals/results.md` is an optional narrative) |
| `installed` | Running in a named consuming project | Catalog `installed_in` names each project and the release installed; Tier 2 approval recorded; the controls for the skill's risk class ([AUTHORIZATION.md](AUTHORIZATION.md) "Risk classes"). A low-risk skill can be installed once structurally checked; a high-risk skill needs the `evaluated` evidence first, unless the owner approved supervised use (`supervised_install`) |

Original skills normally go `drafted → structurally-checked → evaluated`. Upstream skills normally go `retrieved → inspected → adapted (if modified) → structurally-checked → evaluated`.

## The evaluation bar

`evals/cases.md` must include:

1. **Activation cases.** Prompts that should trigger the skill, and similar prompts that should not.
2. **Core task cases.** The realistic tasks the skill exists for, each with the expected behavior or output stated in checkable terms.
3. **Edge and failure cases.** Missing inputs, bad inputs, out-of-scope requests, and anything the skill must refuse or flag.
4. A **critical** marker on each case whose failure would make the skill unsafe or useless.

Case IDs in `evals/cases.md` start with `A` (activation), `T` (core task), or `E` (edge and failure), followed by a number (`A1`, `T2`, `E3`); the last column of each case row says `yes` when the case is critical. At least one case of each kind is required.

`evals/results.json` is the machine-checkable record that `scripts/validate.py` reads before accepting `evaluated`, or `installed` for a high-risk skill. Each run records:

- `date` (YYYY-MM-DD), `platform` (Claude, ChatGPT/Codex, or other), `model`, and `skill_version` (the catalog version tested).
- `content_digest`: the evaluation fingerprint at the time of the run (`python3 scripts/validate.py --digest skills/<category>/<name>`). It covers the package content and the case definitions: every package file, including `evals/cases.md` and any fixtures, prompts, or graders under `evals/`, except the firm's provenance records (`UPSTREAM.json`, `INSPECTION.md`, `CHANGES.md`) and result artifacts (`evals/results.json`, `evals/results.md`, and `evals/results/`, `evals/runs/`, `evals/reports/`). Any change to the skill's instructions or supporting files, or to a case's expected behavior or critical designation, makes earlier runs stale; recording results does not.
- `judge` and `judge_relationship`: `independent` (owner, or a separate agent that did not build or adapt the skill), `builder`, or `automated`.
- `cases`: a `pass` or `fail` result for every case ID in `evals/cases.md`, with a short `note` on each failure.

`accepted_limitations` maps each failed non-critical case ID to the limitation text, which must also appear in the skill's `SKILL.md`. `evals/results.md` may hold a readable narrative of the same runs; it is not evidence on its own. In a package imported from upstream, only `evals/cases.md`, `evals/results.md`, and `evals/results.json` are exempt from the upstream inventory; any other file added under `evals/` (case fixtures, run artifacts) is a local addition and must be declared like any other change (`source.modified`, `CHANGES.md`, and the `local` record in `UPSTREAM.json`). Template: `templates/skill/evals/results.json`.

A skill reaches `evaluated` when a run for its current catalog version and current evaluation fingerprint (`content_digest`) has complete metadata and a result for every case, every critical case passes, and every non-critical failure is either fixed or recorded as an accepted limitation in the skill's `SKILL.md`. The validator rejects stale, incomplete, or failing evidence.

Do not use pass-rate percentages as the bar. A judge that also built the skill does not count as independent verification; note it when that is the only judge available.

## Re-evaluation

Re-run evaluations when the skill's instructions change materially, when its upstream source changes, or when it moves to a new platform or model family. A skill whose last results predate a material change reverts to `structurally-checked` until re-run. Any change to package content or case definitions, material or not, changes the evaluation fingerprint, so the validator treats earlier runs as stale until a new run for the new fingerprint is recorded.
