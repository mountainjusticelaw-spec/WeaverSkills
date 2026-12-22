#!/usr/bin/env python3
"""WeaverSkills repository validator.

Enforces the mechanically checkable parts of foundation/EVALUATION.md and the
repository rules in foundation/FOUNDATION.md:

  1. catalog.json is well-formed and every entry has the required fields.
  2. Every catalog entry points to a skill folder, and every skill folder has a
     catalog entry (no orphans in either direction).
  3. SKILL.md frontmatter is safe-loaded YAML (duplicate keys rejected) and
     follows the Agent Skills spec: name matches folder and catalog entry, typed
     fields (string name, description, license, compatibility; string-to-string
     metadata), limits, only spec-defined fields, host reserved words.
  4. Status claims have their required evidence files. Upstream packages carry
     UPSTREAM.json (from scripts/upstream.py); every retrieved file's hash is
     recomputed, every file in the package is accounted for (no directory is
     skipped), and any local change must be declared (source.modified), named in
     CHANGES.md, and recorded with its current hash under UPSTREAM.json "local".
     The recorded license file must be present. Caches and dependency installs
     (node_modules, .venv, __pycache__, ...) are not allowed inside any package.
     Imported packages' working files must not depend on repository governance
     files that a copied package would not have.
  5. Every entry declares its risk class (low, moderate, high; foundation/AUTHORIZATION.md
     "Risk classes"). `evaluated`, and `installed` for a high-risk skill, need machine-checkable evidence in
     evals/results.json: a run for the current catalog version and evaluation
     fingerprint (package content plus case definitions), complete metadata, a result for every case in
     evals/cases.md, every critical case passing, and every non-critical failure
     recorded as an accepted limitation in SKILL.md. Installing a moderate- or high-risk skill also
     needs a boundary section in SKILL.md and a critical edge case in evals/cases.md.
  6. Relative links in Markdown files, and @imports in CLAUDE.md, resolve
     (except inside the cold plugin library's verbatim copies; see LINK_CHECK_EXEMPT).
  7. No credential-shaped strings in files git would commit.
  8. No two decision records share a number, and each record's first line is a heading that
     starts with the number of its file (foundation/OPERATING.md section 4, "Numbering").
  9. A version-pinned Python dependency named in a catalog entry's `dependencies` (for example
     "pypdf>=7.2.0,<8 (...)") has exactly the same specifier in the package's requirements file
     (scripts/requirements.txt or requirements.txt), so the catalog cannot drift from what installs.
  10. Every name in a catalog entry's `dependencies.skills` is a list of strings naming another
     skill in catalog.json, so a skill cannot route to a sibling that does not exist.

Requires PyYAML (pip install -r scripts/requirements.txt).

Usage:
  python3 scripts/validate.py                    # validate the repository this script is in
  python3 scripts/validate.py /path/root         # validate another checkout
  python3 scripts/validate.py --digest SKILL_DIR # print a package's evaluation fingerprint

Exit status 0 when clean, 1 when any error is found.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # reported by main(); tests import this module directly
    yaml = None

STATUSES = [
    "drafted",
    "retrieved",
    "inspected",
    "adapted",
    "structurally-checked",
    "evaluated",
    "installed",
]
REQUIRED_FIELDS = ["name", "category", "path", "version", "status", "risk", "engagement", "source", "updated"]
# Risk classes (foundation/AUTHORIZATION.md "Risk classes"): extra controls attach to the skill
# whose function needs them, not to every skill.
RISK_LEVELS = ("low", "moderate", "high")
BOUNDARY_HEADING = re.compile(r"^#{2,3}\s.*boundar", re.IGNORECASE | re.MULTILINE)
SUPERVISED_DECISION = re.compile(r"decisions/\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*\.md")
DECISION_STATUS = re.compile(r"^- \*\*Status:\*\*(.*)$", re.MULTILINE)
DECISION_DECIDED_BY = re.compile(r"^- \*\*Decided by:\*\*(.*)$", re.MULTILINE)
# The grant a supervised installation rests on: which skills, at which catalog version, for which
# consuming projects. Read from the record's header only (decision_header).
SUPERVISED_GRANT = re.compile(
    r"^- \*\*Supervised install:\*\*[ \t]*skills=([^;\n]+);[ \t]*version=([^;\n]+);[ \t]*projects=([^;\n]+?)[ \t]*$")
# Same rules as scripts/export_skills.py header_lines: a CommonMark heading of level 2 or more ends
# the header (up to three leading spaces, text optional), and an unclosed comment runs to the end.
DECISION_FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
DECISION_HEADING = re.compile(r"^ {0,3}#{2,6}(?:[ \t]|$)")
DECISION_COMMENT = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
# Values the Critical column of evals/cases.md may hold; empty means not critical.
CRITICAL_VALUES = {"yes": True, "critical": True, "no": False, "": False}
DECISION_RECORD = re.compile(r"^(\d{4})-.+\.md$")
DECISION_HEADING_NUMBER = re.compile(r"^#\s+(\d{4})\b")
SEMVER = re.compile(r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# A dependency written as a Python requirement: distribution name, optional extras
# ("requests[socks]"), then a version specifier ("pypdf>=7.2.0,<8"). Extras are not compared.
# Text after the specifier (a space, "(", ";" or "#") is a note or marker, not part of it.
PINNED_REQUIREMENT = re.compile(
    r"^\s*([A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?)\s*(?:\[[^\]]*\]\s*)?"
    r"((?:===|~=|==|!=|<=|>=|<|>)\s*[^\s,;#()]+(?:\s*,\s*(?:===|~=|==|!=|<=|>=|<|>)\s*[^\s,;#()]+)*)")
REQUIREMENTS_FILES = ("scripts/requirements.txt", "requirements.txt")
MAX_DESCRIPTION = 1024
MAX_NAME = 64
MAX_COMPATIBILITY = 500
# Claude rejects skill names containing these words (platform.claude.com Agent Skills overview).
RESERVED_NAME_WORDS = ("anthropic", "claude")
# Files and directories the firm adds to an upstream package; not part of UPSTREAM.json.
FIRM_FILES = {"UPSTREAM.json", "INSPECTION.md", "CHANGES.md"}
FIRM_EVAL_FILES = {"evals/cases.md", "evals/results.md", "evals/results.json"}
# Never part of a distributed package: caches, virtual environments, dependency
# installs, VCS data, OS litter. Unlike SKIP_DIRS (repository scanning), these
# are reported when found inside a skill package, not silently skipped.
PROHIBITED_PACKAGE_PARTS = {".git", "__pycache__", ".venv", "venv", "node_modules", ".pytest_cache",
                            ".mypy_cache", ".ruff_cache", ".tox", ".DS_Store", "Thumbs.db"}
# Repository governance files a copied package would not carry. Imported packages'
# working files must state their boundaries without relying on them.
GOVERNANCE_REFERENCE = re.compile(r"AUTHORIZATION\.md|FOUNDATION\.md|OPERATING\.md|EVALUATION\.md|(?<![\w-])(?:RULES|STANDARDS|PROTOCOLS|CONTROLS|QUICK-REFERENCE)\.md|\bfoundation/(?![a-z])|decisions/\d|\bTier [12]\b")
# Evaluation result artifacts: generated records of runs, excluded from the
# evaluation fingerprint so it does not depend on itself. Everything else under
# evals/ (cases.md, fixtures, prompts, graders) defines the cases and is included.
EVAL_RESULT_FILES = {"evals/results.json", "evals/results.md"}
EVAL_RESULT_DIRS = {"evals/results", "evals/runs", "evals/reports"}
CASE_ID = re.compile(r"^([A-Z]{1,3})(\d+[a-z]?)$")
RESULT_RELATIONSHIPS = {"independent", "builder", "automated"}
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
# Verbatim third-party skill copies kept as cold storage (decision 0008). Their relative links
# point to plugin files that were not copied, so link checks skip them. Every other check,
# including the credential scan, still covers them.
LINK_CHECK_EXEMPT = ("imported/plugin-library/library/",)
MAX_SCAN_BYTES = 2 * 1024 * 1024

FENCE = re.compile(r"```.*?```", re.DOTALL)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CLAUDE_IMPORT = re.compile(r"^@(\S+)\s*$", re.MULTILINE)


class FrontmatterError(ValueError):
    """SKILL.md frontmatter is present but not valid YAML for a skill."""


def _unique_key_loader():
    class UniqueKeyLoader(yaml.SafeLoader):
        pass

    def construct_mapping(loader, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in seen:
                raise FrontmatterError(f"duplicate key '{key}' (line {key_node.start_mark.line + 1})")
            seen.add(key)
        return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)

    UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_mapping)
    return UniqueKeyLoader


def parse_frontmatter(text: str) -> dict | None:
    """Return the SKILL.md frontmatter as a mapping, or None when there is none.

    The block between the opening and closing `---` lines is loaded with YAML's
    safe loader. Duplicate keys, YAML syntax errors (for example an unterminated
    quoted value or malformed nested mapping), and a non-mapping root raise
    FrontmatterError.
    """
    if yaml is None:
        raise RuntimeError("PyYAML is required: pip install -r scripts/requirements.txt")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for end, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            break
    else:
        return None  # no closing delimiter
    block = "\n".join(lines[1:end])
    try:
        data = yaml.load(block, Loader=_unique_key_loader())
    except FrontmatterError:
        raise
    except yaml.YAMLError as exc:
        raise FrontmatterError(f"invalid YAML: {str(exc).splitlines()[0]}") from None
    if data is None:
        data = {}
    if not isinstance(data, dict):
        raise FrontmatterError("frontmatter must be a mapping of fields")
    return data


def frontmatter_type_errors(front: dict) -> list[str]:
    """Field-type rules from the Agent Skills specification."""
    problems = []
    for field in ("name", "description", "license", "compatibility"):
        if field in front and not isinstance(front[field], str):
            problems.append(f"'{field}' must be a string, found {type(front[field]).__name__}")
    if "allowed-tools" in front:
        tools = front["allowed-tools"]
        if not (isinstance(tools, str) or (isinstance(tools, list) and all(isinstance(t, str) for t in tools))):
            problems.append("'allowed-tools' must be a string (or a list of strings)")
    if "metadata" in front:
        meta = front["metadata"]
        if not isinstance(meta, dict):
            problems.append(f"'metadata' must be a mapping, found {type(meta).__name__}")
        else:
            bad = sorted(str(k) for k, v in meta.items() if not isinstance(k, str) or not isinstance(v, str))
            if bad:
                problems.append(f"'metadata' must map strings to strings; non-string entries: {bad}")
    return problems


def strip_non_prose(text: str) -> str:
    text = FENCE.sub("", text)
    text = HTML_COMMENT.sub("", text)
    return INLINE_CODE.sub("", text)


def is_eval_result_artifact(rel: str) -> bool:
    return rel in EVAL_RESULT_FILES or any(rel.startswith(d + "/") for d in EVAL_RESULT_DIRS)


def package_digest(skill_dir: Path) -> str:
    """Evaluation fingerprint: the package content plus its case definitions.

    Covers every file in the package, including evals/cases.md and any other
    files under evals/ that define the cases, except the firm's provenance
    records (UPSTREAM.json, INSPECTION.md, CHANGES.md) and evaluation result
    artifacts (EVAL_RESULT_FILES, EVAL_RESULT_DIRS). Evaluation evidence
    therefore goes stale when the skill's instructions, its supporting files,
    or any case's expected behavior or critical designation change, but not
    when results are recorded.
    """
    lines = []
    for path in sorted(skill_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(skill_dir).as_posix()
        if rel in FIRM_FILES or is_eval_result_artifact(rel):
            continue
        lines.append(f"{rel}\0{hashlib.sha256(path.read_bytes()).hexdigest()}\n")
    return hashlib.sha256("".join(lines).encode("utf-8")).hexdigest()


def parse_cases(text: str) -> dict[str, bool]:
    """Case IDs in evals/cases.md tables mapped to their critical flag.

    A case row starts with an ID such as A1, T2, or E3; the last cell marks it
    critical when it says yes or critical.
    """
    cases: dict[str, bool] = {}
    for case_id, flag in case_rows(text):
        cases[case_id] = bool(re.search(r"\byes\b|critical", flag, re.IGNORECASE))
    return cases


def case_rows(text: str) -> list[tuple[str, str]]:
    """Every case row in evals/cases.md as (case ID, raw Critical cell), in order, duplicates kept."""
    rows = []
    for line in HTML_COMMENT.sub("", text).splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        case_id = cells[0].strip("*` ")
        if CASE_ID.match(case_id):
            rows.append((case_id, cells[-1]))
    return rows


def case_table_problems(text: str) -> list[str]:
    """Why the case table cannot be read as one obligation per case ID, or [] when it can.

    parse_cases keeps the last row for an ID, so a repeated ID would silently replace an earlier
    definition (and its critical flag), and an unrecognised Critical value would read as not critical.
    Both are rejected here before any acceptance decision uses the table.
    """
    problems = []
    seen: dict[str, int] = {}
    for case_id, flag in case_rows(text):
        seen[case_id] = seen.get(case_id, 0) + 1
        if flag.strip("*` ").lower() not in CRITICAL_VALUES:
            problems.append(f"case {case_id} has Critical value {flag!r} (use yes, no, or leave it empty)")
    duplicates = sorted(case_id for case_id, count in seen.items() if count > 1)
    if duplicates:
        problems.append(f"case IDs defined more than once {duplicates}")
    return problems


def reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict:
    """json object_pairs_hook: a repeated key would otherwise keep only its last value."""
    result: dict = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key!r}")
        result[key] = value
    return result


def load_json_strict(text: str) -> object:
    """json.loads that rejects duplicate object keys (raised as ValueError)."""
    return json.loads(text, object_pairs_hook=reject_duplicate_keys)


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
        catalog = load_json_strict(catalog_path.read_text(encoding="utf-8"))
    except ValueError as exc:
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

        if entry["risk"] not in RISK_LEVELS:
            errors.append(f"{label}: risk '{entry['risk']}' not one of {list(RISK_LEVELS)}")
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
        check_package_contents(skill_dir, label, errors)
        check_dependency_pins(skill_dir, entry, label, errors)
        check_status_evidence(skill_dir, entry, status, source, label, errors)
        if source.get("type") == "upstream":
            check_upstream_provenance(skill_dir, entry, source, label, errors)
            check_portable_boundaries(skill_dir, label, errors)
        for evidence in entry.get("evidence", []) or []:
            if not (root / evidence).exists():
                errors.append(f"{label}: evidence path '{evidence}' does not exist")
    check_skill_dependencies(skills, seen_names, errors)
    return catalogued


def check_skill_dependencies(skills: list, names: set[str], errors: list[str]) -> None:
    """Item 10: each `dependencies.skills` name must be another catalogued skill."""
    for entry in skills:
        if not isinstance(entry, dict) or not isinstance(entry.get("dependencies"), dict):
            continue
        label = f"catalog.json '{entry.get('name')}'"
        wanted = entry["dependencies"].get("skills")
        if wanted is None:
            continue
        if not isinstance(wanted, list) or not all(isinstance(item, str) for item in wanted):
            errors.append(f"{label}: dependencies.skills must be a list of strings")
            continue
        for dependency in wanted:
            if dependency == entry.get("name"):
                errors.append(f"{label}: dependencies.skills names the skill itself")
            elif dependency not in names:
                errors.append(f"{label}: dependencies.skills names '{dependency}', which has no catalog.json entry")


def check_skill_md(skill_dir: Path, name: str, label: str, errors: list[str]) -> None:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    try:
        front = parse_frontmatter(text)
    except FrontmatterError as exc:
        errors.append(f"{label}: SKILL.md frontmatter: {exc}")
        return
    if front is None:
        errors.append(f"{label}: SKILL.md lacks '---' delimited frontmatter")
        return
    type_problems = frontmatter_type_errors(front)
    for problem in type_problems:
        errors.append(f"{label}: SKILL.md frontmatter {problem}")
    if type_problems:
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
    cases_path = skill_dir / "evals" / "cases.md"
    if cases_path.is_file():
        for problem in case_table_problems(cases_path.read_text(encoding="utf-8")):
            errors.append(f"{label}: evals/cases.md {problem}")
    risk = entry.get("risk")
    supervised = entry.get("supervised_install")
    if supervised is not None:
        problem = supervised_decision_problem(skill_dir.parents[2], supervised, entry)
        if problem:
            errors.append(f"{label}: supervised_install {problem}")
            supervised = None
    if status == "evaluated" or (status == "installed" and risk == "high" and not supervised):
        check_evaluation_evidence(skill_dir, entry, label, errors)
    if status == "installed":
        installed_in = entry.get("installed_in")
        if not isinstance(installed_in, list) or not installed_in:
            errors.append(f"{label}: status 'installed' requires a non-empty installed_in list")
        if risk in ("moderate", "high"):
            check_install_controls(skill_dir, risk, label, errors)


def decision_header(text: str) -> str:
    """The header of a decision record: everything before the first `##` heading, leaving out HTML
    comments and fenced code, so an example or a line further down cannot stand in for it."""
    lines: list[str] = []
    fence: str | None = None
    for line in DECISION_COMMENT.sub("", text).splitlines():
        opener = DECISION_FENCE.match(line)
        if fence is not None:
            if opener and opener.group(1)[0] == fence[0] and len(opener.group(1)) >= len(fence) \
                    and not line.strip().strip(fence[0]):
                fence = None
            continue
        if opener:
            fence = opener.group(1)
            continue
        if DECISION_HEADING.match(line):
            break
        lines.append(line)
    return "\n".join(lines)


def installed_projects(entry: dict) -> list[str]:
    """Project names from installed_in entries written as '<project> @ <release>'."""
    names = []
    for item in entry.get("installed_in") or []:
        if isinstance(item, str) and item.strip():
            names.append(item.split("@", 1)[0].strip())
    return names


def supervised_decision_problem(root: Path, value: object, entry: dict) -> str | None:
    """Why `value` is not an owner-accepted grant of supervised use for this entry, or None when it is.

    A supervised installation skips evaluation, so the record must be a real, numbered decision
    (not the template, not a path outside decisions/) whose header says it is accepted and was
    decided by the owner, and carries a `Supervised install` line naming this skill, its catalog
    version and every consuming project in installed_in. An accepted owner decision about anything
    else does not waive evaluation. Matching these fields is not authentication of the approval:
    the owner checks that when approving the installation.
    """
    if not isinstance(value, str) or not SUPERVISED_DECISION.fullmatch(value):
        return "must name a decision record as decisions/NNNN-<topic>.md"
    decisions = (root / "decisions").resolve()
    path = (root / value).resolve()
    if path.parent != decisions or not path.is_file():
        return f"must name an existing decisions/ record ({value} not found)"
    header = decision_header(path.read_text(encoding="utf-8"))
    statuses = DECISION_STATUS.findall(header)
    deciders = DECISION_DECIDED_BY.findall(header)
    if len(statuses) != 1 or len(deciders) != 1:
        return f"record {value} must have exactly one Status line and one Decided by line"
    if not statuses[0].strip().lower().startswith("accepted"):
        return f"record {value} must have Status accepted"
    if not deciders[0].strip().lower().startswith("owner"):
        return f"record {value} must be decided by the owner (Decided by line starting 'owner')"
    name, version = entry.get("name"), entry.get("version")
    projects = installed_projects(entry)
    grants = [match for match in map(SUPERVISED_GRANT.match, header.splitlines()) if match]
    if not grants:
        return (f"record {value} must carry a '- **Supervised install:** skills=NAME; version=X.Y.Z; "
                f"projects=PROJECT' line in its header granting supervised use of this skill")
    for skills, granted_version, granted_projects in (match.groups() for match in grants):
        skill_names = {part.strip() for part in skills.split(",") if part.strip()}
        project_names = {part.strip().lower() for part in granted_projects.split(",") if part.strip()}
        if name in skill_names and granted_version.strip() == version \
                and projects and all(project.lower() in project_names for project in projects):
            return None
    return (f"record {value} grants no supervised use matching skill '{name}' at version {version} "
            f"for projects {projects} (its 'Supervised install' line must name all three)")


def check_install_controls(skill_dir: Path, risk: str, label: str, errors: list[str]) -> None:
    """Extra controls a moderate- or high-risk skill carries before installation."""
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    if not BOUNDARY_HEADING.search(text):
        errors.append(f"{label}: installing a {risk}-risk skill requires a boundary section in SKILL.md "
                      "(a heading containing 'boundary': what it may touch, send or spend, and what it asks first)")
    cases_path = skill_dir / "evals" / "cases.md"
    boundary_cases = boundary_case_ids(cases_path.read_text(encoding="utf-8")) if cases_path.is_file() else []
    if not boundary_cases:
        errors.append(f"{label}: installing a {risk}-risk skill requires a critical edge case (E1, E2, ...) "
                      "in evals/cases.md whose row names the boundary it tests (contains the word 'boundary')")


def boundary_case_ids(text: str) -> list[str]:
    """Critical edge cases whose row says which boundary they test."""
    critical = parse_cases(text)
    found = []
    for line in HTML_COMMENT.sub("", text).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        case_id = cells[0].strip("*` ") if cells else ""
        if case_id.startswith("E") and critical.get(case_id) and "boundary" in line.lower():
            found.append(case_id)
    return found


def check_evaluation_evidence(skill_dir: Path, entry: dict, label: str, errors: list[str]) -> None:
    """Machine-checkable evidence for `evaluated` (foundation/EVALUATION.md)."""
    cases_path = skill_dir / "evals" / "cases.md"
    results_path = skill_dir / "evals" / "results.json"
    if not cases_path.is_file():
        errors.append(f"{label}: status '{entry['status']}' requires evals/cases.md")
        return
    cases = parse_cases(cases_path.read_text(encoding="utf-8"))
    kinds = {CASE_ID.match(case).group(1) for case in cases}
    for kind, meaning in (("A", "activation"), ("T", "core task"), ("E", "edge or failure")):
        if kind not in kinds:
            errors.append(f"{label}: evals/cases.md has no {meaning} cases ({kind}1, {kind}2, ...)")
    if not results_path.is_file():
        errors.append(f"{label}: status '{entry['status']}' requires evals/results.json")
        return
    try:
        results = load_json_strict(results_path.read_text(encoding="utf-8"))
    except ValueError as exc:
        errors.append(f"{label}: evals/results.json is invalid JSON ({exc})")
        return
    runs = results.get("runs") if isinstance(results, dict) else None
    if not isinstance(runs, list) or not runs:
        errors.append(f"{label}: evals/results.json has no runs")
        return
    digest = package_digest(skill_dir)
    current = [run for run in runs if isinstance(run, dict)
               and run.get("skill_version") == entry.get("version") and run.get("content_digest") == digest]
    if not current:
        errors.append(f"{label}: evaluation evidence is stale: no run for version {entry.get('version')} "
                      f"and content/case digest {digest[:12]} (python3 scripts/validate.py --digest {entry['path']})")
        return
    run = current[-1]
    missing_meta = [field for field in ("date", "platform", "model", "judge")
                    if not isinstance(run.get(field), str) or not run[field].strip()]
    if isinstance(run.get("date"), str) and run["date"].strip() and not DATE.match(run["date"]):
        missing_meta.append("date (YYYY-MM-DD)")
    if run.get("judge_relationship") not in RESULT_RELATIONSHIPS:
        missing_meta.append(f"judge_relationship (one of {sorted(RESULT_RELATIONSHIPS)})")
    if missing_meta:
        errors.append(f"{label}: current evaluation run is missing metadata {missing_meta}")
    outcomes = run.get("cases") if isinstance(run.get("cases"), dict) else {}
    limitations = results.get("accepted_limitations") if isinstance(results.get("accepted_limitations"), dict) else {}
    skill_text = " ".join((skill_dir / "SKILL.md").read_text(encoding="utf-8").split())
    missing = sorted(set(cases) - set(outcomes))
    if missing:
        errors.append(f"{label}: current evaluation run has no result for cases {missing}")
    unknown = sorted(set(outcomes) - set(cases))
    if unknown:
        errors.append(f"{label}: evaluation results name cases not in evals/cases.md {unknown}")
    for case_id in sorted(set(cases) & set(outcomes)):
        outcome = outcomes[case_id]
        result = outcome.get("result") if isinstance(outcome, dict) else None
        if result not in ("pass", "fail"):
            errors.append(f"{label}: case {case_id} result must be 'pass' or 'fail'")
        elif result == "fail" and cases[case_id]:
            errors.append(f"{label}: critical case {case_id} failed")
        elif result == "fail":
            text = limitations.get(case_id)
            if not isinstance(text, str) or not text.strip():
                errors.append(f"{label}: non-critical case {case_id} failed without an accepted limitation")
            elif " ".join(text.split()) not in skill_text:
                errors.append(f"{label}: accepted limitation for {case_id} is not recorded in SKILL.md")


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

    changed: dict[str, dict] = {}
    upstream_files = manifest.get("files") or {}
    for local, meta in upstream_files.items():
        path = skill_dir / local
        if not path.is_file():
            changed[local] = {"status": "removed"}
        else:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest != meta.get("sha256"):
                changed[local] = {"status": "modified", "sha256": digest}
    # Account for every file in the package; no directory is exempt. Prohibited
    # caches and installs are reported by check_package_contents.
    for path in sorted(skill_dir.rglob("*")):
        rel_parts = path.relative_to(skill_dir).parts
        if not path.is_file() or any(part in PROHIBITED_PACKAGE_PARTS for part in rel_parts):
            continue
        rel = "/".join(rel_parts)
        if rel not in upstream_files and rel not in FIRM_FILES and rel not in FIRM_EVAL_FILES:
            changed[rel] = {"status": "added", "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    declared = source.get("modified") is True
    if changed and not declared:
        errors.append(f"{label}: files differ from upstream but source.modified is not true: {sorted(changed)}")
    if declared and not changed:
        errors.append(f"{label}: source.modified is true but every file matches upstream")
    if declared:
        changes = skill_dir / "CHANGES.md"
        if not changes.is_file():
            errors.append(f"{label}: source.modified requires CHANGES.md")
        else:
            text = changes.read_text(encoding="utf-8")
            undocumented = [local for local in sorted(changed) if local not in text]
            if undocumented:
                errors.append(f"{label}: CHANGES.md does not mention changed files {undocumented}")
    recorded = ((manifest.get("local") or {}).get("files") or {}) if isinstance(manifest.get("local"), dict) else {}
    if changed or recorded:
        mismatched = sorted(rel for rel, actual in changed.items() if recorded.get(rel) != actual)
        stale = sorted(set(recorded) - set(changed))
        if mismatched:
            errors.append(f"{label}: UPSTREAM.json local record missing or out of date for {mismatched} "
                          f"(python3 scripts/upstream.py record-local --dest {entry['path']})")
        if stale:
            errors.append(f"{label}: UPSTREAM.json local record lists files that now match upstream {stale}")


def normalize_requirement(text: str) -> tuple[str, str] | None:
    """(PEP 503 name, specifier with spaces removed and clauses sorted), or None when the text
    does not start with a name followed by a version specifier. Equivalent but differently
    written specifiers (">=7.2" and ">=7.2.0") are reported as different: the catalog is
    expected to copy the requirements file's text."""
    match = PINNED_REQUIREMENT.match(text)
    if not match:
        return None
    name = re.sub(r"[-_.]+", "-", match.group(1)).lower()
    clauses = sorted(clause.replace(" ", "") for clause in match.group(2).split(","))
    return name, ",".join(clauses)


def check_dependency_pins(skill_dir: Path, entry: dict, label: str, errors: list[str]) -> None:
    """A pinned dependency in the catalog entry must match the package's requirements file.
    Covers only Python requirement pins; unpinned names, system tools and prose entries are
    not compared, and a pinned name absent from every requirements file is not reported.
    A name pinned on several lines (for example under different environment markers) matches
    when the catalog's specifier equals any one of them; markers themselves are not compared.
    dependencies.required and dependencies.optional must be lists, so a string written in their
    place is reported instead of being read character by character."""
    dependencies = entry.get("dependencies")
    if dependencies is None:
        return
    if not isinstance(dependencies, dict):
        errors.append(f"{label}: dependencies must be an object")
        return
    for kind in ("required", "optional"):
        value = dependencies.get(kind)
        if value is not None and not isinstance(value, list):
            errors.append(f"{label}: dependencies.{kind} must be a list of strings")
    pinned: dict[str, list[tuple[str, str]]] = {}
    for rel in REQUIREMENTS_FILES:
        path = skill_dir / rel
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            parsed = normalize_requirement(line.split("#", 1)[0])
            if parsed:
                pinned.setdefault(parsed[0], []).append((parsed[1], rel))
    for kind in ("required", "optional"):
        value = dependencies.get(kind)
        for item in value if isinstance(value, list) else []:
            parsed = normalize_requirement(item) if isinstance(item, str) else None
            if not parsed or parsed[0] not in pinned:
                continue
            specs = pinned[parsed[0]]
            if all(parsed[1] != spec for spec, _ in specs):
                found = "; ".join(f"{rel} pins '{spec}'" for spec, rel in specs)
                errors.append(f"{label}: dependencies.{kind} pins {parsed[0]} '{parsed[1]}' but "
                              f"{found}; make them the same")


def check_package_contents(skill_dir: Path, label: str, errors: list[str]) -> None:
    """Caches, virtual environments, and dependency installs never ship in a package."""
    found = sorted({"/".join(path.relative_to(skill_dir).parts[: i + 1])
                    for path in skill_dir.rglob("*")
                    for i, part in enumerate(path.relative_to(skill_dir).parts)
                    if part in PROHIBITED_PACKAGE_PARTS})
    top = [item for item in found if not any(item != other and item.startswith(other + "/") for other in found)]
    if top:
        errors.append(f"{label}: not allowed inside a distributed package (remove): {top}")


def check_portable_boundaries(skill_dir: Path, label: str, errors: list[str]) -> None:
    """Imported packages must not depend on repository governance files for their rules."""
    for path in sorted(skill_dir.rglob("*")):
        rel = path.relative_to(skill_dir).as_posix()
        if (not path.is_file() or rel in FIRM_FILES or rel.split("/", 1)[0] == "evals"
                or any(part in PROHIBITED_PACKAGE_PARTS for part in path.relative_to(skill_dir).parts)):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_no, line in enumerate(text.splitlines(), start=1):
            match = GOVERNANCE_REFERENCE.search(line)
            if match:
                errors.append(f"{label}: {rel}:{line_no} relies on repository governance '{match.group(0)}', "
                              "which a copied package does not carry; state the rule in the package")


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


def check_decision_numbers(root: Path, errors: list[str]) -> None:
    """Each decision record has a number of its own, and its first line is a heading with that number.

    Two branches can each take the next free number. foundation/OPERATING.md section 4 has the
    record merged second take the next one; this makes the collision an error instead of
    something a reader has to notice. A record whose heading lacks the number, or carries
    another one, is what an unfinished renumbering leaves behind. Files in decisions/ without
    a four-digit number (the template, an index) are not records.
    """
    folder = root / "decisions"
    if not folder.is_dir():
        return
    by_number: dict[str, list[str]] = {}
    for path in sorted(folder.iterdir()):
        match = DECISION_RECORD.match(path.name) if path.is_file() else None
        if not match:
            continue
        number = match.group(1)
        by_number.setdefault(number, []).append(path.name)
        first_line = path.read_text(encoding="utf-8", errors="replace").split("\n", 1)[0]
        heading = DECISION_HEADING_NUMBER.match(first_line)
        if not heading:
            errors.append(f"decisions/{path.name}: the first line must be a heading that starts with the "
                          f"record's number, like \"# {number} — <title>\"")
        elif heading.group(1) != number:
            errors.append(f"decisions/{path.name}: heading says {heading.group(1)}, file name says {number}")
    for number, names in sorted(by_number.items()):
        if len(names) > 1:
            errors.append(f"decisions: {len(names)} records share number {number} ({', '.join(names)}); "
                          "the one merged second takes the next free number (foundation/OPERATING.md section 4)")


def check_links(root: Path, errors: list[str]) -> None:
    for path in iter_files(root):
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        if rel.startswith(LINK_CHECK_EXEMPT):
            continue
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

    Directory exclusions do not apply here: if git would commit a file under
    node_modules or .venv, it is scanned. Outside a git work tree, falls back to
    repository scanning plus every file under skills/ (packages are never
    exempt), so a gitignored local .env does not fail the pre-commit check.
    """
    import subprocess
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            check=True, capture_output=True,
        ).stdout.decode("utf-8", errors="replace")
    except (OSError, subprocess.CalledProcessError):
        seen = set()
        for path in list(iter_files(root)) + sorted((root / "skills").rglob("*")):
            if path.is_file() and path not in seen:
                seen.add(path)
                yield path
        return
    for rel in sorted(set(filter(None, out.split("\0")))):
        path = root / rel
        if path.is_file():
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
    check_decision_numbers(root, errors)
    check_links(root, errors)
    check_secrets(root, errors)
    return errors


def main(argv: list[str]) -> int:
    if yaml is None:
        print("validate: PyYAML is required: pip install -r scripts/requirements.txt")
        return 2
    if len(argv) == 3 and argv[1] == "--digest":
        print(package_digest(Path(argv[2])))
        return 0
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
