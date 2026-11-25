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

This manual copy is the same Tier 2 install as the export tool's approved path below, without the tool's checks. If you use it, do those checks by hand: a clean checkout at the approved tag, the `SKILL.md` name equal to the folder name, no symbolic links in the package, no `evals/` folder or caches copied, nothing overwritten, and the owner's approval recorded in `decisions/` and merged to `main`. The export tool is the supported route because it enforces them.

### Export with the tool (staging, or an approved install)

`scripts/export_skills.py` makes the same flat copy with checks (the catalog is validated, the `SKILL.md` name equals the folder and catalog name, no symbolic links, nothing overwritten). It needs only Python 3.10+.

```bash
python3 "$WS/scripts/export_skills.py" --list
STAGE=$(mktemp -d)   # a private folder; avoid shared, predictable paths under /tmp
python3 "$WS/scripts/export_skills.py" --out "$STAGE/skills" --skill systematic-debugging --skill test-driven-development
```

Each skill lands at `<out>/<name>/` without its `evals/` folder (add `--include-evals`), with a `.weaverskills-export.json` marker recording the version, status, source revision, whether the selected packages or `catalog.json` had uncommitted changes (`source_tree_dirty`, which also counts files marked `skip-worktree` or `assume-unchanged` and ignored files the copy includes; `null` when the checkout is not a git repository), and a content digest. The copy is built in a working folder beside `<out>`, not inside it, so a host never sees half a skill. The tool warns when a selected skill lists a sibling skill it depends on that was not selected. It also warns when code outside `evals/` refers to it: today that is the tests of `evidence-ingest` and `evidence-ingest-legal`, which load fixtures from `evals/fixtures`, so they cannot run in a copy made without `--include-evals` (the skills' own scripts do not use `evals/`, and the pointers to `evals/results.md` in their documents resolve only in this repository, where the evaluation evidence stays authoritative).

`--replace` refreshes only a folder this tool wrote for that skill and that has not been changed since: a folder whose files no longer match the marker's digest, or whose marker is missing, forged or from an older version of the tool, is left alone (delete it yourself if you want it replaced). A refresh moves the old folder aside, swaps the new one in, and puts the old one back if the swap fails.

**Host folders need an approval record.** The tool treats any output path with a `.claude`, `.agents`, `.codex` or `.cursor` component (compared without regard to case: `.claude/skills`, `~/.claude/skills`, `~/.claude/plugins/<name>/skills`, `$HOME/.agents/skills`, `.cursor/skills`, `~/.cursor/skills`) and Codex's `/etc/codex/skills` as a host folder, because copying there is the Tier 2 install described above. The list covers the hosts this repository documents; a skills folder under another name, or a host not listed, is not detected, so use a staging folder and treat any other copy into a host as the same Tier 2 install. It refuses unless it is given the owner's decision:

```bash
# The record's header (everything before its first "##" heading) must carry these lines:
#   - **Status:** accepted
#   - **Decided by:** owner, citing <the owner's statement>
#   - **Install approval:** project=Smith Law; root=smith-law; skills=systematic-debugging
#
# Then, in the consuming project's root folder (here named smith-law), from a checkout of this repository
# that contains the merged record (a tag cut before the record was merged does not):
python3 "$WS/scripts/export_skills.py" --out .claude/skills --skill systematic-debugging \
  --approval-ref decisions/NNNN-topic.md --project "Smith Law"
```

What the tool reads and checks, in this order:

1. **The record's header only, as committed.** The tool reads the record from your checkout's `HEAD` commit, not from the working-tree file, so the text it checks is the very blob it compares with `main` (a record that is not a regular committed file is refused). The header is the lines before the first `##` heading, leaving out fenced code and HTML comments (an unterminated `<!--` hides everything after it). Status, who decided and the install approval are read from there; a skill or project mentioned lower down, in an example, or in a comment is context, not an approval. The existing records `0005` to `0007` carry no install line, so they authorize nothing through the tool.
2. **Status and decider.** Exactly one `Status` line that starts with `accepted`, and exactly one `Decided by` line that starts with `owner` (case aside).
3. **The install line.** `- **Install approval:** project=NAME; root=FOLDER; skills=a, b`. `NAME` equals `--project` (case aside), `skills` lists every skill being installed, and the destination covers the folder you are writing to:
   - `root=FOLDER` is the name of the folder that holds the `.claude` (or `.agents`, `.codex`, `.cursor`) folder. A project install into `~/work/smith-law/.claude/skills` needs `root=smith-law`; the same line does not cover `~/work/other-office/.cursor/skills`.
   - `scope=user` replaces `root=` for a folder that every project on the machine loads: a host folder directly under the home directory (`~/.claude/skills`, `~/.agents/skills`, `~/.claude/plugins/<name>/skills`) or directly under the filesystem root, and `/etc/codex/skills`. The home directory is taken from the `HOME` variable and from the account's entry in the password database, and either one counts, so pointing `HOME` somewhere else does not turn a real home folder into a project (Windows has no password database, so there only the variable is used). The outermost host folder in the path decides, and a project whose root is the home directory itself counts as user-wide. A `scope=user` line does not cover a project folder, and a `root=` line does not cover a user-wide one.
4. **Main, fetched now.** The tool requires `origin` to be this repository's GitHub URL, fetches the tip of `main` from that URL into a throw-away repository (60-second limit, no prompts), and requires the record to be byte-identical there and in your checkout. Nothing in your checkout takes part in that fetch: a `refs/remotes/origin/main` that was already on disk is not trusted (anything that runs git in the checkout can move it), a local branch named `origin/main` is not consulted, and settings in the checkout's own git configuration that would send a fetch of `origin` somewhere else (`core.sshCommand`, `remote.origin.uploadpack`, `http.proxy`, `credential.helper` and the like) are not read. The fetch leaves no ref, `FETCH_HEAD` or objects in your checkout. An unreachable remote, a different `origin` (a fork or a mirror) or a missing `main` refuses the install; there is no offline path. A checkout whose `origin` URL carries a token (`https://user:token@github.com/...`, including one a git `insteadOf` rule adds) is also refused, because the allowlist has no user-info part; clone with a plain `https://github.com/...` or SSH URL for an install. The refusal message shows the URL with the token hidden (`***@`), in the `https://user:token@host/` form and the scp-like `user@host:path` form alike; a plain `git@github.com:` is left as it is.

The marker written beside each installed skill records the record, its blob id, the remote and the `main` commit that were checked, the project, the install scope and root, the folder written to, and the source revision.

**What this does not establish.** These are mechanical checks. They show that a record was merged to `main`, not who merged it, and they do not show that the record says what the owner decided, so read it before running the command. Until `main` is protected (decision D2 in the audit record), anyone with push access can put a record there, so the owner's merge is not enforced by anything here. The record names a project and skills, not a revision; the marker records the revision actually installed.

A host install takes only `--skill` selections (never `--category` or `--all`) and needs a git checkout in which the selected packages, `catalog.json` and the record have no uncommitted changes, so the recorded revision describes what was installed. Two things that `git status` hides count as changes: a file marked `skip-worktree` or `assume-unchanged` (git stops looking at it, so the tool cannot say it matches, whether or not it was edited) and an ignored file the copy would include, such as a stray `.env` or `.venv/` inside a skill folder. Bytecode caches and the other junk the copy step skips do not count. The tool trusts git's own view of the checkout for everything else; it does not hash the files itself, so a git configured to misreport changes (a `core.fsmonitor` hook, for example) is not detected. Every git call runs without the `GIT_*` environment variables that choose the repository, work tree, index or configuration (`GIT_WORK_TREE`, `GIT_DIR`, `GIT_INDEX_FILE`, `GIT_CONFIG_*` and the rest), so the shell's environment cannot make git describe a different tree than the one that is copied; only `GIT_CEILING_DIRECTORIES` stays, and the fetch also keeps `GIT_ASKPASS`, `GIT_SSH`, `GIT_SSH_COMMAND`, `GIT_SSH_VARIANT`, `GIT_SSL_CAINFO` and `GIT_SSL_CAPATH`. If a fetch needs another `GIT_*` setting it will fail and the install is refused. The fetch itself still runs with the global git configuration under `HOME`, the caller's `PATH` and the transport variables listed above, so whoever controls the shell's environment (`GIT_SSH_COMMAND`, `GIT_ASKPASS`, `PATH`, `~/.ssh/config`, `~/.gitconfig`) can still choose where it goes: the check guards against mistakes and an unnoticed setting in a checkout, not against a person who controls the shell and could copy the files without this tool. Staging is not installing and does not change a catalog `status`.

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
