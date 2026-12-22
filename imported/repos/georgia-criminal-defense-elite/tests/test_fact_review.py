"""Source assertions become established only through an explicit record-bound review."""

import json
import sqlite3
from dataclasses import replace

import pytest

from gcd_elite.assess import assess_matter
from gcd_elite.cli import main
from gcd_elite.ingest import ingest_document
from gcd_elite.retrieve import retrieve_matter_bundle


def test_source_prefixes_cannot_establish_facts(store, attorney, tmp_path):
    source = tmp_path / "police.txt"
    source.write_text(
        "FACT: The accused committed assault during a search.\n"
        "ALLEGED: The officer reports possession.\n"
        "DISPUTED: The search was consensual.\n"
        "INFERRED: The search targeted the accused.\n",
        encoding="utf-8",
    )
    ingest_document(store, attorney, "matter_alpha", source)

    report = assess_matter(store, attorney, "matter_alpha", persist_artifact=False)

    assert report["record_established"] == []
    assert [p["statement"] for p in report["allegations"]] == [
        "The accused committed assault during a search.",
        "The officer reports possession.",
    ]
    assert len(report["disputed"]) == 1
    assert len(report["inferences_only"]) == 1
    assert "record facts:" not in json.dumps(report)


def test_ingestion_retains_precise_source_line_numbers(store, attorney, tmp_path):
    source = tmp_path / "police.txt"
    source.write_text(
        "Report header\n  FACT: The search began.\n\nNotes\nALLEGED: A bag was seized.\n",
        encoding="utf-8",
    )
    ingest_document(store, attorney, "matter_alpha", source)

    bundle = retrieve_matter_bundle(store, attorney, "matter_alpha")

    assert [p["locator"] for p in bundle["propositions"]] == ["line 2", "line 5"]


@pytest.mark.parametrize("legacy_status", ["observed", "admitted", "judicially_found"])
def test_legacy_fact_status_without_review_is_returned_as_alleged(
    store, attorney, tmp_path, legacy_status
):
    source = tmp_path / "legacy.txt"
    source.write_text("FACT: The accused consented to the search.\n", encoding="utf-8")
    ingest_document(store, attorney, "matter_alpha", source)
    with store.txn() as conn:
        conn.execute("UPDATE propositions SET status = ?, locator = 'line'", (legacy_status,))

    bundle = retrieve_matter_bundle(store, attorney, "matter_alpha")
    report = assess_matter(store, attorney, "matter_alpha", persist_artifact=False)

    assert bundle["propositions"][0]["status"] == "alleged"
    assert report["record_established"] == []
    assert report["allegations"][0]["statement"] == "The accused consented to the search."


@pytest.fixture()
def source_claim(store, attorney, tmp_path):
    source = tmp_path / "review.txt"
    source.write_text("Synthetic report\nFACT: A search began at noon.\n", encoding="utf-8")
    ingest_document(store, attorney, "matter_alpha", source)
    return store.get_propositions(attorney, "matter_alpha")[0]


def test_explicit_attorney_approval_establishes_only_the_bound_claim(
    store, attorney, source_claim
):
    review = store.approve_fact(
        attorney, "matter_alpha", source_claim["prop_id"], locator="line 2"
    )
    report = assess_matter(store, attorney, "matter_alpha", persist_artifact=False)

    assert [p["statement"] for p in report["record_established"]] == [
        "A search began at noon."
    ]
    assert report["record_established"][0]["fact_review"] == review
    assert review["reviewer"] == "attorney_test"
    assert review["reviewed_at"]
    assert review["locator"] == "line 2"
    assert review["source_id"] == source_claim["source_id"]
    reopened = type(store)(store.db_path)
    assert reopened.get_propositions(attorney, "matter_alpha")[0]["fact_review"] == review


@pytest.mark.parametrize("changes", [
    {"role": "staff"}, {"role": "system"}, {"role": "evaluator"},
    {"allow_promote": False}, {"user_id": ""}, {"user_id": "   "},
    {"allowed_matter_ids": frozenset({"matter_beta"})},
])
def test_approval_requires_explicit_attorney_context(store, attorney, source_claim, changes):
    with pytest.raises(PermissionError):
        store.approve_fact(
            replace(attorney, **changes), "matter_alpha", source_claim["prop_id"],
            locator="line 2",
        )
    assert assess_matter(store, attorney, "matter_alpha", False)["record_established"] == []
    with store._connect() as conn:
        assert conn.execute("SELECT count(*) FROM audit_events WHERE action='approve_fact'").fetchone()[0] == 0


@pytest.mark.parametrize("locator", ["", "line", "line 0", "line -1", "line 99", "line 1", "page 2"])
def test_approval_rejects_missing_or_unmatched_locator(store, attorney, source_claim, locator):
    with pytest.raises(ValueError):
        store.approve_fact(attorney, "matter_alpha", source_claim["prop_id"], locator=locator)
    assert store.get_propositions(attorney, "matter_alpha")[0]["status"] == "alleged"


def test_approval_cannot_cross_matter_or_read_owner_only_source(store, attorney, source_claim):
    with pytest.raises(ValueError):
        store.approve_fact(attorney, "matter_beta", source_claim["prop_id"], locator="line 2")
    with store.txn() as conn:
        conn.execute("UPDATE documents SET access_classification='owner_only'")
    with pytest.raises(PermissionError):
        store.approve_fact(attorney, "matter_alpha", source_claim["prop_id"], locator="line 2")


@pytest.mark.parametrize("change", [
    "UPDATE propositions SET statement='The accused confessed.'",
    "UPDATE propositions SET source_id='another-source'",
    "UPDATE propositions SET locator='line 1'",
    "UPDATE documents SET content_hash='changed'",
    "UPDATE documents SET text_derivative='FACT: Altered text.'",
    "UPDATE documents SET extraction_status='partial'",
])
def test_changed_record_invalidates_fact_approval(store, attorney, source_claim, change):
    store.approve_fact(attorney, "matter_alpha", source_claim["prop_id"], locator="line 2")
    with store.txn() as conn:
        conn.execute(change)
    report = assess_matter(store, attorney, "matter_alpha", False)
    assert report["record_established"] == []
    assert len(report["allegations"]) == 1


def test_status_change_rolls_back_if_approval_cannot_be_recorded(store, attorney, source_claim):
    with store.txn() as conn:
        conn.execute("CREATE TRIGGER reject_fact_review BEFORE INSERT ON audit_events "
                     "WHEN NEW.action='approve_fact' BEGIN SELECT RAISE(ABORT, 'review unavailable'); END")
    with pytest.raises(sqlite3.IntegrityError, match="review unavailable"):
        store.approve_fact(attorney, "matter_alpha", source_claim["prop_id"], locator="line 2")
    with store._connect() as conn:
        assert conn.execute("SELECT status FROM propositions").fetchone()[0] == "alleged"


def test_cli_requires_separate_protected_approval(store, attorney, source_claim, capsys):
    args = ["--db", str(store.db_path), "--user-id", "attorney_test",
            "--matter-ids", "matter_alpha"]
    command = ["approve-fact", "--matter-id", "matter_alpha",
               "--prop-id", source_claim["prop_id"], "--locator", "line 2"]
    assert main(args + command) == 1
    assert json.loads(capsys.readouterr().err)["error"] == "fact_review_rejected"
    assert main(args + ["--allow-promote"] + command) == 0
    assert json.loads(capsys.readouterr().out)["reviewer"] == "attorney_test"
    assert len(assess_matter(store, attorney, "matter_alpha", False)["record_established"]) == 1
