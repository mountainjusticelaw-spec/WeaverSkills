"""Regression tests for Bugbot findings on PR #11."""

from __future__ import annotations

from pathlib import Path

import pytest

from gcd_elite.cli import main
from gcd_elite.ingest import apply_superseding_authority, ingest_document
from gcd_elite.retrieve import retrieve_matter_bundle
from gcd_elite.security import AuthContext, safe_join
from gcd_elite.stale import list_review_queue

FIX = Path(__file__).resolve().parents[1] / "tests" / "fixtures"


def test_cli_does_not_bypass_matter_authorization(tmp_path: Path):
    db = tmp_path / "cli.sqlite3"
    # system creates matters
    assert (
        main(
            [
                "--db",
                str(db),
                "--role",
                "system",
                "create-matter",
                "--matter-id",
                "matter_beta",
                "--label",
                "Beta",
            ]
        )
        == 0
    )
    # staff limited to matter_alpha cannot retrieve beta via CLI
    rc = main(
        [
            "--db",
            str(db),
            "--user-id",
            "staff_a",
            "--role",
            "staff",
            "--matter-ids",
            "matter_alpha",
            "retrieve",
            "--matter-id",
            "matter_beta",
        ]
    )
    assert rc == 1


def test_cli_create_matter_requires_authorization(tmp_path: Path):
    db = tmp_path / "cli2.sqlite3"
    rc = main(
        [
            "--db",
            str(db),
            "--role",
            "attorney",
            "--matter-ids",
            "matter_alpha",
            "create-matter",
            "--matter-id",
            "matter_other",
            "--label",
            "Other",
        ]
    )
    assert rc == 1


def test_same_bytes_ingestable_into_two_matters(seeded, attorney):
    path = FIX / "matters" / "matter_alpha" / "police_report.txt"
    # Already in alpha; ingest identical bytes into beta must succeed (distinct source_id)
    result = ingest_document(seeded, attorney, "matter_beta", path)
    assert result["status"] in {"processed", "partial"}
    assert "matter_beta" in result["source_id"]
    docs_a = seeded.get_documents(attorney, "matter_alpha")
    docs_b = seeded.get_documents(attorney, "matter_beta")
    hashes_a = {d["content_hash"] for d in docs_a}
    hashes_b = {d["content_hash"] for d in docs_b}
    shared = hashes_a & hashes_b
    assert shared
    ids_a = {d["source_id"] for d in docs_a if d["content_hash"] in shared}
    ids_b = {d["source_id"] for d in docs_b if d["content_hash"] in shared}
    assert ids_a.isdisjoint(ids_b)


def test_safe_join_blocks_prefix_sibling(tmp_path: Path):
    base = tmp_path / "base"
    base.mkdir()
    evil = tmp_path / "base-evil"
    evil.mkdir()
    (evil / "secret.txt").write_text("x", encoding="utf-8")
    with pytest.raises(PermissionError):
        safe_join(base, "../base-evil/secret.txt")


def test_owner_only_propositions_filtered(seeded, attorney):
    owner_doc = Path(seeded.db_path).parent / "owner_note.txt"
    owner_doc.write_text(
        "FACT: Owner-only strategy: concede stop, fight test.\n", encoding="utf-8"
    )
    ingest_document(
        seeded, attorney, "matter_alpha", owner_doc, access_classification="owner_only"
    )
    staff = AuthContext(
        user_id="staff_a",
        role="staff",
        allowed_matter_ids=frozenset({"matter_alpha"}),
        allow_owner_notes=False,
    )
    bundle = retrieve_matter_bundle(seeded, staff, "matter_alpha")
    statements = [p["statement"] for p in bundle["propositions"]]
    assert not any("Owner-only strategy" in s for s in statements)
    # Attorney with owner notes still sees it
    attorney_notes = AuthContext(
        user_id="attorney_test",
        role="attorney",
        allowed_matter_ids=frozenset({"matter_alpha", "matter_beta"}),
        allow_owner_notes=True,
        allow_promote=True,
    )
    bundle2 = retrieve_matter_bundle(seeded, attorney_notes, "matter_alpha")
    statements2 = [p["statement"] for p in bundle2["propositions"]]
    assert any("Owner-only strategy" in s for s in statements2)


def test_supersede_replay_does_not_duplicate_queue(seeded, attorney):
    q1 = list_review_queue(seeded, attorney, "matter_alpha")
    count1 = len(q1)
    # Replay supersession with same fixture (duplicate ingest path)
    apply_superseding_authority(
        seeded,
        attorney,
        "AUTH_STOP_FIXTURE_V1",
        FIX / "authorities" / "auth_stop_fixture_v2_superseding.json",
    )
    q2 = list_review_queue(seeded, attorney, "matter_alpha")
    assert len(q2) == count1


def test_supersede_requires_promote(seeded, staff_alpha):
    with pytest.raises(PermissionError):
        apply_superseding_authority(
            seeded,
            staff_alpha,
            "AUTH_STOP_FIXTURE_V1",
            FIX / "authorities" / "auth_stop_fixture_v2_superseding.json",
        )
