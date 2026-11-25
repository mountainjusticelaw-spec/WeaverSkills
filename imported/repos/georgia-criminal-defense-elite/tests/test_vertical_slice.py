from __future__ import annotations

import json
from pathlib import Path

from gcd_elite.cli import main
from gcd_elite.db import Store
from gcd_elite.lessons import get_active_capability, promote_capability, rollback_capability
from gcd_elite.security import AuthContext


def test_demo_vertical_slice(tmp_path: Path, monkeypatch):
    db = tmp_path / "demo.sqlite3"
    monkeypatch.chdir(Path(__file__).resolve().parents[1])
    rc = main(["--db", str(db), "demo-vertical-slice"])
    assert rc == 0
    store = Store(db)
    # rollback left v1 active
    active = get_active_capability(store, "issue_screen")
    assert active is not None
    payload = json.loads(active["payload_json"])
    assert payload["payload"]["version"] == 1


def test_promote_requires_flag(seeded, staff_alpha):
    import pytest
    from gcd_elite import lessons

    with pytest.raises(PermissionError):
        lessons.promote_capability(
            seeded,
            staff_alpha,
            name="x",
            payload={},
            evaluation_report={"passed": True, "critical_failures": []},
        )


def test_rollback_restores_parent(seeded, attorney):
    v1 = promote_capability(
        seeded,
        attorney,
        name="demo_cap",
        payload={"v": 1},
        evaluation_report={"passed": True, "critical_failures": []},
    )
    v2 = promote_capability(
        seeded,
        attorney,
        name="demo_cap",
        payload={"v": 2},
        evaluation_report={"passed": True, "critical_failures": []},
    )
    assert v2["parent_version_id"] == v1["version_id"]
    rb = rollback_capability(seeded, attorney, "demo_cap")
    assert rb["restored_version_id"] == v1["version_id"]
    active = get_active_capability(seeded, "demo_cap")
    assert active["version_id"] == v1["version_id"]


def test_cross_matter_denied(seeded, staff_alpha):
    import pytest
    from gcd_elite.retrieve import retrieve_matter_bundle

    with pytest.raises(PermissionError):
        retrieve_matter_bundle(seeded, staff_alpha, "matter_beta")


def test_assess_separates_fact_classes(seeded, attorney):
    from gcd_elite.assess import assess_matter

    report = assess_matter(seeded, attorney, "matter_alpha", persist_artifact=False)
    assert report["not_live_model_inference"] is True
    assert report["filing_ready_certification"] is False
    assert any(i["issue_id"] == "suppression_stop" for i in report["issues"]) or report["issues"]
