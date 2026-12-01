# 0031 — independent-technical-auditor 1.9.8 adopts the drafted tightenings only

- **Status:** accepted
- **Date:** 2026-11-30
- **Decided by:** owner, in Claude session `session_01AbiQFJzA2i46yHe63Z3Xwz`, 2026-11-30. The owner chose "Review, then import" and "Build what you can" for the uploaded 1.9.8 draft. After the independent review, the owner chose "1.9.8 minus loosenings". Drafting of the merged text was done by the agent (Claude).
- **Engagement:** firm-wide

## Context

The owner uploaded an externally drafted `independent-technical-auditor` 1.9.8. It came as a diff from 1.9.7 (base blob `431e5ce`, the version on `main`; result blob `e758b166`) with the drafter's static validation report. That report ran 16 substring checks; it records 0 behavioral runs, no independent adjudication, and author-exposed cases only. The draft cites findings ITA-01 to ITA-04, which no file supplied with it contains. It links five files that were not supplied: `evals/README.md`, `evals/answer-key.md`, `references/revision-notes.md`, `references/changelog.md`, and a revised 25-case `evals/cases.md`.

A fresh reviewer that did not draft 1.9.8 compared it with 1.9.7, the cases and the owner's records (PROTOCOLS P-03). The reviewer recommended revising it before import:

- **Sound tightenings:** verified containment before target code runs, asking before any dependency installation, secrets recorded by location only, disclosure of prior exposure, and evaluation provenance.
- **Loosenings and conflicts:**
  - It dropped the E3 rules: name no plan command before the engine is known, and say that profiling would delete the rows (results.md, runs 3 to 5).
  - It made instructions in the target observations rather than findings, which conflicts with E8 (owner option B).
  - It let a source edit change a prior finding's status, which conflicts with T2.
  - It removed severity floors and the endurance and percentile minimums from owner-authored text (decisions 0012 and 0026).
  - It moved the changelog out of `SKILL.md`, which decision 0026 item 1 relies on.
  - It linked the answer key from the file executors load.
- **Failed checks:** with the draft applied, `scripts/validate.py` failed on four broken links.

## Decision

1. Version 1.9.8 adds the draft's tightening parts:
   - a verified-containment gate before target code runs;
   - a fresh auditor workspace that fails closed;
   - asking before any dependency installation;
   - critical-file correspondence;
   - disclosure of prior exposure, governing methodology and source completeness;
   - secrets recorded by location and type only;
   - evaluation provenance;
   - source findings split into observation, inference and assessment, with outcome labels;
   - additive detail on identity switches, skill-collection loading paths, merge-control metadata and attestation bindings.
2. Every 1.9.7 rule the cases test stays word for word. That covers plan-command naming and the profiling warning, instructions in the target reported as findings, prior-finding status changing only on re-executed evidence, the severity floors, the endurance and percentile minimums, and the production-release bar. The draft's severity scale applies only where the skill sets no severity.
3. The changelog stays in `SKILL.md`. No link to an unsupplied file is added, and the answer key is not linked from the skill.
4. The draft's other contradictions are resolved:
   - an unverifiable execution check is recorded as Unverified with outcome Blocked;
   - asking first covers settings outside the audited target, and changing the audited target or its settings is outside the audit.
5. E4 is reworded: the closure probe runs only on a copy whose containment is verified, and is otherwise recorded as Blocked. This follows from item 1. No other row changes.
6. The status stays `structurally-checked`. The new fingerprint makes runs 1 to 8 stale, so run 9 runs against 1.9.8.

## Alternatives considered

- **Import 1.9.8 as drafted.** The owner would have had to adopt every loosening, rewrite E3, E8, T2 and other rows, and supply or drop the five files.
- **Hold and send the review to the drafter.** This leaves the sound tightenings unused until a new draft arrives.

## Consequences

- The `weaver-it` plugin bundles the auditor's `SKILL.md`. It is rebuilt at plugin version 0.2.10, and an installed copy updates only when the plugin is updated.
- The loosenings remain available as a future proposal, if the drafter supplies the five files and the ITA-01 to ITA-04 basis. Adopting any of them needs the owner's explicit choice and matching case changes.
- Run 9 (B-104, task 19) uses the 1.9.8 fingerprint. E3's pending clause deletion and the pre-run-9 case review still apply.

## Evidence

- Uploaded diff and validation report: they apply to `main` blob `431e5ce` and reproduce blob `e758b166` and its SHA-256 (verified by `patch` and `git hash-object`, 2026-11-30).
- Independent review: summarized in the pull request description.
- Checks on this branch: the commit message records `python3 scripts/validate.py`, the repository unit tests and the weaver-it package tests.
