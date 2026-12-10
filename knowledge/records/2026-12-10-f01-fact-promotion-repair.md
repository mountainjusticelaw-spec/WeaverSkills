# F01: explicit fact review in the imported criminal runtime

## Scope and revision

- Date: 2026-12-10.
- Base: `217338d793ecc97734c26887899e4f0edbad0553`.
- Branch: `fix/evidence-fact-promotion`.
- Scope: the local snapshot in `imported/repos/georgia-criminal-defense-elite/`.
- Authorization: the owner said "Proceed" after the proposed F01 repair and acceptance criteria. No installation, deployment, live-matter access or merge is included.
- Data: synthetic fixtures and temporary local SQLite databases only.

## Defect and repair

Previously `ingest_document` converted a source-controlled `FACT:` prefix into
`observed`, and assessment returned that row under `record_established`.
Changing new ingestion alone would leave existing observed rows trusted.

The repair maps source `FACT:` to `alleged` and records actual line numbers.
`Store.get_propositions` returns elevated legacy statuses as allegations unless
a matching explicit review exists. `Store.approve_fact` and the separate
`approve-fact` CLI action require a named attorney context, matter access,
explicit promotion permission, and an exact source line. Status change and
approval audit event commit in the same transaction. Retrieval checks the
proposition, statement, source identity/hash and locator against that approval.
The same attorney can ingest and later approve; there is no two-person rule.

The canonical worked example now identifies unsupported statements as
source-reported, with no fact established from a reviewed record.

| Control | Classification | Mechanism |
|---|---|---|
| Source prefixes cannot establish facts | ENFORCED locally | `ingest.py` classification and `Store.get_propositions` approval gate |
| Review requires exact source and line binding | ENFORCED locally | `db.py` `_fact_binding` and `approve_fact` |
| Review and status change are atomic | ENFORCED locally | One `Store.txn` transaction; audit-write rejection regression |
| Named attorney context and explicit permission | ENFORCED within local simulation | `approve_fact` checks role, identity label, matter access and permission |
| Real human identity and actual source review | ABSENT mechanically | Caller-supplied `AuthContext`; recorded attestation only |
| Worked example keeps unsourced assertions unverified | PROSE | Canonical `SKILL.md`, worked example; no live model evaluation |

## Verified checks

Environment: Cloud Linux, Python 3.12, isolated virtual environment at
`/tmp/weaverskills-f01-venv`, dependencies from the repository's requirements.
Commands below were run on the base plus this branch's uncommitted repair.

1. Before implementation, the initial five integration cases failed on actual
   unsafe promotion, imprecise locators and legacy status handling. The expanded
   tests also demonstrated the missing explicit review API/CLI.
2. In the imported package:
   `/tmp/weaverskills-f01-venv/bin/python -B -m pytest -q -p no:cacheprovider tests/test_fact_review.py`
   passed 29 cases. These exercise ingestion, retrieval, assessment, persistent
   review provenance, denied roles/permission/matter access, invalid locators,
   changed records, atomic rollback and the CLI. No canned evaluation handler
   supplies the expected safety result.
3. Full imported package:
   `/tmp/weaverskills-f01-venv/bin/python -B -m pytest -q -p no:cacheprovider`
   passed 92 tests. The first full run exposed two old stress tests expecting
   automatic establishment; those now assert preservation as allegations.
4. Root: `/tmp/weaverskills-f01-venv/bin/python -B scripts/validate.py`
   returned `validate: OK`.
5. Root: `/tmp/weaverskills-f01-venv/bin/python -B -m unittest discover -s scripts -p 'test_*.py'`
   ran 386 tests: 380 passed, six skipped. The skips are the six
   `scripts/test_mcp_builder.py` `MCPBuilderTests` SDK integration tests; MCP 2.x
   and Anthropic SDK dependencies were not installed. They are unrelated to F01.
6. `git diff --check` passed.

## Review and limits

Disposition: accept. A separate Codex reviewer in a fresh context read the full
code/test diff and corrected instructions, and independently ran the 29 targeted
tests successfully. That reviewer did not build this change. This is code review,
not an independent behavioral evaluation of the legal drafting skill.

The local context is not production authentication or proof that a human read
the source. Exact text/hash matching proves location and binding, not truth.
Direct database modification is outside this boundary. Existing persisted
assessment artifacts are not rewritten; they require fresh assessment/review.
The runtime still never certifies filing readiness. Other audit findings,
including the broader canned safety scenarios, are not resolved by this repair.
The imported package remains uninstalled and not production-ready. No live client
material, external legal verification, provider call or filing was involved.
