#!/usr/bin/env python3
"""Export selected skills from the category layout into a flat folder.

Skill hosts discover skills only as direct children of a skills directory
(`.claude/skills/<name>/SKILL.md`, `.agents/skills/<name>/SKILL.md`), but this
repository groups skills by category (`skills/<category>/<name>`). This tool
copies chosen packages into `<out>/<name>/` so a host can find them.

Rules it enforces:
  * Skills are chosen one by one (`--skill`), by category, or with an explicit
    `--all`. There is no default selection.
  * Copying is not installing. Writing into a host discovery folder is an install
    into a consuming project, which AUTHORIZATION.md lists as Tier 2. A host folder
    is any output path with a `.claude`, `.agents`, `.codex` or `.cursor` component
    (compared without regard to case, so it covers `.claude/skills`,
    `~/.claude/plugins/x/skills`, `.cursor/skills` and the like) or Codex's
    `/etc/codex/skills`. Such an install needs
    `--approval-ref decisions/NNNN-topic.md` and `--project NAME`. The record must
    exist and, in its header (the lines before its first `##` heading, leaving out
    code fences and HTML comments), have Status "accepted", say it was decided by the
    owner, and carry `- **Install approval:** project=NAME; root=FOLDER; skills=a, b`:
    the project, the name of the folder that holds the `.claude` (or `.agents`, ...)
    folder, and every skill being installed. A host folder directly under the home
    directory, and `/etc/codex/skills`, are loaded by every project on the machine, so
    they need `scope=user` in place of `root=FOLDER`. Only those header lines count: a
    skill or project mentioned elsewhere in a record, or in an example, is context, not
    an approval. The record must also be identical on `main` of this repository's GitHub
    remote, which the tool fetches first into a scratch repository (a local `origin/main`
    ref can be moved by anything that runs git here, and the checkout's own git
    configuration can redirect a fetch of `origin`). These are mechanical checks. They show that a
    record was merged, not who merged it, and they do not replace reading the record;
    while `main` takes pushes from anyone with access, the owner's merge is not enforced
    (skills/LOADING.md).
  * A host install takes skills one at a time (`--skill`); `--category` and `--all`
    are for staging folders only. It also needs a git checkout with no uncommitted
    changes to the selected packages, `catalog.json` or the record, so the recorded
    revision describes what was copied. Files marked skip-worktree or assume-unchanged
    (which `git status` never looks at) and ignored files the copy would include count
    as changes, and the record is read from the HEAD commit, not the working tree.
    Staging exports are allowed from any state and record the dirty state in the
    marker (null when git state is unknown).
  * Nothing is overwritten. An existing `<out>/<name>` stops the run, except that
    `--replace` may refresh a folder this tool wrote earlier and that has not been
    changed since: the marker (`.weaverskills-export.json`) records a content digest,
    and a folder whose files differ from it, or whose marker is missing, forged or from
    an older tool, is left alone. A refresh moves the old folder aside, swaps the new
    one in and restores the old one if the swap fails.
  * The frontmatter name must equal the catalog name and the folder name, and a
    package containing symbolic links is refused.
  * The catalog is validated before use: every entry must be an object with slug
    `name` and `category` and `path` equal to `skills/<category>/<name>`.
  * `evals/` is not copied unless `--include-evals`. When code outside `evals/`
    refers to it (a test that loads a fixture, for example), the tool says so.

Standard library only. Run `python3 scripts/export_skills.py --help`.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath
from typing import NamedTuple

try:
    import pwd
except ImportError:  # Windows has no password database
    pwd = None

TOOL = "scripts/export_skills.py"
MARKER = ".weaverskills-export.json"
ALWAYS_SKIP = {"__pycache__", ".pytest_cache", ".git", ".DS_Store"}


def is_junk(name: str) -> bool:
    """True for a file or folder name the copy step leaves out, and the change check ignores.

    One rule serves both: if the digest counted what the copier never wrote, a Finder or Python run inside an
    installed skill would make an unchanged skill look edited.
    """
    return name in ALWAYS_SKIP or name.endswith(".pyc")


# Any path with one of these components is treated as a host skills folder, compared without regard to
# case: Claude Code (`.claude/skills`, user-wide `~/.claude/skills`, plugin skills under `~/.claude/plugins`),
# the Codex/agents convention (`.agents/skills`, `$HOME/.agents/skills`), `.codex`, and Cursor
# (`.cursor/skills`, `~/.cursor/skills`; Cursor's documented skill folders). The admin folder
# below is a fixed absolute path (Codex admin skills). A list of known host names cannot be complete:
# a host not named here is not detected (see skills/LOADING.md).
HOST_PARTS = {".claude", ".agents", ".codex", ".cursor"}
ADMIN_HOST_DIRS = (Path("/etc/codex/skills"),)
CODE_SUFFIXES = {".py", ".sh", ".js", ".mjs", ".ts"}
EVALS_PATH = re.compile(r"(?<![\w.-])evals(?:/|[\"'])")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
APPROVAL_REF = re.compile(r"decisions/\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md")
# The header line of a decision record that the exporter reads as an install approval. The project name
# ends at the first `;`. The destination is either `root=FOLDER` (the name of the folder that holds the
# host folder, a project install) or `scope=user` (a folder every project on the machine loads). The skills
# are a comma-separated list of exact catalog names.
INSTALL_APPROVAL = re.compile(
    r"^- \*\*Install approval:\*\*[ \t]*project=([^;\n]+);[ \t]*(?:root=([^;\n/\\]+)|scope=(user));[ \t]*skills=(.+)$"
)
FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
HEADING = re.compile(r"^ {0,3}#{2,6}(?:[ \t]|$)")
# An HTML comment; an unterminated `<!--` runs to the end of the text, so a record that hides lines this way
# loses them rather than keeping them.
COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
# Invariant: an approval record is accepted only when its blob id equals the record's blob id on main of this
# repository's own GitHub remote. Mechanism: the tool fetches main into a scratch repository under this ref and reads
# the blob id there; it never reads or writes a ref in the checkout, because a ref there (`origin/main` included) can be
# moved by anything that runs git in the checkout. Not covered: who merged the record.
SCRATCH_MAIN_REF = "refs/heads/main"
CANONICAL_REMOTE = re.compile(
    r"(?:https://github\.com/|ssh://git@github\.com/|git@github\.com:)mountainjusticelaw-spec/WeaverSkills(?:\.git)?/?"
)
FETCH_TIMEOUT_SECONDS = 60
# Git reads `GIT_*` variables that name the repository, work tree, index, object store or configuration a command
# acts on. Left in the environment they let the caller make git describe a different tree than the one the copy
# step reads (`GIT_WORK_TREE` pointed at a clean checkout makes an edited skill read as clean), so every git call
# here runs without them. Two groups survive: `GIT_CEILING_DIRECTORIES`, which can only stop git finding a
# repository and never choose another, and, for the fetch alone, the transport and credential settings a clone
# needs. Anything else beginning `GIT_` is dropped, which includes ones git adds later.
GIT_ENV_KEEP = frozenset({"GIT_CEILING_DIRECTORIES"})
GIT_FETCH_ENV_KEEP = GIT_ENV_KEEP | {
    "GIT_ASKPASS", "GIT_SSH", "GIT_SSH_COMMAND", "GIT_SSH_VARIANT", "GIT_SSL_CAINFO", "GIT_SSL_CAPATH",
}
# `user:token@` in a URL. git applies url.<base>.insteadOf when it reports a remote, so a clean `origin` can come back
# with an access token in it (checkouts made from a tokened URL are common); nothing printed may carry one.
# Two shapes: after `://`, and the scp-like `user@host:path`, which has no `://`. The bare `git@` of the scp-like
# form carries no secret and stays readable, so a message can still say which remote it means.
URL_USERINFO = re.compile(
    r"(?<=://)[^/@\s]+@"
    r"|(?<![^\s'\"(<=])(?!git@)[^\s/@'\"]+@(?=[\w.-]+:)"
)


class ExportError(Exception):
    """A problem that stops the export; the message says what to fix."""


def validate_entry(entry: object, where: str) -> None:
    """Reject a catalog entry the exporter could not handle safely, with a plain message."""
    if not isinstance(entry, dict):
        raise ExportError(f"{where} is not an object")
    for key in ("name", "category", "path"):
        if not isinstance(entry.get(key), str) or not entry[key]:
            raise ExportError(f"{where} needs a non-empty text value for '{key}'")
    name, category, path = entry["name"], entry["category"], entry["path"]
    for key in ("name", "category"):
        if not SLUG.fullmatch(entry[key]):
            raise ExportError(f"{where}: {key} {entry[key]!r} is not a lowercase hyphenated slug")
    folder = PurePosixPath(path).name
    if folder != name:
        raise ExportError(f"{name}: folder name '{folder}' differs from the catalog name")
    if path != f"skills/{category}/{name}":
        raise ExportError(f"{name}: path must be 'skills/{category}/{name}', found {path!r}")
    for key in ("version", "status"):
        if key in entry and not isinstance(entry[key], str):
            raise ExportError(f"{name}: '{key}' must be text")
    deps = entry.get("dependencies")
    if deps is not None:
        if not isinstance(deps, dict):
            raise ExportError(f"{name}: 'dependencies' must be an object")
        skills = deps.get("skills", [])
        if not isinstance(skills, list) or not all(isinstance(s, str) for s in skills):
            raise ExportError(f"{name}: dependencies.skills must be a list of skill names")


def load_catalog(repo_root: Path) -> list[dict]:
    path = repo_root / "catalog.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ExportError(f"cannot read {path}: {exc}") from exc
    skills = data.get("skills") if isinstance(data, dict) else None
    if not isinstance(skills, list):
        raise ExportError(f"{path} has no 'skills' list")
    for index, entry in enumerate(skills):
        validate_entry(entry, f"{path.name} skills[{index}]")
    return skills


def frontmatter_name(skill_md: Path) -> str | None:
    try:
        text = skill_md.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise ExportError(f"cannot read {skill_md} as UTF-8 text: {exc}") from exc
    match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    if not match:
        return None
    name = re.search(r"^name:\s*(.+?)\s*$", match.group(1), re.M)
    return name.group(1).strip("'\"") if name else None


def select(catalog: list[dict], skills: list[str], categories: list[str], everything: bool) -> list[dict]:
    by_name = {entry["name"]: entry for entry in catalog}
    if len(by_name) != len(catalog):
        raise ExportError("catalog.json has duplicate skill names; a flat export needs unique names")
    chosen: dict[str, dict] = {}
    for name in skills:
        if name not in by_name:
            hint = difflib.get_close_matches(name, by_name, n=3)
            raise ExportError(f"unknown skill '{name}'" + (f"; did you mean {', '.join(hint)}?" if hint else ""))
        chosen[name] = by_name[name]
    known_categories = {entry["category"] for entry in catalog}
    for category in categories:
        if category not in known_categories:
            raise ExportError(f"unknown category '{category}'; categories: {', '.join(sorted(known_categories))}")
        for entry in catalog:
            if entry["category"] == category:
                chosen[entry["name"]] = entry
    if everything:
        chosen = dict(by_name)
    if not chosen:
        raise ExportError("nothing selected: use --skill NAME (repeatable), --category NAME, or --all")
    return [chosen[name] for name in sorted(chosen)]


def check_package(repo_root: Path, entry: dict) -> Path:
    validate_entry(entry, "catalog entry")
    name = entry["name"]
    package = repo_root / entry["path"]
    if package.is_symlink():
        raise ExportError(f"{name}: the package folder is a symbolic link")
    if not package.resolve().is_relative_to(repo_root.resolve()):
        raise ExportError(f"{name}: {entry['path']} resolves outside the repository checkout")
    skill_md = package / "SKILL.md"
    if not skill_md.is_file():
        raise ExportError(f"{name}: {skill_md} is missing")
    declared = frontmatter_name(skill_md)
    if declared != name:
        raise ExportError(f"{name}: SKILL.md frontmatter name is {declared!r}, expected {name!r}")
    links = [str(p.relative_to(package)) for p in package.rglob("*") if p.is_symlink()]
    if links:
        raise ExportError(f"{name}: symbolic links are not exported ({', '.join(links[:3])})")
    return package


class HostLocation(NamedTuple):
    """Where in the file system a host skills folder sits, which decides what an approval must say.

    `scope` is "user" for a folder every project on the machine loads (directly under the home directory or
    the filesystem root, and Codex's admin folder) and "project" for one project's folder. For a project,
    `root` is the name of the folder that holds the `.claude` (or `.agents`, ...) folder.
    """

    scope: str
    root: str | None


def home_dirs() -> set[Path]:
    """The user's home directory by every route available, resolved.

    `Path.home()` follows the process's `HOME` (`USERPROFILE` on Windows), which whoever starts the tool can
    point somewhere else, so on its own it would let the real home folder pass as an ordinary project. The
    account's entry in the password database does not follow the environment, so it counts too. Either one
    matching makes a folder user-wide. Without a password database (Windows) only the variable is available,
    which `skills/LOADING.md` and the audit record state as a limit.
    """
    homes: set[Path] = set()
    try:
        homes.add(Path.home().resolve())
    except (RuntimeError, OSError):
        pass
    if pwd is not None:
        try:
            entry = pwd.getpwuid(os.getuid()).pw_dir
            if entry:
                homes.add(Path(entry).resolve())
        except (KeyError, OSError, AttributeError):
            pass
    return homes


def host_location(out: Path) -> HostLocation | None:
    """Classify an output path: None for a staging folder, otherwise a user-wide or project host folder.

    The outermost host component decides (`~/.claude/projects/x/.claude/skills` is user-wide). A project
    folder that is the home directory itself counts as user-wide, the cautious reading.
    """
    resolved = out.resolve()
    text = str(resolved).casefold()
    for admin in ADMIN_HOST_DIRS:
        base = str(admin.resolve()).casefold()
        if text == base or text.startswith(base + "/"):
            return HostLocation("user", None)
    parts = resolved.parts
    for index, part in enumerate(parts):
        if part.casefold() in HOST_PARTS:
            holder = Path(*parts[:index]) if index else Path(resolved.anchor)
            if holder in home_dirs() or holder.parent == holder:
                return HostLocation("user", None)
            return HostLocation("project", holder.name)
    return None


def is_host_dir(out: Path) -> bool:
    return host_location(out) is not None


def git_env(*, fetch: bool = False) -> dict[str, str]:
    """The environment for a git call: this process's, without the `GIT_*` variables (see `GIT_ENV_KEEP`).

    `fetch` additionally keeps the transport and credential variables a network fetch needs. Variables that
    do not begin `GIT_` (`HOME`, `PATH`, the proxy settings) are untouched; `HOME` still decides which global
    git configuration applies, which is a limit this does not close.
    """
    keep = GIT_FETCH_ENV_KEEP if fetch else GIT_ENV_KEEP
    return {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_") or key.upper() in keep}


def git(repo_root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo_root), *args], capture_output=True, text=True, check=True, env=git_env()
    )
    return done.stdout


def source_state(repo_root: Path, paths: list[str]) -> tuple[str | None, bool | None]:
    """Return (HEAD revision, whether `catalog.json` or `paths` differ from it).

    Both are None when the checkout is not a usable git repository, so the marker says
    "unknown" rather than claiming a clean state it could not check.

    `git status` believes the index flags skip-worktree and assume-unchanged and never looks at the files
    they mark, so an edit to a flagged file would read as clean. `git ls-files -v` tags such an entry
    `S`, `s` or `h` (every ordinary entry is `H`), so a flagged file counts as changed whether or not it
    differs: with git not looking, the tool cannot say the file matches the revision.

    `git status` also leaves out ignored files, but the copy includes them (an ignored `.env` or `.venv/`
    inside a skill folder would be installed), so an ignored file counts as a change too, except the junk the
    copy step skips anyway (bytecode caches and the like, which a script run inside a skill leaves behind).
    The ignored-file listing deliberately omits `--directory`: without it git lists the files inside an
    ignored folder (a `.venv/`, a `build/`) rather than only the folder, which the junk filter needs to see.
    """
    try:
        revision = git(repo_root, "rev-parse", "HEAD").strip() or None
        changed = git(repo_root, "status", "--porcelain", "--untracked-files=all", "--", "catalog.json", *paths)
        tagged = git(repo_root, "ls-files", "-v", "-z", "--", "catalog.json", *paths)
        ignored = git(repo_root, "ls-files", "--others", "--ignored", "--exclude-standard", "-z", "--", "catalog.json", *paths)
    except (OSError, subprocess.CalledProcessError):
        return None, None
    flagged = any(entry[:1] != "H" for entry in tagged.split("\0") if entry)
    stray = any(not any(is_junk(part) for part in PurePosixPath(entry).parts) for entry in ignored.split("\0") if entry)
    return revision, bool(changed.strip()) or flagged or stray


def require_approval_ref_shape(ref: str) -> None:
    if not APPROVAL_REF.fullmatch(ref):
        raise ExportError(f"--approval-ref must look like decisions/NNNN-topic.md, not {ref!r}")


class Approval(NamedTuple):
    """One `Install approval` line: the project, where it may be installed, and which skills."""

    project: str
    scope: str  # "project" (root names the folder that holds the host folder) or "user"
    root: str | None
    skills: frozenset[str]


def header_lines(text: str) -> list[str]:
    """The lines of a decision record that count as its header.

    That is everything before the first `##` heading, leaving out fenced code and HTML comments. Status,
    who decided and the install approval are read from here only, so an example in a code block, a line
    hidden in a comment, or a sentence further down the record cannot stand in for them.
    """
    lines: list[str] = []
    fence: tuple[str, int] | None = None
    for line in COMMENT.sub("", text).splitlines():
        opener = FENCE.match(line)
        if fence is not None:
            if opener and opener.group(1)[0] == fence[0] and len(opener.group(1)) >= fence[1] and not line.strip().strip(fence[0]):
                fence = None
            continue
        if opener:
            fence = (opener.group(1)[0], len(opener.group(1)))
            continue
        if HEADING.match(line):
            break
        lines.append(line)
    return lines


def header_field(header: list[str], label: str) -> list[str]:
    """The values of every `- **Label:** value` line in a record's header."""
    pattern = re.compile(rf"^- \*\*{re.escape(label)}:\*\*[ \t]*(.*?)[ \t]*$")
    return [match.group(1) for match in map(pattern.match, header) if match]


def approved_installs(text: str) -> list[Approval]:
    """Return the `Install approval` lines in a record's header.

    Nothing else in the record counts. A skill or project that is merely mentioned (a storage decision,
    a history of an earlier install, a template placeholder, an example in a code block) is not an approval
    to install it.
    """
    found = []
    for line in header_lines(text):
        match = INSTALL_APPROVAL.match(line)
        if match:
            project, root, scope, skills = match.groups()
            names = frozenset(part.strip() for part in skills.split(",") if part.strip())
            found.append(Approval(project.strip(), "user" if scope else "project", root.strip() if root else None, names))
    return found


REGULAR_FILE_MODES = {"100644", "100755"}


def committed_record(repo_root: Path, ref: str) -> tuple[str, str]:
    """Return (blob id, text) of the decision record as committed at HEAD.

    The record is read from the commit, not the working tree. The blob id is what gets compared with main,
    so the text that is parsed has to be that same blob: a working-tree file can differ from HEAD without
    `git status` showing it (index flags, a lying fsmonitor), and a symbolic link would read as whatever it
    points to. A record that is not a regular file at HEAD is refused.
    """
    missing = ExportError(
        f"approval record {ref} does not exist as a regular file in the source checkout's HEAD commit. Record the "
        "owner's approval first (decisions/_TEMPLATE.md), commit it and get it merged to main."
    )
    try:
        listing = git(repo_root, "ls-tree", "-z", "HEAD", "--", ref)
    except (OSError, subprocess.CalledProcessError) as exc:
        raise missing from exc
    match = re.fullmatch(r"(\d+) blob ([0-9a-f]+)\t(.+)\0", listing, re.S)
    if not match or match.group(1) not in REGULAR_FILE_MODES or match.group(3) != ref:
        raise missing
    blob = match.group(2)
    try:
        raw = subprocess.run(
            ["git", "-C", str(repo_root), "cat-file", "blob", blob], capture_output=True, check=True, env=git_env()
        ).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        raise missing from exc
    return blob, raw.decode("utf-8", errors="replace")


def redact_userinfo(text: str) -> str:
    """Replace the `user:token@` part of every URL in `text` (both `scheme://user@host` and `user@host:path`), so a
    message cannot leak a token. Applying it twice gives the same text."""
    return URL_USERINFO.sub("***@", text)


def fetch_main(repo_root: Path, ref: str) -> tuple[str, str, str | None]:
    """Fetch main of this repository's GitHub remote; return (remote URL, commit fetched, blob id of `ref` there).

    Only `origin` is used, and only when it is this repository's own GitHub URL, so a fork or a look-alike
    remote cannot supply the approval. The blob id is None when main has no such file.

    The fetch runs in a scratch bare repository, from the URL that was just checked, not as `git fetch origin`
    in the checkout. A fetch in the checkout reads the checkout's own configuration, and that can send it to
    another repository while `origin` still reads as the canonical URL (`core.sshCommand`,
    `remote.origin.uploadpack`, `http.proxy`, `credential.helper`, ...). A fresh repository has none of it.
    Nothing is written into the checkout: no ref (one that already existed is not trusted either, since
    anything that runs git there can move it), no FETCH_HEAD, no objects. The global git configuration under
    `HOME`, and the caller's `PATH` and kept transport variables (`git_env`), still apply.
    """
    try:
        url = git(repo_root, "remote", "get-url", "origin").strip()
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ExportError(
            "this checkout has no 'origin' remote, so the approval record cannot be checked against main of "
            "the repository on GitHub. Clone the repository from GitHub and run the install there."
        ) from exc
    if not CANONICAL_REMOTE.fullmatch(url):
        raise ExportError(
            f"origin is {redact_userinfo(url)!r}, not this repository's GitHub remote "
            "(github.com/mountainjusticelaw-spec/WeaverSkills), so its main cannot vouch for the approval record."
        )
    fetch_env = dict(git_env(fetch=True), GIT_TERMINAL_PROMPT="0")
    scratch = None
    try:
        scratch = tempfile.mkdtemp(prefix="weaverskills-main-")
        # `--git-dir` names the repository outright, so a user setting such as safe.bareRepository=explicit cannot refuse it.
        scratch_git = ["git", "--git-dir", scratch]
        subprocess.run(
            ["git", "init", "--bare", "--quiet", scratch],
            capture_output=True, text=True, check=True, timeout=FETCH_TIMEOUT_SECONDS, env=git_env(),
        )
        subprocess.run(
            [*scratch_git, "fetch", "--quiet", "--no-tags", "--depth=1", url, f"+refs/heads/main:{SCRATCH_MAIN_REF}"],
            capture_output=True, text=True, check=True, timeout=FETCH_TIMEOUT_SECONDS, env=fetch_env,
        )
        commit = subprocess.run(
            [*scratch_git, "rev-parse", "--verify", f"{SCRATCH_MAIN_REF}^{{commit}}"],
            capture_output=True, text=True, check=True, env=git_env(),
        ).stdout.strip()
        found = subprocess.run(
            [*scratch_git, "rev-parse", "--verify", f"{SCRATCH_MAIN_REF}:{ref}"],
            capture_output=True, text=True, env=git_env(),
        )
        blob = found.stdout.strip() if found.returncode == 0 else None
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        detail = redact_userinfo(getattr(exc, "stderr", "") or "").strip().splitlines()
        raise ExportError(
            f"could not fetch main from {redact_userinfo(url)}" + (f" ({detail[-1]})" if detail else "")
            + ". The approval record is trusted only as it stands on main there, so the install needs network access to it."
        ) from exc
    finally:
        if scratch:
            shutil.rmtree(scratch, ignore_errors=True)
    return url, commit, blob


def check_approval(repo_root: Path, ref: str, names: list[str], project: str, location: HostLocation) -> dict[str, str]:
    """Check the decision record behind a host install; return its blob id, the remote and the main commit.

    Mechanical only. The record is read from the HEAD commit, not the working tree (`committed_record`). In its
    header it must have Status "accepted", say the owner decided it, and
    carry an `Install approval` line whose project equals `project` (ignoring case, not as a fragment),
    whose destination covers `location` (`root=` the folder that holds the host folder, or `scope=user`),
    and whose skills include every name. The record must also be identical on main of this repository's
    GitHub remote, fetched just now. That shows the record was merged, not who merged it, and whether it
    really records the owner's approval is for a person to read.
    """
    require_approval_ref_shape(ref)
    here, text = committed_record(repo_root, ref)
    header = header_lines(text)
    status = header_field(header, "Status")
    if len(status) != 1 or not status[0].casefold().startswith("accepted"):
        raise ExportError(f"{ref} is not an accepted decision (its header needs exactly one Status line that starts with 'accepted')")
    decided = header_field(header, "Decided by")
    if len(decided) != 1 or not re.match(r"owner\b", decided[0], re.I):
        raise ExportError(f"{ref} does not say the owner decided it (its header needs exactly one 'Decided by' line that starts with 'owner')")
    if location.scope == "user":
        shape, destination = "scope=user", "a skills folder that every project on this machine loads"
    else:
        shape, destination = f"root={location.root}", f"the project folder '{location.root}'"
    line = f"'- **Install approval:** project={project}; {shape}; skills={', '.join(names)}'"
    approvals = approved_installs(text)
    if not approvals:
        raise ExportError(
            f"{ref} has no install approval line in its header. Add {line} (see decisions/_TEMPLATE.md); a skill "
            "or project mentioned elsewhere in a record, or in an example, is not an approval"
        )
    wanted = project.strip().casefold()
    named = [a for a in approvals if a.project.casefold() == wanted]
    if not named:
        raise ExportError(f"{ref} does not name the project {project!r} on an install approval line")
    covering = [
        a for a in named
        if a.scope == location.scope and (a.scope == "user" or (a.root or "").casefold() == (location.root or "").casefold())
    ]
    if not covering:
        raise ExportError(
            f"{ref} approves {project!r} for a different destination than {destination}. "
            f"Its install approval line needs {shape}; to approve this destination, add {line}"
        )
    approved: set[str] = set()
    for approval in covering:
        approved |= approval.skills
    for name in names:
        if name not in approved:
            raise ExportError(
                f"{ref} does not name skill '{name}' on its install approval line for {project!r} and {destination}, "
                "so it cannot be the approval for installing it"
            )
    remote, main_commit, there = fetch_main(repo_root, ref)
    if there is None:
        raise ExportError(
            f"{ref} is not on main of {remote}. Merge the record to main first; an approval that exists only "
            "on a working branch is not the owner's recorded decision."
        )
    if here != there:
        raise ExportError(f"{ref} differs from its copy on main of {remote}; install from a checkout that matches the merged record")
    return {"blob": here, "remote": remote, "main_commit": main_commit}


def tree_digest(folder: Path) -> str | None:
    """SHA-256 over a folder's relative paths and file contents, ignoring the marker and copy-step junk.

    Junk (`__pycache__`, `*.pyc`, `.DS_Store`, ...; see `is_junk`) is ignored because the copy step never
    writes it, so its appearance later is not an edit. A symbolic link anywhere, junk folders included, is
    not ignored. None when the folder holds a symbolic link or cannot be read, which callers treat as modified.
    """
    digest = hashlib.sha256()
    try:
        for path in sorted(folder.rglob("*")):
            relative = path.relative_to(folder)
            rel = relative.as_posix()
            if rel == MARKER:
                continue
            if path.is_symlink():
                return None
            if any(is_junk(part) for part in relative.parts):
                continue
            if path.is_dir():
                digest.update(b"D" + rel.encode() + b"\0")
            elif path.is_file():
                digest.update(b"F" + rel.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    except OSError:
        return None
    return digest.hexdigest()


def check_replaceable(target: Path, name: str) -> None:
    """Allow --replace only for an unchanged folder this tool wrote for this skill."""
    try:
        marker = json.loads((target / MARKER).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        marker = None
    if not isinstance(marker, dict) or marker.get("tool") != TOOL or marker.get("skill") != name:
        raise ExportError(
            f"{target} carries a marker that this tool did not write for {name}, so --replace will not touch it. "
            "Delete the folder yourself if you want it replaced."
        )
    recorded = marker.get("content_sha256")
    if not isinstance(recorded, str):
        raise ExportError(
            f"{target} was exported by an older version of this tool that did not record a content digest, "
            "so it cannot be checked for local changes. Delete the folder yourself to refresh it."
        )
    if tree_digest(target) != recorded:
        raise ExportError(
            f"{target} has changed since it was exported (its files no longer match the marker), so --replace "
            "will not overwrite it. Move your changes aside or delete the folder yourself."
        )


def code_referring_to_evals(package: Path) -> list[str]:
    """Code files outside `evals/` that name an `evals/` path (tests loading fixtures, for example)."""
    found: list[str] = []
    for path in sorted(package.rglob("*")):
        rel = path.relative_to(package)
        if rel.parts[0] == "evals" or ALWAYS_SKIP & set(rel.parts):
            continue
        if path.suffix in CODE_SUFFIXES and path.is_file():
            if EVALS_PATH.search(path.read_text(encoding="utf-8", errors="ignore")):
                found.append(rel.as_posix())
    return found


def ignore_for(include_evals: bool, package: Path):
    def ignore(directory: str, names: list[str]) -> set[str]:
        skipped = {n for n in names if is_junk(n)}
        if not include_evals and Path(directory) == package and "evals" in names:
            skipped.add("evals")
        return skipped

    return ignore


def swap_in(package: Path, out: Path, target: Path, name: str, include_evals: bool, marker: dict) -> None:
    """Copy `package` next to `out`, write the marker, then swap it into `target`.

    The working copy is built in a holder folder beside `out`, not inside it, so a host scanning `out` never
    loads a partly copied skill. An existing target is renamed into the holder before the new copy is renamed
    into place. If an exception or KeyboardInterrupt interrupts the swap in this process, the earlier copy is
    renamed back; if that rename also fails, the holder is kept and its path reported, because deleting it would
    delete the only copy. Not covered: termination of the process between the two renames (for example a kill
    signal or power loss). The earlier copy then remains in the `.weaverskills-export-*` holder beside `out`, and
    is restored by moving it back by hand.
    """
    holder = Path(tempfile.mkdtemp(prefix=".weaverskills-export-", dir=out.parent))
    aside = holder / "previous"
    keep_holder = False
    try:
        staging = holder / name
        shutil.copytree(package, staging, symlinks=False, ignore=ignore_for(include_evals, package))
        marker["content_sha256"] = tree_digest(staging)
        (staging / MARKER).write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
        if target.exists():
            target.rename(aside)
        staging.rename(target)
    except BaseException as exc:
        if aside.exists() and not target.exists():
            try:
                aside.rename(target)
            except BaseException as restore_exc:
                # Anything can interrupt the restore, including a second Ctrl-C. Keep the holder unless the
                # earlier copy is verifiably back, because the holder may contain the only copy.
                if aside.exists() and not target.exists():
                    keep_holder = True
                    message = (
                        f"the swap of {name} failed and the earlier copy could not be put back. It is kept at "
                        f"{aside}; move it back to {target} yourself"
                    )
                    if isinstance(restore_exc, Exception) and isinstance(exc, Exception):
                        raise ExportError(message) from exc
                    print(f"error: {message}", file=sys.stderr)
                if not isinstance(restore_exc, Exception):
                    raise restore_exc
        raise
    finally:
        if not keep_holder:
            shutil.rmtree(holder, ignore_errors=True)


def export(
    repo_root: Path,
    out: Path,
    entries: list[dict],
    *,
    include_evals: bool = False,
    replace: bool = False,
    dry_run: bool = False,
    approval_ref: str | None = None,
    project: str | None = None,
    bulk: bool = False,
) -> list[str]:
    location = host_location(out)
    host = location is not None
    if host:
        if bulk:
            raise ExportError(
                f"{out} is a host skills folder: install skills there one at a time with --skill. "
                "--category and --all are for staging folders (foundation: select skills individually)."
            )
        if not approval_ref or not project:
            raise ExportError(
                f"{out} is a host skills folder. Copying skills there installs them in a consuming project, "
                "which needs the owner's approval (foundation/AUTHORIZATION.md, Tier 2 item 3) recorded as an "
                "accepted decision in decisions/ and merged to main. Export to a staging folder instead, or pass "
                "--approval-ref decisions/NNNN-topic.md and --project NAME once it is."
            )
        require_approval_ref_shape(approval_ref)
    elif approval_ref or project:
        raise ExportError("--approval-ref and --project apply only when --out is a host skills folder")

    for entry in entries:
        validate_entry(entry, "catalog entry")
    packages = {entry["name"]: check_package(repo_root, entry) for entry in entries}
    if out.resolve().is_relative_to(repo_root.resolve()):
        raise ExportError("--out must be outside the repository checkout")

    revision, dirty = source_state(
        repo_root, [entry["path"] for entry in entries] + ([approval_ref] if approval_ref else [])
    )
    approval: dict[str, str] | None = None
    if host:
        if revision is None or dirty is None:
            raise ExportError(
                "cannot read the source checkout's git state, so an install could not record which revision it "
                "came from. Run from a git checkout of this repository."
            )
        if dirty:
            raise ExportError(
                "the selected skills, catalog.json or the approval record have uncommitted changes (this counts "
                "ignored files the copy would include, and files marked skip-worktree or assume-unchanged), so the "
                "recorded source revision would not describe what is installed. Commit or remove them first (staging "
                "exports are allowed and record the dirty state)."
            )
        approval = check_approval(repo_root, approval_ref, [e["name"] for e in entries], project, location)

    selected = {entry["name"] for entry in entries}
    for entry in entries:
        wanted = (entry.get("dependencies") or {}).get("skills", [])
        missing = [s for s in wanted if s not in selected]
        if missing:
            print(f"note: {entry['name']} lists skill dependencies not selected: {', '.join(missing)}", file=sys.stderr)
        if not include_evals:
            refs = code_referring_to_evals(packages[entry["name"]])
            if refs:
                print(
                    f"note: {entry['name']}: {len(refs)} code file(s) outside evals/ refer to evals/ "
                    f"(for example {refs[0]}); evals/ is not copied, so pass --include-evals if they must work "
                    "in the copy",
                    file=sys.stderr,
                )

    targets = {name: out / name for name in packages}
    for name, target in targets.items():
        if target.is_symlink():
            raise ExportError(f"{target} is a symbolic link; nothing was changed.")
        if not target.exists():
            continue
        if replace and target.is_dir() and (target / MARKER).is_file():
            check_replaceable(target, name)
            continue
        if target.is_dir() and (target / MARKER).is_file():
            advice = "it is an earlier export; pass --replace to refresh it"
        else:
            advice = "it was not written by this tool, so --replace will not touch it"
        raise ExportError(f"{target} already exists; nothing was changed ({advice}).")

    done: list[str] = []
    for entry in entries:
        name = entry["name"]
        target = targets[name]
        line = f"{name}@{entry.get('version', '?')} [{entry.get('status', '?')}] -> {target}"
        if dry_run:
            done.append("would export " + line)
            continue
        marker = {
            "tool": TOOL,
            "skill": name,
            "version": entry.get("version"),
            "status": entry.get("status"),
            "source_repo_revision": revision,
            "source_tree_dirty": dirty,
            "evals_included": include_evals,
            "approval_ref": approval_ref,
            "approval_record_blob": approval["blob"] if approval else None,
            "approval_remote": approval["remote"] if approval else None,
            "approval_main_commit": approval["main_commit"] if approval else None,
            "project": project,
            "install_scope": location.scope if location else None,
            "install_root": location.root if location else None,
            "output_dir": str(out.resolve()) if host else None,
        }
        try:
            out.mkdir(parents=True, exist_ok=True)
            swap_in(packages[name], out, target, name, include_evals, marker)
        except (OSError, ExportError) as exc:
            earlier = f" Already exported before the failure: {', '.join(done)}." if done else ""
            if isinstance(exc, ExportError):
                raise ExportError(f"{exc}.{earlier}") from exc
            raise ExportError(f"could not export {name} to {target}: {exc}. Any previous copy was left in place.{earlier}") from exc
        done.append("exported " + line)
    return done


def print_listing(catalog: list[dict]) -> None:
    width = max(len(entry["name"]) for entry in catalog)
    for entry in sorted(catalog, key=lambda e: (e["category"], e["name"])):
        print(f"{entry['category']:<16} {entry['name']:<{width}}  {entry.get('version', '?'):<7} {entry.get('status', '?')}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Export selected skills into a flat folder for a skill host.")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parent.parent, help=argparse.SUPPRESS)
    parser.add_argument("--list", action="store_true", help="list catalog skills and exit")
    parser.add_argument("--out", type=Path, help="destination folder (outside the repository)")
    parser.add_argument("--skill", action="append", default=[], metavar="NAME", help="skill to export (repeatable)")
    parser.add_argument("--category", action="append", default=[], metavar="NAME", help="export every skill in a category")
    parser.add_argument("--all", action="store_true", dest="everything", help="export every skill (rarely what you want)")
    parser.add_argument("--include-evals", action="store_true",
                        help="also copy each skill's evals/ folder (tests and docs may refer to its fixtures)")
    parser.add_argument("--replace", action="store_true",
                        help="refresh folders this tool wrote earlier and that have not been changed since")
    parser.add_argument("--dry-run", action="store_true", help="show what would be exported; write nothing")
    parser.add_argument("--approval-ref", metavar="decisions/NNNN-topic.md",
                        help="host skills folders only (a Tier 2 install): the accepted decision record whose "
                             "'Install approval' line names the project, the destination folder (root=FOLDER or scope=user) and each skill, "
                             "identical on main of this repository's GitHub remote (fetched first)")
    parser.add_argument("--project", metavar="NAME", help="host skills folders only: the consuming project the record names")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        catalog = load_catalog(args.repo_root)
        if args.list:
            print_listing(catalog)
            return 0
        if args.out is None:
            raise ExportError("--out is required (or use --list)")
        entries = select(catalog, args.skill, args.category, args.everything)
        for line in export(
            args.repo_root,
            args.out,
            entries,
            include_evals=args.include_evals,
            replace=args.replace,
            dry_run=args.dry_run,
            approval_ref=args.approval_ref,
            project=args.project,
            bulk=bool(args.category or args.everything),
        ):
            print(line)
    except ExportError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
