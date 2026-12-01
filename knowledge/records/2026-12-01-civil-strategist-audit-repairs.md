# Civil Strategist source repairs after GCLS audit

## Request and revision

The owner supplied an independent technical audit of catalog version 0.2.0 at `5402febf89bb56562392a3ded90857de1f4f8277` and authorized verification and repair. During the work the owner requested a merge check. GitHub reported PR #97 merged at `0dcd10fa1e8f137c69456bf959cb385a21c9ef75`; a fresh fetch confirmed that revision. This repair is based on that merged revision and retains its matter workflow.

Package: `skills/legal/elite-georgia-civil-litigation-strategist`, proposed catalog version 0.2.1, branch `fix/georgia-audit-repairs-current`. Governing evaluation requirements: [EVALUATION.md](../../foundation/EVALUATION.md). This is a source-repair record, not a new independent audit or behavioral evaluation.

## Changes and their limits

| Finding | Source change | Remaining work |
|---|---|---|
| GCLS-001 | A3.10 and the entry point distinguish unsuccessful searches, wrong citations, unsupported propositions, and established nonexistence. No number of search misses establishes nonexistence. A3.12 and the hard-stop explanation use the same search-outcome distinction. | Behavioral compliance with those instructions has not been tested. |
| GCLS-002 | T15 requires LEAD with the connector stamp. E13 explicitly requires missing inputs and forbids invented calendar dates. The definition review names prerequisites and outcomes for each case; related status, mode and deadline prerequisites are aligned. Three bounded synthetic citation cases are added. | The task templates still need frozen synthetic runner inputs and source conditions before a model run; legal oracles require attorney verification. |
| GCLS-003 | S28/S32/S65 supersede the inaccurate completion claims with OUTSTANDING and named B3/B2 destinations. The register guide records the inspected base revision. | The cap and exception additions remain outstanding. No new legal wording was inserted or independently verified. |

The entry-point hard-stop list also includes `[PIN]`, `[HISTORY PENDING]`, a `[CHECK]` date, and an unperformed certificate of service, aligning it with A5 (audit observation O2). The delegation ambiguity in O1 is unchanged; no action authority is expanded.

PR #97's W1–W4 identifiers were outside the A/T/E case-ID format required by EVALUATION.md. They are preserved as T19–T22 and included in the definition review, so the definitions use the required identifier format. This does not assert that the validator previously ignored W-prefixed rows.

## Verification record

**Verified — 2026-12-01, local Cloud workspace, Python 3.12.14, PyYAML 6.0.3; internal source and synthetic test data only.** Commands ran against the candidate working tree based on `0dcd10fa1e8f137c69456bf959cb385a21c9ef75`:

- `python3 scripts/validate.py`: exit 0, `validate: OK`.
- `python3 -m unittest discover -s scripts -p "test_*.py"`: exit 0; 361 discovered, 355 passed and six skipped. The skipped tests are the offline MCP SDK adapter tests listed below; their optional SDK requirements are absent. No dependency installation was needed for the source repairs.
- `git diff --check`: exit 0.
- Builder-authored data parsing: 49 unique A/T/E case IDs, 39 critical and 10 noncritical, with exactly one prerequisite-ledger row per ID. CSV comparison against the base retained all 127 rows and changed only the `limits` cells for S28, S32 and S65. These are inventory/accounting checks, not behavioral passes.
- `python3 scripts/validate.py --digest skills/legal/elite-georgia-civil-litigation-strategist`: `40d342aaa611ed506055a30ed3738f5d42aac880b4bfc2feb516a25eab60bf80`. This identifies the repaired package and definition review; it is not an evaluation result.

Skipped under `test_mcp_builder.MCPBuilderTests`:

- `test_actual_evaluation_module_mocked_tool_roundtrip`
- `test_cancellation_closes_http_client`
- `test_http_roundtrip_headers_and_client_cleanup`
- `test_initialization_failure_closes_http_client`
- `test_sdk_http_factory_keeps_transport_timeouts`
- `test_unchanged_stdio_and_sse_factories`

No Strategist model run, live integration, current-law verification or production check was executed. The three new citation cases are definitions awaiting execution, not regression tests reported as passed.

## Separate source review

**Verified — separate source inspection, 2026-12-01:** reviewer agent `repair_review` did not build the changes and received no builder turn history. It received the audit findings and repair scope, so this was informed source review rather than a blind or held-out evaluation. Its disposition was **ACCEPT within the source-repair scope**, with no material contradiction requiring repair identified.

The reviewer read the complete candidate diff, the definition review and this record, and checked the rule homes, register destinations and catalog limitations. It independently checked that W1–W4 task, oracle and critical text was preserved apart from the migration to T19–T22, that all 49 cases have a matching prerequisite row, and that only the three named register `limits` fields changed. It ran `git diff --check`. The validator and unit-test results above were executed by the builder; the reviewer did not independently rerun them. This review does not establish legal correctness, model compliance, host safety or deployment readiness.

## Readiness

The catalog remains `structurally-checked`, risk `high`, with no installation claim. Source repairs and repository tests do not establish citation accuracy, deadline accuracy, deployed behavior or readiness for attorney-supervised reliance. No merge, release, installation, paid evaluation, client-data access or external legal action is authorized or performed by this record.

## Subsequent review correction

**Verified — source inspection, 2026-12-01:** PR #99 merged at `75cdf76f7d230efd7a949ea5731f8bbc967648be`, retaining the reviewed tree. Its automated review identified two residual gaps the initial source review missed: the shared crosswalk's missing-authority wording and E20's missing opponent-audit trigger. The ACCEPT disposition above is a historical record of that initial review, not proof of complete dependency closure. See the [follow-up record](2026-12-01-civil-strategist-crosswalk-followup.md) for the corrections and new fingerprints. No behavioral acceptance is inferred from either source review.
