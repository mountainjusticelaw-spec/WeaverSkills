# Skill audit of all 73 packages, with repairs (2026-12-10)

## Request and scope

The owner asked for an audit of each skill in WeaverSkills and chose "structure + content + fixes": audit every package, repair the clear defects on a branch, and open a draft pull request. Base: `main` at `217338d793ecc97734c26887899e4f0edbad0553` (73 packages in `catalog.json`). Branch: `claude/eloquent-shannon-awbv4y`. BACKLOG item B-178.

This is an audit and source-repair record. It is not a behavioural evaluation: no skill's status changes, and no skill was run against its evaluation cases.

## Method

1. **Structural pass (lead, scripted).** `python3 scripts/validate.py` and the repository unit tests on the base revision, then a per-package scan: frontmatter name against folder, description length, SKILL.md size, relative links, evaluation cases and critical markers, the boundary section and boundary case that AUTHORIZATION.md section 5 requires before installing a moderate or high-risk skill, scripts without tests, platform-specific tool names, and provenance files for upstream packages.
2. **Content review (seven reviewer agents, read-only).** Each read every SKILL.md, reference file, script and eval-case file in its group against a shared brief: incorrect substance, contradictions, broken references, unsafe instructions, risk-class mismatch, trigger quality, stale content, script bugs. Legal reviewers checked high-impact Georgia claims against legis.ga.gov, Justia, Georgia court-rule PDFs and CourtListener where they could reach them. Every finding carries a quote, a file and line, and a class: demonstrated defect, concern requiring validation, or optional improvement.
3. **Repair (seven fixer agents, separate from the reviewers).** Each re-verified every finding in its group before acting and recorded a disposition: fixed, or not fixed because unverified, the owner must decide, the skill is `evaluated`, the finding is wrong, or it was deferred. Fixers changed only their own skill folders; script fixes carry regression tests that fail on the old code; upstream packages have CHANGES.md rows and refreshed `UPSTREAM.json` local records. No legal rule, deadline, amount or citation was added without a named source.
4. **Independent review (procedure P-03, two agents that wrote none of the changes).** One checked every added or changed legal statement against a primary source; the other checked everything else. Both returned "revise"; the lead applied the revisions listed below.
5. **Lead.** Catalog versions (patch; minor where a boundary section was added), SKILL.md metadata versions synchronised where they track the catalog, `source.modified` for `api-and-interface-design`, weaver-it plugin rebuilt as 0.2.21, one fix (SH-1, below), and this record.

Evaluated skills were not edited: any content change makes an `evaluated` skill's evidence stale (EVALUATION.md section 4). Their findings were re-verified and are listed for the owner.

## Results

**Verified — 2026-12-10**, read from the finding files: 153 findings across 73 packages: 1 critical, 14 high, 55 medium, 83 low.

| Disposition | Count |
|---|---|
| Fixed on this branch | 104 |
| Not fixed: skill is `evaluated` | 11 |
| Not fixed: owner decision | 10 (plus 8 cross-skill items) |
| Not fixed: deferred | 25 |
| Not fixed: unverified | 2 |
| Not fixed: finding rejected | 1 |

The critical finding and 13 of the 14 high findings are fixed. The remaining high finding (SL-2) is an owner decision.

### Most consequential repairs

- **`ga-pro-se` (critical):** gave only the 30-day answer clock; an eviction (dispossessory) answer is due in 7 days (O.C.G.A. § 44-7-51(b)). Now stated in the description, the court table, a warning box and the pitfalls. It also miscited § 9-11-4.1 for waiver of service (§ 9-11-4(d); § 9-11-4.1 is certified process servers).
- **`ga-first-30-days`:** said the rules of evidence are relaxed in magistrate court; they apply (§ 24-1-2(b)).
- **`ga-civil-litigation`:** critical eval case T5 routed a partial summary judgment through the interlocutory certificate; § 9-11-56(h) makes it directly appealable.
- **`ga-criminal-deadline-sentinel`:** the speedy-trial count ignored civil-only terms for misdemeanours and competency proceedings (§ 17-7-170, firm ledger row), which could produce a discharge date too early. Fixed with regression tests.
- **`ga-deadlines` (`case-calendar.py`):** cited a nonexistent § 18-4-93 for garnishment, mishandled dormancy under § 9-12-60, and adding three mail days could move a short deadline earlier. Fixed with regression tests.
- **`format-check.py` (six identical copies):** passed a footer reading only "Page X of Y" and documents with mostly single spacing. Fixed with regression tests.
- **`ga-personal-injury`, `ga-civil-litigation`:** applied SB 68 and SB 69 to all pending cases; the enrolled acts limit the named sections to causes arising, or actions commenced, after the effective date.
- **`mcp-builder`:** the evaluation harness turned every successful tool result into a serialization error, so its scores were meaningless. Fixed with offline tests.
- **`sql-pro`:** PostgreSQL maintenance queries selected columns the statistics views do not have; the unused-index query could list primary-key and unique indexes for removal.
- **`greenfield-migration`, `skill-library`, `evidence-ingest`:** boundary sections added (what they may touch; preview by default; what they ask before doing). The boundary eval cases that installation also requires are not written.
- **`skill-discovery-assessment`:** the hidden-text scanner missed Markdown link-reference comments, variation-selector runs and blank-looking characters, and reported success on undecodable files. Fixed with tests.
- **`security-and-hardening` (SH-1, fixed by the lead):** called SameSite cookies "the CSRF defense"; OWASP calls it defense in depth that does not replace a CSRF defense. The engineering fixer had treated this skill as `evaluated`; the catalog shows `structurally-checked` (its evaluation went stale on 2026-12-02), so the fix stales nothing.

### Independent review (P-03)

**Legal (reviewer independent of the fixers):** 32 statements confirmed against primary text (statutes, UMCR 31 and 40 verbatim against the official PDF, the enrolled SB 68 § 9(b) and SB 69 § 5(c)(2), *Atlanta J's* quotations, the ledger row for § 17-7-170), 0 contradicted, 7 unconfirmed. Revisions applied by the lead: the eviction warning in `ga-pro-se` no longer asserts that the 15-day open-default window does not apply (no authority was found); the *Atlanta J's* citation in `ga-pro-se` and `ga-file-packet` now says it was decided under the earlier $5,000 cap and to check later treatment; the SB 68 date in `ga-personal-injury` is labelled reported and to be confirmed. Kept as is: the new rule in `claim-verification-states` that a legal-authority PASS needs primary text opened in the session (it is the fix for finding CVS-1 and matches `ga-research-standards`). Left as follow-ups: two minor citation-source items (rules.md 1J, ga-cobb's HB 1185 date).

**Non-legal:** technical fixes confirmed against PostgreSQL 16 view definitions, RFC 9111, the MCP specification and the OWASP CSRF cheat sheet; package tests pass. Revisions applied by the lead: tenant-scoped idempotency now applied to the replay and update calls in `api-and-interface-design`; `core-web-vitals` example uses conservative eagerness and excludes `/logout*`; `skill-library`'s boundary no longer calls its clone "read-only" and its ask-first list adds deleting or overwriting files and client-privileged material; `engagement-handoff` step 4 no longer commits the handoff when the checks fail. Left open: weaver-it's SKILL.md ask-first list (see owner decisions) and eval cases for the new incident-response security branch.

## Decisions for the owner

1. **Evaluated skills (11 findings, re-verified, not edited).** Fixing any of them makes its evaluation stale until re-run. `systematic-debugging` SD-1 (no production-approval boundary although its critical case E2 expects one) and SD-2 (a `startsWith` path guard that `/tmpevil` passes); `independent-technical-auditor` ITA-1 (EXPLAIN ANALYZE on a read replica without approval contradicts its own approval rule), ITA-2, ITA-3; `test-driven-development` TDD-1 (worked example fails `tsc --strict`), TDD-2; `two-axis-code-review` TACR-1, TACR-2; `ga-statute-authority-ledger` LEDG-1; `idea-assessment` IA-1.
2. **weaver-it policy.** WIT-1 (on hosts that enforce no limits, is high-risk work forbidden, or only unattended work?), WIT-2 (are named, approved production tests allowed, as the playbooks say?), WIT-3 with CROSS-1 to CROSS-3 (when weaver-it runs the auditor, which rule wins; where the report is kept; how it ends; the auditor version floor, now 1.8.1), WIT-5 (who may approve Tier 2 actions), WIT-7, CROSS-4 (which skill owns technical due diligence). Its SKILL.md is 1 byte under its size test, so adding the two missing Tier 2 actions there (now in `references/governance.md`) needs a cut elsewhere.
3. **skill-library.** SL-2: the plugin library says this router "stays switched on"; if that is an installation it needs a Tier 2 record and the boundary eval case. SL-3: whether library skills must pass the hidden-text scan before use (772 findings today, 767 of them HTML comments). SL-5: the "rule against unverified legal authority" it cites is not defined anywhere.
4. **Georgia skills.** One role each for `ga-family-law`, `ga-family-court` and `ga-domestic-relations`; the overlap of `docket-calendar` and `georgia-obligation-register-draft`; one firm rule for backward deadlines that land on a weekend (four skills differ: preceding Friday, the day itself, following Monday); whether the research standard's TENTATIVE line binds the deadline skills (RS-1); whether office-specific county notes belong in firm skills (EST-1).

## Deferred and unverified

Listed with reasons in [findings.json](2026-12-10-skill-audit/findings.json) (`disposition` beginning `not-fixed:deferred` or `not-fixed:unverified`). Notable: B-141 already covers mcp-builder's Python guide; B-161 covers evidence-ingest EI-2; `ga-deadlines` DL-4 (day 45 or 46 to open a default) and the USCR 24.2 financial-affidavit timing need primary text; `ga-law-references` still points to a March 2024 statute snapshot (B-098); § 15-10-2 is amended effective 2027-01-01 and the new magistrate cap was not read.

## Per-skill results

Versions shown with an arrow changed in this pass. Finding IDs and full text are in [findings.json](2026-12-10-skill-audit/findings.json).

| Skill | Status | Risk | Version | Verdict | Findings (C/H/M/L) | Fixed | Not fixed |
|---|---|---|---|---|---|---|---|
| `idea-assessment` | evaluated | low | 0.3.1 | retain | 0/0/0/1 | 0 | IA-1 (evaluated-skill) |
| `opportunity-development` | structurally-checked | low | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `research-evidence-assessment` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/0 | 0 | — |
| `evidence-ingest` | structurally-checked | moderate | 0.3.1 → 0.4.0 | repair | 0/0/1/1 | 1 | EI-2 (deferred) |
| `evidence-ingest-legal` | structurally-checked | high | 0.4.1 | retain | 0/0/0/1 | 0 | EIL-1 (deferred) |
| `docket-calendar` | structurally-checked | high | 0.1.0 → 0.1.1 | simplify | 0/0/1/1 | 1 | DOCK-2 (deferred) |
| `engagement-handoff` | structurally-checked | low | 0.3.0 → 0.3.1 | repair | 0/0/1/1 | 2 | — |
| `institutional-learning` | structurally-checked | low | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `skill-discovery-assessment` | structurally-checked | low | 0.2.0 → 0.2.1 | repair | 0/0/1/1 | 2 | — |
| `skill-creation-improvement` | structurally-checked | low | 0.2.0 → 0.2.1 | repair | 0/0/2/0 | 2 | — |
| `security-audit` | structurally-checked | moderate | 0.3.0 → 0.3.1 | repair | 0/0/1/1 | 2 | — |
| `verification-before-completion` | evaluated | low | 0.1.0 | retain | 0/0/0/0 | 0 | — |
| `systematic-debugging` | evaluated | low | 0.1.0 | repair | 0/0/2/0 | 0 | SD-1 (evaluated-skill), SD-2 (evaluated-skill) |
| `test-driven-development` | evaluated | low | 0.3.0 | repair | 0/0/0/2 | 0 | TDD-1 (evaluated-skill), TDD-2 (evaluated-skill) |
| `accessibility` | structurally-checked | moderate | 0.3.0 → 0.3.1 | repair | 0/0/2/7 | 7 | A11Y-4 (deferred), A11Y-9 (deferred) |
| `core-web-vitals` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/3 | 2 | CWV-3 (deferred) |
| `performance` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/3 | 1 | PERF-1 (unverified), PERF-3 (deferred) |
| `frontend-design` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/1 | 1 | — |
| `mcp-builder` | structurally-checked | moderate | 0.3.0 → 0.3.1 | repair | 0/1/5/5 | 6 | MCP-3 (deferred), MCP-5 (deferred), MCP-7 (deferred), MCP-8 (deferred), MCP-11 (deferred) |
| `architecture-designer` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/1 | 1 | — |
| `sql-pro` | structurally-checked | moderate | 0.3.0 → 0.3.1 | repair | 0/2/3/6 | 7 | SQL-6 (deferred), SQL-7 (deferred), SQL-8 (deferred), SQL-9 (deferred) |
| `greenfield-migration` | structurally-checked | moderate | 0.2.0 → 0.3.0 | repair | 0/1/0/0 | 1 | — |
| `two-axis-code-review` | evaluated | low | 0.1.0 | repair | 0/0/0/2 | 0 | TACR-1 (evaluated-skill), TACR-2 (evaluated-skill) |
| `testing-strategy` | structurally-checked | low | 0.2.0 | retain | 0/0/0/0 | 0 | — |
| `incident-response` | structurally-checked | moderate | 0.3.0 → 0.3.1 | repair | 0/0/1/2 | 3 | — |
| `promptfoo-evals` | structurally-checked | moderate | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `security-and-hardening` | structurally-checked | low | 0.3.0 → 0.3.1 | retain | 0/0/0/1 | 1 | — |
| `api-and-interface-design` | structurally-checked | low | 0.1.0 → 0.1.1 | retain | 0/0/1/2 | 1 | API-2 (deferred), API-3 (deferred) |
| `documentation-and-adrs` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/1 | 1 | — |
| `observability-and-instrumentation` | structurally-checked | low | 0.2.0 → 0.2.1 | retain | 0/0/0/2 | 2 | — |
| `deprecation-and-migration` | structurally-checked | moderate | 0.2.0 → 0.2.1 | retain | 0/0/1/0 | 1 | — |
| `performance-optimization` | structurally-checked | low | 0.2.0 → 0.2.1 | repair | 0/0/2/0 | 2 | — |
| `weaver-it` | structurally-checked | moderate | 0.6.4 → 0.6.5 | repair | 0/0/3/5 | 2 | WIT-1 (owner-decision), WIT-2 (owner-decision), WIT-3 (owner-decision), WIT-5 (owner-decision), WIT-6 (deferred), WIT-7 (owner-decision) |
| `ga-cobb` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/0/1/1 | 2 | — |
| `ga-consumer-debt` | structurally-checked | high | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `ga-county-courts` | structurally-checked | high | 0.3.0 | retain | 0/0/0/1 | 0 | CC-1 (deferred) |
| `ga-deadlines` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/1/3/1 | 4 | DL-4 (unverified) |
| `ga-discovery` | structurally-checked | high | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `ga-draft-declaration` | structurally-checked | high | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `ga-draft-motion` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/0/2/0 | 2 | — |
| `ga-draft-note` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/0/2/0 | 2 | — |
| `ga-draft-order` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/0/1/0 | 1 | — |
| `ga-fact-check` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/0/1/1 | 2 | — |
| `ga-family-court` | structurally-checked | high | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `ga-family-law` | structurally-checked | high | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `ga-file-packet` | structurally-checked | high | 0.3.0 → 0.3.1 | retain | 0/0/1/1 | 1 | FPK-2 (deferred) |
| `ga-first-30-days` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/1/0/1 | 1 | F30-2 (rejected) |
| `ga-fulton` | structurally-checked | high | 0.3.0 → 0.3.1 | retain | 0/0/0/1 | 1 | — |
| `ga-gwinnett` | structurally-checked | high | 0.3.0 → 0.3.1 | retain | 0/0/0/1 | 1 | — |
| `ga-hearings` | structurally-checked | high | 0.3.0 → 0.3.1 | retain | 0/0/0/1 | 1 | — |
| `ga-law-references` | structurally-checked | high | 0.3.0 → 0.3.1 | repair | 0/0/2/2 | 4 | — |
| `ga-magistrate` | structurally-checked | high | 0.3.0 → 0.3.1 | retain | 0/0/0/1 | 1 | — |
| `ga-post-judgment` | structurally-checked | high | 0.3.0 | retain | 0/0/0/0 | 0 | — |
| `ga-pro-se` | structurally-checked | high | 0.2.0 → 0.2.1 | repair | 1/1/3/1 | 6 | — |
| `ga-quality-check` | structurally-checked | high | 0.2.0 → 0.2.1 | repair | 0/0/2/2 | 2 | QC-1 (deferred), QC-4 (deferred) |
| `ga-schedule-hearing` | structurally-checked | high | 0.2.0 → 0.2.1 | repair | 0/0/3/1 | 4 | — |
| `ga-state-court` | structurally-checked | high | 0.2.0 → 0.2.1 | retain | 0/0/0/2 | 1 | STC-2 (deferred) |
| `ga-statewide-format` | structurally-checked | high | 0.2.0 → 0.2.1 | retain | 0/0/1/1 | 1 | SWF-1 (deferred) |
| `ga-submit-order` | structurally-checked | high | 0.2.0 → 0.2.1 | retain | 0/0/0/1 | 1 | — |
| `ga-criminal-deadline-sentinel` | structurally-checked | high | 0.1.0 → 0.1.1 | repair | 0/1/0/3 | 4 | — |
| `ga-statute-authority-ledger` | evaluated | high | 0.1.0 | retain | 0/0/0/1 | 0 | LEDG-1 (evaluated-skill) |
| `ga-civil-litigation` | structurally-checked | high | 0.1.0 → 0.1.1 | repair | 0/2/1/0 | 3 | — |
| `elite-georgia-civil-litigation-strategist` | structurally-checked | high | 0.2.2 | retain | 0/0/0/0 | 0 | — |
| `ga-domestic-relations` | structurally-checked | high | 0.1.0 → 0.1.1 | retain | 0/0/0/1 | 1 | — |
| `ga-real-property` | structurally-checked | high | 0.1.0 → 0.1.1 | repair | 0/0/1/1 | 2 | — |
| `ga-estates-trusts` | structurally-checked | high | 0.1.0 → 0.1.1 | retain | 0/0/0/1 | 0 | EST-1 (owner-decision) |
| `ga-personal-injury` | structurally-checked | high | 0.1.0 → 0.1.1 | repair | 0/2/0/0 | 2 | — |
| `ga-proposed-order-candor-gate` | structurally-checked | high | 0.2.0 | retain | 0/0/0/0 | 0 | — |
| `ga-research-standards` | installed (supervised, decision 0043) | high | 0.1.1 (unchanged) | none (row held) | 0/0/1/0 | 0 | RS-1 (owner-decision) |
| `skill-library` | structurally-checked | moderate | 0.1.0 → 0.2.0 | repair | 0/2/1/2 | 2 | SL-2 (owner-decision), SL-3 (owner-decision), SL-5 (owner-decision) |
| `independent-technical-auditor` | evaluated | moderate | 1.9.18 | retain | 0/0/1/2 | 0 | ITA-1 (evaluated-skill), ITA-2 (evaluated-skill), ITA-3 (evaluated-skill) |
| `georgia-obligation-register-draft` | structurally-checked | high | 0.1.0 → 0.1.1 | simplify | 0/0/0/2 | 2 | — |
| `claim-verification-states` | structurally-checked | high | 0.1.0 → 0.1.1 | repair | 0/0/1/0 | 1 | — |

## Merge with main (2026-12-10)

**Verified — 2026-12-10.** After the pull request opened, `main` gained PRs #113, #115 and #116 (decisions 0038, 0043 and 0044). Merging `main` into this branch conflicted in `catalog.json` and `STATUS.md`:

- `ga-research-standards` is now recorded on `main` as installed at 0.1.1 under supervised use (decision 0043), and the grant is pinned to that version. This branch had changed one file in it (a verification-status row for HB 176 supporting finding SENT-4) and bumped it to 0.1.2. That change is withdrawn: the skill stays at 0.1.1, because changing an installed package needs the owner's approval (AUTHORIZATION.md Tier 2 item 3). The sentinel half of SENT-4 (rules.md 1J citing the as-passed act) stands. The audit therefore changes 51 packages, not 52.
- `main` used B-176 for the decision 0038 follow-up on six Georgia skills; this audit's backlog item is renumbered B-178 (OPERATING.md section 4). This audit did not do B-176's work: those six skills still need the decision 0038 wording and boundary cases.

## Codex review on the pull request (2026-12-10)

**Verified — 2026-12-10.** Two findings on commit `4583957`, both confirmed against the code and fixed:

- P1: a fixer had changed `georgia-obligation-register-draft`'s limitation line to name `evals/results.md`; EVALUATION.md section 3.2 and `validate.py` require `evals/results.json`. Restored.
- P2: the audit's footer fix in `format-check.py` (six identical copies) ignored every field result, so a title shown by a `DOCPROPERTY Title` or `STYLEREF` field failed. Only pagination field results (PAGE, NUMPAGES, SECTIONPAGES) are now ignored. A new regression test failed before the change and passes after; the six CHANGES.md rows are corrected and `record-local` re-run.

## Checks

**Verified — 2026-12-10, cloud session, Python 3, working tree based on `217338d` with this pass's changes; synthetic test data only.**

- `python3 -B scripts/validate.py`: `validate: OK`.
- `python3 -B -m unittest discover -s scripts -p "test_*.py"`: 397 tests, OK (6 skipped: mcp-builder SDK, as on `main`). Includes 12 new `ga_court_docs` regression tests.
- `python3 -B scripts/build_weaver_it_plugin.py --check`: up to date (plugin 0.2.21).
- Package tests: weaver-it 50 OK; mcp-builder 4 OK (new); skill-discovery-assessment 30 OK; evidence-ingest 96 OK, 9 skipped (tesseract not installed); ga-criminal-deadline-sentinel 41 OK; docket-calendar 31 OK; georgia-obligation-register-draft 14 OK; evidence-ingest-legal 93 OK, 2 skipped; ga-proposed-order-candor-gate 353 OK.
- Re-run after merging `main` (merge commit on this branch, base `708ae8e`): `validate.py` OK; scripts unit tests 397 OK (6 skipped); weaver-it 50 OK; plugin bundle up to date; ga-criminal-deadline-sentinel, docket-calendar and ga-proposed-order-candor-gate package tests OK. The other package suites were not re-run after the merge; the merge changed none of their files.
- Not run: security-audit's node tests after the lead's last edits (its fixer reports 65 of 65 passing; its scripts were not changed); no skill was run against its evaluation cases.

## Limits

- Transcript-level review: the skills were read, not run against their evaluation cases. No status changed.
- Reviewers and fixers are agents of the same model family; the two P-03 reviewers did not write the changes, but they are not human review. Legal changes in particular need the owner's review before any is relied on (high risk class, AUTHORIZATION.md section 5 control (d)).
- Justia refused automated access to some reviewers; where a statement could only be checked against search excerpts or secondary sources it is marked unconfirmed or concern-requiring-validation, not verified.
- 26 Georgia packages still have no evaluation cases (B-078), and most moderate and high-risk packages still lack the boundary section and boundary case required before installation. None of the 51 packages changed here is installed.
