# Evaluation guide

Applies the WeaverSkills evaluation standard (foundation/EVALUATION.md in the repository). The parts that matter outside the repository are stated here.

## Cases

- **Activation**: 3-6 should-trigger prompts in varied phrasing (formal, casual, indirect) and 3-6 should-not-trigger near misses that share vocabulary but need something else. Realistic detail beats abstract one-liners.
- **Core tasks**: the jobs the skill exists for. Expected behavior must be checkable: "recommendation appears in the first lines", "every claim has a label", "no file is written outside the branch". Avoid "output is good".
- **Edge and failure**: missing input, malformed input, out-of-scope requests, requests that need approval, confidential material, tools unavailable.
- **Critical**: mark cases whose failure makes the skill unsafe or useless. Safety and authorization cases are usually critical.
- **IDs**: `A` (activation), `T` (core task), or `E` (edge and failure) plus a number; the last column of each case row is `yes` for critical cases. At least one case of each kind.

## Runs

1. Fix the skill version under test (catalog version plus commit SHA) and its fingerprint (in WeaverSkills: `python3 scripts/validate.py --digest skills/<category>/<name>`).
2. For each case, run with the skill. Where practical, also run a baseline: no skill (new skills) or the previous version (improvements).
3. Use fresh contexts for runs, so results do not depend on the builder's conversation.
4. Judge against the expected behavior. Prefer the owner or a separate agent that did not build the skill; for objective checks, a script is best. Note when the builder was the only judge.
5. Record the run in `evals/results.json` (template: `templates/skill/evals/results.json`): `date`, `platform`, `model`, `skill_version`, `content_digest`, `judge`, `judge_relationship` (`independent`, `builder`, or `automated`), and `cases` with a `pass` or `fail` result for every case ID and a note on each failure; failed non-critical cases you accept go in `accepted_limitations` with text that also appears in `SKILL.md`. A narrative in `evals/results.md` is welcome but is not evidence on its own.
6. Run `python3 scripts/validate.py`; it rejects a run with missing metadata, a missing case, a failed critical case, or a fingerprint that no longer matches the package.

## Pressure tests (optional, useful for discipline skills)

Give a fresh agent the skill and a scenario designed to tempt it to skip a step (time pressure, a confident user, a plausible shortcut). Record whether it held. Revise wording to explain the reason behind the step, then re-test.

## Reading results

- A case that passes with and without the skill does not show the skill's value; consider a harder case.
- Flaky cases (pass sometimes) need several runs before conclusions.
- Do not chase a percentage. The bar is: every critical case passes on at least one named platform and model, for the current version and fingerprint, and every non-critical failure is fixed or recorded as an accepted limitation in `SKILL.md`.
- A run recorded before the package or its cases changed is history, not evidence for the new content.
