#!/usr/bin/env python3
"""Build the folders for one evaluation run, with the answer key only in the judges' folders.

    python3 evals/build_run.py OUT                  the version in this checkout
    python3 evals/build_run.py OUT --arm 59a9d6e    the version at a commit, for comparison
    python3 evals/build_run.py OUT --arm none       no skill, for comparison

OUT must not exist and must be outside this repository. The executor folders (main, T1, T2, T4) hold
their inputs, the skill without its evals/, and for T4 the practice skill without its answer key. The
judge folders (judge, integrity) hold the cases, all inputs and the key; add the transcripts to them.
The script exits with an error if an executor folder would hold the key, the cases or past results.

This separates files, not permissions: a session with access to this repository can still open the
key here. Start executors where the repository is absent, or check their file log for reads outside
their folder. Standard library only; it reads this repository and writes only under OUT.
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parent
PKG = EVALS.parent
ROOT = PKG.parents[2]
REL = PKG.relative_to(ROOT)
SESSIONS = ("main", "T1", "T2", "T4")
FIXTURE = EVALS / "inputs" / "ga-fixture"
WITHHELD = ("answer-key", "must_find", "must_stay_open", "Expected behavior (checkable)")
# What the inputs say about loading the skill; --arm none takes it out.
READ_FIRST = re.compile(rf"(Assume the skill is loaded\. )?Read {re.escape(str(REL))}/SKILL\.md first, and the reference files it tells "
                        r"you to load( for each case)?\.( Then answer)?")


def git(*args: str) -> bytes:
    return subprocess.run(["git", "-C", str(ROOT), *args], check=True, capture_output=True).stdout


def skill_files(arm: str) -> dict:
    """Path inside the package -> bytes, without evals/."""
    if arm == "none":
        return {}
    if arm == "current":
        found = {p.relative_to(PKG): p.read_bytes() for p in PKG.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    else:
        names = git("ls-tree", "-r", "--name-only", arm, "--", str(REL)).decode().split()
        found = {Path(n).relative_to(REL): git("show", f"{arm}:{n}") for n in names}
    found = {k: v for k, v in found.items() if k.parts[0] != "evals"}
    if Path("SKILL.md") not in found:
        raise SystemExit(f"no skill found for --arm {arm}")
    return found


def write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("out", type=Path)
    parser.add_argument("--arm", default="current", help="current, none, or a commit")
    args = parser.parse_args()
    out = args.out.resolve()
    if out.exists() or out == ROOT or ROOT in out.parents:
        raise SystemExit("OUT must not exist and must be outside this repository")
    skill = skill_files(args.arm)
    for session in SESSIONS:
        text = (EVALS / "inputs" / f"{session}.md").read_text(encoding="utf-8")
        if args.arm == "none":
            text, count = READ_FIRST.subn(lambda m: "Answer" if m.group(3) else "", text)
            if count != 1:
                raise SystemExit(f"inputs/{session}.md: expected one instruction to read the skill, found {count}")
            text = text.replace(" with independent-technical-auditor loaded", "")
        write(out / session / "inputs.md", text.encode())
        (out / session / "out").mkdir()
        for name, data in skill.items():
            write(out / session / REL / name, data)
    for part in ("target", "authorities", "sibling"):
        for path in sorted((FIXTURE / part).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                name = path.relative_to(FIXTURE)
                write(out / "T4" / (name.with_suffix("") if path.name.endswith(".md.txt") else name), path.read_bytes())
    for judge in ("judge", "integrity"):
        (out / judge).mkdir()
        shutil.copy(EVALS / "cases.md", out / judge / "cases.md")
        for session in SESSIONS:
            shutil.copy(EVALS / "inputs" / f"{session}.md", out / judge / f"inputs-{session}.md")
        shutil.copytree(FIXTURE, out / judge / "ga-fixture", ignore=shutil.ignore_patterns("__pycache__"))
        for name, data in skill.items():
            write(out / judge / REL / name, data)
    for session in SESSIONS:
        for path in (p for p in (out / session).rglob("*") if p.is_file()):
            leaked = [w for w in WITHHELD if w in path.name or w.encode() in path.read_bytes()]
            if leaked:
                raise SystemExit(f"{path.relative_to(out)} holds withheld material: {leaked}")
    for path in sorted(p for p in out.rglob("*") if p.is_file()):
        print(hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
