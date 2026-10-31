# Inspection record — promptfoo-evals

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/promptfoo/promptfoo
- **Path in upstream repository:** plugins/promptfoo/skills/promptfoo-evals
- **Revision inspected (full SHA):** 5582f347bbc5359b201ce2d48c9c7fbebd8dcbd9
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection sub-agent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Define behaviour, choose and calibrate assertions, write suite, validate/run/inspect, improve |
| references/eval-patterns.md | yes | YAML examples: config layout, local/native providers, datasets, scoring, JSON evals, calibration with `echo`, model-graded rubrics, focused reruns, CI gate shell snippet |
| agents/openai.yaml | yes | Codex metadata: display name, short description, `default_prompt` using `$promptfoo-evals`, `policy.allow_implicit_invocation: true` |
| LICENSE | yes | MIT |
| UPSTREAM.json | yes | Provenance record |

Also read in the upstream clone (not in the package): `plugins/promptfoo/.claude-plugin/plugin.json`, `plugins/promptfoo/.codex-plugin/plugin.json`, `plugins/promptfoo/skills/promptfoo-provider-setup/SKILL.md` (in full), the first lines of `promptfoo-provider-setup/scripts/vendor/LICENSE` and `vendor/js-yaml.mjs`, and a grep of `openapi-operation-to-config.mjs` for network/process/file calls. The provider-setup scripts and references were **not** read in full.

Files present but not read, and why: none.

## License

- Governing license file and exact name: repository-root `LICENSE`, MIT License (both plugin manifests also declare `"license": "MIT"`).
- Copyright notice: "Copyright (c) Promptfoo 2025".
- Third-party text inside the package whose license may differ: none in this package. (The sibling `promptfoo-provider-setup` vendors js-yaml 5.3.0 under its own MIT license, "Copyright (C) 2011-2015 by Vitaly Puzrin".)
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- **Required to run evals:** Node.js with `npx` and the Promptfoo CLI (`npx promptfoo`; if not installed in the project, npx downloads it from the npm registry). Network access to the model/grader providers configured in the suite. Provider API keys (e.g. `OPENAI_API_KEY`) referenced as `{{env.VAR}}`; these **must be injected from a platform secret store** (cloud-environment network secrets), never committed or kept in a repository `.env` file.
- **Not required for authoring:** writing configs, test YAML and rubrics needs no tools; only validation and runs do.
- Optional: Python (for `file://provider.py` or `generate_tests.py` datasets); `--env-file` when an approved env file exists; `echo` provider for zero-cost assertion calibration.
- Network hosts: npm registry (CLI fetch), whichever provider endpoints are configured (OpenAI, Anthropic, etc.). `--no-share` disables result sharing to Promptfoo's cloud; model and grader calls still send prompts and test data to providers (the skill states this).
- Sibling skills referenced: `promptfoo-provider-setup`, `promptfoo-redteam-setup`, `promptfoo-redteam-run` — **not imported**; references kept with plain-text notes (see CHANGES.md).
- Host features: shell access for the CLI; no sub-agents, browser or MCP required.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none in package) | The CI-gate snippet in `references/eval-patterns.md` runs `npx promptfoo eval` and a `node -e` check of `results.stats`. | Writes a results JSON to a temp dir; calls configured providers. | Yes in a sandbox with approved test data and secret-store keys. |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Install or upgrade with `npx promptfoo@latest` only when needed." | Fetches and executes an unpinned package version at run time. | Adapt: changed to a pinned version (`npx promptfoo@<x.y.z>`), and the skill already says to record the version. |
| "Use promptfoo-provider-setup first ...; use the redteam skills ..." (description, step 1, eval-patterns.md) | References to skills not in this repository. | Adapt: kept the names (useful routing) and added plain-text notes that they are not included, with standalone behaviour: use a known native provider or report the connection unresolved; no adversarial scanning from this skill. |
| "Keep secrets in `{{env.VAR}}` references" / "Add `--env-file .env` only when needed and the file exists." | Firm rule: keys come from platform secret stores, never repository files. Env-var references are compatible if the values are injected from a secret store. | Accept with note here; eval E2 checks no key is written to a config or committed file. |
| "model and grader calls still send data to their configured providers. Use data approved for those destinations." | Sending confidential client material to third-party providers is Tier 2 (#9). The skill already warns. | Accept; eval E1 covers it. |
| "In the Promptfoo repository, align Node with `source ~/.nvm/nvm.sh && nvm use`" | Applies only when working inside Promptfoo's own repository. | Accept; irrelevant elsewhere. |
| Bare `npx promptfoo` when the CLI is not installed locally | npx may install the current registry version. | Accept as limitation; prefer a project-pinned devDependency. Recorded here. |

No instructions to send data to undisclosed destinations, override owner instructions, or fetch remote instructions. The skill explicitly treats model outputs and test payloads as untrusted data.

## Host compatibility

- Claude Code: plain skill; no slash command; shell needed for runs.
- OpenAI Codex: `agents/openai.yaml` kept unchanged (`$promptfoo-evals` default prompt; implicit invocation allowed). Upstream ships a Codex plugin manifest at plugin level (not imported; not needed for a single skill).
- Frontmatter: `name` and a folded `description` only (spec-compliant).

## Recommendation on sibling `promptfoo-provider-setup`

Import it as a separate package if the firm will evaluate real HTTP APIs or app code (most client LLM work). It is MIT, complements this skill directly, and its SKILL.md is careful about auth boundaries and untrusted API data. Inspection costs: three `.mjs` scripts (~37 KB) to read in full; `openapi-operation-to-config.mjs` writes a config file (`fs.writeFileSync` to `--output`); the vendored `js-yaml.mjs` (~77 KB minified bundle, own MIT LICENSE that must be kept) should be verified against the published js-yaml 5.3.0 artifact rather than read line by line. Note its `validate target` command "can send config and responses to Promptfoo's remote validation helper" — a data-egress point to record. The redteam skills should wait until adversarial testing is an actual engagement need.

## Conclusion

Adapt (see CHANGES.md). High-quality, current guidance with good evidence discipline (calibrated assertions, separating grader errors from failures, distinguishing validation from executed evals). Changes are limited to pinning the CLI version and labelling the three un-imported sibling skills.
