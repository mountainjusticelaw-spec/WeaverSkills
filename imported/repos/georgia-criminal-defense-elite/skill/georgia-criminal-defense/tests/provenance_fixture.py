"""TEST-ONLY fixture: a synthetic provenance record marked INSPECTED, used solely to prove that the
PRIMARY_SOURCE_CHECKED gate logic is reachable when complete evidence exists. It is never written to
data/provenance.json and asserts nothing about the law."""
import contextlib


def synthetic_inspected(lid: str) -> dict:
    return {
        "id": f"TEST-FIXTURE-{lid}", "ledger_ids": [lid], "citations": ["TEST FIXTURE — not a real verification"],
        "source_located": {"status": "LOCATED", "locations": [{"location": "test fixture", "how": "test"}]},
        "text_previously_reported_read": {"status": "REPORTED"},
        "primary_text_directly_inspected": {"status": "INSPECTED", "date": "2099-01-01", "inspector": "TEST",
                                            "document_version": "TEST", "pinpoint": "TEST", "text_inspected": "TEST"},
        "operative_version_confirmed": {"status": "CONFIRMED"},
        "applicability_verified": {"status": "VERIFIED"},
        "subsequent_treatment_checked": {"status": "NOT_CHECKED"},
        "attorney_approval": {"status": "NOT_APPROVED"},
        "quarantine_ids": [],
    }


@contextlib.contextmanager
def inspected(g, *lids, **overrides):
    """Temporarily replace the engine's provenance cache with synthetic INSPECTED records for `lids`."""
    saved = g._PROVENANCE_CACHE
    cache = {}
    for lid in lids:
        rec = synthetic_inspected(lid)
        for k, v in overrides.items():
            rec[k] = v
        cache[lid] = [rec]
    g._PROVENANCE_CACHE = cache
    try:
        yield
    finally:
        g._PROVENANCE_CACHE = saved
