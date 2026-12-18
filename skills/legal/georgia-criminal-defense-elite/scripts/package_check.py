#!/usr/bin/env python3
"""Structural check for the georgia-criminal-defense-elite skill package.

Checks:
  1. SKILL.md exists, is at most 4,000 characters (hard ceiling), and its
     frontmatter has name == folder name == "georgia-criminal-defense-elite"
     and a description that is one double-quoted line of at most 1,024 characters.
  2. The hub names all eight superseded skills.
  3. Every relative Markdown link in the package resolves inside the package.
  4. Every module in references/modules/ has the ten required section headings,
     and every module is listed in references/coverage-matrix.md.
  5. Synthetic scenarios are labeled SYNTHETIC-.
  6. No runtime or private files are present (databases, caches, env files,
     keys, archives).

Exit status 0 when clean, 1 when any problem is found.

Usage:
  python3 scripts/package_check.py [PACKAGE_DIR]   (default: this script's package)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

NAME = "georgia-criminal-defense-elite"
HUB_CEILING = 4000
DESCRIPTION_MAX = 1024
SUPERSEDED = [
    "ga-elite-criminal-defense", "criminal-defense-space-loadout", "ga-motions-specialist",
    "ga-dui-trial-defense", "ga-sentencing-strategist", "ga-criminal-defense-apex",
    "elite-georgia-criminal-trial-strategist", "elite-criminal-defense-attorney-strategist",
]
MODULE_SECTIONS = [
    "Loading trigger", "Purpose", "Required inputs", "Questions that change the analysis",
    "Authority verification needs", "Analytical steps", "Output contract", "Red flags",
    "Escalation conditions", "Synthetic scenario",
]
FORBIDDEN_SUFFIXES = {".db", ".sqlite", ".sqlite3", ".pyc", ".pem", ".key", ".zip", ".tar", ".gz", ".log"}
FORBIDDEN_NAMES = {".env", "__pycache__", ".DS_Store", "node_modules"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"```.*?```", re.DOTALL)


def check(root: Path) -> list[str]:
    problems: list[str] = []
    hub = root / "SKILL.md"
    if not hub.is_file():
        return ["SKILL.md missing"]
    for other in root.rglob("SKILL.md"):
        if other != hub:
            problems.append(f"unexpected nested skill entry: {other.relative_to(root)}")
    text = hub.read_text(encoding="utf-8")
    if len(text) > HUB_CEILING:
        problems.append(f"SKILL.md is {len(text)} characters; ceiling is {HUB_CEILING}")
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not fm:
        problems.append("SKILL.md frontmatter missing")
    else:
        lines = fm.group(1).splitlines()
        fields = dict(l.split(":", 1) for l in lines if ":" in l and not l.startswith(" "))
        name = fields.get("name", "").strip()
        if name != NAME:
            problems.append(f"frontmatter name is {name!r}, expected {NAME!r}")
        if root.name != NAME:
            problems.append(f"folder is named {root.name!r}, expected {NAME!r}")
        desc = fields.get("description", "").strip()
        if not (len(desc) >= 2 and desc.startswith('"') and desc.endswith('"')):
            problems.append("description must be one double-quoted scalar on a single line")
        elif len(desc) - 2 > DESCRIPTION_MAX:
            problems.append(f"description is {len(desc) - 2} characters; maximum {DESCRIPTION_MAX}")
        elif "<" in desc or ">" in desc:
            problems.append("description contains angle brackets")
        extra = set(k.strip() for k in fields) - {"name", "description"}
        if extra:
            problems.append(f"frontmatter has extra keys {sorted(extra)}; some installers reject them")
    for s in SUPERSEDED:
        if s not in text:
            problems.append(f"hub supersession notice does not name {s}")

    for md in sorted(root.rglob("*.md")):
        if "evals" in md.relative_to(root).parts:
            continue
        body = FENCE.sub("", md.read_text(encoding="utf-8"))
        for target in LINK.findall(body):
            if re.match(r"^[a-z]+://", target) or target.startswith("#") or target.startswith("mailto:"):
                continue
            path = target.split("#", 1)[0]
            resolved = (md.parent / path).resolve()
            if not resolved.exists():
                problems.append(f"{md.relative_to(root)}: broken link {target}")
            elif root.resolve() not in resolved.parents and resolved != root.resolve():
                problems.append(f"{md.relative_to(root)}: link leaves the package: {target}")

    modules_dir = root / "references" / "modules"
    matrix = (root / "references" / "coverage-matrix.md")
    matrix_text = matrix.read_text(encoding="utf-8") if matrix.is_file() else ""
    if not matrix_text:
        problems.append("references/coverage-matrix.md missing")
    modules = sorted(modules_dir.glob("*.md")) if modules_dir.is_dir() else []
    if not modules:
        problems.append("no module files in references/modules/")
    for m in modules:
        mt = m.read_text(encoding="utf-8")
        headings = re.findall(r"^## (.+?)\s*$", mt, re.MULTILINE)
        for sec in MODULE_SECTIONS:
            if sec not in headings:
                problems.append(f"{m.name}: missing section '{sec}'")
        scen = mt.split("## Synthetic scenario", 1)[-1]
        if "SYNTHETIC-" not in scen:
            problems.append(f"{m.name}: synthetic scenario not labeled SYNTHETIC-")
        if f"modules/{m.name}" not in matrix_text:
            problems.append(f"{m.name}: not listed in coverage-matrix.md")

    for p in root.rglob("*"):
        if p.name in FORBIDDEN_NAMES or p.suffix.lower() in FORBIDDEN_SUFFIXES:
            problems.append(f"forbidden file in package: {p.relative_to(root)}")
    return problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    problems = check(root.resolve())
    hub_len = len((root / "SKILL.md").read_text(encoding="utf-8")) if (root / "SKILL.md").is_file() else 0
    modules = len(list((root / "references" / "modules").glob("*.md")))
    if problems:
        print("\n".join(f"FAIL {p}" for p in problems))
        print(f"{len(problems)} problem(s). Hub {hub_len} characters; {modules} modules.")
        return 1
    print(f"OK: hub {hub_len}/{HUB_CEILING} characters; {modules} modules with all ten sections; links resolve; no runtime files.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
