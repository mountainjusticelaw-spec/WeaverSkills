# Inspection record — two-axis-code-review (upstream name: code-review)

Required before a retrieved skill can claim status `inspected` (see foundation/EVALUATION.md). Record only what you actually read. "Located" or "skimmed" is not "read".

- **Upstream URL:** https://github.com/mattpocock/skills
- **Path in upstream repository:** skills/engineering/code-review
- **Revision inspected (full SHA):** 4ae2317ddb22b046e26455e4f9c9b3aaaf62212d
- **Retrieved into this repository at commit:** branch claude/weaverskills-foundation-byneh5, commit recorded in catalog update
- **Inspector:** Claude Code (Claude Opus 5.5), inspection sub-agent
- **Date:** 2026-10-31

## Files read

| File | Read in full? | Notes |
|---|---|---|
| SKILL.md | yes | Two-axis (Standards / Spec) diff review via two parallel sub-agents; Fowler smell baseline |
| agents/openai.yaml | yes | Codex UI metadata only (`display_name`, `short_description`) |
| LICENSE | yes | MIT |
| UPSTREAM.json | yes | Provenance record written by scripts/upstream.py |

Read in the upstream clone for context (not in the package): `docs/engineering/code-review.md` (upstream's user documentation for this skill, in full), `skills/engineering/setup-matt-pocock-skills/SKILL.md` (in full), and the code-review lines of `skills/engineering/README.md`.

Files present but not read, and why: none.

## License

- Governing license file and exact name: `LICENSE` (repository root, copied into the package), MIT License.
- Copyright notice: "Copyright (c) 2026 Matt Pocock".
- Third-party text inside the package whose license may differ: none copied. The smell baseline names and paraphrases twelve code smells from Fowler, _Refactoring_, ch. 3 (one-line summaries, attributed); no verbatim text.
- Compatible with the firm's license policy (sources/README.md)? yes.

## Dependencies and environment

- Required: `git` and a repository with a resolvable fixed point and non-empty diff (`git rev-parse`, `git diff <fp>...HEAD`, `git log`). Read-only git commands only.
- Host features: upstream design requires **sub-agents** (two parallel, fresh-context). Adapted: a labelled sequential fallback for hosts without them.
- Optional: an issue tracker reachable from the host (e.g. `gh` CLI for GitHub issues) to fetch the spec named in commit messages; a tracker doc at `docs/agents/issue-tracker.md`.
- Sibling skills referenced: `setup-matt-pocock-skills` (writes the tracker doc; **not imported**; reference replaced with plain text). Upstream docs also place it in a chain with `implement`, `implement-spec`, `retro`, `to-spec`, `to-tickets` — none are referenced from SKILL.md and none are required.
- Network: none, unless fetching issues from a remote tracker.
- Credentials: none beyond whatever tracker CLI auth the host already has.
- Does not use `CONTEXT.md`/`GLOSSARY.md`/ADR conventions; reads `CODING_STANDARDS.md`, `CONTRIBUTING.md` and any other repo standards files, and looks for specs under `docs/`, `specs/`, `.scratch/`.

## Scripts

| Script | What it does (from reading) | Side effects (files, processes, network) | Safe to run in sandbox? |
|---|---|---|---|
| (none) | — | — | — |

Scripts were not executed during inspection unless stated here with the sandbox used and the result.

## Instruction conflicts and risks

| Quote | Conflict | Handling (adapt, accept as limitation, reject) |
|---|---|---|
| "Runs both reviews in parallel sub-agents" / "Spawn both sub-agents in parallel" / "Start every sub-agent with a fresh context window." | Mandatory sub-agents with no fallback; "fresh context" could be read as independent review. FOUNDATION: "Multiple role prompts do not by themselves establish independent verification." | Adapt: added a statement that separate sub-agents are not independent verification, and a sequential fallback whose report must be headed as single-context and not independent. |
| "The issue tracker should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`." | References a sibling skill not in this repository. | Adapt: replaced with plain text (use a documented tracker workflow if present, else host tracker access or ask the user); states the sibling is not included. |
| (absence) Sub-agent briefs do not forbid re-invoking the skill. Upstream docs: "Its sub-agents keep invoking `/code-review` again and spawn more agents ... One report reached more than 50 agents." | Runaway agent fan-out (cost, unattended processes). | Adapt: appended upstream's own documented guard line to both briefs. |
| Name `code-review` | Collides with Claude Code's built-in `/code-review` and with the knowledge-work-plugins `engineering:code-review` skill (upstream docs call the collision "the most reported problem with the skill"). | Flagged by the inspector; the lead renamed the package to `two-axis-code-review` (CHANGES.md row 5). |
| Reviews `git diff <fp>...HEAD` only. | Uncommitted work is not reviewed (upstream docs confirm). | Accept as limitation; covered by eval E2. |

No destructive git commands, no installation, no network fetch of instructions, no telemetry.

## Host compatibility

- Claude Code: works with the Task/agent tool for sub-agents; `/code-review` slash invocation collides with the built-in (see above).
- OpenAI Codex: `agents/openai.yaml` supplies display metadata only; no `policy` block, so default invocation rules apply. Codex sub-agent availability varies by surface — the sequential fallback covers hosts without it.
- Frontmatter uses only `name` and `description` (spec-compliant).

## Conclusion

Adapt (see CHANGES.md). The method — separating standards conformance from spec conformance, requiring a citation per finding, and refusing to merge or rerank axes — is sound and distinct from a bug-hunting review. Three small edits make it honest and safe on hosts without sub-agents: a not-independent label, a labelled sequential fallback, and upstream's own anti-recursion guard; the missing sibling reference is replaced with plain text. The name collision needs a lead decision.

## Re-inspection 2026-12-28 (re-pin to `a4351dd`)

- Read: `git diff 4ae2317 a4351dd -- skills/engineering/code-review` in full: two commits, both `SKILL.md` only. `793bb19` (2026-12-03, PR #1532) reviews uncommitted and untracked work with `git diff --merge-base <fixed-point>` and `git ls-files --others --exclude-standard`; `665a2d0` (2026-12-14, PR #1605) drops the 400-word cap on sub-agent reports. `agents/openai.yaml` and `LICENSE` unchanged.
- Verified in a scratch repository (git 2.43.0): `git diff --merge-base main` on a branch shows committed and uncommitted changes and none of `main`'s later commits; with fixed point `HEAD` it shows only uncommitted changes. Untracked files appear only in the `ls-files` list.
- Gap found and answered locally (CHANGES.md row 7): upstream's "diff is non-empty" check misses a change made only of untracked files, and the untracked list carries names, not contents.
- License compatibility unchanged (MIT). Conclusion unchanged: adapt.
