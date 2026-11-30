# Independent audit of 0998a41: validator acceptance controls (2026-11-30)

- **Status:** findings repaired on branch `claude/eloquent-shannon-awbv4y` (B-149); verification of the repair by an independent auditor pending
- **Audited commit:** `0998a412bef13494373f78d0fd11fb173719c163` (tree `28dff8d1`), pinned; `main` later moved to `4b4c2cf`, which the audit did not cover
- **Auditor:** independent-technical-auditor 1.9.8 run by the owner outside this repository, review with prior exposure; report pasted into Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz` on 2026-11-30. The full report and evidence package are held by the owner and are not copied here.
- **Scope (source-reported by the audit):** partial, read-only. 19 files inspected (13 complete, 6 partial), 29 listed only. No target code, test suite or build was executed; four files were hash-matched to their pinned blobs (including `scripts/validate.py`, blob `de652cdb`).
- **Disposition (source-reported):** insufficient evidence to determine repository-wide readiness; continued synthetic development not barred.

## New findings

| ID | Severity | Evidence | Finding | Repair on this branch |
|---|---|---|---|---|
| WSA-01 | Medium | Source Verified | `parse_cases` keeps the last row for a repeated case ID, so a later non-critical row can replace a critical definition; `json.loads` keeps the last of duplicate keys in `results.json` | `case_table_problems` rejects repeated case IDs and unrecognised Critical values (allowed: yes, no, empty) for every catalogued skill with `evals/cases.md`; `results.json` and `catalog.json` are parsed with duplicate keys rejected |
| WSA-02 | Medium | Source Verified | `supervised_decision_problem` accepted any accepted, owner-decided record, without checking that it grants supervised use of this skill | The record's header (before the first `##`, outside code and comments) must carry `- **Supervised install:** skills=...; version=...; projects=...` naming the skill, its catalog version and every `installed_in` project; Status and Decided by are read from the header only. The decision template and the catalog schema note describe the line |

Both were confirmed by the builder (Claude) at `8068015` before repair: the two functions were unchanged from the audited commit. No catalog entry uses `supervised_install`, and no `evals/cases.md` in the repository has a repeated ID or a Critical value outside yes, no or empty (checked 2026-11-30), so the tightening rejects nothing that exists.

## Verification of the repair (builder-run, not independent)

- 11 new or changed tests in `scripts/test_validate.py` cover: a repeated ID replacing a critical row; an unrecognised Critical value; duplicate keys in `results.json` and `catalog.json`; an unrelated accepted decision; a grant for another skill, version or project; a grant only below the header, in a code block or in a comment; and a grant listing several skills and projects. Each new rejection test fails against the previous `validate.py` (11 failures) and passes against the repaired one.
- `python3 scripts/validate.py`: OK; repository tests: OK (6 mcp-builder SDK skips, as on `main`).
- Matching a grant's fields is not authentication of the owner's approval; the owner still checks that when approving an installation (AUTHORIZATION.md section 5).

## Prior findings the audit re-checked

The audit's status rows for PR33-01 (branch protection, B-005), PR33-03 (host-alias path classification in the exporter), PR33-09, PR33-12, PR33-13 and PR33-14 are recorded in the owner's copy of the report; this repair does not change them. PR33-03's alias case (a resolved path can lose a lexical host-folder component) remains open.
