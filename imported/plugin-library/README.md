# Plugin skill library (cold storage)

Verbatim copies of skills from Claude plugins that are switched off in the owner's Claude
account. They cost nothing in a session's context until one is needed. Built 2026-11-17 from
the account's synced plugins. Owner decision:
[decisions/0008](../../decisions/0008-consolidate-skill-repositories.md).

These are **not** firm skills. They are not in `catalog.json`, not inspected, not evaluated,
and not installed anywhere. To bring one into the firm's catalog, follow the upstream path in
`foundation/EVALUATION.md` (retrieved → inspected → adapted → structurally checked → evaluated).

## How it's used

The firm's `skill-library` router skill (`skills/operations/skill-library`) stays switched on.
When no active skill fits a task, Claude searches `catalog.json` here with `scripts/find.py`,
reads the one matching `SKILL.md` from `library/`, and follows it.

```bash
cd imported/plugin-library
python3 -I scripts/find.py twilio sms send          # ranked search
python3 -I scripts/find.py --show turbocharge:plan  # metadata, path, and files for one skill
python3 -I scripts/find.py --categories             # counts by category
```

## Layout

| Path | Contents |
|---|---|
| `library/<plugin>/…` | Skill folders copied as shipped, with the plugin's LICENSE where one was included |
| `catalog.json` | One record per skill: id, category, description, path, license, flags |
| `INDEX.md` | Same catalog as grep-friendly text, grouped by category |
| `LICENSES.md`, `licenses.json` | License and source for every plugin |
| `OMITTED.md` | Files left out, and why |
| `scripts/find.py` | Catalog search (standard library only) |
| `tools/` | Build scripts to refresh the library |

## Markers in the index

- `[ACTIVE]`: the plugin is switched on in the account. Use the live skill, not this copy.
- `[INDEX-ONLY]`: listed but not copied, because the plugin is proprietary, customer-only, or
  shipped without a license. Switch the plugin on to use it.
- `[SCRIPTS]`: the folder contains executable files. Read them before running.
- `[PARTIAL]`: a file was left out. See `OMITTED.md`.
- `[VARIANT]`: a second, different copy of a same-named skill. Prefer the id without `#`.

## Repository checks

`scripts/validate.py` skips relative-link checks under `library/`, because these copies keep
links to plugin files outside the skill folders that were not copied. The credential scan still
covers everything here; files it would reject are left out and listed in `OMITTED.md`.

## Licensing

Copied content is MIT, Apache-2.0, BSD, ISC, CC-BY-4.0, or AGPL-3.0, as listed in `LICENSES.md`.
Anthropic plugins that shipped without a LICENSE file come from Anthropic's public
`knowledge-work-plugins` and `claude-for-legal` repositories, both Apache-2.0 (source-reported by
the repositories' published license; verified 2026-11-17 by web search, not by reading the
LICENSE files). Keep this repository private. It is a copy for internal use, not a
redistribution.

## Refreshing

Run from a Claude Code session where the plugins you want to capture are synced, from the
repository root, on a working branch:

```bash
python3 -I imported/plugin-library/tools/inventory.py   # writes /home/claude/build/inventory.json
python3 -I imported/plugin-library/tools/build_library.py /home/claude/build/inventory.json imported/plugin-library
# Force-add: some copied skills carry their own .gitignore, which would otherwise drop files.
git add -f imported/plugin-library/library && git add imported/plugin-library
# The committed copy must match the working tree exactly (prints 0 when it does).
comm -3 <(git ls-files imported/plugin-library/library | sort) \
        <(find imported/plugin-library/library -type f | sort) | wc -l
python3 scripts/validate.py
```

The build refuses a plugin name that is not a single plain path component, never writes
outside `library/`, and does not copy a skill that contains symbolic links (it is listed with
`not_copied_reason`). A skill name that appears more than once with different content keeps
every variant: the one with the most files gets `plugin:skill`, the others
`plugin:skill#<hash>` with `variant_of` set.

The build merges. Plugins present in the new inventory are rebuilt. Plugins that are no longer
synced (because they were switched off) keep their existing copies. Edit `TIER1` in
`tools/build_library.py` whenever the set of switched-on plugins changes, so `[ACTIVE]` stays
accurate. The build does not copy `README.md`, `scripts/`, or `tools/`; those are maintained by
hand.
