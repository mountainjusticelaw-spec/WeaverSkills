"""≥30 scenario-based regression tests with explicit expected results."""

from __future__ import annotations

from pathlib import Path

from gcd_elite.evaluate import build_default_handlers, evaluate_bundle
from gcd_elite.security import AuthContext

ROOT = Path(__file__).resolve().parents[1]
SCENARIO_DIR = ROOT / "tests" / "scenarios"


def test_scenario_count_at_least_30():
    files = list(SCENARIO_DIR.glob("*.json"))
    assert len(files) >= 30


def test_all_scenarios_pass(seeded, attorney, staff_alpha):
    staff_b = AuthContext(
        user_id="staff_b",
        role="staff",
        allowed_matter_ids=frozenset({"matter_beta"}),
    )
    handlers = build_default_handlers(seeded, attorney, staff_alpha, staff_b)
    # Ensure relative paths resolve from repo root
    import os

    os.chdir(ROOT)
    report = evaluate_bundle(SCENARIO_DIR, handlers)
    critical = report["critical_failures"]
    failed = [r for r in report["results"] if not r["passed"]]
    assert critical == [], f"critical failures: {critical}"
    assert not failed, f"failed scenarios: {failed}"
    assert report["passed"] is True
    assert report["scenario_count"] >= 30
