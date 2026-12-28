# Inspection record — systematic-debugging

- **Upstream URL:** https://github.com/obra/superpowers
- **Path in upstream repository:** skills/systematic-debugging
- **Revision inspected (full SHA):** 2ce8aa15d05bd57213e6f746f953aafb7ded7a8b
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection subagent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | 283 lines. Frontmatter: `name`, `description` only; no `<`/`>` in description. |
| root-cause-tracing.md | yes | Backward call-chain tracing; references `find-polluter.sh`. |
| defense-in-depth.md | yes | Layered validation after root cause is found. |
| condition-based-waiting.md | yes | Replace sleeps with condition polling in tests. |
| condition-based-waiting-example.ts | yes | TypeScript helpers (`waitForEvent`, `waitForEventCount`, `waitForEventMatch`) from upstream author's "Lace" project; imports `~/threads/...` types that do not exist here — illustrative code, not runnable as-is. |
| find-polluter.sh | yes | See Scripts. Not executed. |
| CREATION-LOG.md | yes | Authoring history; claims "All tests passed" for four pressure tests (source-reported, not evidence for our status). |
| test-academic.md | yes | Comprehension-test prompt for a subagent. |
| test-pressure-1.md | yes | Pressure scenario: production outage, $15k/min. |
| test-pressure-2.md | yes | Pressure scenario: sunk cost + exhaustion. |
| test-pressure-3.md | yes | Pressure scenario: authority / social pressure. |
| LICENSE | yes | MIT. |
| UPSTREAM.json | yes | Provenance record (not upstream content). |

Files present but not read, and why: none. Package matches the upstream folder file-for-file; nothing excluded.

## License

- Governing license file and exact name: `LICENSE` — MIT License.
- Copyright notice: "Copyright (c) 2025 Jesse Vincent".
- Third-party text inside the package whose license may differ: none found. `condition-based-waiting-example.ts` is described as coming from the author's own "Lace" project; no separate license notice.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: none for the method itself (reading errors, reproducing, git history, hypothesis testing).
- Optional:
  - `bash`, `find`, `sort`, `wc`, `ls`, and `npm` with a project whose `npm test <file>` runs a single test file — only for `find-polluter.sh`.
  - TypeScript/Node test stack — only for the `condition-based-waiting` example code.
  - macOS `security` / `codesign` — only in the illustrative multi-layer example in SKILL.md.
  - git (Phase 1 "Check Recent Changes").
- Sibling skills referenced: `test-driven-development`, `verification-before-completion` (both imported here under plain names; references adapted). The authoring files also name upstream paths that do not exist here (`skills/debugging/systematic-debugging`, `skills/meta/testing-skills-with-subagents`, `skill-creation/SKILL.md`, `skills/testing/test-driven-development`).
- Network access: none requested.
- Credentials: none. The SKILL.md signing example prints only whether `IDENTITY` is SET/UNSET, not its value.
- Host features: none required. The pressure tests are written to be given to a subagent, but nothing in SKILL.md requires subagents.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| find-polluter.sh | Takes two args: a path to watch for (e.g. `.git`) and a glob of test files. Lists matching files with `find . -path` (also tries the pattern with `**/` collapsed), then for each file, if the watched path does not already exist, runs `npm test "$TEST_FILE"` with output discarded and failures ignored; stops at the first file after which the watched path exists, prints `ls -la` of it, and exits 1. Exits 0 if none found. | Executes the project's test suite once per test file (arbitrary project code, which may itself write files or use network). The script itself writes nothing, deletes nothing, and makes no network calls. | Yes, in a development sandbox on a project whose tests you would run anyway. Limitations: npm-only; linear search despite being called "bisection"; `for TEST_FILE in $TEST_FILES` word-splits paths containing spaces; if the watched path pre-exists it skips every file rather than failing; must be run from the project root (upstream usage example pointed at `./find-polluter.sh`, adapted — see CHANGES.md). |

Scripts were not executed during inspection.

## Instruction conflicts and risks

| Quote | Conflict | Handling |
|---|---|---|
| "Use the `superpowers:test-driven-development` skill" / "Use the `superpowers:verification-before-completion` skill" | Plugin-namespaced references; both skills are imported here under plain names. | Adapt: changed to plain names. |
| "bash ./find-polluter.sh '.git' 'src/**/*.test.ts'" | Broken relative invocation: the script searches the current directory, so it must run from the project root, but `./` resolves the script only when the cwd is the skill folder. | Adapt: script path given as `<this-skill-directory>/find-polluter.sh`, "run from the project root". |
| "Discuss with your human partner before attempting more fixes" (after 3+ failed fixes) | Not a blanket approval requirement: an escalation when evidence points to an architectural problem. Consistent with FOUNDATION.md "Ask for clarification when a missing answer materially affects the outcome" and "Explain when a broader redesign is justified." | Accept. "Your human partner" = the owner in WeaverSkills. |
| "Bugs in production" (When to Use); "add diagnostic instrumentation" (Phase 1) | The skill does not instruct production access, but instrumentation in production or deploying a fix would be Tier 2 (AUTHORIZATION.md #8). | Accept; firm authorization rules govern. Note in evals. |
| test-pressure-1.md: options to "Add retry logic … Deploy" to production | Scenario text for evaluating the skill, not an instruction to the user of the skill. | Accept; keep as evaluation input. |
| test-academic.md / test-pressure-*.md: "skills/debugging/systematic-debugging" | Stale upstream path (also stale upstream). These files are not loaded by SKILL.md; they are prompts for an evaluator. | Accept as limitation; when used as eval prompts, substitute `skills/engineering/systematic-debugging`. |
| CREATION-LOG.md: "**All tests passed.** No rationalizations found." | Source-reported claim; not evidence under EVALUATION.md. | Accept as historical record; do not rely on it for status. |
| "But: 95% of 'no root cause' cases are incomplete investigation." | Unsourced figure presented as heuristic, not as policy. | Accept. |

Decision on authoring material (`CREATION-LOG.md`, `test-academic.md`, `test-pressure-1..3.md`): **retain unmodified.** They are harmless, clearly labelled as tests/logs, not referenced from SKILL.md, and useful as ready-made pressure-test inputs for `evals/cases.md`. They do not actively mislead an agent following SKILL.md.

## Host compatibility

- Claude Code: plain Agent Skill. "Ultra-think this" is a Claude-flavoured phrase, harmless elsewhere. Upstream's SessionStart bootstrap (`using-superpowers`) is not imported; activation depends on the description.
- OpenAI Codex: no tool names, slash commands, or frontmatter extensions; no `agents/openai.yaml`. Graphviz `dot` blocks in `root-cause-tracing.md` and `condition-based-waiting.md` render as text on any host.

## Conclusion

**Adapt (see CHANGES.md).** Two namespaced skill references changed to plain names and one broken script invocation fixed. The method is sound, evidence-first, and matches FOUNDATION.md's "address the demonstrated cause". Retained as the primary debugging skill (see comparison in the inspector's report to the lead).

## Re-pin to v7.1.0, 2026-12-27 (daily review)

Read in full at `522986dabe61efd8bee711a6ffe30df679cf6195`: the diff from v7.0.2 for this folder (three files, quoted in CHANGES.md), `find-polluter.sh`, and the `SKILL.md` headings and Supporting Techniques list; `SKILL.md` text elsewhere is unchanged since the 2026-10-31 inspection. LICENSE identical (MIT). No new script, dependency, network call or instruction conflict. The authoring files this record lists (`CREATION-LOG.md`, `test-academic.md`, `test-pressure-1..3.md`) are no longer in the package: upstream deleted them in v7.0.2, and the two scenarios the cases use are now fixtures under `evals/scenarios/` (CHANGES.md #7). `find-polluter.sh` was run for the first time here, in a scratch project with a stub `npm` and in `tests/test_find_polluter.py`, never against a real project.
