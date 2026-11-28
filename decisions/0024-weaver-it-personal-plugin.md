# 0024 — Weaver IT becomes a personal Claude plugin, not for reproduction

- **Status:** accepted
- **Date:** 2026-11-28
- **Decided by:** owner, in the Claude session of 2026-11-26 to 28. After the agent proposed continuing the kernel with Step 5A, the owner wrote: "Building this to be a plug in on Claude is my intention". Asked what to build first (the plugin, the plugin with guard hooks, or Step 5A), the owner answered: "I just want it to be personal", then added: "Not for reproduction". Items 1 and 4 under Decision are the owner's. Items 2, 3 and 5 to 7 are the agent's design within Tier 1, open to the owner's change.
- **Engagement:** weaver-it

## Context

Weaver IT runs in Claude Code as two agent definitions that read the rulebook live from a WeaverSkills checkout ([decision 0020](0020-weaver-it-agent-rules-in-its-folder.md)). That decision left an account-wide version, usable in other repositories, as a future step needing its own approval (engagement task E-016, item 2). Claude Code installs a plugin as a self-contained copy, and it rejects paths that leave the plugin folder (code.claude.com plugin docs, loading and manifest reference, read 2026-11-28). So an installed plugin cannot read `skills/` from this repository.

## Decision

1. **Weaver IT is packaged as a Claude plugin, for the owner's personal use only.** It is not for reproduction or distribution. It is listed only in this private repository's marketplace (`.claude-plugin/marketplace.json`, marketplace `weaverskills`), carries license `UNLICENSED`, and says "not for reproduction" in its manifest, marketplace entry and README.
2. **The plugin bundles a generated copy of its skills, where only its agents read them.** `plugins/weaver-it/rules/` holds the runtime files of `weaver-it` (`SKILL.md`, `references/`, `scripts/`) and of `independent-technical-auditor` (`SKILL.md`), which the rulebook uses for audits "if installed". `scripts/build_weaver_it_plugin.py` writes the copy and `BUNDLED.json` with their catalog versions. `scripts/test_weaver_it_plugin.py` fails while the copy differs from `skills/`, so `skills/` stays the only place the rules are edited. Evaluation cases and runs, tests and other hosts' adapters are not bundled. The copy is under `rules/`, not the plugin's `skills/` folder: Claude Code offers a plugin's skills to every session and loads one when its description matches, so a broad technical request could otherwise load the rulebook without Weaver IT being asked for (Codex, review of pull request 73). `RELEASES.json` pins a content digest to each plugin version, and a test fails if the content changes without a new version, because an installed copy only updates when the version changes.
3. **The plugin's agents** (`weaver-it:weaver-it`, `weaver-it:weaver-it-reviewer`) read the bundled rulebook through `${CLAUDE_PLUGIN_ROOT}`. Their `tools` lines are the same as the in-repository agents', and a test holds them equal. The reviewer still has no editing tools, and neither agent can start agents, invoke skills or call connectors.
4. **Personal and minimal: no skills, hooks, connectors or commands.** A plugin hook or connector applies to every session where the plugin is enabled, not only to Weaver IT's. A test keeps them out. Adding a guard hook is a separate decision.
5. **Lessons outside this repository.** In this repository the agents use `knowledge/` as before ([decision 0022](0022-weaver-it-learns-through-the-repository.md)). They recognise it only when `git remote get-url origin` names `mountainjusticelaw-spec/WeaverSkills` and the checkout holds `foundation/FOUNDATION.md` and `knowledge/_TEMPLATE.md`; a `knowledge/` folder alone is not enough (Cursor Bugbot, review of pull request 73). Elsewhere, or when unsure, no lesson store is connected: a lesson comes back in the agent's report under "Lesson to file", and nothing is written.
6. **The in-repository agents stay.** `.claude/agents/` remains the way to work on Weaver IT inside this repository with the live rulebook. The plugin carries a fixed version and changes only when it is rebuilt, its version bumped and the installed copy updated.
7. **Kernel Step 5A is paused.** The plugin never loads the offline reference kernel, so the remaining kernel steps (engagement tasks E-003 to E-009) do not bring the plugin closer. They stay open, not dropped.

## Alternatives considered

- **Point the plugin at a checkout of this repository**, as decision 0020's agents do. Rejected: an installed plugin is a copy, and a session in another project has no checkout to read.
- **Plugin with guard hooks** that ask before risky commands (push to `main`, merge, deploy, deletion outside the project). Offered to the owner; not chosen. It remains available as real enforcement of the Boundaries section, at the cost of affecting every session where the plugin is on.
- **A copy kept by hand.** Rejected: it would drift from `skills/` without anyone noticing. The build script and test catch drift.
- **Step 5A first.** Offered; not chosen.

## Consequences

- Installing the plugin is Tier 2 (AUTHORIZATION.md item 3) and is the owner's own act: `/plugin marketplace add mountainjusticelaw-spec/WeaverSkills`, then `/plugin install weaver-it@weaverskills`, user scope for every project on that machine. This record does not approve or record an installation. When the owner installs it, the catalog's `installed_in` is updated with that approval.
- The skill stays `structurally-checked`; packaging changes nothing about its evaluation. `weaver-it` is in risk class moderate, whose installation controls (a boundary section and a critical boundary case) are present, so installation does not wait for `evaluated`.
- Any change to the plugin's files needs a rebuild, a version bump in `plugin.json` and `marketplace.json`, and a new `RELEASES.json` entry. Updating an installed copy takes the plugin update command, not only a marketplace refresh.
- E-016 item 2 (an account-wide version) is answered by this plugin; its install is the open part.

## Evidence

- Owner statements quoted above (this session).
- Plugin format: code.claude.com docs (plugins manifest reference, components, marketplace reference, install, loading, CLI reference, hooks), summarized by a documentation agent on 2026-11-28. Source-reported until the owner's install confirms them in practice.
- **Verified** (builder-run 2026-11-28, Claude Code 2.1.332): `claude plugin validate plugins/weaver-it --strict` and `claude plugin validate .claude-plugin/marketplace.json --strict` both pass. After the review fixes the plugin provides only the two agents; the only warning is a missing icon, which concerns public directory listings.
- **Verified:** `scripts/test_weaver_it_plugin.py` passes; planted defects are each caught by a named test after a passing control run (counts in the pull request).
- Review of pull request 73: Codex's four findings (update command, notice in the marketplace entry, the rulebook loading on its own, version bump not enforced) and Cursor Bugbot's one (a `knowledge/` folder alone taken as this repository) were all adopted.
- **Open question:** the agents have not run from an installed copy. The building session cannot install into the owner's account, and its command-line client is not signed in (engagement task E-014 records the same limit).
