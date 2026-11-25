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
    `--approval-ref decisions/NNNN-topic.md` and `--project NAME`: the record must
    exist, have Status "accepted", carry an `- **Install approval:** project=NAME;
    skills=a, b` line that names the project exactly and lists every skill being
    installed, and be identical on `origin/main` (so the owner's merge, not the
    installing session, put it there). Only that line counts: a skill or project
    mentioned elsewhere in a record is context, not an approval. These are
    mechanical checks; they do not replace reading the record.
  * A host install takes skills one at a time (`--skill`); `--category` and `--all`
    are for staging folders only. It also needs a git checkout with no uncommitted
    changes to the selected packages, `catalog.json` or the record, so the recorded
    revision describes what was copied. Staging exports are allowed from any state
    and record the dirty state in the marker (null when git state is unknown).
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
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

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
# The one line of a decision record that the exporter reads as an install approval. The project name
# ends at the first `;` and the skills are a comma-separated list of exact catalog names.
INSTALL_APPROVAL = re.compile(r"^- \*\*Install approval:\*\*[ \t]*project=([^;\n]+);[ \t]*skills=(.+)$", re.M)
APPROVAL_BASE = "origin/main"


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


def is_host_dir(out: Path) -> bool:
    resolved = out.resolve()
    if any(part.casefold() in HOST_PARTS for part in resolved.parts):
        return True
    text = str(resolved).casefold()
    for admin in ADMIN_HOST_DIRS:
        base = str(admin.resolve()).casefold()
        if text == base or text.startswith(base + "/"):
            return True
    return False


def git(repo_root: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(repo_root), *args], capture_output=True, text=True, check=True)
    return done.stdout


def source_state(repo_root: Path, paths: list[str]) -> tuple[str | None, bool | None]:
    """Return (HEAD revision, whether `catalog.json` or `paths` differ from it).

    Both are None when the checkout is not a usable git repository, so the marker says
    "unknown" rather than claiming a clean state it could not check.
    """
    try:
        revision = git(repo_root, "rev-parse", "HEAD").strip() or None
        changed = git(repo_root, "status", "--porcelain", "--untracked-files=all", "--", "catalog.json", *paths)
    except (OSError, subprocess.CalledProcessError):
        return None, None
    return revision, bool(changed.strip())


def require_approval_ref_shape(ref: str) -> None:
    if not APPROVAL_REF.fullmatch(ref):
        raise ExportError(f"--approval-ref must look like decisions/NNNN-topic.md, not {ref!r}")


def approved_installs(text: str) -> list[tuple[str, set[str]]]:
    """Return the (project, skills) pairs on a record's `Install approval` lines.

    Nothing else in the record counts. A skill or project that is merely mentioned (a storage decision,
    a history of an earlier install, a template placeholder) is not an approval to install it.
    """
    found = []
    for match in INSTALL_APPROVAL.finditer(text):
        skills = {part.strip() for part in match.group(2).split(",") if part.strip()}
        found.append((match.group(1).strip(), skills))
    return found


def check_approval(repo_root: Path, ref: str, names: list[str], project: str) -> str:
    """Check the decision record behind a host install; return its git blob id.

    Mechanical only: the record must exist, be accepted, carry an `Install approval` line whose project
    equals `project` (ignoring case, not as a fragment) and whose skills include every name, and be
    identical on `origin/main`. Whether it really records the owner's approval is for a person to read.
    """
    require_approval_ref_shape(ref)
    path = repo_root / ref
    if path.is_symlink() or not path.is_file():
        raise ExportError(
            f"approval record {ref} does not exist in the source checkout. Record the owner's approval first "
            "(decisions/_TEMPLATE.md) and get it merged to main."
        )
    text = path.read_text(encoding="utf-8", errors="replace")
    status = re.search(r"^- \*\*Status:\*\*\s*(.+)$", text, re.M)
    if not status or not status.group(1).strip().lower().startswith("accepted"):
        raise ExportError(f"{ref} is not an accepted decision (its Status line must start with 'accepted')")
    approvals = approved_installs(text)
    if not approvals:
        raise ExportError(
            f"{ref} has no install approval line. Add '- **Install approval:** project=NAME; skills=a, b' "
            "(see decisions/_TEMPLATE.md); a skill or project mentioned elsewhere in a record is not an approval"
        )
    wanted = project.strip().casefold()
    approved: set[str] = set()
    for recorded_project, skills in approvals:
        if recorded_project.casefold() == wanted:
            approved |= skills
    if not approved:
        raise ExportError(f"{ref} does not name the project {project!r} on an install approval line")
    for name in names:
        if name not in approved:
            raise ExportError(
                f"{ref} does not name skill '{name}' on its install approval line for {project!r}, "
                "so it cannot be the approval for installing it"
            )
    try:
        here = git(repo_root, "rev-parse", f"HEAD:{ref}").strip()
        there = git(repo_root, "rev-parse", f"{APPROVAL_BASE}:{ref}").strip()
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ExportError(
            f"{ref} is not on {APPROVAL_BASE}. Merge the record to main and fetch it first; an approval that "
            "exists only on a working branch is not the owner's recorded decision."
        ) from exc
    if here != there:
        raise ExportError(f"{ref} differs from its copy on {APPROVAL_BASE}; install from a checkout that matches the merged record")
    return here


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

    The working copy lives beside `out`, not inside it, so a host never sees half a skill. An existing
    target is moved aside first and put back if the swap fails.
    """
    holder = Path(tempfile.mkdtemp(prefix=".weaverskills-export-", dir=out.parent))
    try:
        staging = holder / name
        shutil.copytree(package, staging, symlinks=False, ignore=ignore_for(include_evals, package))
        marker["content_sha256"] = tree_digest(staging)
        (staging / MARKER).write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
        aside = holder / "previous"
        if target.exists():
            target.rename(aside)
        try:
            staging.rename(target)
        except OSError:
            if aside.exists() and not target.exists():
                aside.rename(target)
            raise
    finally:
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
    host = is_host_dir(out)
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
    approval_blob = None
    if host:
        if revision is None or dirty is None:
            raise ExportError(
                "cannot read the source checkout's git state, so an install could not record which revision it "
                "came from. Run from a git checkout of this repository."
            )
        if dirty:
            raise ExportError(
                "the selected skills, catalog.json or the approval record have uncommitted changes, so the "
                "recorded source revision would not describe what is installed. Commit them first (staging "
                "exports are allowed and record the dirty state)."
            )
        approval_blob = check_approval(repo_root, approval_ref, [e["name"] for e in entries], project)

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
            "approval_record_blob": approval_blob,
            "project": project,
        }
        try:
            out.mkdir(parents=True, exist_ok=True)
            swap_in(packages[name], out, target, name, include_evals, marker)
        except OSError as exc:
            earlier = f" Already exported before the failure: {', '.join(done)}." if done else ""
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
                             "'Install approval' line lists each skill and the project, identical on origin/main")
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
