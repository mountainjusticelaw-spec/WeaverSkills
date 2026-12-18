"""Check the archived references and pointers to Elite in WeaverSkills.

These tests check the package, not the law. Passing them does not verify any authority.
"""
import csv
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".cursor" / "skills" / "georgia-criminal-defense-elite"
RETIRED = (SKILL, ROOT / "skill", ROOT / "skill" / "georgia-criminal-defense")
ELITE = (
    "https://github.com/mountainjusticelaw-spec/WeaverSkills/blob/main/"
    "skills/legal/georgia-criminal-defense-elite/SKILL.md"
)
MAP = SKILL / "references" / "core" / "georgia-authority-map.md"
STATUSES = ("VERIFIED", "PARTIAL", "UNVERIFIED", "WATCH", "SUPERSEDED")


def _text_files():
    return [p for p in SKILL.rglob("*") if p.is_file() and p.suffix in {".md", ".csv"}]


def test_retired_entry_points_are_absent():
    for directory in RETIRED:
        assert not (directory / "SKILL.md").exists(), directory
        assert not (directory / "README.md").read_text(encoding="utf-8").startswith("---"), directory


def test_active_docs_point_to_elite_and_local_links_resolve():
    docs = [directory / "README.md" for directory in RETIRED]
    docs += [
        ROOT / "AGENTS.md",
        ROOT / "README.md",
        ROOT / "georgia-crim-defense/README.md",
        ROOT / "docs/adr/0001-architecture.md",
        ROOT / "docs/reconciliation/CONFLICT_SUPERSESSION_MAP.md",
    ]
    for path in docs:
        links = re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8"))
        assert ELITE in links, path
        for link in links:
            if not link.startswith(("https://", "http://", "#")):
                assert (path.parent / link.split("#")[0]).exists(), (path, link)


def test_every_referenced_file_exists():
    missing = []
    for path in _text_files():
        for ref in re.findall(r"(?:references|templates)/[A-Za-z0-9/_.-]+\.(?:md|csv)", path.read_text(encoding="utf-8")):
            if not (SKILL / ref).is_file():
                missing.append(f"{path.relative_to(SKILL)} -> {ref}")
    assert not missing, missing


def test_archive_inventory_covers_every_topic_and_core_reference():
    inventory = (SKILL / "README.md").read_text(encoding="utf-8")
    refs = SKILL / "references"
    topics = list(refs.glob("[0-9][0-9]-*.md"))
    core = list((refs / "core").glob("*.md"))
    assert len(topics) >= 21 and len(core) >= 7
    for path in topics + core:
        assert f"]({path.relative_to(SKILL).as_posix()})" in inventory, path


def _map_rows():
    rows = []
    for line in MAP.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| (GA-[SCLR]-[0-9-]+) \|", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
            rows.append((m.group(1), cells))
    return rows


def test_authority_map_ids_unique_and_statused():
    rows = _map_rows()
    assert len(rows) >= 100
    ids = [r[0] for r in rows]
    assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
    bad = [i for i, cells in rows if not any(cells[-2].startswith(s) or s in cells[-2] for s in STATUSES)]
    assert not bad, bad


def test_authority_map_recheck_column_present():
    bad = [i for i, cells in rows_with_recheck() if not cells]
    assert not bad, bad


def rows_with_recheck():
    out = []
    for ident, cells in _map_rows():
        recheck = cells[-1]
        ok = re.search(r"\d{4}-\d{2}-\d{2}", recheck) or re.search(r"weekly|quarterly|annual|each|before", recheck, re.I)
        out.append((ident, recheck if ok else ""))
    return out


def test_report_overdue_rechecks_without_failing():
    # Overdue entries are treated as PARTIAL by the skill; list them so the weekly run sees them.
    today = date.today().isoformat()
    overdue = [i for i, recheck in rows_with_recheck() if re.match(r"\d{4}-\d{2}-\d{2}", recheck) and recheck[:10] < today]
    print("Overdue rechecks:", overdue or "none")


def test_learning_ledgers_parse():
    ledger = list(csv.DictReader((SKILL / "references" / "learning" / "weakness-ledger.csv").open(encoding="utf-8")))
    assert ledger and {"id", "status", "verification"} <= set(ledger[0])
    ids = [r["id"] for r in ledger]
    assert len(ids) == len(set(ids))
    log = list(csv.DictReader((SKILL / "references" / "learning" / "learning-log.csv").open(encoding="utf-8")))
    assert all(r["id"] in ids for r in log)


CLIENT_PATTERNS = [
    re.compile(r"\b[A-Z][a-z]+\.[A-Z][a-z]+_(?:19|20)\d{2}_"),          # matter folder labels
    re.compile(r"\b\d{2,4}-?(?:SUCR|SUCV|CR|CV)-?\d{3,}\b"),           # court case numbers
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),                               # SSN shape
    re.compile(r"(?:api[_-]?key|token|password)\s*[:=]\s*\S{8,}", re.I),
]


def test_no_client_identifiers_or_secrets_in_skill():
    hits = []
    for path in _text_files():
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for rx in CLIENT_PATTERNS:
                if rx.search(line):
                    hits.append(f"{path.relative_to(SKILL)}:{n}: {rx.pattern[:30]}")
    assert not hits, hits


# --- Review fixes (2026-11-10): each test pins one fix so it cannot silently regress. ---

def _core(name):
    return (SKILL / "references" / "core" / name).read_text(encoding="utf-8")


def test_matter_reads_require_access_check():
    safeguards = (SKILL / "README.md").read_text(encoding="utf-8")
    assert "AuthContext.assert_matter_access(matter_id)" in safeguards
    assert "not that the requester may see it" in safeguards
    assert "Stop without reading" in safeguards


def test_ledger_never_falls_back_into_a_repository():
    text = _core("learned-intelligence.md")
    assert "./intel/" not in text and "never inside a git repository" in text
    assert "intel/" in (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()


def test_dropbox_writes_follow_permissions_config():
    perms = (ROOT / "config" / "permissions.json").read_text(encoding="utf-8")
    assert '"dropbox": "DISABLED"' in perms
    assert "Dropbox writes must be enabled" in _core("learned-intelligence.md")
    assert "only if Dropbox writes are enabled" in _core("weekly-improvement-protocol.md")


def test_weekly_run_only_proposes_authority_map_changes():
    text = _core("weekly-improvement-protocol.md")
    assert "do not edit the installed map" in text
    assert "the installed map stays unchanged" in text
    assert "carries a proposed result" in text
    assert "Add or update an authority-map entry" not in text


def test_ledger_compilation_uses_entry_ids_not_dates():
    text = _core("learned-intelligence.md")
    assert "Compiled through" not in text and "Compiled entries:" in text


def test_retired_skill_name_not_used_as_a_trigger():
    for path in _text_files():
        for line in path.read_text(encoding="utf-8").splitlines():
            if "ga-criminal-defense-apex" in line:
                assert "replaces" in line, f"{path.relative_to(SKILL)}: {line[:80]}"


def test_every_ledger_item_has_a_regression_row():
    text = (SKILL / "references" / "learning" / "regression-tests.md").read_text(encoding="utf-8")
    rows = set(re.findall(r"^\| ([A-Z]+-\d+)[a-z]? \|", text, re.M))
    ledger = [r["id"] for r in csv.DictReader((SKILL / "references" / "learning" / "weakness-ledger.csv").open(encoding="utf-8"))]
    assert not [i for i in ledger if i not in rows]
    assert "| HYG-04a |" in text and "| HYG-04b |" in text


def test_unread_october_2026_uscr_order_is_not_verified():
    row = next(cells for ident, cells in _map_rows() if ident == "GA-R-08")
    assert "PARTIAL (Oct. 5, 2026 order)" in row[-2]
    assert "order text not read" in row[2]


def test_revocation_credit_counts_confinement_days_only():
    matrix = _core("case-type-attack-matrix.md")
    assert "day-for-day credit from the date" not in matrix
    assert "days at liberty after the violation earn no credit" in matrix
    assert "day-for-day credit from the violation date" not in MAP.read_text(encoding="utf-8")
