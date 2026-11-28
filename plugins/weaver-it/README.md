# weaver-it plugin (personal)

**Personal use only. Not for reproduction or distribution.** This plugin is for the owner's own Claude account. It is listed only in this private repository's marketplace and must not be copied to a public marketplace or shared with others.

## What it contains

| Part | Invoked as | Source |
|---|---|---|
| Lead agent | `weaver-it:weaver-it` | `agents/weaver-it.md` (edited here) |
| Review lane | `weaver-it:weaver-it-reviewer` | `agents/weaver-it-reviewer.md` (edited here) |
| Rulebook skill | `/weaver-it:weaver-it` | generated copy of `skills/engineering/weaver-it` (`SKILL.md`, `references/`, `scripts/`) |
| Auditor skill | `/weaver-it:independent-technical-auditor` | generated copy of `skills/engineering/independent-technical-auditor/SKILL.md` |

`BUNDLED.json` records the catalog version of each bundled skill. There are no hooks, connectors or commands, so enabling the plugin changes nothing in a session until one of the agents or skills is used.

## Editing

Edit the skills in `skills/`, never under `plugins/weaver-it/skills/`. Then run:

```
python3 scripts/build_weaver_it_plugin.py
```

`scripts/test_weaver_it_plugin.py` fails while the copy is out of date. Bump `version` in `.claude-plugin/plugin.json` and in `.claude-plugin/marketplace.json` at the repository root whenever the plugin's content changes, or an installed copy will not update.

## Installing (the owner does this; Tier 2)

Installing is the owner's own act and needs their explicit approval (foundation/AUTHORIZATION.md, Tier 2 item 3). The repository is private, so Claude Code needs the owner's GitHub credentials (for example `gh auth login`). In Claude Code:

```
/plugin marketplace add mountainjusticelaw-spec/WeaverSkills
/plugin install weaver-it@weaverskills
```

Choose the user scope to have it in every project on that machine. Updating: `/plugin marketplace update weaverskills`.

## Differences from the in-repository agents

The agents in `.claude/agents/` (decision 0020) read the rulebook live from a WeaverSkills checkout and are for working inside this repository. The plugin's agents read the copy bundled at the plugin's `version`, so an installed plugin does not see edits until it is rebuilt, its version bumped and the plugin updated. Outside a WeaverSkills checkout no lesson store is connected, and lessons come back in the agent's report under "Lesson to file" (decision 0024).
