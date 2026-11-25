#!/usr/bin/env python3
"""Export selected skills from the category layout into a flat folder.

Skill hosts discover skills only as direct children of a skills directory
(`.claude/skills/<name>/SKILL.md`, `.agents/skills/<name>/SKILL.md`), but this
repository groups skills by category (`skills/<category>/<name>`). This tool
copies chosen packages into `<out>/<name>/` so a host can find them.

Rules it enforces:
  * Skills are chosen one by one (`--skill`), by category, or with an explicit
    `--all`. There is no default selection.
  * Copying is not installing. Writing into a host discovery folder
    (`.claude/skills`, `.agents/skills`, or Codex's `/etc/codex/skills`) is an
    install into a consuming project, which AUTHORIZATION.md lists as Tier 2, so
    it needs `--approved-install`. Even then it takes skills one at a time with
    `--skill`; `--category` and `--all` are for staging folders only.
  * An approved install also needs a clean source: if the selected packages or
    `catalog.json` have uncommitted changes, the recorded revision would not
    describe what was copied, so the run stops. Staging exports are allowed and
    record the dirty state in the marker.
  * Nothing is overwritten. An existing `<out>/<name>` stops the run, except
    that `--replace` may refresh a folder this tool wrote earlier (it carries a
    `.weaverskills-export.json` marker).
  * The frontmatter name must equal the catalog name and the folder name, and a
    package containing symbolic links is refused.
  * `evals/` is not copied unless `--include-evals`. When code outside `evals/`
    refers to it (a test that loads a fixture, for example), the tool says so.

Standard library only. Run `python3 scripts/export_skills.py --help`.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

MARKER = ".weaverskills-export.json"
ALWAYS_SKIP = {"__pycache__", ".pytest_cache", ".git", ".DS_Store"}
# Folders a host scans for skills, as documented in skills/LOADING.md. The first set matches by its
# last two path parts, so it covers a project folder and the user-wide `~/.claude/skills` and
# `$HOME/.agents/skills`. The second is a fixed absolute path (Codex admin skills).
HOST_DIRS = {(".claude", "skills"), (".agents", "skills")}
ADMIN_HOST_DIRS = (Path("/etc/codex/skills"),)
CODE_SUFFIXES = {".py", ".sh", ".js", ".mjs", ".ts"}
EVALS_PATH = re.compile(r"(?<![\w.-])evals(?:/|[\"'])")


class ExportError(Exception):
    """A problem that stops the export; the message says what to fix."""


def load_catalog(repo_root: Path) -> list[dict]:
    path = repo_root / "catalog.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ExportError(f"cannot read {path}: {exc}") from exc
    skills = data.get("skills")
    if not isinstance(skills, list):
        raise ExportError(f"{path} has no 'skills' list")
    return skills


def frontmatter_name(skill_md: Path) -> str | None:
    text = skill_md.read_text(encoding="utf-8")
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
    package = repo_root / entry["path"]
    if package.name != entry["name"]:
        raise ExportError(f"{entry['name']}: folder name '{package.name}' differs from the catalog name")
    skill_md = package / "SKILL.md"
    if not skill_md.is_file():
        raise ExportError(f"{entry['name']}: {skill_md} is missing")
    declared = frontmatter_name(skill_md)
    if declared != entry["name"]:
        raise ExportError(f"{entry['name']}: SKILL.md frontmatter name is {declared!r}, expected {entry['name']!r}")
    links = [str(p.relative_to(package)) for p in package.rglob("*") if p.is_symlink()]
    if links:
        raise ExportError(f"{entry['name']}: symbolic links are not exported ({', '.join(links[:3])})")
    return package


def is_host_dir(out: Path) -> bool:
    resolved = out.resolve()
    parts = resolved.parts
    if len(parts) >= 2 and (parts[-2], parts[-1]) in HOST_DIRS:
        return True
    return resolved in {admin.resolve() for admin in ADMIN_HOST_DIRS}


def source_state(repo_root: Path, paths: list[str]) -> tuple[str | None, bool | None]:
    """Return (HEAD revision, whether `catalog.json` or `paths` differ from it).

    Both are None when the checkout is not a usable git repository, so the marker says
    "unknown" rather than claiming a clean state it could not check.
    """

    def git(*args: str) -> str:
        done = subprocess.run(["git", "-C", str(repo_root), *args], capture_output=True, text=True, check=True)
        return done.stdout

    try:
        revision = git("rev-parse", "HEAD").strip() or None
        changed = git("status", "--porcelain", "--untracked-files=all", "--", "catalog.json", *paths)
    except (OSError, subprocess.CalledProcessError):
        return None, None
    return revision, bool(changed.strip())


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
        skipped = {n for n in names if n in ALWAYS_SKIP or n.endswith(".pyc")}
        if not include_evals and Path(directory) == package and "evals" in names:
            skipped.add("evals")
        return skipped

    return ignore


def export(
    repo_root: Path,
    out: Path,
    entries: list[dict],
    *,
    include_evals: bool = False,
    replace: bool = False,
    dry_run: bool = False,
    approved_install: bool = False,
) -> list[str]:
    if is_host_dir(out) and not approved_install:
        raise ExportError(
            f"{out} is a host skills folder. Copying skills there installs them in a consuming project, "
            "which needs the owner's approval (foundation/AUTHORIZATION.md, Tier 2 item 3). "
            "Export to a staging folder instead, or pass --approved-install once approved."
        )
    packages = {entry["name"]: check_package(repo_root, entry) for entry in entries}
    if out.resolve().is_relative_to(repo_root.resolve()):
        raise ExportError("--out must be outside the repository checkout")

    revision, dirty = source_state(repo_root, [entry["path"] for entry in entries])
    if dirty and is_host_dir(out):
        raise ExportError(
            "the selected skills or catalog.json have uncommitted changes, so the recorded source revision "
            "would not describe what is installed. Commit them first (staging exports are allowed and "
            "record the dirty state)."
        )

    selected = {entry["name"] for entry in entries}
    for entry in entries:
        missing = [s for s in entry.get("dependencies", {}).get("skills", []) if s not in selected]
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
        if target.exists():
            if replace and (target / MARKER).is_file():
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
        out.mkdir(parents=True, exist_ok=True)
        staging = out / f".{name}.exporting"
        if staging.exists():
            shutil.rmtree(staging)
        shutil.copytree(packages[name], staging, symlinks=False, ignore=ignore_for(include_evals, packages[name]))
        marker = {
            "tool": "scripts/export_skills.py",
            "skill": name,
            "version": entry.get("version"),
            "status": entry.get("status"),
            "source_repo_revision": revision,
            "source_tree_dirty": dirty,
            "evals_included": include_evals,
        }
        (staging / MARKER).write_text(json.dumps(marker, indent=2) + "\n", encoding="utf-8")
        if target.exists():
            shutil.rmtree(target)
        staging.rename(target)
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
    parser.add_argument("--replace", action="store_true", help="refresh folders this tool wrote earlier")
    parser.add_argument("--dry-run", action="store_true", help="show what would be exported; write nothing")
    parser.add_argument("--approved-install", action="store_true",
                        help="the owner approved installing into this host skills folder (Tier 2); "
                             "takes --skill selections only and a clean source checkout")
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
        if (args.category or args.everything) and is_host_dir(args.out):
            raise ExportError(
                f"{args.out} is a host skills folder: install skills there one at a time with --skill. "
                "--category and --all are for staging folders (foundation: select skills individually)."
            )
        entries = select(catalog, args.skill, args.category, args.everything)
        for line in export(
            args.repo_root,
            args.out,
            entries,
            include_evals=args.include_evals,
            replace=args.replace,
            dry_run=args.dry_run,
            approved_install=args.approved_install,
        ):
            print(line)
    except ExportError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
