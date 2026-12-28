#!/usr/bin/env python3
"""Retrieve upstream skill packages with provenance, and compare them with local copies.

Retrieval copies files exactly as they exist at a pinned commit of a local clone
(using `git show`, so nothing in the clone is executed or checked out) and writes
UPSTREAM.json into the package: repository, full revision, original paths,
retrieval date, license file, and a SHA-256 for every retrieved file.
scripts/validate.py later recomputes those hashes, so any local change to an
upstream file must be declared (catalog `source.modified`) and described in
CHANGES.md.

Usage:
  python3 scripts/upstream.py retrieve --clone DIR --repo URL --revision SHA \
      --path PKG_PATH --dest skills/<category>/<name> [--license-from PATH] \
      [--extra UPSTREAM_PATH=LOCAL_PATH ...] [--exclude GLOB ...] [--date YYYY-MM-DD]
  python3 scripts/upstream.py diff --clone DIR --dest skills/<category>/<name>
  python3 scripts/upstream.py record-local --dest skills/<category>/<name> [--date YYYY-MM-DD]

`diff` prints a unified diff from the pinned upstream files to the local files,
which is the reviewable upstream-to-local comparison for an adapted package.

`record-local` writes, under "local" in UPSTREAM.json, the current SHA-256 of
every file that differs from the pinned upstream (modified, added, or removed).
The upstream hashes under "files" are never changed. scripts/validate.py
requires this record to match the package exactly.

Retrieval never copies caches, virtual environments, or dependency installs
(node_modules, .venv, __pycache__, ...); any such upstream path is listed under
"excluded" instead.
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import fnmatch
import hashlib
import json
import subprocess
import sys
from pathlib import Path, PurePosixPath

MANIFEST = "UPSTREAM.json"
# Files the firm adds to a package; never part of the upstream comparison.
FIRM_FILES = {MANIFEST, "INSPECTION.md", "CHANGES.md"}
# The firm's case and result records under evals/. Any other file there (case
# fixtures, prompts, run artifacts) is a local addition and is recorded, the same
# rule scripts/validate.py applies (FIRM_EVAL_FILES there).
FIRM_EVAL_FILES = {"evals/cases.md", "evals/results.md", "evals/results.json"}
# Same set as scripts/validate.py PROHIBITED_PACKAGE_PARTS.
PROHIBITED_PACKAGE_PARTS = {".git", "__pycache__", ".venv", "venv", "node_modules", ".pytest_cache",
                            ".mypy_cache", ".ruff_cache", ".tox", ".DS_Store", "Thumbs.db"}


def git(clone: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(clone), *args], check=True, capture_output=True).stdout


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def resolve_revision(clone: Path, revision: str) -> str:
    return git(clone, "rev-parse", "--verify", f"{revision}^{{commit}}").decode().strip()


def list_files(clone: Path, revision: str, path: str) -> list[str]:
    args = ["ls-tree", "-r", "--name-only", revision]
    if path not in ("", "."):
        args += ["--", path]
    return [line for line in git(clone, *args).decode().splitlines() if line]


def relative(upstream_path: str, package_path: str) -> str:
    if package_path in ("", "."):
        return upstream_path
    return str(PurePosixPath(upstream_path).relative_to(package_path))


def retrieve(args: argparse.Namespace) -> int:
    clone, dest = Path(args.clone), Path(args.dest)
    revision = resolve_revision(clone, args.revision)
    if dest.exists() and any(dest.iterdir()):
        print(f"refusing to overwrite non-empty {dest}", file=sys.stderr)
        return 1
    files: dict[str, dict] = {}
    excluded: list[str] = []

    def put(upstream_path: str, local: str) -> None:
        data = git(clone, "show", f"{revision}:{upstream_path}")
        target = dest / local
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        files[local] = {"upstream_path": upstream_path, "sha256": sha256(data), "bytes": len(data)}

    for upstream_path in list_files(clone, revision, args.path):
        local = relative(upstream_path, args.path)
        if (any(fnmatch.fnmatch(local, pattern) for pattern in args.exclude)
                or any(part in PROHIBITED_PACKAGE_PARTS for part in PurePosixPath(local).parts)):
            excluded.append(upstream_path)
            continue
        put(upstream_path, local)
    for pair in args.extra:
        upstream_path, _, local = pair.partition("=")
        put(upstream_path, local or upstream_path)

    license_local = None
    if args.license_from:
        in_package = [local for local, meta in files.items() if meta["upstream_path"] == args.license_from]
        if in_package:
            license_local = in_package[0]
        else:
            license_local = "LICENSE" if "LICENSE" not in files else "LICENSE.upstream"
            put(args.license_from, license_local)

    manifest = {
        "schema": 1,
        "repository": args.repo,
        "revision": revision,
        "package_path": args.path,
        "retrieved": args.date or dt.date.today().isoformat(),
        "license_file": license_local,
        "license_upstream_path": args.license_from,
        "files": dict(sorted(files.items())),
        "excluded": excluded,
    }
    (dest / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"retrieved {len(files)} files from {args.repo}@{revision[:12]}:{args.path} into {dest}")
    return 0


def diff(args: argparse.Namespace) -> int:
    clone, dest = Path(args.clone), Path(args.dest)
    manifest = json.loads((dest / MANIFEST).read_text(encoding="utf-8"))
    revision = manifest["revision"]
    out: list[str] = []
    for local, meta in manifest["files"].items():
        original = git(clone, "show", f"{revision}:{meta['upstream_path']}").decode("utf-8", errors="replace")
        target = dest / local
        current = target.read_text(encoding="utf-8", errors="replace") if target.exists() else ""
        if original != current:
            out.extend(difflib.unified_diff(
                original.splitlines(keepends=True), current.splitlines(keepends=True),
                fromfile=f"upstream/{meta['upstream_path']}@{revision[:12]}",
                tofile=f"local/{local}" if target.exists() else "/dev/null (removed locally)"))
    known = set(manifest["files"]) | FIRM_FILES
    for path in sorted(dest.rglob("*")):
        rel = path.relative_to(dest).as_posix()
        if path.is_file() and rel not in known and rel not in FIRM_EVAL_FILES:
            out.extend(difflib.unified_diff([], path.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True),
                                            fromfile="/dev/null (added locally)", tofile=f"local/{rel}"))
    sys.stdout.write("".join(out))
    return 0


def local_changes(dest: Path, manifest: dict) -> dict[str, dict]:
    """Files whose local content differs from the pinned upstream files."""
    upstream_files = manifest.get("files") or {}
    changes: dict[str, dict] = {}
    for local, meta in upstream_files.items():
        target = dest / local
        if not target.is_file():
            changes[local] = {"status": "removed"}
        else:
            digest = sha256(target.read_bytes())
            if digest != meta["sha256"]:
                changes[local] = {"status": "modified", "sha256": digest}
    for path in sorted(dest.rglob("*")):
        rel = path.relative_to(dest).as_posix()
        if (path.is_file() and rel not in upstream_files and rel not in FIRM_FILES
                and rel not in FIRM_EVAL_FILES
                and not any(part in PROHIBITED_PACKAGE_PARTS for part in path.relative_to(dest).parts)):
            changes[rel] = {"status": "added", "sha256": sha256(path.read_bytes())}
    return dict(sorted(changes.items()))


def record_local(args: argparse.Namespace) -> int:
    dest = Path(args.dest)
    manifest = json.loads((dest / MANIFEST).read_text(encoding="utf-8"))
    changes = local_changes(dest, manifest)
    if changes:
        manifest["local"] = {
            "recorded": args.date or dt.date.today().isoformat(),
            "note": "Hashes of the local package content where it differs from the pinned upstream files above; "
                    "see CHANGES.md. Upstream hashes in 'files' are unchanged.",
            "files": changes,
        }
    else:
        manifest.pop("local", None)
    (dest / MANIFEST).write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"recorded {len(changes)} local change(s) in {dest / MANIFEST}")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("retrieve")
    r.add_argument("--clone", required=True)
    r.add_argument("--repo", required=True)
    r.add_argument("--revision", required=True)
    r.add_argument("--path", required=True)
    r.add_argument("--dest", required=True)
    r.add_argument("--license-from")
    r.add_argument("--extra", action="append", default=[])
    r.add_argument("--exclude", action="append", default=[])
    r.add_argument("--date")
    d = sub.add_parser("diff")
    d.add_argument("--clone", required=True)
    d.add_argument("--dest", required=True)
    rl = sub.add_parser("record-local")
    rl.add_argument("--dest", required=True)
    rl.add_argument("--date")
    args = parser.parse_args(argv[1:])
    return {"retrieve": retrieve, "diff": diff, "record-local": record_local}[args.command](args)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
