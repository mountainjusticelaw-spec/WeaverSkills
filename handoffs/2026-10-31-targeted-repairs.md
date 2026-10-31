# Handoff — Targeted repairs (PR #2 and PR #3)

- **Status:** closed (2026-10-31: PR #3 and PR #2 merged on the owner's instruction, decision 0004; later work continues from `main`)
- **From → to:** Claude cloud session → owner (review; Tier 2 decisions), then ChatGPT/Codex or a later Claude session
- **Date:** 2026-10-31

## Engagement and objective

Firm-wide. Bounded repairs requested in the owner's brief "Claude — targeted WeaverSkills repairs" (2026-10-31): portable spending and disclosure boundaries; owner decisions versus repository incorporation; proportional approval and TDD recovery; safe YAML validation; full package inventory; two content corrections; machine-checkable evaluation evidence. No merge, publication, installation, paid model call, Supabase configuration, or settings change.

## Revisions and PR relationships

| | Branch | Base | Head before repairs | Head after repairs |
|---|---|---|---|---|
| `main` | `main` | — | `030657d7ed959c747904d587c5895cf1b775d44a` | unchanged |
| PR #2 (draft) | `claude/weaverskills-foundation-byneh5` | `main` | `aaef028fd22d10fa45bdd0d6979253a510620b30` | `bd5d13f2ad59c13bef9b36cd2267a1bce16139c1` + the commit adding this handoff (see PR #2 head) |
| PR #3 (draft, stacked on PR #2) | `fix/validator-review-findings` | `claude/weaverskills-foundation-byneh5` | `1f89fec8dbf9d7af968534f01729fb8d74189ec9` | `f763dd928f7c26f9012421e3e53bae6c7008410f` |

PR #3 history (no rewrite): `1f89fec` (its original fixes, kept) → `1c286cf` (merge of PR #2 branch at `bd5d13f`) → `0ee8f29` (validator repairs) → `f763dd9` (boundary regression test, hint paths). Package and foundation repairs are on PR #2; validator, tooling, CI, and the evaluation-evidence standard they enforce are on PR #3. The combined result (PR #2 merged with PR #3) is PR #3's head; it was verified in a disposable worktree without merging either PR.

## Work completed, by repair

| # | Repair | Branch | Files |
|---|---|---|---|
| 1 | Portable spending and disclosure boundaries | PR #2 | `skills/ai-engineering/promptfoo-evals/SKILL.md`, `.../references/eval-patterns.md`; `skills/integrations/mcp-builder/SKILL.md`, `.../reference/evaluation.md`; `skills/security/security-audit/SKILL.md`; `skills/reliability/incident-response/SKILL.md` (wording no longer depends on WeaverSkills records) |
| 2 | Owner decisions versus incorporation | PR #2 | `decisions/0003-owner-decisions-versus-incorporation.md` (new); status lines in `decisions/0001`, `decisions/0002`, `decisions/_TEMPLATE.md`; version lines in all six `foundation/` files; `STATUS.md`. Original wording preserved in each corrected line |
| 3 | Proportional approval and TDD recovery | PR #2 | `skills/security/security-and-hardening/SKILL.md`, `.../references/hardening-patterns.md`; `skills/engineering/test-driven-development/SKILL.md` |
| 4 | Safe YAML validation | PR #3 | `scripts/validate.py`, `scripts/test_validate.py`, `scripts/requirements.txt` (PyYAML 6.0.3), `.github/workflows/validate.yml`, `README.md`, `CLAUDE.md`, `AGENTS.md` |
| 5 | Package inventory coverage | PR #3 | `scripts/validate.py` (no skipped directories in packages; caches and installs prohibited; secret scan of committable files no longer skips them), `scripts/upstream.py` (retrieval excludes them) |
| 6 | Content errors | PR #2 | `skills/web/accessibility/SKILL.md` (WCAG large text in points: 18pt / 14pt bold, about 24px / 18.5px); `skills/data/sql-pro/references/query-patterns.md` (PostgreSQL 12+ CTE folding and materialization) |
| 7 | Evaluation evidence | PR #3 | `scripts/validate.py` (results.json, content digest, case coverage, critical outcomes, accepted limitations, metadata); `foundation/EVALUATION.md`; `templates/skill/evals/results.json` (new), `templates/skill/evals/results.md` |
| — | Local change evidence | PR #2 data, PR #3 enforcement | `UPSTREAM.json` "local" section in all 14 adapted packages; `scripts/upstream.py record-local`; validator check |
| — | Isolated-copy regression test | PR #3 | `scripts/test_package_boundaries.py` (new) |

## Provenance, adaptation, catalog, and version records

- Every modified imported file has a new row in its package's `CHANGES.md` (promptfoo-evals rows 5-6, mcp-builder 5-6, security-audit 2, incident-response 5, security-and-hardening 6-7, test-driven-development 6, accessibility 3, sql-pro 2), with reasons and, for content corrections, the primary sources.
- Upstream hashes under `files` in `UPSTREAM.json` are unchanged. Local hashes of every changed file are recorded separately under `local` for all 14 adapted packages; `scripts/upstream.py record-local` reproduces them exactly.
- Local versions raised to 0.2.0: promptfoo-evals, mcp-builder, security-audit, incident-response, security-and-hardening, test-driven-development, accessibility, sql-pro. `source.modified` was already true for all of them. `upstream.py diff` still reproduces each upstream-to-local comparison.
- No package changed status; all 29 remain `structurally-checked`.

## Commands actually run and results

| Command / check | Where | Result |
|---|---|---|
| `python3 scripts/validate.py` | PR #2 head `bd5d13f` | OK |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | PR #2 head | 29 tests OK |
| `python3 scripts/validate.py` | PR #3 head `f763dd9` | OK |
| unit tests | PR #3 head | 49 tests OK (20 new across PR #3: 15 validator/tool, 1 isolated-copy boundary test, plus PR #3's original 4) |
| Same two checks | Disposable worktree: PR #2 head merged with PR #3 head (fast-forward to `0ee8f29`, later `f763dd9` adds only the test) | OK; 48 then 49 tests OK |
| Seeded faults in disposable copies of the combined tree (`negative.sh`, scratch) | duplicate key; unterminated quote; malformed nested metadata; non-string metadata value; `node_modules` in a package; `.venv` in an original package; unrecorded local edit; governance reference; evaluation evidence: valid synthetic, stale content, failed critical, missing case, incomplete metadata | Each fault rejected with a specific message; the structurally valid synthetic evidence was accepted (validator test only, not an evaluation; not committed) |
| Isolated package-copy check (5 packages copied alone, no root files) | combined tree | All pass |
| Same isolated check | pre-repair `aaef028` | All 5 fail (26 problems), so the check detects the gap |
| `upstream.py record-local` on a scratch copy of sql-pro | combined tree | Output identical to the committed local record |
| `validate.py` with PyYAML hidden | PR #3 head | Exit 2 with install instructions |
| `pip download PyYAML==6.0.3 --no-deps` | scratch | Wheel available (not installed) |

Primary sources fetched for corrections (2026-10-31): W3C WCAG 2.2 (large-scale text definition) and Understanding SC 1.4.3 (point/pixel relationship); PostgreSQL 18 documentation, WITH Queries section 7.8.3. Promptfoo telemetry and sharing behavior: Promptfoo docs at the pinned revision `5582f34`.

Kinds of evidence, kept distinct: static inspection (reading sources and packages), structural checks (validator and unit tests), synthetic execution (seeded faults, tool round trips in temporary directories), host discovery (none new in this repair; earlier Claude Code scratch observation unchanged), behavioral evaluation (none), installation (none).

## Findings repaired, deferred, unresolved

- **Repaired:** all seven requested repairs; local change evidence; validator hint paths.
- **Deferred (B-040):** three firm-original skills refer to repository governance (`Tier 2`, `foundation/AUTHORIZATION.md`, `foundation/OPERATING.md`, `foundation/EVALUATION.md`) in `engagement-handoff`, `institutional-learning` templates, and `skill-creation-improvement`. The new portability rule covers imported packages only, as briefed.
- **Deferred (B-036):** remaining recorded content concerns, triaged in BACKLOG, not corrected.
- **Unresolved, owner:** decision 0003 rows; Dropbox folder (B-002); Vercel license handling (B-030); share-alike references (B-034); persona lines (B-035); merging either PR.

## Open questions and blockers

The open questions listed in decision 0003; merging is Tier 2 and was not authorized.

## Expected next output

Owner review of PR #2 and PR #3. Then evaluation runs (B-003) recorded in `evals/results.json` per the new standard, and the Codex check (B-008).

## Acceptance criteria

Validator and all unit tests pass on both heads and on the combined result; isolated-copy boundary test passes; no package promoted without a current `results.json` run.

## Dependencies and responsibility

Owner: review, merge decisions, open questions. CI needs `pip install -r scripts/requirements.txt` (added to the workflow on PR #3).

## Applicable authorization

The owner's repair brief authorized the listed repairs and checks on the current branches, including commits to PR #3's branch. No merge, publication, installation, paid model call, Supabase configuration, or settings change was made.

## Follow-up: two remaining findings closed (owner brief "Close two remaining WeaverSkills findings", 2026-10-31)

Branches were not merged into each other this time; the combination was tested only in a disposable scratch worktree.

| | Branch | Base | Head reviewed | Head after follow-up |
|---|---|---|---|---|
| PR #2 | `claude/weaverskills-foundation-byneh5` | `main` `030657d7ed959c747904d587c5895cf1b775d44a` | `4470cad169708ff6f01562595e262c21c2bf3558` | `4c3d2c38e69a64d04623aff84ff773165ea648cd` + the commit adding this section (see PR #2 head) |
| PR #3 | `fix/validator-review-findings` | PR #2 branch (merge-base `bd5d13f`) | `f763dd928f7c26f9012421e3e53bae6c7008410f` | `79967c38a6288f83a323f1a2016e374b62506994` |

**Finding 1, evaluation freshness (PR #3, `4ea6a74`, `79967c3`).** The evaluation fingerprint (`content_digest`, `validate.py --digest`) now covers package content and case definitions: every package file including `evals/cases.md` and other case-defining files under `evals/`, excluding the firm's provenance records and result artifacts (`evals/results.json`, `evals/results.md`, `evals/results/`, `evals/runs/`, `evals/reports/`). Files: `scripts/validate.py`, `scripts/test_validate.py` (3 new tests), `foundation/EVALUATION.md`, `templates/skill/evals/results.json`. Evidence: the 3 new tests fail on the previous validator `f763dd9` (4 failures including subtests) and pass now; on a disposable copy of the combined tree with synthetic evidence for `verification-before-completion`, changing T1's expected behavior or making A3 critical made the evidence stale, and adding result artifacts to the firm-original `idea-assessment` left the fingerprint identical (`7406c286…`) and the evidence accepted. Remaining limitation (documented in EVALUATION.md): in imported packages, PR #3's inventory rule still counts any `evals/` file other than `cases.md`, `results.md`, `results.json` as a local addition to declare; kept so files such as `evals/run.sh` cannot escape accounting.

**Finding 2, TDD approval gate (PR #2, `4c3d2c3`).** `skills/engineering/test-driven-development/SKILL.md`: "Any other exception needs your human partner's instruction" replaced by proportionate judgment (follow project requirements and instructions already given; one-sentence reason; alternative verification fitted to the risk; never described as test-driven; test-first preferred; spending, disclosure, production, and access limits not relaxed); the closing line points to the same rule. "Ask your human partner" under "Don't know how to test" is advice to seek help, not an approval gate, and was kept. Records: CHANGES.md row 7, UPSTREAM.json local hash for SKILL.md (upstream revision and hashes unchanged; `record-local` reproduces the record exactly), catalog and VERIFICATION.md 0.3.0, eval case E2 updated and E3 added (not run).

**Commands and results (follow-up).**

| Check | Where | Result |
|---|---|---|
| `python3 scripts/validate.py` | PR #2 `4c3d2c3`; PR #3 `79967c3` | OK; OK |
| unit tests | PR #2; PR #3 | 29 OK; 52 OK |
| validator + tests | combined in disposable worktree (`4c3d2c3` merged with `4ea6a74`, local only) | OK; 52 OK |
| new fingerprint tests against old validator `f763dd9` | scratch | 4 failures (expected) |
| `upstream.py record-local` on a copy of the TDD package | combined tree | identical to committed record |
| `upstream.py diff` for TDD | combined tree | reproducible comparison against obra/superpowers `2ce8aa1` |
| isolated copy of the TDD package | scratch | no approval-gate wording; new rule present |
| synthetic evidence edits on real packages (`fingerprint_e2e.sh`) | scratch copies | as described under Finding 1 |

No package was promoted; all 29 remain `structurally-checked`. Synthetic records exercised the validator only and were not committed.
