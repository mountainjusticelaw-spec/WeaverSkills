# Loading skills into Claude Code and Codex

Storing a skill in this repository does **not** make any host discover it. A host finds a skill only when its folder sits in a directory that host scans. This guide covers installing **selected** skills into **one project** at a time.

Installing into any consuming project (including law-office projects) is Tier 2 in [AUTHORIZATION.md](../foundation/AUTHORIZATION.md): it needs the owner's explicit approval naming the skill, version, and project. Record it in the catalog's `installed_in` and set status `installed` only after discovery is confirmed in that host.

## What the hosts document (verified 2026-10-31)

Sources read on 2026-10-31:
- Claude Code skills: https://code.claude.com/docs/en/skills
- Claude Code plugins: https://code.claude.com/docs/en/plugins
- Codex skills: https://learn.chatgpt.com/docs/build-skills (developers.openai.com/codex/skills now redirects there)
- Codex plugins: https://learn.chatgpt.com/docs/plugins
- Agent Skills specification: https://agentskills.io/specification

| | Claude Code | Codex |
|---|---|---|
| Project directory | `.claude/skills/<skill-name>/SKILL.md`; also `.claude/skills/` in parent directories up to the repository root | `.agents/skills/<skill-name>/SKILL.md`, in every directory from the working directory up to the repository root |
| User-wide directory | `~/.claude/skills/<skill-name>/` (all projects on that machine; not cloud sessions) | `$HOME/.agents/skills/` (admin: `/etc/codex/skills`) |
| Category layer (`skills/<category>/<name>/`) | Not documented; **observed not discovered** (see below) | Not documented |
| Symlinked skill folder | Supported ("can be a symlink to a directory elsewhere on disk") | Supported ("follows the symlink target") |
| Supporting files | Loaded on demand through relative links; `${CLAUDE_SKILL_DIR}` gives the skill's folder | `scripts/`, `references/`, `assets/`, `agents/openai.yaml` beside `SKILL.md` |
| Frontmatter | Recognises spec fields plus extensions (`argument-hint`, `disable-model-invocation`, `user-invocable`, `allowed-tools`, `context`, `paths`, and others); ignores unknown fields | Requires `name` and `description`; other fields not documented. Invocation policy goes in `agents/openai.yaml` |
| Automatic use | Chosen from the `description` (listing truncates description plus `when_to_use` at 1,536 characters) | Chosen when the task matches the `description`; the initial skill list is capped (about 2% of context or 8,000 characters) |
| Explicit use | `/skill-name` | `/skills` picker, or `$skill-name` |
| Turn off automatic use | `disable-model-invocation: true`, or the `skillOverrides` setting (`"off"`, `"name-only"`, `"user-invocable-only"`) | `policy.allow_implicit_invocation: false` in `agents/openai.yaml` (explicit `$skill` still works) |
| Pick up changes | Live, within the session; run `/reload-skills` if the skills directory did not exist at session start; invoke the skill again after an edit | Detected automatically; restart Codex if a change does not appear |
| Bundles | Plugins (`.claude-plugin/plugin.json`, `/plugin`, `claude plugin install`) | Plugins (`/plugins`); start a new session before using bundled skills |

`npx skills add` appears in neither host's documentation; it is a third-party tool and is not used here.

## Install one skill into one project

Run in the **consuming project's** root. `WS` is a checkout of this repository at the release tag being installed (a symlink to a working clone silently follows whatever branch is checked out there, so prefer a copy pinned to a tag).

```bash
WS=/path/to/WeaverSkills            # checked out at the approved release tag
S=engineering/systematic-debugging  # <category>/<skill-name> from catalog.json
N=$(basename "$S")

# Claude Code
mkdir -p .claude/skills && cp -R "$WS/skills/$S" ".claude/skills/$N"

# Codex
mkdir -p .agents/skills && cp -R "$WS/skills/$S" ".agents/skills/$N"
```

Always install **flat** (`<skills-dir>/<skill-name>/`). Do not point a host at this repository's `skills/` folder or copy the category layer.

### Stage with the export tool

`scripts/export_skills.py` makes the same flat copy with checks (the `SKILL.md` name equals the folder and catalog name, no symbolic links, nothing overwritten). It needs only Python 3.10+.

```bash
python3 "$WS/scripts/export_skills.py" --list
python3 "$WS/scripts/export_skills.py" --out /tmp/skill-staging --skill systematic-debugging --skill test-driven-development
```

Each skill lands at `<out>/<name>/` without its `evals/` folder (add `--include-evals`), with a `.weaverskills-export.json` marker recording the version, status, source revision, and whether the selected packages or `catalog.json` had uncommitted changes (`source_tree_dirty`; `null` when the checkout is not a git repository). `--replace` refreshes only folders carrying that marker. The tool warns when a selected skill lists a sibling skill it depends on that was not selected. It also warns when code outside `evals/` refers to it: today that is the tests of `evidence-ingest` and `evidence-ingest-legal`, which load fixtures from `evals/fixtures`, so they cannot run in a copy made without `--include-evals` (the skills' own scripts do not use `evals/`, and the pointers to `evals/results.md` in their documents resolve only in this repository, where the evaluation evidence stays authoritative).

The tool refuses a host skills folder (`.claude/skills`, `.agents/skills`, including the user-wide `~/.claude/skills` and `$HOME/.agents/skills`, and Codex's `/etc/codex/skills`) unless `--approved-install` is passed, because copying there is the Tier 2 install described above. Even then it accepts only `--skill` selections, not `--category` or `--all`, so an install stays selective, and it stops if the selected packages or `catalog.json` have uncommitted changes, so the recorded revision describes what was installed. Staging is not installing and does not change a catalog `status`.

### Dependencies

- Check the skill's catalog entry (`dependencies`) and its `INSPECTION.md` before installing. Install required sibling skills in the same skills directory; some packages link to siblings by relative path (for example `core-web-vitals` and `performance` link to each other as `../performance/` and `../core-web-vitals/`).
- Runtimes, CLIs, API keys, and network access listed as required must exist in the consuming environment. API keys come from that host's secret store, never from files in the skill.

### Confirm discovery (required before recording `installed`)

- Claude Code: run `/skills` (or ask which skills are available) and confirm the name appears. Do not rely on `claude plugin validate` for skills: in our test it reported success while checking zero skills (see below).
- Codex: run `/skills` or type `$` and confirm the name appears.

Record in the catalog entry: project, skill version, release tag, host, date, and how discovery was confirmed.

### Use

- Automatic: describe the task; the host decides from the description.
- Explicit: `/systematic-debugging` (Claude Code) or `$systematic-debugging` (Codex).

### Update

Replace the installed folder with the folder from the new release tag (or delete and copy again). Claude Code picks it up live; invoke the skill again. Restart Codex if the change does not appear. Updating a skill in a consuming project is Tier 2, like installing.

### Remove or disable

- Remove: delete `.claude/skills/<name>` or `.agents/skills/<name>`.
- Disable without deleting: Claude Code `skillOverrides: {"<name>": "off"}` in the project's settings; Codex `[[skills.config]]` with `path` and `enabled = false` in `~/.codex/config.toml` (user-wide; restart Codex).

## Keep it selective

- Do not install into `~/.claude/skills` or `~/.agents/skills` unless the owner approves user-wide installation; those apply to every project on the machine.
- Do not list or import skills from root `CLAUDE.md` or `AGENTS.md`; that loads them into every session's context instead of on demand.
- Do not install a whole category or the whole collection. Pick skills individually.

## Portability notes for packages in this repository

- Folder name equals frontmatter `name` for every package (the validator enforces it; the spec requires it and Codex follows the spec).
- Frontmatter stays within the six spec fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`); host-specific extensions such as `argument-hint` are kept under `metadata` so the same package works on claude.ai and the Skills API, which reject unknown fields.
- Some packages carry Codex metadata in `agents/openai.yaml` (for example `code-review`, `promptfoo-evals`); Claude Code ignores it.
- Packages whose method assumes subagents, a browser, MCP servers, or a sandbox say so in `INSPECTION.md` and state the fallback.

## Observed host behavior (2026-10-31, Claude Code 2.1.316)

Run in throwaway scratch projects, not in any consuming project; nothing was installed anywhere else.

| Test | Result |
|---|---|
| All 29 packages copied **flat** to a scratch project's `.claude/skills/<name>/`; headless `claude -p` asked to list project skills without using tools | All 29 names listed, matching `catalog.json` |
| Two packages copied under a **category** layer (`.claude/skills/engineering/systematic-debugging/`, `.claude/skills/data/sql-pro/`), nothing flat | No project skills discovered ("NONE") |
| `claude plugin validate` on `.claude/skills`, on the project root, and on a scratch plugin wrapping the skills | Exit 0 with zero components checked; a copy with deliberately broken frontmatter also passed. Provides no evidence about skill packages |

The discovery listing is the model's report of the skills presented to it, from one run per test (about $0.28 each). It shows the host found the packages; it does not show any skill behaves well (that is evaluation).

## Not yet verified

- No skill has been installed in a consuming project, in either host.
- Codex was not available in this environment; its behavior here is from documentation only.
- Explicit invocation (`/name`, `$name`) was not exercised.
