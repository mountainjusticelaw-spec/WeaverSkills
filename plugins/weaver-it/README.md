# weaver-it plugin (personal)

**Personal use only. Not for reproduction or distribution.** This plugin is for the owner's own Claude account. It is listed only in this private repository's marketplace and must not be copied to a public marketplace or shared with others.

## What it contains

| Part | Invoked as | Source |
|---|---|---|
| Lead agent | `weaver-it:weaver-it` | `agents/weaver-it.md` (edited here) |
| Review lane | `weaver-it:weaver-it-reviewer` | `agents/weaver-it-reviewer.md` (edited here) |
| Rulebook | read by the agents only | generated copy of `skills/engineering/weaver-it` (`SKILL.md`, `references/`, `scripts/`) in `rules/weaver-it/` |
| Auditor skill | read by the agents only | generated copy of `skills/engineering/independent-technical-auditor` (`SKILL.md`, `references/`, `scripts/`) in `rules/independent-technical-auditor/` |

The copies sit under `rules/`, not `skills/`, on purpose. Claude Code offers a plugin's `skills/` to every session and loads one when its description matches, so a broad technical request could load the rulebook without Weaver IT being asked for. Under `rules/`, only the two agents read it.

`BUNDLED.json` records the catalog version of each bundled skill. There are no skills, hooks, connectors or commands, so enabling the plugin changes nothing in a session until one of the agents is asked for.

## Editing

Edit the skills in `skills/`, never under `plugins/weaver-it/rules/`. Then:

```
python3 scripts/build_weaver_it_plugin.py            # rebuild the copy
python3 scripts/build_weaver_it_plugin.py --digest   # new content digest
```

An installed copy only updates when the plugin's version changes. So for any change to the plugin's files, raise `version` in `.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json` at the repository root, and add the new version with its digest to `RELEASES.json`. `scripts/test_weaver_it_plugin.py` fails while the copy is out of date, or while the content does not match the digest recorded for the current version.

## Installing (the owner does this; Tier 2)

Installing is the owner's own act and needs their explicit approval (foundation/AUTHORIZATION.md, Tier 2 item 3). The repository is private, so Claude Code needs the owner's GitHub credentials (for example `gh auth login`). In Claude Code:

```
/plugin marketplace add mountainjusticelaw-spec/WeaverSkills
/plugin install weaver-it@weaverskills
```

Choose the user scope to have it in every project on that machine.

Updating after a new version is merged: refresh the marketplace with `/plugin marketplace update weaverskills`, then update the installed plugin itself, with "Update now" in the `/plugin` Installed panel or `claude plugin update weaver-it@weaverskills`, and start a new session. Refreshing the marketplace alone leaves the installed copy as it was.

## Differences from the in-repository agents

The agents in `.claude/agents/` (decision 0020) read the rulebook live from a WeaverSkills checkout and are for working inside this repository. The plugin's agents read the copy bundled at the plugin's `version`, so an installed plugin does not see edits until it is rebuilt, its version bumped and the plugin updated. Outside a WeaverSkills checkout no lesson store is connected, and lessons come back in the agent's report under "Lesson to file" (decision 0024).
