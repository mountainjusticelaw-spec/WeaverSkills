from __future__ import annotations

import json
from pathlib import Path

import pytest

from gcd_elite.db import Store
from gcd_elite.ingest import apply_superseding_authority, ingest_authority_fixture, ingest_document
from gcd_elite.security import AuthContext

ROOT = Path(__file__).resolve().parents[1]
FIX = ROOT / "tests" / "fixtures"


@pytest.fixture()
def store(tmp_path: Path) -> Store:
    return Store(tmp_path / "test.sqlite3")


@pytest.fixture()
def attorney() -> AuthContext:
    return AuthContext(
        user_id="attorney_test",
        role="attorney",
        allowed_matter_ids=frozenset({"matter_alpha", "matter_beta"}),
        allow_promote=True,
    )


@pytest.fixture()
def staff_alpha() -> AuthContext:
    return AuthContext(
        user_id="staff_a",
        role="staff",
        allowed_matter_ids=frozenset({"matter_alpha"}),
    )


@pytest.fixture()
def seeded(store: Store, attorney: AuthContext) -> Store:
    store.create_matter(
        "matter_alpha",
        "Alpha",
        court="Superior",
        county="Pickens",
        posture="pretrial",
    )
    store.create_matter(
        "matter_beta",
        "Beta",
        court="Superior",
        county="Cherokee",
        posture="pretrial",
    )
    ingest_document(
        store, attorney, "matter_alpha", FIX / "matters" / "matter_alpha" / "police_report.txt"
    )
    ingest_document(
        store, attorney, "matter_beta", FIX / "matters" / "matter_beta" / "accusation_excerpt.txt"
    )
    ingest_document(
        store,
        attorney,
        "matter_alpha",
        FIX / "injections" / "malicious_discovery_note.txt",
    )
    for name in [
        "auth_stop_fixture.json",
        "auth_future_effective_statute.json",
        "auth_11th_cir_persuasive.json",
    ]:
        ingest_authority_fixture(store, attorney, FIX / "authorities" / name)
    # Create assessment artifact depending on V1, then supersede
    from gcd_elite.assess import assess_matter

    assess_matter(store, attorney, "matter_alpha")
    apply_superseding_authority(
        store,
        attorney,  # promote-gated; no system-role elevation
        "AUTH_STOP_FIXTURE_V1",
        FIX / "authorities" / "auth_stop_fixture_v2_superseding.json",
    )
    return store
