#!/usr/bin/env python3
"""WeaverSkills repository validator.

Enforces the mechanically checkable parts of foundation/EVALUATION.md and the
repository rules in foundation/FOUNDATION.md:

  1. catalog.json is well-formed and every entry has the required fields.
  2. Every catalog entry points to a skill folder, and every skill folder has a
     catalog entry (no orphans in either direction).
  3. SKILL.md frontmatter is present and follows the Agent Skills spec: name
     matches folder and catalog entry, name and description within limits,
     only spec-defined fields.
  4. Status claims have their required evidence files. Upstream packages carry
     UPSTREAM.json (from scripts/upstream.py); every retrieved file's hash is
     recomputed, and any local change must be declared (source.modified) and
     named in CHANGES.md. The recorded license file must be present.
  5. Relative links in Markdown files, and @imports in CLAUDE.md, resolve.
  6. No credential-shaped strings are committed anywhere in the repository.

Usage:
  python3 scripts/validate.py            # validate the repository this script is in
  python3 scripts/validate.py /path/root # validate another checkout

Exit status 0 when clean, 1 when any error is found.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

STATUSES = [
    "drafted",
    "retrieved",
    "inspected",
    "adapted",
    "structurally-checked",
    "evaluated",
    "installed",
]
REQUIRED_FIELDS = ["name", "category", "path", "version", "status", "engagement", "source", "updated"]
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MAX_DESCRIPTION = 1024
MAX_NAME = 64
MAX_COMPATIBILITY = 500
# Claude rejects skill names containing these words (platform.claude.com Agent Skills overview).
RESERVED_NAME_WORDS = ("anthropic", "claude")
# Files and directories the firm adds to an upstream package; not part of UPSTREAM.json.
FIRM_FILES = {"UPSTREAM.json", "INSPECTION.md", "CHANGES.md"}
FIRM_EVAL_FILES = {"evals/cases.md", "evals/results.md"}
# Frontmatter fields allowed by the Agent Skills specification
# (agentskills/agentskills docs/specification.mdx, see sources/upstream/agentskills-specification.md).
ALLOWED_FRONTMATTER = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}

SECRET_PATTERNS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("OpenAI-style API key", re.compile(r"\bsk-(?!ant-)(?:proj-|svcacct-|admin-)?[A-Za-z0-9_\-]{32,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}")),
    ("Stripe live key", re.compile(r"\b(?:sk|rk)_live_[0-9A-Za-z]{20,}")),
    ("Supabase secret key", re.compile(r"\bsb_secret_[A-Za-z0-9_\-]{20,}")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----")),
    ("JWT (e.g., Supabase key)", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
]
SKIP_DIRS = {".git", "__pycache__", ".venv", "node_modules"}
MAX_SCAN_BYTES = 2 * 1024 * 1024

FENCE = re.compile(r"```.*?```", re.DOTALL)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CLAUDE_IMPORT = re.compile(r"^@(\S+)\s*$", re.MULTILINE)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse top-level `key: value` YAML frontmatter. Returns None if absent.

    Supports single-line values and block scalars (`>`, `|`, with optional
    chomping indicators) whose content is indented on following lines. Other
    indented lines (nested values such as `metadata` entries) are skipped; they
    belong to the preceding top-level key.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    data: dict[str, str] = {}
    block_key, block_style, block_lines = None, "", []

    def close_block() -> None:
        if block_key is not None:
            joined = " ".join(l.strip() for l in block_lines) if block_style == ">" else "\n".join(l.strip() for l in block_lines)
            data[block_key] = joined.strip()

    for line in lines[1:]:
        if line.strip() == "---":
            close_block()
            return data
        if block_key is not None:
            if not line.strip() or line[0] in " \t":
                block_lines.append(line)
                continue
            close_block()
            block_key, block_lines = None, []
        if not line.strip() or line.lstrip().startswith("#") or line[0] in " \t":
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key, value = key.strip(), value.strip()
        if value[:1] in (">", "|") and value.rstrip("+-") in (">", "|"):
            block_key, block_style, block_lines = key, value[0], []
            continue
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key] = value
    return None  # no closing delimiter


def strip_non_prose(text: str) -> str:
    text = FENCE.sub("", text)
    text = HTML_COMMENT.sub("", text)
    return INLINE_CODE.sub("", text)


def has_recorded_run(results_text: str) -> bool:
    return bool(re.search(r"^## Run \S", HTML_COMMENT.sub("", results_text), re.MULTILINE))


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file():
            yield path


def check_catalog(root: Path, errors: list[str]) -> set[str]:
    """Validate catalog.json and the skills it names. Returns catalogued skill paths."""
    catalog_path = root / "catalog.json"
    if not catalog_path.is_file():
        errors.append("catalog.json: missing")
        return set()
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"catalog.json: invalid JSON ({exc})")
        return set()

    if not isinstance(catalog.get("catalog_version"), int):
        errors.append("catalog.json: 'catalog_version' must be an integer")
    skills = catalog.get("skills")
    if not isinstance(skills, list):
        errors.append("catalog.json: 'skills' must be a list")
        return set()

    catalogued: set[str] = set()
    seen_names: set[str] = set()
    for index, entry in enumerate(skills):
        label = f"catalog.json skills[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: must be an object")
            continue
        missing = [field for field in REQUIRED_FIELDS if field not in entry]
        if missing:
            errors.append(f"{label}: missing fields {missing}")
            continue

        name, category, rel_path = entry["name"], entry["category"], entry["path"]
        label = f"catalog.json '{name}'"
        if name in seen_names:
            errors.append(f"{label}: duplicate name")
        seen_names.add(name)
        if not SLUG.match(str(name)):
            errors.append(f"{label}: name must be lowercase-hyphenated")
        if not SLUG.match(str(category)):
            errors.append(f"{label}: category must be lowercase-hyphenated")
        expected_path = f"skills/{category}/{name}"
        if rel_path != expected_path:
            errors.append(f"{label}: path must be '{expected_path}', found '{rel_path}'")
        if not SEMVER.match(str(entry["version"])):
            errors.append(f"{label}: version '{entry['version']}' is not semver")
        if not DATE.match(str(entry["updated"])):
            errors.append(f"{label}: updated must be YYYY-MM-DD")

        status = entry["status"]
        if status not in STATUSES:
            errors.append(f"{label}: status '{status}' not one of {STATUSES}")
            continue

        source = entry["source"]
        if not isinstance(source, dict) or source.get("type") not in ("original", "upstream"):
            errors.append(f"{label}: source.type must be 'original' or 'upstream'")
            source = {}
        if source.get("type") == "upstream":
            for field in ("url", "revision", "license"):
                if not source.get(field):
                    errors.append(f"{label}: upstream source requires source.{field}")

        skill_dir = root / rel_path
        catalogued.add(rel_path)
        if not (skill_dir / "SKILL.md").is_file():
            errors.append(f"{label}: {rel_path}/SKILL.md not found")
            continue
        check_skill_md(skill_dir, name, label, errors)
        check_status_evidence(skill_dir, entry, status, source, label, errors)
        if source.get("type") == "upstream":
            check_upstream_provenance(skill_dir, entry, source, label, errors)
        for evidence in entry.get("evidence", []) or []:
            if not (root / evidence).exists():
                errors.append(f"{label}: evidence path '{evidence}' does not exist")
    return catalogued


def check_skill_md(skill_dir: Path, name: str, label: str, errors: list[str]) -> None:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    front = parse_frontmatter(text)
    if front is None:
        errors.append(f"{label}: SKILL.md lacks '---' delimited frontmatter")
        return
    if front.get("name") != name:
        errors.append(f"{label}: SKILL.md name '{front.get('name')}' must equal '{name}'")
    if skill_dir.name != name:
        errors.append(f"{label}: folder '{skill_dir.name}' must equal name '{name}'")
    if len(name) > MAX_NAME:
        errors.append(f"{label}: name is {len(name)} chars (max {MAX_NAME})")
    reserved = [word for word in RESERVED_NAME_WORDS if word in name]
    if reserved:
        errors.append(f"{label}: name contains reserved word(s) {reserved}")
    unknown = sorted(set(front) - ALLOWED_FRONTMATTER)
    if unknown:
        errors.append(f"{label}: SKILL.md frontmatter has fields outside the Agent Skills spec: {unknown}")
    compatibility = front.get("compatibility")
    if compatibility is not None and not 1 <= len(compatibility) <= MAX_COMPATIBILITY:
        errors.append(f"{label}: compatibility must be 1-{MAX_COMPATIBILITY} chars")
    description = front.get("description", "")
    if not description:
        errors.append(f"{label}: SKILL.md description is empty")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"{label}: description is {len(description)} chars (max {MAX_DESCRIPTION})")
    elif "<" in description or ">" in description:
        errors.append(f"{label}: description must not contain angle brackets")


def check_status_evidence(skill_dir: Path, entry: dict, status: str, source: dict, label: str, errors: list[str]) -> None:
    rank = STATUSES.index(status)
    if source.get("type") == "upstream" and rank >= STATUSES.index("inspected") and not (skill_dir / "INSPECTION.md").is_file():
        errors.append(f"{label}: status '{status}' for an upstream skill requires INSPECTION.md")
    if status == "adapted" and not (skill_dir / "CHANGES.md").is_file():
        errors.append(f"{label}: status 'adapted' requires CHANGES.md")
    if rank >= STATUSES.index("evaluated"):
        cases = skill_dir / "evals" / "cases.md"
        results = skill_dir / "evals" / "results.md"
        if not cases.is_file():
            errors.append(f"{label}: status '{status}' requires evals/cases.md")
        if not results.is_file():
            errors.append(f"{label}: status '{status}' requires evals/results.md")
        elif not has_recorded_run(results.read_text(encoding="utf-8")):
            errors.append(f"{label}: evals/results.md has no recorded '## Run' section")
    if status == "installed":
        installed_in = entry.get("installed_in")
        if not isinstance(installed_in, list) or not installed_in:
            errors.append(f"{label}: status 'installed' requires a non-empty installed_in list")


def check_upstream_provenance(skill_dir: Path, entry: dict, source: dict, label: str, errors: list[str]) -> None:
    """Verify UPSTREAM.json against the catalog and the files on disk."""
    manifest_path = skill_dir / "UPSTREAM.json"
    if not manifest_path.is_file():
        errors.append(f"{label}: upstream skill requires UPSTREAM.json (create it with scripts/upstream.py retrieve)")
        return
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{label}: UPSTREAM.json is invalid JSON ({exc})")
        return
    if manifest.get("revision") != source.get("revision"):
        errors.append(f"{label}: UPSTREAM.json revision does not match catalog source.revision")
    if manifest.get("repository") != source.get("url"):
        errors.append(f"{label}: UPSTREAM.json repository does not match catalog source.url")
    license_file = manifest.get("license_file")
    if not license_file or not (skill_dir / license_file).is_file():
        errors.append(f"{label}: upstream license file '{license_file}' is missing from the package")

    changed = []
    for local, meta in (manifest.get("files") or {}).items():
        path = skill_dir / local
        if not path.is_file():
            changed.append(local)
        elif hashlib.sha256(path.read_bytes()).hexdigest() != meta.get("sha256"):
            changed.append(local)
    listed = set(manifest.get("files") or {})
    for path in sorted(skill_dir.rglob("*")):
        rel_parts = path.relative_to(skill_dir).parts
        if not path.is_file() or any(part in SKIP_DIRS for part in rel_parts):
            continue
        rel = "/".join(rel_parts)
        if rel not in listed and rel not in FIRM_FILES and rel not in FIRM_EVAL_FILES:
            changed.append(rel)  # added locally; not part of the pinned upstream
    declared = source.get("modified") is True
    if changed and not declared:
        errors.append(f"{label}: files differ from upstream but source.modified is not true: {changed}")
    if declared and not changed:
        errors.append(f"{label}: source.modified is true but every file matches upstream")
    if declared:
        changes = skill_dir / "CHANGES.md"
        if not changes.is_file():
            errors.append(f"{label}: source.modified requires CHANGES.md")
        else:
            text = changes.read_text(encoding="utf-8")
            undocumented = [local for local in changed if local not in text]
            if undocumented:
                errors.append(f"{label}: CHANGES.md does not mention changed files {undocumented}")


def check_orphans(root: Path, catalogued: set[str], errors: list[str]) -> None:
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return
    for skill_md in sorted(skills_root.rglob("SKILL.md")):
        rel_dir = skill_md.parent.relative_to(root).as_posix()
        depth = len(skill_md.relative_to(skills_root).parts)
        if depth != 3:
            errors.append(f"{rel_dir}/SKILL.md: skills must be at skills/<category>/<skill>/SKILL.md")
        elif rel_dir not in catalogued:
            errors.append(f"{rel_dir}: skill folder has no catalog.json entry")


def check_links(root: Path, errors: list[str]) -> None:
    for path in iter_files(root):
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8", errors="replace")
        prose = strip_non_prose(text)
        targets = [m.group(1) for m in MD_LINK.finditer(prose)]
        if path.name == "CLAUDE.md":
            targets += CLAUDE_IMPORT.findall(prose)
        for target in targets:
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith("#"):
                continue  # external URL, mailto, or in-page anchor
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            base = root if target_path.startswith("/") else path.parent
            if not (base / target_path.lstrip("/")).exists():
                errors.append(f"{rel}: broken link '{target}'")


def committable_files(root: Path):
    """Files git would commit: tracked plus untracked-not-ignored.

    Falls back to every file when root is not a git work tree, so a gitignored
    local .env holding real keys does not fail the pre-commit check.
    """
    import subprocess
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            check=True, capture_output=True,
        ).stdout.decode("utf-8", errors="replace")
    except (OSError, subprocess.CalledProcessError):
        yield from iter_files(root)
        return
    for rel in sorted(set(filter(None, out.split("\0")))):
        path = root / rel
        if path.is_file() and not any(part in SKIP_DIRS for part in Path(rel).parts):
            yield path


def check_secrets(root: Path, errors: list[str]) -> None:
    for path in committable_files(root):
        if path.stat().st_size > MAX_SCAN_BYTES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(root).as_posix()
        for line_no, line in enumerate(text.splitlines(), start=1):
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"{rel}:{line_no}: possible {label} committed")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    catalogued = check_catalog(root, errors)
    check_orphans(root, catalogued, errors)
    check_links(root, errors)
    check_secrets(root, errors)
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate(root)
    if errors:
        print(f"validate: {len(errors)} error(s) in {root}")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"validate: OK ({root})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
