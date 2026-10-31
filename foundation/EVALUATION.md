# Skill Status and Evaluation Standard

Version: 1.0.0 (on `main` since merge commit `030657d`; owner adoption status of its contents: [decisions/0003](../decisions/0003-owner-decisions-versus-incorporation.md))

A skill's status in `catalog.json` is a claim. Each status requires the evidence below. A skill does not advance without it, and `scripts/validate.py` enforces the parts that can be checked mechanically.

## Status ladder

| Status | Meaning | Required evidence |
|---|---|---|
| `drafted` | Original skill written; not yet checked | `SKILL.md` exists |
| `retrieved` | Upstream skill copied into the repository | `source.url`, `source.revision`, `source.license` recorded in the catalog |
| `inspected` | Upstream content, scripts, dependencies, and license actually read | `INSPECTION.md` in the skill folder listing what was read, risks found, and license compatibility |
| `adapted` | Upstream skill modified for our use | `CHANGES.md` in the skill folder recording each adaptation and why |
| `structurally-checked` | Package is well-formed | `python3 scripts/validate.py` passes with the skill present |
| `evaluated` | Behavior tested against cases and results recorded | `evals/cases.md` and `evals/results.md` meet the bar below |
| `installed` | Running in a named consuming project | Catalog `installed_in` names each project and the release installed; Tier 2 approval recorded |

Original skills normally go `drafted → structurally-checked → evaluated`. Upstream skills normally go `retrieved → inspected → adapted (if modified) → structurally-checked → evaluated`.

## The evaluation bar

`evals/cases.md` must include:

1. **Activation cases.** Prompts that should trigger the skill, and similar prompts that should not.
2. **Core task cases.** The realistic tasks the skill exists for, each with the expected behavior or output stated in checkable terms.
3. **Edge and failure cases.** Missing inputs, bad inputs, out-of-scope requests, and anything the skill must refuse or flag.
4. A **critical** marker on each case whose failure would make the skill unsafe or useless.

`evals/results.md` must record, for each run:

- Date, platform (Claude, ChatGPT/Codex, or other), model, and skill version.
- Pass or fail per case, with a short note on each failure.
- Who or what judged the result (owner, a separate agent that did not build the skill, or automated check).

A skill reaches `evaluated` when every critical case passes on at least one named platform and model, and every non-critical failure is either fixed or recorded as an accepted limitation in the skill's `SKILL.md`.

Do not use pass-rate percentages as the bar. A judge that also built the skill does not count as independent verification; note it when that is the only judge available.

## Re-evaluation

Re-run evaluations when the skill's instructions change materially, when its upstream source changes, or when it moves to a new platform or model family. A skill whose last results predate a material change reverts to `structurally-checked` until re-run.
