# Complex stress test report (25 cases)

**Branch:** `cursor/independent-audit-stress-23fa`  
**Command:** `PYTHONPATH=src python3 -m pytest -q tests/test_stress_complex.py -v`  
**Result:** **25 / 25 passed** (after one product fix from ST25)  
**Full regression with stress:** **45 passed**

## Case index

| ID | Focus | Result |
|---|---|---|
| ST01 | 50-matter isolation matrix + cross-access deny | PASS |
| ST02 | 20-thread concurrent duplicate ingest | PASS |
| ST03 | Identical bytes across matters; prop/source IDs disjoint | PASS |
| ST04 | Artifact IDs not listed cross-matter | PASS |
| ST05 | Empty user_id / matter_id fail closed | PASS |
| ST06 | Supersede stales only dependent artifacts | PASS |
| ST07 | Promote rejects failed eval + critical_failures | PASS |
| ST08 | Double rollback along capability chain | PASS |
| ST09 | CLI supersede without `--allow-promote` → exit 1 | PASS |
| ST10 | Confidential→global lesson blocked; firm OK | PASS |
| ST11 | Prompt injection quarantined in coverage_gaps | PASS |
| ST12 | SSRF / host spoof URL matrix blocked | PASS |
| ST13 | Allowlisted host resolve-or-fail-closed | PASS |
| ST14 | Path traversal sibling/prefix matrix | PASS |
| ST15 | Offline fetch + non-allowlisted blocked | PASS |
| ST16 | Filing-ready certification never auto-true | PASS |
| ST17 | Unsupported media + injection ⇒ incomplete review | PASS |
| ST18 | Conflicting FACT/DISPUTED retained across assesses | PASS |
| ST19 | Owner-only text absent from staff retrieve JSON | PASS |
| ST20 | `system` role bypasses matter ACL (documented privilege) | PASS |
| ST21 | CLI staff cannot assess unauthorized matter | PASS |
| ST22 | SQLite backup copy restore preserves propositions | PASS |
| ST23 | ~5k-line ingest + assess still finds suppression | PASS |
| ST24 | Meta: ≥8 default scenario handlers are non-falsifiable stubs | PASS |
| ST25 | Parallel assess after supersede; no V1 re-bind; queue stable | PASS |

## Defect found under stress (fixed)

**ST25 initial failure:** Concurrent post-supersession `assess_matter` calls attached superseded `AUTH_STOP_FIXTURE_V1` into new artifact `depends_on`, so a later supersede replay re-filled the review queue (1 → 16).

**Fix:** `assess.py` now records superseded authorities in the report body but binds artifact dependencies only to **live** authority IDs.

## Audit linkage

ST24 confirms independent audit finding **H1** (stub scenario handlers). ST20 confirms **H4** (system ACL bypass). No deadline engine appeared under stress — confirms **H2**.
