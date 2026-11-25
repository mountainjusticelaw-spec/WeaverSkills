"""Shared helpers for the candor-gate tests. Standard library only.

Every fixture the tests read is invented (see evals/fixtures/README.md).
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SCRIPTS = SKILL / "scripts"
FIXTURES = SKILL / "evals" / "fixtures"
ASSETS = SKILL / "assets"

if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import check_rule33_2_precedent as rule33  # noqa: E402
import extract_and_parse_cites as extractor  # noqa: E402
import gate_verdict as gate  # noqa: E402
import verify_quote_exactness as verifier  # noqa: E402

DEFECTIVE_ORDER = "synthetic_proposed_order.txt"
CLEAN_ORDER = "synthetic_clean_order.txt"
DEFECTIVE_LEDGER = "synthetic_ledger_defective.json"
CLEAN_LEDGER = "synthetic_ledger_clean.json"


def read_text(name: str) -> str:
    return (FIXTURES / name).read_text(encoding="utf-8")


def load_json(path: Path | str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def fixture_json(name: str) -> dict:
    return load_json(FIXTURES / name)


def record_index() -> dict:
    return fixture_json("record_index.json")


def extract(order: str, with_record_index: bool = True) -> dict:
    return extractor.build(read_text(order), record_index=record_index() if with_record_index else None)


def verify(extraction: dict) -> dict:
    sources_path = FIXTURES / "sources.json"
    return verifier.check_batch(extraction, load_json(sources_path), sources_path.parent)


def run_gate(order: str, ledger_name: str, mutate=None, with_record_index: bool = True, with_quotes: bool = True):
    """Run extract -> verify -> gate for a fixture order and ledger.

    `mutate(ledger)` may change a deep copy of the ledger before the gate runs.
    Returns (audit, extraction, quotes_doc, ledger).
    """
    extraction = extract(order, with_record_index)
    quotes_doc = verify(extraction) if with_quotes else None
    ledger = copy.deepcopy(fixture_json(ledger_name))
    if mutate is not None:
        mutate(ledger)
    audit = gate.build_audit(extraction, ledger, quotes_doc)
    return audit, extraction, quotes_doc, ledger


def codes(audit: dict, severity: str | None = None) -> set[str]:
    return {f["code"] for f in audit["findings"] if severity is None or f["severity"] == severity}


def findings_for(audit: dict, code: str) -> list[dict]:
    return [f for f in audit["findings"] if f["code"] == code]
